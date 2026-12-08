"""Pass prediction with skyfield. Skipped when skyfield is not installed.

The two line elements are the International Space Station set printed in
the sgp4 package's own documentation on PyPI (epoch 2019 December 9). They
are years old and are used only at their own date, to test the code.
"""
from datetime import datetime, timedelta, timezone

import pytest

import predict_passes
from commslab import orbit, passes

pytest.importorskip("skyfield")

ISS = """ISS (ZARYA)
1 25544U 98067A   19343.69339541  .00001764  00000-0  38792-4 0  9991
2 25544  51.6439 211.2001 0007417  17.6667  85.6398 15.50103472202482
"""
START = datetime(2019, 12, 9, 17, 0, tzinfo=timezone.utc)
BOSTON = (42.36, -71.06, 10.0)


def test_find_tle_by_number_and_by_name():
    name, l1, l2 = passes.find_tle(ISS, "25544")
    assert name == "ISS (ZARYA)" and l1.startswith("1 25544") and l2.startswith("2 25544")
    assert passes.find_tle(ISS, "zarya")[1] == l1
    with pytest.raises(ValueError):
        passes.find_tle(ISS, "59051")


def test_epoch_and_altitude_from_the_elements():
    _, l1, l2 = passes.find_tle(ISS, "25544")
    assert passes.tle_epoch_utc(l1, l2).date().isoformat() == "2019-12-09"
    assert 400 < passes.mean_altitude_km(l2) < 440


def test_passes_look_like_low_orbit_passes():
    name, l1, l2 = passes.find_tle(ISS, "25544")
    found = passes.next_passes(name, l1, l2, *BOSTON, START, hours=48, min_elevation_deg=10)
    assert 3 <= len(found) <= 14
    for p in found:
        assert p.rise_utc < p.peak_utc < p.set_utc
        assert 10 <= p.max_elevation_deg <= 90
        assert 30 < p.duration_s < orbit.pass_duration_s(420, 90, 10) + 60
    assert found == sorted(found, key=lambda p: p.rise_utc)


def test_track_doppler_matches_the_simple_model():
    name, l1, l2 = passes.find_tle(ISS, "25544")
    found = passes.next_passes(name, l1, l2, *BOSTON, START, hours=72, min_elevation_deg=10)
    best = max(found, key=lambda p: p.max_elevation_deg)
    rows = passes.track(name, l1, l2, *BOSTON, best.rise_utc, best.set_utc, 145.8e6, step_s=5)
    assert max(r.elevation_deg for r in rows) == pytest.approx(best.max_elevation_deg, abs=1.0)
    assert rows[0].doppler_hz > 0 > rows[-1].doppler_hz
    assert all(a.doppler_hz > b.doppler_hz for a, b in zip(rows, rows[1:]))
    # range at the top agrees with the round-Earth formula to a few percent
    top = max(rows, key=lambda r: r.elevation_deg)
    alt = passes.mean_altitude_km(l2)
    assert top.range_km == pytest.approx(orbit.slant_range_km(alt, top.elevation_deg), rel=0.05)
    # the Earth turning under the orbit changes the shift a little, not a lot
    model = max(p.doppler_hz for p in orbit.pass_track(alt, min(best.max_elevation_deg, 90), 145.8e6, min_elevation_deg=10))
    assert rows[0].doppler_hz == pytest.approx(model, rel=0.12)


def test_predict_passes_tool(tmp_path, capsys):
    tle = tmp_path / "iss.tle"
    tle.write_text(ISS)
    out = tmp_path / "predicted.csv"
    args = [str(tle), "--sat", "25544", "--lat", "42.36", "--lon", "-71.06", "--start", "2019-12-09T17:00",
            "--track", "1", "--freq", "145.8", "--csv", str(out)]
    assert predict_passes.main(args) == 0
    text = capsys.readouterr().out
    assert "elements from 2019-12-09" in text and "max_el_deg" in text and "doppler_hz" in text
    assert "WARNING" not in text
    assert out.read_text().splitlines()[0].startswith("utc,elevation_deg")
    old = [str(tle), "--sat", "25544", "--lat", "42.36", "--lon", "-71.06", "--start", "2020-03-01T00:00"]
    assert predict_passes.main(old) == 0
    assert "WARNING" in capsys.readouterr().out
