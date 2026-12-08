import math

from roverlab.config import RoverConfig
from roverlab.executive import Executive
from roverlab.fault import MONITORS, Persistence
from roverlab.sequence import parse
from roverlab.sim import ROVER_RADIUS_M, SimRover, World


def run(text, world=None, faults=None, cfg=None):
    cfg = cfg or RoverConfig()
    hw = SimRover(cfg, world, faults=faults)
    ex = Executive(hw, cfg)
    return ex.run(parse(text)), hw, ex


def names(r):
    return [e[1] for e in r.events]


def test_blind_drive_stops_short_of_a_rock_and_keeps_doing_science():
    r, hw, _ = run("SEQ 1\nDRIVE 3\nTURN 90\nWAIT 2\nPHOTO\nEND\n", World(obstacles=[(1.5, 0.0, 0.15)]))
    gap = 1.5 - 0.15 - hw.truth_pose().x
    assert 0.15 < gap < 0.30                       # stopped near the 0.25 m stop distance
    assert r.mode == "NOMINAL" and r.fault == "HAZARD_STOP"
    assert names(r).count("CMD_SKIPPED") == 1      # the TURN was refused
    assert r.commands_done == 2                    # WAIT and PHOTO still ran
    assert len(r.hazards) == 1 and abs(r.hazards[0][0] - 1.35) < 0.08


def test_goto_reaches_a_waypoint_behind_a_rock_it_was_not_told_about():
    world = World(obstacles=[(1.5, 0.03, 0.15)])
    r, hw, _ = run("SEQ 2\nGOTO 3 0\nEND\n", world)
    t = hw.truth_pose()
    assert r.mode == "NOMINAL" and r.commands_done == 1 and "AVOID" in names(r)
    assert math.hypot(t.x - 3.0, t.y) < 0.20       # within 20 cm of the waypoint, in truth
    assert not hw.blocked


def test_goto_never_touches_the_rock():
    world = World(obstacles=[(1.5, 0.03, 0.15)])
    cfg = RoverConfig()
    hw = SimRover(cfg, world)
    ex = Executive(hw, cfg)
    closest = [9.0]
    real_advance = hw.advance

    def watched(dt):
        real_advance(dt)
        closest[0] = min(closest[0], math.hypot(hw.truth.x - 1.5, hw.truth.y - 0.03) - 0.15 - ROVER_RADIUS_M)

    hw.advance = watched
    ex.run(parse("SEQ 2\nGOTO 3 0\nEND\n"))
    assert closest[0] > 0.02


def test_goto_gives_up_when_walled_in():
    wall = [(1.2, y / 10.0, 0.12) for y in range(-15, 16, 2)] + [(x / 10.0, s * 1.5, 0.12) for x in range(-4, 13, 2) for s in (-1, 1)] + [(-0.5, y / 10.0, 0.12) for y in range(-15, 16, 2)]
    r, hw, _ = run("SEQ 3\nGOTO 3 0\nWAIT 1\nEND\n", World(obstacles=wall))
    assert r.fault in ("NO_PATH", "CMD_TIMEOUT")
    assert hw.truth_pose().x < 1.2
    assert hw.cmd == (0.0, 0.0)


def test_dead_encoder_enters_safe_mode_within_a_few_seconds():
    r, hw, ex = run("SEQ 4\nDRIVE 2\nWAIT 1\nEND\n", faults=["encoder_dead_left"])
    assert (r.mode, r.fault) == ("SAFE", "STALL")
    assert r.commands_done == 0 and r.seconds < 4
    assert hw.truth_pose().x < 0.5 and hw.cmd == (0.0, 0.0)
    assert names(r)[-1] == "SAFE_MODE"


def test_pinned_against_a_wall_is_a_stall():
    cfg = RoverConfig(stop_distance_m=0.0)  # pretend the hazard stop is switched off
    r, hw, _ = run("SEQ 4\nDRIVE 2\nEND\n", World(obstacles=[(1.0, 0.0, 0.3)]), cfg=cfg)
    assert (r.mode, r.fault) == ("SAFE", "STALL")


def test_tilt_and_battery_and_reversed_motor():
    r, _, _ = run("SEQ 5\nDRIVE 2\nEND\n", World(tilt_zones=[(1.0, 0.0, 0.2, 35)]))
    assert (r.mode, r.fault) == ("SAFE", "TILT")
    r, _, _ = run("SEQ 5\nWAIT 5\nEND\n", faults=["battery_low"])
    assert (r.mode, r.fault) == ("SAFE", "BATTERY_LOW")
    r, hw, _ = run("SEQ 5\nDRIVE 2\nEND\n", faults=["motor_reversed_left"])
    assert (r.mode, r.fault) == ("SAFE", "OFF_COURSE")
    assert math.hypot(hw.truth_pose().x, hw.truth_pose().y) < 0.3


def test_sonar_lost_inhibits_driving_but_not_safe_mode():
    r, hw, _ = run("SEQ 6\nDRIVE 2\nWAIT 1\nEND\n", faults=["sonar_dead"])
    assert r.mode == "NOMINAL" and r.fault == "HAZARD_STOP" or r.fault == "SONAR_LOST"
    assert hw.truth_pose().x < 0.2 and r.commands_done == 1


def test_safe_mode_rejects_sequences_until_resume():
    r, hw, ex = run("SEQ 4\nDRIVE 2\nEND\n", faults=["encoder_dead_left"])
    assert ex.mode == "SAFE"
    hw.faults.clear()                                 # the fault is repaired
    r2 = ex.run(parse("SEQ 8\nDRIVE 0.5\nEND\n"))
    assert names(r2) == ["REJECTED"] and r2.commands_done == 0   # repaired is not resumed
    ex.resume()
    r3 = ex.run(parse("SEQ 9\nDRIVE 0.5\nEND\n"))
    assert r3.mode == "NOMINAL" and r3.commands_done == 1


def test_rover_checks_the_sequence_again_itself():
    cfg = RoverConfig()
    from roverlab.sequence import Command, Sequence
    hw = SimRover(cfg)
    ex = Executive(hw, cfg)
    r = ex.run(Sequence(3, (Command("DRIVE", (150.0,)),)))
    assert (r.mode, r.fault) == ("SAFE", "BAD_SEQUENCE") and hw.truth_pose().x == 0.0


def test_persistence_ignores_one_bad_reading():
    p = Persistence(0.3)
    assert [p.update(c, t) for t, c in ((0.0, True), (0.1, False), (0.2, True), (0.3, True), (0.5, True))] == [False, False, False, False, True]


def test_every_monitor_has_a_unique_code():
    codes = [v[0] for v in MONITORS.values()]
    assert len(set(codes)) == len(codes) and 0 not in codes
