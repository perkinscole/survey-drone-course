import os

import pytest

import geotag
import surveylib as sl


def test_dms_round_trip():
    for value in (42.5000001, -72.4999999, 0.0, 59.99999999, -0.000001):
        dms = geotag.to_dms_rationals(value)
        back = geotag.from_dms_rationals(dms, "N" if value >= 0 else "S")
        assert abs(back - value) < 1e-7
        assert dms[1][0] < 60 and dms[2][0] < 60 * 10000


def test_gps_ifd_refs():
    when = sl.parse_time("2027-03-06T14:05:09Z")
    ifd = geotag.build_gps_ifd(42.5, -72.5, 61.25, when)
    assert ifd[1] == "N" and ifd[3] == "W"
    assert ifd[6] == (245, 4)
    assert ifd[7] == ((14, 1), (5, 1), (9, 1))
    assert ifd[29] == "2027:03:06"


def test_geo_txt_puts_longitude_first(dataset):
    photos, _ = sl.read_logger_csv(os.path.join(dataset, "flight.csv"))
    lines = geotag.geo_txt_lines(photos[:2], ground_elev_m=100.0)
    assert lines[0] == "EPSG:4326"
    name, x, y, z = lines[1].split()
    assert name == photos[0].filename
    assert float(x) < 0 < float(y)            # x is longitude (west), y is latitude
    assert abs(float(z) - (photos[0].alt_m + 100.0)) < 0.01


@pytest.mark.parametrize("backend", ["piexif", "pillow"])
def test_exif_write_and_read_back(dataset, tmp_path, backend):
    pytest.importorskip("PIL")
    if backend == "piexif":
        pytest.importorskip("piexif")
    photos, _ = sl.read_logger_csv(os.path.join(dataset, "flight.csv"))
    p = photos[17]
    src = os.path.join(dataset, "photos", p.filename)
    dst = str(tmp_path / p.filename)
    geotag.write_gps_exif(src, dst, p.lat, p.lon, p.alt_m, p.time, backend=backend)
    got = geotag.read_gps_exif(dst)
    assert sl.distance_m(p.lat, p.lon, got["lat"], got["lon"]) < 0.05
    assert abs(got["alt_m"] - p.alt_m) < 0.02
    assert geotag.read_gps_exif(src) is None      # the original is untouched


def test_geotag_folder(dataset, tmp_path):
    pytest.importorskip("PIL")
    out = tmp_path / "tagged"
    result = geotag.geotag_folder(os.path.join(dataset, "flight.csv"),
                                  os.path.join(dataset, "photos"), str(out))
    assert result["tagged"] == result["rows"] == 224
    assert not result["missing"]
    assert len((out / "geo.txt").read_text().splitlines()) == 225


def test_refuses_to_overwrite_originals(dataset):
    with pytest.raises(ValueError):
        geotag.geotag_folder(os.path.join(dataset, "flight.csv"),
                             os.path.join(dataset, "photos"),
                             os.path.join(dataset, "photos"))
