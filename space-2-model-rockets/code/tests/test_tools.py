import os

import pytest

from conftest import DATA

import design_sheet
import fit_cd
import motor_report
import recovery_report
import simulate
import track_altitude


def test_motor_report():
    text = "\n".join(motor_report.report("C6-5", table=True))
    assert "8.82 N s" in text and "class C" in text and "83 s" in text


def test_simulate_tool(capsys):
    r = simulate.main(["--motor", "B6-4", "--mass-g", "40", "--diameter-mm", "25", "--trace", "1"])
    out = capsys.readouterr().out
    assert r["apogee_m"] == pytest.approx(170.2, abs=0.5)
    assert "burnout to peak       4.86 s" in out and "time_s" in out


def test_simulate_tool_on_a_rocket_that_cannot_lift(capsys):
    simulate.main(["--motor", "A8-3", "--mass-g", "2000", "--diameter-mm", "25"])
    assert "never leaves the pad" in capsys.readouterr().out


def test_fit_cd_tool(capsys):
    cd = fit_cd.main(["--motor", "B6-4", "--mass-g", "40", "--diameter-mm", "25", "--measured-m", "150"])
    assert cd == pytest.approx(0.82, abs=0.01)
    assert fit_cd.main(["--motor", "B6-4", "--mass-g", "40", "--diameter-mm", "25", "--measured-m", "900"]) is None
    assert "No fit" in capsys.readouterr().out


def test_recovery_and_tracking_tools(capsys):
    recovery_report.main(["--mass-g", "50", "--diameter-mm", "300", "--from-m", "170"])
    recovery_report.main(["--mass-g", "50", "--want-rate", "4.5"])
    recovery_report.main(["--mass-g", "30", "--diameter-mm", "300", "--drop-m", "4.0", "--drop-s", "1.5"])
    out = capsys.readouterr().out
    assert "3.8 m/s" in out and "251 mm" in out and "cd 0.70" in out
    assert track_altitude.main(["--baseline", "100", "--angle", "52", "--eye", "1.6"]) == pytest.approx(129.6, abs=0.1)
    assert track_altitude.main(["--baseline", "200", "--angle", "48", "--angle-b", "61", "--eye", "1.6"]) == pytest.approx(139, abs=1)


def test_design_sheet_tool(capsys):
    design_sheet.main([os.path.join(DATA, "example_rocket.json")])
    out = capsys.readouterr().out
    assert "Checks failed: 1" in out and "1.84 calibers" in out


def test_sensitivity_numbers_quoted_in_build_session_b(capsys):
    base = ["--motor", "B6-4", "--mass-g", "40", "--diameter-mm", "25"]
    ref = simulate.main(base)["apogee_m"]
    def delta(*extra):
        args = list(base)
        for k, v in zip(extra[::2], extra[1::2]):
            if k in args:
                args[args.index(k) + 1] = v
            else:
                args += [k, v]
        return simulate.main(args)["apogee_m"] - ref
    assert delta("--thrust-scale", "1.1") == pytest.approx(21, abs=0.5)
    assert delta("--mass-g", "44") == pytest.approx(-11, abs=0.5)
    assert delta("--motor-mass-g", "18.5") == pytest.approx(-8, abs=0.5)
    assert delta("--cd", "0.66") == pytest.approx(-6, abs=0.5)
    assert delta("--temperature-c", "0") == pytest.approx(-3.5, abs=0.3)
