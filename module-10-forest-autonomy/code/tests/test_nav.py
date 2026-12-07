import os

import numpy as np

import dflog
from nav import drift_demo
from nav.dead_reckoning import (error_at, estimate_bias, fuse_velocity, integrate,
                                load_imu_csv)
from nav.export_log import export


def _still(seconds=20.0, bias=0.05, rate=100.0):
    t = np.arange(0, seconds, 1 / rate)
    return t, np.full_like(t, bias), np.zeros_like(t), np.zeros_like(t)


def test_constant_bias_drifts_as_half_b_t_squared():
    t, ax, ay, gz = _still()
    p, _ = integrate(t, ax, ay, gz)
    for s in (5.0, 10.0, 19.9):
        assert abs(p[int(s * 100), 0] - 0.5 * 0.05 * s * s) < 0.06


def test_doubling_the_time_quadruples_the_drift():
    t, ax, ay, gz = _still()
    p, _ = integrate(t, ax, ay, gz)
    ratio = p[1999, 0] / p[999, 0]
    assert 3.9 < ratio < 4.1


def test_gyro_bias_bends_a_track_even_with_a_perfect_velocity_sensor():
    # 1 m/s straight ahead for 30 s, measured perfectly in the aircraft's own
    # frame. A gyro bias of 0.01 rad/s turns the believed heading by 17 degrees.
    t = np.arange(0, 30, 0.01)
    zero = np.zeros_like(t)
    mt = np.arange(0, 30, 0.1)
    mv = np.column_stack([np.ones_like(mt), np.zeros_like(mt)])
    p_ok, _ = fuse_velocity(t, zero, zero, zero, mt, mv, gain=1.0)
    p_bent, _ = fuse_velocity(t, zero, zero, np.full_like(t, 0.01), mt, mv, gain=1.0)
    assert abs(p_ok[-1, 1]) < 1e-6 and abs(p_ok[-1, 0] - 29.9) < 0.2
    assert abs(p_bent[-1, 1] - (1 - np.cos(0.3)) / 0.01) < 0.2   # 4.5 m sideways


def test_velocity_sensor_turns_quadratic_drift_into_a_small_error():
    t, ax, ay, gz = _still(seconds=60.0)
    mt = np.arange(0, 60, 0.1)
    mv = np.zeros((len(mt), 2))  # the sensor says: not moving
    p_imu, _ = integrate(t, ax, ay, gz)
    p_fus, _ = fuse_velocity(t, ax, ay, gz, mt, mv, gain=0.2)
    assert np.hypot(*p_imu[-1]) > 80.0
    assert np.hypot(*p_fus[-1]) < 2.0


def test_gain_zero_ignores_the_sensor():
    t, ax, ay, gz = _still()
    mt = np.arange(0, 20, 0.1)
    p_imu, _ = integrate(t, ax, ay, gz)
    p_fus, _ = fuse_velocity(t, ax, ay, gz, mt, np.zeros((len(mt), 2)), gain=0.0)
    assert abs(p_imu[-1, 0] - p_fus[-1, 0]) < 0.05


def test_sample_log_report_shows_the_improvement():
    rep = drift_demo.sample_report()
    raw, cal, fus = (rep[k] for k in ("IMU only, as logged", "IMU only, bias removed", "IMU + velocity sensor"))
    assert raw[60] > 20.0
    assert cal[60] < raw[60]
    assert fus[60] < 1.0
    assert fus[30] < cal[30] / 5.0


def test_bias_estimate_from_the_still_period():
    d = load_imu_csv(drift_demo.SAMPLE)
    assert abs(estimate_bias(d["t"], d["ax"], 2.0) - 0.05) < 0.012
    assert abs(estimate_bias(d["t"], d["ay"], 2.0) + 0.03) < 0.012


def test_export_from_onboard_log_and_still_report(tmp_path):
    imu = [(i * 10000, k, 0.0, 0.0, 0.001, 0.04, -0.02, -9.8) for i in range(1500) for k in (0, 1)]
    rf = [(i * 100000, 0, 5.0 - i * 0.1, 4, 0) for i in range(20)]
    log = tmp_path / "bench.bin"
    prx = [(i * 100000, 2, 1, 4.0, 0, 0, 0, 0, 0, 0, 0, 4.0) for i in range(7)]
    dflog.write_log(str(log), imu, rf, prx)
    assert export(str(log), "PRX", str(tmp_path / "p.csv")) == 7
    assert (tmp_path / "p.csv").read_text().splitlines()[0].startswith("TimeUS,Layer,He,D0")
    out = tmp_path / "imu.csv"
    assert export(str(log), "IMU", str(out)) == 1500   # instance 0 only
    assert export(str(log), "RFND", str(tmp_path / "r.csv")) == 20
    rep, bias, dur = drift_demo.still_report(str(out))
    assert abs(bias[0] - 0.04) < 1e-3 and 14.9 < dur < 15.1
    assert rep["IMU only, as logged"][10] > 1.5       # 0.5 x 0.045 x 100 = 2.2 m
    assert rep["IMU only, bias removed"][10] < 0.01


def test_missing_column_is_reported(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("TimeUS,AccX\n0,0\n")
    try:
        load_imu_csv(str(bad))
    except ValueError as e:
        assert "AccY" in str(e)
    else:
        raise AssertionError("expected ValueError")


def test_error_at_uses_the_right_sample():
    t = np.arange(0, 10, 0.1)
    est = np.column_stack([t, np.zeros_like(t)])
    assert abs(error_at(t, est, np.zeros_like(est), 5.0) - 5.0) < 0.11
    assert os.path.exists(drift_demo.SAMPLE)
