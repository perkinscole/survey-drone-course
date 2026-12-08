import math

import pytest

import doppler_compare
from commslab import dopplerfit, orbit


def curve(shift_s=0.0, freq_error=0.0, step=10):
    track = orbit.pass_track(820, 60, 137.9e6, step_s=1.0)
    t0 = track[0].t_s
    return [(p.t_s - t0 + shift_s, p.doppler_hz + freq_error) for p in track if int(p.t_s) % step == 0]


def test_identical_curves_have_no_error():
    mean, rms, n = dopplerfit.residuals(curve(), curve())
    assert abs(mean) < 1e-6 and rms < 1e-6 and n > 50


def test_fit_recovers_a_time_shift_and_a_frequency_error():
    predicted = curve(step=5)
    # the satellite ran 20 s late and the receiver reads 150 Hz high
    measured = [(t, f) for t, f in curve(shift_s=20.0, freq_error=150.0) if 200 <= t <= 700]
    fit = dopplerfit.best_fit(measured, predicted)
    assert fit["time_shift_s"] == pytest.approx(-20.0, abs=1.0)
    assert fit["freq_error_hz"] == pytest.approx(150.0, abs=5.0)
    assert fit["rms_hz"] < 5.0


def test_span_and_interp():
    assert dopplerfit.measured_span_hz([(0, 2500.0), (10, 0.0), (20, -2400.0)]) == 4900.0
    assert dopplerfit.interp([0, 10], [0.0, 100.0], 2.5) == 25.0
    assert dopplerfit.interp([0, 10], [0.0, 100.0], 11) is None


def test_too_few_points_is_an_error():
    with pytest.raises(ValueError):
        dopplerfit.residuals([(0, 1.0), (1, 2.0)], curve())
    with pytest.raises(ValueError):
        dopplerfit.best_fit([(10_000 + i, 0.0) for i in range(5)], curve())


def test_doppler_compare_tool(tmp_path, capsys):
    from datetime import datetime, timedelta, timezone
    start = datetime(2026, 12, 20, 15, 41, 7, tzinfo=timezone.utc)
    pred = tmp_path / "predicted.csv"
    meas = tmp_path / "measured.csv"
    with open(pred, "w") as f:
        f.write("utc,elevation_deg,azimuth_deg,range_km,range_rate_km_s,doppler_hz\n")
        for t, d in curve(step=10):
            f.write(f"{(start + timedelta(seconds=t)):%Y-%m-%dT%H:%M:%SZ},0,0,0,0,{d:.1f}\n")
    with open(meas, "w") as f:
        f.write("t_s,offset_hz,snr_db\n")
        for t, d in curve(freq_error=-200.0, step=10):
            if 250 <= t <= 650:
                f.write(f"{t:.1f},{d + 30 * math.sin(t):.0f},8.0\n")
    assert doppler_compare.main([str(meas), str(pred), "--start", "2026-12-20T15:41:07"]) == 0
    out = capsys.readouterr().out
    assert "receiver frequency error -2" in out and "ppm" in out
    assert doppler_compare.main([str(meas), str(pred), "--start", "2026-12-25T00:00:00"]) == 1
