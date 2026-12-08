"""Each command line tool runs and prints the number its lesson quotes."""
import os
import xml.dom.minidom

import pytest

from conftest import DATA
from orbitlab import passes

import bounce
import fall
import g_drop
import g_pendulum
import iss_passes
import mission_sheet
import orbit_sim
import periods
import projectile
import read_tle
import rocket_eq
import transfer

TLE = os.path.join(DATA, "iss_sample.tle")


def run(module, args, capsys):
    assert module.main(args) == 0
    return capsys.readouterr().out


def test_g_pendulum(capsys):
    out = run(g_pendulum, ["--length", "1.000", "--swings", "20", "--time", "40.1"], capsys)
    assert "9.820" in out and "1.50 %" in out and "inside" in out


def test_g_drop(capsys):
    out = run(g_drop, ["--height", "2.00", "--frames", "153", "--fps", "240"], capsys)
    assert "9.84" in out and "3.11 %" in out


def test_bounce(capsys):
    out = run(bounce, ["--drop", "1.00", "--bounce", "0.55", "--mass", "0.058"], capsys)
    assert "55 %" in out and "0.447" in out


def test_fall_fit(capsys):
    out = run(fall, ["--mass", "0.0015", "--height", "2.0", "--fit-time", "2.3"], capsys)
    assert "0.0307" in out and "0.89 m/s" in out


def test_projectile(capsys):
    out = run(projectile, ["--speed", "12", "--angle", "40", "--cd-area", "0.0018"], capsys)
    assert "14.46" in out and "12.10" in out


def test_orbit_sim_table(capsys):
    out = run(orbit_sim, ["--table", "--orbits", "2"], capsys)
    assert out.count("euler") == 3 and "5553.6" in out


def test_orbit_sim_svg(tmp_path, capsys):
    target = tmp_path / "o.svg"
    run(orbit_sim, ["--method", "euler", "--dt", "20", "--orbits", "2", "--svg", str(target)], capsys)
    xml.dom.minidom.parse(str(target))


def test_periods(capsys):
    out = run(periods, ["400", "20200", "35786", "--moon", "--period-hours", "23.9345"], capsys)
    assert "92.56" in out and "11.978" in out and "altitude 35786 km" in out and "27.28" in out


def test_read_tle(capsys):
    out = run(read_tle, [TLE], capsys)
    assert "91.60 min" in out and "'15.72125391'" in out and "mean altitude     353 km" in out


def test_transfer(capsys):
    out = run(transfer, ["--from-alt", "400", "--to-alt", "35786", "--mars"], capsys)
    assert "3.854 km/s" in out and "5.29 hours" in out and "259 days" in out and "780 days" in out


def test_rocket_eq(capsys):
    out = run(rocket_eq, ["--dv", "3854", "--ve", "3000", "--empty-mass", "1500"], capsys)
    assert "3.613" in out and "72.3 %" in out and "3920 kg" in out
    assert "63.2 %" in run(rocket_eq, ["--table"], capsys)


def test_mission_sheet_make_and_reveal(tmp_path, capsys):
    out = run(mission_sheet, ["make", "--seed", "7", "--dir", str(tmp_path)], capsys)
    assert "sheet 7" in out
    assert "Training mission sheet 7" in (tmp_path / "mission-sheet.md").read_text()
    out = run(mission_sheet, ["reveal", "--dir", str(tmp_path)], capsys)
    assert out.count("wrong cell") == 6 and "7.669" in out


def test_iss_passes_says_what_to_install_or_lists_passes(capsys):
    args = [TLE, "--lat", "42.36", "--lon", "-71.06", "--start", "2008-09-20T13:00", "--hours", "72", "--tz", "-4"]
    if passes.have_sgp4():
        out = run(iss_passes, args, capsys)
        assert "20:24:40" in out and "4 listed" in out
    else:
        assert iss_passes.main(args) == 2
        assert "pip install sgp4" in capsys.readouterr().out
