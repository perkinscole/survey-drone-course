import copy
import math

from roverlab.config import RoverConfig
from roverlab.executive import Executive
from roverlab.odometry import Odometer, Pose, bearing_to, step_pose, ticks_to_m, wrap
from roverlab.sequence import parse
from roverlab.sim import SimRover, World

SQUARE = parse("SEQ 1\n" + "DRIVE 1\nTURN 90\n" * 4 + "END\n")


def test_ticks_to_distance():
    assert abs(ticks_to_m(20, 0.063, 20) - math.pi * 0.063) < 1e-12
    assert abs(ticks_to_m(101, 0.063, 20) - 1.0) < 0.005


def test_straight_step_and_turn_on_the_spot():
    p = step_pose(Pose(), 0.5, 0.5, 0.15)
    assert (round(p.x, 6), round(p.y, 6), p.heading) == (0.5, 0.0, 0.0)
    quarter = math.pi / 2 * 0.15 / 2  # each side rolls this far, opposite ways
    p = step_pose(Pose(), -quarter, quarter, 0.15)
    assert abs(p.heading - math.pi / 2) < 1e-9 and abs(p.x) < 1e-9


def test_many_small_steps_make_a_circle():
    # Left side 0.9 mm and right side 1.1 mm per step on a 0.15 m track.
    p = Pose()
    for _ in range(100000):
        p = step_pose(p, 0.0009, 0.0011, 0.15)
        if abs(p.heading) < 1e-3 and abs(p.x) < 1e-3 and p.y < 0.01 and _ > 10:
            break
    radius = 0.15 / 2 * (0.0011 + 0.0009) / (0.0011 - 0.0009)
    assert abs(radius - 0.75) < 1e-9
    assert math.hypot(p.x, p.y) < 0.01  # back at the start after one lap


def test_gyro_heading_replaces_encoder_heading():
    p = step_pose(Pose(), 0.1, 0.2, 0.15, d_heading=0.0)
    assert p.heading == 0.0 and abs(p.x - 0.15) < 1e-12


def test_wrap_and_bearing():
    assert abs(wrap(math.radians(190)) - math.radians(-170)) < 1e-9
    assert abs(bearing_to(Pose(0, 0, math.pi / 2), 0, 1)) < 1e-9
    assert abs(bearing_to(Pose(), 0, 1) - math.pi / 2) < 1e-9


def test_odometer_needs_the_commanded_direction():
    cfg = RoverConfig()
    o = Odometer(cfg)
    o.update((0, 0), 1, 1)
    o.update((10, 10), -1, -1)  # the encoders cannot tell: we said backward
    assert o.pose.x < 0 and abs(o.total_m - 10 * cfg.m_per_tick) < 1e-9


def test_square_with_gyro_closes_within_10_cm():
    cfg = RoverConfig()
    hw = SimRover(cfg)
    r = Executive(hw, cfg).run(SQUARE)
    t = hw.truth_pose()
    assert r.mode == "NOMINAL" and r.commands_done == 8
    assert math.hypot(t.x, t.y) < 0.10


def test_square_on_encoders_alone_with_uncalibrated_scrub_is_far_off():
    cfg = RoverConfig(use_gyro=False)
    ground = copy.copy(cfg)          # what the ground really does
    cfg.turn_scrub = 1.0             # what the rover believes: turns do not scrub
    hw = SimRover(ground)
    r = Executive(hw, cfg).run(SQUARE)
    t = hw.truth_pose()
    assert math.hypot(r.pose.x, r.pose.y) < 0.10       # the rover thinks it is home
    assert math.hypot(t.x, t.y) > 1.0                  # it is not


def test_embedding_is_invisible_to_the_encoders():
    cfg = RoverConfig()
    hw = SimRover(cfg, World(stuck_zones=[(0.8, 0.0, 0.2)]))
    r = Executive(hw, cfg).run(parse("SEQ 1\nDRIVE 2\nEND\n"))
    assert r.mode == "NOMINAL" and r.pose.x > 1.9      # reports success
    assert hw.truth_pose().x < 1.0                     # wheels spun in place


def test_sonar_sees_a_rock_ahead_and_not_one_behind():
    cfg = RoverConfig()
    ahead = SimRover(cfg, World(obstacles=[(1.0, 0.0, 0.1)])).read_sensors()["range_m"]
    behind = SimRover(cfg, World(obstacles=[(-1.0, 0.0, 0.1)])).read_sensors()["range_m"]
    assert abs(ahead - 0.9) < 0.03 and behind == cfg.sonar_max_m
