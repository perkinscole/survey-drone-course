import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gps_scatter  # noqa: E402


def ring(radius_m, n=40, lat0=42.2, lon0=-71.43):
    m_lat = math.radians(1.0) * gps_scatter.EARTH_RADIUS_M
    m_lon = m_lat * math.cos(math.radians(lat0))
    return [(lat0 + radius_m * math.cos(2 * math.pi * i / n) / m_lat,
             lon0 + radius_m * math.sin(2 * math.pi * i / n) / m_lon) for i in range(n)]


def test_ring_of_known_radius():
    s = gps_scatter.scatter(ring(2.0))
    assert math.isclose(s["median_m"], 2.0, abs_tol=0.01)
    assert math.isclose(s["max_m"], 2.0, abs_tol=0.01)
    assert math.isclose(s["mean_lat"], 42.2, abs_tol=1e-7)


def test_csv_and_limit(tmp_path, capsys):
    f = tmp_path / "notes.csv"
    f.write_text("time,lat,lon\n" + "\n".join(f"{i},{lat:.7f},{lon:.7f}" for i, (lat, lon) in enumerate(ring(1.5))))
    assert gps_scatter.main([str(f)]) == 0
    assert "inside the limit" in capsys.readouterr().out
    f.write_text("lat,lon\n" + "\n".join(f"{lat:.7f},{lon:.7f}" for lat, lon in ring(8.0)))
    assert gps_scatter.main([str(f)]) == 1


def test_too_few_points(tmp_path):
    f = tmp_path / "one.csv"
    f.write_text("lat,lon\n42.2,-71.43\n")
    assert gps_scatter.main([str(f)]) == 2
