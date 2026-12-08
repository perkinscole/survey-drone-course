import math
import os

import pytest

from conftest import DATA
from rocketlab import cluster, motor_out, motors, sim, staging

K3 = os.path.join(DATA, "stacks", "example-cluster-3.json")


def setup(path=K3):
    d = staging.load(path)
    s0 = d["stages"][0]
    clus = staging.stage_cluster(s0)
    cfg = staging.configurations(d)[0]
    pts = cluster.positions_mm(s0["motors"]["layout"], s0["motors"]["pitch_mm"])
    base = cfg["mass_ignition_g"] / 1000 - clus.mass_kg(0)
    kw = dict(cd=s0["cd"], frontal_diameter_mm=max(s["diameter_mm"] for s in d["stages"]),
              ref_diameter_mm=d["nose"]["base_diameter_mm"], rod_length_m=d["rod_length_m"])
    return d, clus, cfg, pts, base, kw


def test_all_lit_in_still_air_flies_straight_and_matches_the_1d_simulator():
    d, clus, cfg, pts, base, kw = setup()
    r = motor_out.cluster_case(clus, pts, base, cfg, stop_at_burnout=False, **kw)
    assert r["max_tilt_deg"] == pytest.approx(0, abs=1e-6) and r["sideways_at_apogee_m"] == pytest.approx(0, abs=1e-6)
    assert r["apogee_m"] == pytest.approx(staging.simulate_stack(d)["apogee_m"], rel=0.01)


def test_trim_angle_formula_term_by_term():
    base = motor_out.trim_angle_deg(5.05, 12.1, 15, 16.61, 50, 93.7)
    assert base == pytest.approx(8.3, abs=0.1)
    assert motor_out.trim_angle_deg(10.1, 12.1, 15, 16.61, 50, 93.7) == pytest.approx(2 * base)     # twice the missing thrust
    assert motor_out.trim_angle_deg(5.05, 24.2, 15, 16.61, 50, 93.7) == pytest.approx(2 * base)     # twice as far out
    assert motor_out.trim_angle_deg(5.05, 12.1, 30, 16.61, 50, 93.7) == pytest.approx(base / 4)     # twice the speed
    assert motor_out.trim_angle_deg(5.05, 12.1, 15, 16.61, 50, 187.4) == pytest.approx(base / 2)    # twice the margin
    with pytest.raises(ValueError):
        motor_out.trim_angle_deg(5.05, 12.1, 0, 16.61, 50, 93.7)


def test_one_motor_out_numbers_quoted_in_capstone_2():
    d, clus, cfg, pts, base, kw = setup()
    r = motor_out.cluster_case(clus, pts, base, cfg, out_index=0, **kw)
    assert r["motors_lit"] == 2 and r["thrust_line_offset_mm"] == pytest.approx(6.1, abs=0.1)
    assert r["rod_exit_speed_ms"] == pytest.approx(16.2, abs=0.3)
    assert r["thrust_to_weight"] == pytest.approx(6.3, abs=0.1)
    assert abs(r["tilt_at_burnout_deg"]) == pytest.approx(8.0, abs=0.7)
    assert r["max_alpha_deg"] == pytest.approx(5.5, abs=0.7)
    assert r["trim_at_rod_exit_deg"] == pytest.approx(7.2, abs=0.4)


def test_the_nose_turns_toward_the_dead_motor():
    d, clus, cfg, pts, base, kw = setup()
    # Put the thrust line at +x (dead motor at -x): the nose swings toward -x.
    r = motor_out.fly(clus.thrust_n, lambda t: base + clus.mass_kg(t), clus.burn_time_s, cfg["inertia_kg_m2"],
                      cfg["cna_per_rad"], 50, cfg["cp_mm"] - cfg["cg_ignition_mm"], 0.75, 50, offset_mm=6.0,
                      rod_length_m=1.2, stop_at_burnout=True)
    assert r["tilt_at_burnout_deg"] < -1 and r["sideways_at_burnout_m"] < 0


def test_a_longer_rail_and_a_bigger_margin_both_help():
    d, clus, cfg, pts, base, kw = setup()
    short = motor_out.cluster_case(clus, pts, base, cfg, out_index=0, **kw)
    kw2 = dict(kw, rod_length_m=1.8)
    long = motor_out.cluster_case(clus, pts, base, cfg, out_index=0, **kw2)
    assert abs(long["tilt_at_burnout_deg"]) < abs(short["tilt_at_burnout_deg"])
    weak = dict(cfg, cp_mm=cfg["cg_ignition_mm"] + 25)            # half a caliber
    bad = motor_out.cluster_case(clus, pts, base, weak, out_index=0, **kw)
    assert abs(bad["tilt_at_burnout_deg"]) > 2 * abs(short["tilt_at_burnout_deg"])


def test_a_stable_rocket_turns_into_the_wind():
    d, clus, cfg, pts, base, kw = setup()
    r = motor_out.cluster_case(clus, pts, base, cfg, wind_ms=4.0, **kw)
    # Wind blows toward +x, so the nose turns toward -x, by roughly atan(wind / speed off the rod).
    assert r["tilt_at_burnout_deg"] < 0
    rough = math.degrees(math.atan(4.0 / r["rod_exit_speed_ms"]))
    assert abs(r["tilt_at_burnout_deg"]) == pytest.approx(rough, abs=4)
