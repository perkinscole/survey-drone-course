import numpy as np

from forest_sim.forest import (VEHICLE_RADIUS_M, clearance, make_forest, ray_range,
                               segment_clear, sensed_trunks)
from forest_sim.planners import GridAStar, ReactivePlanner
from forest_sim.sim import fly
from forest_sim.speed_limit import brake_test, stopping_distance_m


def test_same_seed_same_forest_and_density_is_right():
    a, b = make_forest(500, 7), make_forest(500, 7)
    assert np.array_equal(a.trunks, b.trunks)
    assert len(a.trunks) == 90  # 500 per hectare on 0.18 hectare
    assert abs(a.stems_per_hectare - 500) < 1
    assert clearance(a, a.start) >= 3.0 and clearance(a, a.goal) >= 3.0


def test_ray_range_reads_distance_to_trunk_surface():
    f = make_forest(0, 0)
    f = type(f)(f.width, f.length, np.array([[15.0, 10.0, 0.5]]))
    assert abs(ray_range(f, (15.0, 2.0), np.pi / 2, 12.0) - 7.5) < 1e-9
    assert ray_range(f, (15.0, 2.0), np.pi / 2, 6.0) is None      # beyond range
    assert ray_range(f, (15.0, 2.0), 0.0, 12.0) is None           # pointing away
    assert ray_range(f, (15.6, 2.0), np.pi / 2, 12.0) is None     # beam passes beside the trunk


def test_sensor_range_and_field_of_view_limit_what_is_seen():
    f = make_forest(0, 0)
    f = type(f)(f.width, f.length, np.array([[15.0, 10.0, 0.2], [20.0, 2.0, 0.2]]))
    p = np.array([15.0, 2.0])
    assert len(sensed_trunks(f, p, np.pi / 2, 12.0)) == 2
    assert len(sensed_trunks(f, p, np.pi / 2, 6.0)) == 1
    assert len(sensed_trunks(f, p, np.pi / 2, 12.0, fov_deg=60)) == 1


def test_segment_clear():
    t = np.array([[5.0, 0.0, 0.5]])
    assert not segment_clear(t, (0, 0), (10, 0), 0.4)
    assert segment_clear(t, (0, 1.5), (10, 1.5), 0.4)
    assert not segment_clear(t, (0, 1.2), (10, 1.2), 0.9)


def test_both_planners_cross_an_empty_plot_in_a_straight_line():
    f = make_forest(0, 0)
    for planner in (ReactivePlanner(), GridAStar()):
        r = fly(f, planner)
        assert r.success
        assert abs(r.path_length_m - 55.0) < 1.5


def test_planners_keep_their_margin_in_a_sparse_forest():
    for seed in range(5):
        f = make_forest(300, seed)
        for planner in (ReactivePlanner(margin=0.5), GridAStar(margin=0.5)):
            r = fly(f, planner)
            assert r.success, (seed, planner.name)
            assert r.closest_approach_m >= 0.45, (seed, planner.name, r.closest_approach_m)


def test_astar_path_never_enters_a_blocked_cell():
    f = make_forest(800, 3)
    p = GridAStar()
    path = p.plan(f)
    assert path is not None
    for q in path[1:-1]:
        assert clearance(f, q) >= VEHICLE_RADIUS_M + p.margin


def test_astar_reports_no_path_when_walled_in():
    f = make_forest(0, 0)
    wall = np.array([[x, 30.0, 0.5] for x in np.arange(0.0, 30.5, 0.5)])
    f = type(f)(f.width, f.length, wall)
    assert GridAStar().plan(f) is None
    r = fly(f, GridAStar())
    assert not r.success and r.stuck


def test_map_based_planner_beats_reactive_in_dense_forest():
    dense = [make_forest(1200, s) for s in range(8)]
    ok_reactive = sum(fly(f, ReactivePlanner()).success for f in dense)
    ok_astar = sum(fly(f, GridAStar()).success for f in dense)
    assert ok_astar > ok_reactive


def test_speed_beyond_the_sensor_causes_crashes():
    forests = [make_forest(400, s) for s in range(10)]
    slow = sum(fly(f, ReactivePlanner(sensor_range=3.0), v_max=1.0, a_max=2.5, latency_s=0.3).collided for f in forests)
    fast = sum(fly(f, ReactivePlanner(sensor_range=3.0), v_max=6.0, a_max=2.5, latency_s=0.3).collided for f in forests)
    assert slow == 0
    assert fast >= 5


def test_stopping_distance_matches_the_brake_test():
    for v in (1.0, 3.0, 5.0):
        d = stopping_distance_m(v, 2.5, 0.3)
        gap = brake_test(v, 6.0, 2.5, 0.3)
        assert abs((6.0 - gap) - d) < 0.1
    assert abs(stopping_distance_m(5.0, 2.5, 0.3) - 6.5) < 1e-9
