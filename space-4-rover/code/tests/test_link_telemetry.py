import json

import pytest

from roverlab import groundplan, link, sequence, station, telemetry
from roverlab.config import RoverConfig
from roverlab.executive import Executive
from roverlab.sim import SimRover, World

ROCK = World(obstacles=[(1.5, 0.03, 0.15)])
PLAN = sequence.parse("SEQ 2\nGOTO 3 0\nSCAN 12\nEND\n")


def a_result():
    cfg = RoverConfig()
    hw = SimRover(cfg, ROCK)
    return Executive(hw, cfg).run(PLAN)


def test_health_is_21_bytes_and_the_minimum_downlink_is_27():
    r = a_result()
    assert len(telemetry.pack_health(r, 1)) == 21
    d = telemetry.parse_downlink(telemetry.build_downlink(r, 1, 27))
    assert d["bytes"] == 27 and d["events"] == [] and d["track"] == []
    assert abs(d["x_m"] - r.pose.x) < 0.006 and d["mode"] == "NOMINAL"
    with pytest.raises(ValueError):
        telemetry.build_downlink(r, 1, 26)


def test_downlink_never_exceeds_its_budget_and_drops_the_track_first():
    r = a_result()
    for budget in (27, 40, 80, 120, 200, 400):
        data = telemetry.build_downlink(r, 1, budget)
        assert len(data) <= budget
    small = telemetry.parse_downlink(telemetry.build_downlink(r, 1, 90))
    big = telemetry.parse_downlink(telemetry.build_downlink(r, 1, 400))
    assert len(small["events"]) == len(big["events"]) == len(r.events)
    assert len(small["track"]) < len(big["track"]) == len(r.track)
    assert big["science_ranges_m"] and big["hazards"]


def test_packed_downlink_is_several_times_smaller_than_json():
    r = a_result()
    packed = telemetry.build_downlink(r, 1, 400)
    assert len(telemetry.as_json_bytes(r, 1)) > 4 * len(packed)
    json.loads(telemetry.as_json_bytes(r, 1))


def test_damaged_downlink_is_rejected():
    data = bytearray(telemetry.build_downlink(a_result(), 1, 200))
    data[30] ^= 1
    with pytest.raises(ValueError, match="checksum"):
        telemetry.parse_downlink(bytes(data))


def test_thin_keeps_the_ends():
    pts = list(range(100))
    assert telemetry.thin(pts, 5) == [0, 25, 50, 74, 99] and telemetry.thin(pts, 1) == [99] and telemetry.thin(pts, 0) == []


def test_split_and_reassemble_in_any_order():
    payload = bytes(range(256)) * 2
    frames = link.split_message(9, payload)
    assert len(frames) == 3 and max(len(f) for f in frames) <= link.MAX_FRAME
    r = link.Reassembler()
    assert [r.add(f) for f in reversed(frames)][:2] == [None, None]
    r2 = link.Reassembler()
    out = [r2.add(f) for f in (frames[2], frames[0], frames[1])]
    assert out[-1] == payload
    bad = bytearray(frames[0])
    bad[5] ^= 0xFF
    assert r2.add(bytes(bad)) is None and r2.rejected == 1


def test_delayed_channel_holds_frames_for_light_time_and_bit_rate():
    clock = station.FakeClock()
    a, b = link.LoopbackChannel.pair()
    d = link.DelayedChannel(a, one_way_delay_s=240, bits_per_second=100, clock=clock)
    arrive = d.send(b"x" * 50)            # 400 bits at 100 bit/s is 4 s, then 240 s of flight
    assert arrive == 244.0
    second = d.send(b"y" * 50)            # queues behind the first
    assert second == 248.0
    clock.t = 243.9
    d.poll()
    assert b.poll() == []
    clock.t = 244.0
    d.poll()
    assert b.poll() == [b"x" * 50]
    b.send(b"z" * 25)                     # the rover answers at t = 244
    assert d.poll() == []
    clock.t = 244 + 2 + 239.9
    assert d.poll() == []
    clock.t = 244 + 2 + 240
    assert d.poll() == [b"z" * 25]
    assert (d.bytes_up, d.bytes_down) == (100, 25)


def make_loop(world=None, delay=240, bps=100, faults=None, budget=200):
    cfg = RoverConfig()
    clock = station.FakeClock()
    g_end, r_end = link.LoopbackChannel.pair()
    ground = station.GroundStation(link.DelayedChannel(g_end, delay, bps, clock))
    hw = SimRover(cfg, world, faults=faults)
    rover = station.RoverNode(hw, cfg, r_end, downlink_budget=budget)
    return ground, rover, clock, hw


def test_full_cycle_plan_uplink_execute_downlink():
    ground, rover, clock, hw = make_loop(ROCK)
    down, tl = station.simulated_cycle(ground, rover, clock, sequence.encode(PLAN))
    assert down["mode"] == "NOMINAL" and down["commands_done"] == 2 and down["sol"] == 1
    assert abs(down["x_m"] - 3.0) < 0.11 and len(down["science_ranges_m"]) == 12
    assert tl["uplink_arrived_s"] > 240
    assert tl["downlink_received_s"] > 2 * 240 + tl["executed_s"]
    assert tl["downlink_bytes"] <= 200


def test_two_sols_safe_mode_then_resume():
    ground, rover, clock, hw = make_loop(faults=["encoder_dead_left"])
    down, _ = station.simulated_cycle(ground, rover, clock, sequence.encode(sequence.parse("SEQ 1\nDRIVE 2\nEND\n")))
    assert (down["mode"], down["fault"]) == ("SAFE", "STALL")
    hw.faults.clear()
    down, _ = station.simulated_cycle(ground, rover, clock, sequence.encode(sequence.parse("SEQ 2\nDRIVE 1\nEND\n")))
    assert down["mode"] == "SAFE" and down["events"][-1][1] == "REJECTED"
    down, _ = station.simulated_cycle(ground, rover, clock, station.RESUME)
    assert down["mode"] == "NOMINAL" and down["events"][-1][1] == "RESUMED"
    down, _ = station.simulated_cycle(ground, rover, clock, sequence.encode(sequence.parse("SEQ 3\nDRIVE 1\nEND\n")))
    assert down["mode"] == "NOMINAL" and down["commands_done"] == 1 and down["sol"] == 3


def test_rover_state_survives_a_restart(tmp_path):
    cfg = RoverConfig()
    path = str(tmp_path / "state.json")
    a, b = link.LoopbackChannel.pair()
    rover = station.RoverNode(SimRover(cfg, ROCK), cfg, b, state_path=path)
    for f in link.split_message(1, sequence.encode(PLAN)):
        a.send(f)
    rover.service()
    again = station.RoverNode(SimRover(cfg), cfg, b, state_path=path)
    assert again.sol == 1 and abs(again.ex.odo.pose.x - 3.0) < 0.11 and len(again.ex.hazard_map) >= 1


def test_tcp_channel_carries_frames():
    import socket
    s1, s2 = socket.socketpair()
    a, b = link.TcpChannel(s1), link.TcpChannel(s2)
    a.send(b"hello")
    a.send(b"\x00" * 150)
    got = []
    for _ in range(50):
        got += b.poll()
        if len(got) == 2:
            break
    assert got == [b"hello", b"\x00" * 150]
    a.close()
    b.close()


def test_ground_route_goes_around_known_hazards():
    hazards = [(1.5, 0.0), (1.5, 0.2)]
    path = groundplan.simplify(groundplan.plan_route((0, 0), (3, 0), hazards), hazards)
    assert path[0] == (0, 0) and path[-1] == (3, 0) and 3 <= len(path) <= 5
    cmds = groundplan.route_to_commands(path)
    assert all(c.op == "GOTO" for c in cmds) and len(cmds) == len(path) - 1
    assert groundplan.plan_route((0, 0), (1.5, 0.1), hazards) is None       # target inside a keep-out
    assert groundplan.simplify(groundplan.plan_route((0, 0), (3, 0), []), []) == [(0, 0), (3, 0)]
