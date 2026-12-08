import pytest

from commslab import orbit


def test_low_orbit_speed_and_period():
    # 820 km: about 7.4 km/s and one orbit in about 101 minutes
    assert orbit.orbit_speed_km_s(820) == pytest.approx(7.45, abs=0.01)
    assert orbit.orbit_period_s(820) / 60 == pytest.approx(101.1, abs=0.2)
    # the space station at about 420 km: about 93 minutes
    assert orbit.orbit_period_s(420) / 60 == pytest.approx(92.8, abs=0.2)


def test_slant_range_overhead_is_the_altitude_and_grows_toward_the_horizon():
    assert orbit.slant_range_km(820, 90) == pytest.approx(820.0)
    assert orbit.slant_range_km(820, 0) == pytest.approx(3335, abs=2)
    assert orbit.slant_range_km(820, 10) == pytest.approx(2407, abs=2)
    with pytest.raises(ValueError):
        orbit.slant_range_km(820, 95)


def test_footprint_is_thousands_of_km_wide():
    assert orbit.footprint_radius_km(820) == pytest.approx(3072, abs=3)
    assert orbit.footprint_radius_km(820, 10) < orbit.footprint_radius_km(820)


def test_doppler_sign_and_size():
    # closing at 6.6 km/s on 137.9 MHz: a little over +3 kHz
    assert orbit.doppler_shift_hz(137.9e6, -6.6) == pytest.approx(3036, abs=2)
    assert orbit.doppler_shift_hz(137.9e6, 6.6) == pytest.approx(-3036, abs=2)
    assert orbit.doppler_shift_hz(137.9e6, 0.0) == 0.0
    # doubling the frequency doubles the shift
    assert orbit.doppler_shift_hz(275.8e6, -6.6) == pytest.approx(2 * orbit.doppler_shift_hz(137.9e6, -6.6))


def test_overhead_pass_shape():
    track = orbit.pass_track(820, 90, 137.9e6, step_s=1.0)
    mid = track[len(track) // 2]
    assert mid.t_s == 0 and mid.elevation_deg == pytest.approx(90, abs=0.01)
    assert mid.range_km == pytest.approx(820, abs=0.1) and abs(mid.doppler_hz) < 1
    # horizon to horizon in about fifteen and a half minutes
    assert track[-1].t_s - track[0].t_s == pytest.approx(930, abs=4)
    # approaching first (positive shift), receding last (negative), symmetric
    assert track[0].doppler_hz == pytest.approx(3034, abs=10)
    assert track[-1].doppler_hz == pytest.approx(-track[0].doppler_hz, abs=1)
    assert all(a.doppler_hz > b.doppler_hz for a, b in zip(track, track[1:]))


def test_lower_passes_are_shorter_and_shift_less():
    assert orbit.pass_duration_s(820, 30) < orbit.pass_duration_s(820, 90)
    assert orbit.pass_duration_s(820, 90, min_elevation_deg=10) == pytest.approx(648, abs=4)
    high = max(p.doppler_hz for p in orbit.pass_track(820, 90, 137.9e6))
    low = max(p.doppler_hz for p in orbit.pass_track(820, 15, 137.9e6))
    assert low < high


def test_range_rate_never_exceeds_orbit_speed():
    track = orbit.pass_track(820, 90, 137.9e6)
    assert max(abs(p.range_rate_km_s) for p in track) < orbit.orbit_speed_km_s(820)


def test_light_time():
    assert orbit.light_time_s(820) * 1000 == pytest.approx(2.7, abs=0.05)
    assert orbit.light_time_s(384_400) == pytest.approx(1.28, abs=0.01)


def test_bad_pass_inputs():
    with pytest.raises(ValueError):
        orbit.pass_track(820, 0, 137.9e6)
    with pytest.raises(ValueError):
        orbit.pass_track(820, 60, 137.9e6, step_s=0)
