import math

from payload_logger import geo


def test_distance_one_degree_of_latitude():
    assert math.isclose(geo.distance_m(42.0, -71.0, 43.0, -71.0), 111195, rel_tol=1e-3)


def test_offset_and_distance_agree():
    lat, lon = geo.offset_latlon(42.2, -71.43, 30.0, 40.0)
    assert math.isclose(geo.distance_m(42.2, -71.43, lat, lon), 50.0, abs_tol=0.01)


def test_cross_track():
    a = (42.2, -71.43)
    b = geo.offset_latlon(*a, 0.0, 100.0)
    p = geo.offset_latlon(*a, 3.0, 50.0)
    assert math.isclose(geo.cross_track_m(*p, a, b), 3.0, abs_tol=0.01)
    beyond = geo.offset_latlon(*a, 0.0, 104.0)
    assert math.isclose(geo.cross_track_m(*beyond, a, b), 4.0, abs_tol=0.01)


def test_gsd_matches_aircraft_md():
    # AIRCRAFT.md: about 1.8 cm per pixel at 60 m, footprint about 82 m x 46 m.
    gsd = geo.gsd_m(60.0, 1.4e-6, 4.74e-3)
    assert math.isclose(gsd, 0.0177, abs_tol=0.0001)
    assert math.isclose(geo.footprint_m(60.0, 4608, 1.4e-6, 4.74e-3), 81.7, abs_tol=0.1)
    assert math.isclose(geo.footprint_m(60.0, 2592, 1.4e-6, 4.74e-3), 45.9, abs_tol=0.1)


def test_overlap():
    assert math.isclose(geo.overlap_fraction(10.0, 40.0), 0.75)
    assert geo.overlap_fraction(50.0, 40.0) < 0
