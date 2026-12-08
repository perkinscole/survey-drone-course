import math

import pytest

from rocketlab import cluster, limits, motors, sim


def test_thrusts_impulses_and_propellant_add():
    one = motors.load("C6")
    three = cluster.Cluster([one] * 3)
    for t in (0.1, 0.192, 1.0, 1.8):
        assert three.thrust_n(t) == pytest.approx(3 * one.thrust_n(t))
    assert three.total_impulse_ns == pytest.approx(3 * one.total_impulse_ns)
    assert three.propellant_kg == pytest.approx(3 * one.propellant_kg)
    assert three.peak_thrust_n == pytest.approx(3 * one.peak_thrust_n)
    assert three.burn_time_s == one.burn_time_s                      # burn time does NOT add
    assert three.specific_impulse_s == pytest.approx(one.specific_impulse_s)  # nor does specific impulse
    assert three.mass_kg(0) == pytest.approx(3 * one.total_kg)
    assert three.mass_kg(5) == pytest.approx(3 * (one.total_kg - one.propellant_kg))


def test_a_motor_that_does_not_light_gives_no_thrust_and_keeps_its_mass():
    one = motors.load("B6")
    c = cluster.Cluster([one] * 3).with_out(0)
    assert c.lit_count == 2
    assert c.thrust_n(0.3) == pytest.approx(2 * one.thrust_n(0.3))
    assert c.total_impulse_ns == pytest.approx(2 * one.total_impulse_ns)
    assert c.installed_impulse_ns == pytest.approx(3 * one.total_impulse_ns)   # the code counts what is installed
    assert c.propellant_kg == pytest.approx(3 * one.propellant_kg)             # so does the law
    assert c.mass_kg(5) == pytest.approx(3 * one.total_kg - 2 * one.propellant_kg)


def test_cluster_flies_in_the_single_stage_simulator():
    one = motors.load("B6")
    three = cluster.Cluster([one] * 3)
    r3 = sim.simulate(three, 0.117, 50, 0.75, rod_length_m=1.2)
    r1 = sim.simulate(one, 0.039, 50 / math.sqrt(3), 0.75, rod_length_m=1.2)
    # A third of the mass and a third of the frontal area on one motor is the same flight.
    assert r3["apogee_m"] == pytest.approx(r1["apogee_m"], rel=1e-6)
    assert r3["apogee_m"] == pytest.approx(139, abs=1)


def test_weighed_masses_replace_the_file():
    one = motors.load("C6")
    c = cluster.Cluster([one] * 2, weighed_kg=[0.0245, 0.0250])
    assert c.mass_kg(0) == pytest.approx(0.0495)
    assert c.mass_kg(0, total_kg=0.050) == pytest.approx(0.050)


def test_layouts_have_the_right_counts_and_spacing():
    want = {"single": 1, "pair": 2, "inline3": 3, "triangle": 3, "square": 4, "ring6": 6,
            "center+3": 4, "center+4": 5, "center+6": 7, "center+7": 8}
    for name, n in want.items():
        pts = cluster.positions_mm(name, 21)
        assert len(pts) == n
        if n > 1:
            nearest = min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
            assert nearest == pytest.approx(21, rel=1e-6), name
        assert sum(x for x, _ in pts) == pytest.approx(0, abs=1e-9) and sum(y for _, y in pts) == pytest.approx(0, abs=1e-9)
    assert cluster.mount_circle_mm("center+6", 21, 18) == pytest.approx(60)
    assert cluster.mount_circle_mm("triangle", 21, 18) == pytest.approx(42.2, abs=0.1)


def test_thrust_line_moves_away_from_the_dead_motor():
    pts = cluster.positions_mm("triangle", 21)
    assert cluster.thrust_line_offset_mm(pts, [True] * 3)[2] == pytest.approx(0, abs=1e-9)
    x, y, off = cluster.thrust_line_offset_mm(pts, [False, True, True])
    r = 21 / math.sqrt(3)
    assert off == pytest.approx(r / 2) and x < 0 < pts[0][0]
    # Lit thrust times the offset equals the missing motor's thrust times its radius.
    assert cluster.offset_moment_nm(2 * 5.05, off) == pytest.approx(cluster.offset_moment_nm(5.05, r))
    assert cluster.offset_moment_nm(5.05, r) == pytest.approx(0.061, abs=0.001)
    assert cluster.worst_single_out(cluster.positions_mm("center+6", 21)) == 1   # a ring motor, never the centre


def test_direct_staging_needs_a_motor_directly_beneath():
    assert cluster.not_lit_from_below("center+6", 21, "inline3", 21) == []
    assert cluster.not_lit_from_below("center+4", 21, "inline3", 21) == []
    assert cluster.not_lit_from_below("ring6", 21, "triangle", 21 * math.sqrt(3)) == []
    assert cluster.not_lit_from_below("triangle", 36.373, "single", 1) == [0]      # 6 + 3 + 1 stops here
    assert cluster.not_lit_from_below("ring6", 21, "single", 1) == [0]
    assert cluster.not_lit_from_below("center+4", 21, "center+3", 21) != []


def test_ignition_odds_quoted_in_the_sessions():
    assert cluster.p_all_light(0.98, 1) == 0.98
    assert cluster.p_all_light(0.98, 3) == pytest.approx(0.941, abs=0.001)
    assert cluster.p_all_light(0.98, 7) == pytest.approx(0.868, abs=0.001)
    assert cluster.p_all_light(0.98, 10) == pytest.approx(0.817, abs=0.001)
    assert cluster.p_exactly_k_fail(0.98, 7, 1) == pytest.approx(0.124, abs=0.001)
    assert cluster.p_at_least_one_fails(0.98, 7) == pytest.approx(0.132, abs=0.001)
    assert cluster.p_needed_per_motor(0.95, 7) == pytest.approx(0.9927, abs=0.0001)
    assert cluster.p_flight_as_planned([7, 3], 0.98, 0.95) == pytest.approx(0.744, abs=0.001)
    assert sum(cluster.p_exactly_k_fail(0.9, 5, k) for k in range(6)) == pytest.approx(1.0)


def test_a_clean_record_still_leaves_room_for_failure():
    assert cluster.failure_rate_upper_bound(30) == pytest.approx(0.095, abs=0.001)   # rule of three says 0.10
    assert cluster.failure_rate_upper_bound(10) == pytest.approx(0.259, abs=0.001)
    assert cluster.failure_rate_upper_bound(100) == pytest.approx(0.0295, abs=0.0005)
    assert cluster.failure_rate_upper_bound(30, 1) > cluster.failure_rate_upper_bound(30, 0)
    assert cluster.failure_rate_upper_bound(5, 5) == 1.0


@pytest.mark.parametrize("bad", [lambda: cluster.p_all_light(1.2, 3), lambda: cluster.p_all_light(0.9, 0),
                                 lambda: cluster.Cluster([]), lambda: cluster.positions_mm("hexagon", 21),
                                 lambda: cluster.failure_rate_upper_bound(0), lambda: cluster.p_exactly_k_fail(0.9, 3, 4)])
def test_bad_inputs_are_refused(bad):
    with pytest.raises(ValueError):
        bad()


def test_legal_arithmetic_for_ten_motors():
    c6, d12 = motors.load("C6"), motors.load("D12")
    ten_c = cluster.Cluster([c6] * 10)
    assert ten_c.propellant_kg * 1000 == pytest.approx(108.0)
    assert ten_c.installed_impulse_ns == pytest.approx(88.2, abs=0.1)
    ok, over = limits.classify(500, 108.0, ten_c.installed_impulse_ns, c6.total_impulse_ns, c6.average_thrust_n)
    assert ok and over == []
    # The other published C6 file says 12.48 g a motor: ten is 124.8 g, 0.2 g under the line.
    assert limits.propellant_headroom_g(10 * 12.48) == pytest.approx(0.2)
    assert limits.classify(500, 11 * 12.48, 97, 8.8, 4.7)[0] is False
    ten_d = cluster.Cluster([d12] * 10)
    assert ten_d.propellant_kg * 1000 == pytest.approx(211.0)
    assert ten_d.installed_impulse_ns == pytest.approx(168.4, abs=0.1)        # under 320 N s
    ok, over = limits.classify(900, 211.0, ten_d.installed_impulse_ns, d12.total_impulse_ns, d12.average_thrust_n)
    assert not ok and len(over) == 1 and "125 g" in over[0]                   # propellant is the limit that binds
    assert limits.classify(1600, 50, 50)[0] is False
    assert limits.classify(900, 50, 330)[0] is False
    assert limits.classify(900, 50, 200, 170, 30)[0] is False
    assert limits.classify(900, 50, 100, 60, 90)[0] is False


def test_site_table():
    assert limits.site_dimension(8.8) == ("C", 400, pytest.approx(121.92))
    assert limits.site_dimension(13.0)[1] == 500
    assert limits.site_dimension(74.7)[1] == 1000
    assert limits.site_dimension(88.2)[:2] == ("G", 1000)
    assert limits.site_dimension(168.4)[1] == 1500
    assert limits.site_dimension(321) is None
