import os

import numpy as np

from avoid import approach_log
from avoid.stop_model import needed_range_m, simulate
from lidar_bench.range_error import load, summarise, usable_range

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)


def test_slow_approach_stops_short_of_the_panel():
    r = simulate(pilot_speed=1.0, margin=2.0, seen_from=6.0)
    assert not r.hit
    assert 1.5 <= r.final_gap_m <= 2.2
    assert abs(r.first_seen_m - 6.0) < 0.05


def test_no_delay_and_a_strong_aircraft_keep_the_full_margin():
    r = simulate(pilot_speed=1.0, margin=2.0, latency_s=0.0, vehicle_accel=6.0, noise_m=0.0)
    assert not r.hit and r.final_gap_m >= 1.95


def test_too_fast_for_the_range_breaks_the_margin():
    r = simulate(pilot_speed=4.0, margin=2.0, seen_from=4.0)
    assert r.hit or r.final_gap_m < 1.0


def test_each_planted_fault_ends_in_a_hit():
    for fault in ("units", "orientation", "switch_off"):
        assert simulate(pilot_speed=1.0, fault=fault).hit, fault


def test_needed_range_arithmetic():
    assert abs(needed_range_m(1.0, 2.0, 2.5, 0.2) - 2.4) < 1e-9
    assert abs(needed_range_m(5.0, 2.0, 2.5, 0.3) - 8.5) < 1e-9


def test_sample_cart_approach_passes():
    d = approach_log.load(os.path.join(CODE, "avoid", "data", "sample_cart_approach.csv"))
    r = approach_log.analyse(d)
    assert r["orient_ok"] and r["range_enough"]
    assert abs(r["first_seen_m"] - 5.4) < 0.1
    assert 0.6 < r["closing_speed_m_s"] < 1.1
    assert approach_log.main([os.path.join(CODE, "avoid", "data", "sample_cart_approach.csv"), "--tape-stop", "2.1"]) == 0


def test_wrong_orientation_in_the_log_fails(tmp_path):
    p = tmp_path / "down.csv"
    rows = ["TimeUS,Instance,Dist,Stat,Orient"] + [f"{i * 50000},0,0.12,4,25" for i in range(100)]
    p.write_text("\n".join(rows) + "\n")
    r = approach_log.analyse(approach_log.load(str(p)))
    assert not r["orient_ok"]
    assert approach_log.main([str(p)]) == 1


def test_panel_never_seen_fails(tmp_path):
    p = tmp_path / "blind.csv"
    rows = ["TimeUS,Instance,Dist,Stat,Orient"] + [f"{i * 50000},0,0,3,0" for i in range(100)]
    p.write_text("\n".join(rows) + "\n")
    assert approach_log.main([str(p)]) == 1


def test_range_error_table(tmp_path):
    p = tmp_path / "r.csv"
    p.write_text("surface,tape_m,lidar_m\n"
                 "bark,1.0,1.02\nbark,1.0,1.04\nbark,1.0,1.03\nbark,1.0,1.01\nbark,1.0,1.05\n"
                 "bark,3.0,3.02\nbark,3.0,3.01\nbark,3.0,\nbark,3.0,\nbark,3.0,3.00\n"
                 "stick,1.0,\nstick,1.0,4.80\nstick,1.0,4.82\nstick,1.0,1.01\nstick,1.0,\n")
    rows = summarise(load(str(p)))
    by = {(r["surface"], r["tape_m"]): r for r in rows}
    assert abs(by[("bark", 1.0)]["mean_error_m"] - 0.03) < 1e-9
    assert by[("bark", 1.0)]["usable"]
    assert by[("bark", 3.0)]["missed"] == 2 and not by[("bark", 3.0)]["usable"]
    assert not by[("stick", 1.0)]["usable"]      # two readings are of the wall behind it
    assert usable_range(rows) == {"bark": 1.0, "stick": 0.0}


def test_sample_readings_file_loads():
    rows = summarise(load(os.path.join(CODE, "lidar_bench", "sample_readings.csv")))
    ur = usable_range(rows)
    assert ur["thin stick"] < ur["leaves"] < ur["bark"]
    assert not np.isnan([r["tape_m"] for r in rows]).any()


def test_prx_export_is_accepted(tmp_path):
    p = tmp_path / "prx.csv"
    rows = ["TimeUS,Layer,He,D0,D45,D90,D135,D180,D225,D270,D315,CDis"]
    for i in range(200):
        gap = max(2.0, 9.0 - 0.04 * i)
        d0 = gap if gap <= 5.0 else 0.0
        rows.append(f"{i * 50000},2,1,{d0:.2f},0,0,0,0,0,0,0,{d0:.2f}")
        rows.append(f"{i * 50000},1,1,0,0,0,0,0,0,0,0,0")
    p.write_text("\n".join(rows) + "\n")
    r = approach_log.analyse(approach_log.load(str(p)))
    assert abs(r["first_seen_m"] - 5.0) < 0.05 and abs(r["final_m"] - 2.0) < 0.01
    assert 0.7 < r["closing_speed_m_s"] < 0.9 and r["range_enough"]
