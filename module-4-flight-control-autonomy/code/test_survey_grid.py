"""Tests for survey_grid.py. Run: python3 -m pytest -q"""
import math
import os
import tempfile

import pytest

import survey_grid as sg

HOME = (42.2000, -71.4000)
CORNER = (42.2010, -71.4000)


def mission(**kw):
    args = dict(home_lat=HOME[0], home_lon=HOME[1], corner_lat=CORNER[0], corner_lon=CORNER[1],
                heading_deg=0.0, length_m=300.0, width_m=200.0)
    args.update(kw)
    return sg.build_mission(**args)


def test_spacing_from_footprint_and_overlap():
    assert sg.line_spacing(81.0, 0.65) == pytest.approx(28.35)
    assert sg.photo_interval(46.0, 0.75) == pytest.approx(11.5)


def test_line_count_six_hectares():
    # 200 m / 28.35 m = 7.05, so 8 gaps and 9 lines
    assert sg.line_count(200.0, sg.line_spacing(81.0, 0.65)) == 9


def test_lines_never_further_apart_than_spacing():
    for width in (50, 123, 200, 333):
        s = sg.line_spacing(81.0, 0.65)
        n = sg.line_count(width, s)
        assert width / (n - 1) <= s + 1e-9


def test_grid_geometry_heading_north():
    pts = sg.grid_points(*CORNER, 0.0, 300.0, 200.0, 28.35)
    assert len(pts) == 18
    # first line runs 300 m north from the corner
    assert sg.distance_m(*pts[0], *CORNER) == pytest.approx(0.0, abs=0.01)
    assert sg.distance_m(*pts[0], *pts[1]) == pytest.approx(300.0, abs=0.5)
    assert pts[1][0] > pts[0][0] and pts[1][1] == pytest.approx(pts[0][1])
    # the second line starts to the east (right of north) and flies back south
    assert pts[2][1] > pts[1][1]
    assert sg.distance_m(*pts[1], *pts[2]) == pytest.approx(25.0, abs=0.5)
    assert pts[3][0] < pts[2][0]
    # the last line sits on the far edge
    assert sg.distance_m(*pts[0], *pts[-2]) == pytest.approx(200.0, abs=0.5) or \
        sg.distance_m(*pts[0], *pts[-1]) == pytest.approx(200.0, abs=0.5)


def test_grid_rotates_with_heading():
    pts = sg.grid_points(*CORNER, 90.0, 300.0, 200.0, 28.35)
    # heading east: first leg goes east, lines step south (right of east)
    assert pts[1][1] > pts[0][1]
    assert pts[1][0] == pytest.approx(pts[0][0], abs=1e-7)
    assert pts[2][0] < pts[1][0]


def test_mission_structure():
    items = mission()
    assert [i.seq for i in items] == list(range(len(items)))
    assert items[0].current == 1 and items[0].command == sg.MAV_CMD_NAV_WAYPOINT
    assert items[1].command == sg.MAV_CMD_NAV_TAKEOFF and items[1].alt == 60.0
    assert items[2].command == sg.MAV_CMD_DO_CHANGE_SPEED and items[2].p2 == 5.0
    assert items[-1].command == sg.MAV_CMD_NAV_RETURN_TO_LAUNCH
    wps = [i for i in items[1:] if i.command == sg.MAV_CMD_NAV_WAYPOINT]
    assert len(wps) == 18
    assert all(w.alt == 60.0 and w.frame == sg.MAV_FRAME_GLOBAL_RELATIVE_ALT for w in wps)


def test_height_limits_mr3():
    with pytest.raises(ValueError):
        mission(height_m=130.0)
    with pytest.raises(ValueError):
        mission(height_m=40.0)
    # the tarp test field may use a lower floor, on purpose
    assert mission(height_m=15.0, min_height_m=5.0)[1].alt == 15.0


def test_wpl_text_format():
    text = sg.to_wpl(mission())
    lines = text.splitlines()
    assert lines[0] == "QGC WPL 110"
    for row in lines[1:]:
        assert len(row.split("\t")) == 12
    assert chr(0x2014) not in text and chr(0x2013) not in text


def test_pymavlink_reads_the_file():
    mavwp = pytest.importorskip("pymavlink.mavwp")
    items = mission()
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "m.waypoints")
        with open(path, "w") as f:
            f.write(sg.to_wpl(items))
        loader = mavwp.MAVWPLoader()
        assert loader.load(path) == len(items)
    for ours, theirs in zip(items, (loader.wp(i) for i in range(loader.count()))):
        assert theirs.command == ours.command
        assert theirs.frame == ours.frame
        assert theirs.x == pytest.approx(ours.lat, abs=1e-6)   # x is latitude
        assert theirs.y == pytest.approx(ours.lon, abs=1e-6)   # y is longitude
        assert theirs.z == pytest.approx(ours.alt)


def test_six_hectares_does_not_fit_in_one_mr7_flight():
    # Lesson 2 finding: the flight lines alone are 9 x 300 m = 2700 m, which is
    # 9 minutes at 5 m/s before any climb, transit, turn or landing.
    items = mission()
    assert sg.path_length_m(items) > 2900
    assert sg.estimate_flight_time_s(items, 5.0, 60.0) > 12 * 60


def test_three_hectares_fits():
    items = mission(width_m=100.0)
    assert sg.estimate_flight_time_s(items, 5.0, 60.0) < 12 * 60


def test_cli_writes_file(tmp_path, capsys):
    out = tmp_path / "s.waypoints"
    rc = sg.main(["--home", "42.2", "-71.4", "--corner", "42.201", "-71.4", "--heading", "0",
                  "--length", "300", "--width", "200", "-o", str(out)])
    assert rc == 0
    assert out.read_text().startswith("QGC WPL 110\n")
    assert "line spacing" in capsys.readouterr().out
