import math

import pytest

from orbitlab import orbits, rocket, sheet
from orbitlab.constants import MU_EARTH, R_EARTH


def test_correct_sheet_obeys_the_equations():
    s = sheet.correct_sheet(400, 12000, 3.25, 3000)
    assert s["park_r_km"] == pytest.approx(6778.137)
    assert s["park_v_km_s"] == pytest.approx(7.669, abs=1e-3)
    assert s["park_T_min"] == pytest.approx(92.56, abs=0.01)
    assert orbits.kepler_ratio(s["park_r_km"], s["park_T_min"]) == pytest.approx(orbits.kepler_ratio(s["target_r_km"], s["target_T_min"]))
    assert s["transfer_a_km"] == pytest.approx((s["park_r_km"] + s["target_r_km"]) / 2)
    assert s["full_mass_kg"] / s["empty_mass_kg"] == pytest.approx(s["mass_ratio"])
    assert rocket.delta_v(s["ve_km_s"], s["full_mass_kg"], s["empty_mass_kg"]) == pytest.approx(s["dv_total_km_s"])


@pytest.mark.parametrize("seed", range(1, 41))
def test_every_sheet_has_four_faults_each_findable_by_its_check(seed):
    result = sheet.make_sheet(seed)
    bad, good = result["sheet"], result["correct"]
    assert [p["fault"] for p in result["planted"]] == list(sheet.FAULTS)
    wrong_cells = {c for p in result["planted"] for c in p["cells"]}
    for cell in good:
        if cell in wrong_cells:
            assert sheet.fmt(cell, bad[cell]) != sheet.fmt(cell, good[cell]), cell
        else:
            assert bad[cell] == good[cell], cell
    # requirements are never touched
    assert not wrong_cells & {"park_alt_km", "target_alt_km", "ve_km_s", "empty_mass_kg"}
    # unit slip: one speed is far above escape speed
    speeds = [bad["park_v_km_s"], bad["target_v_km_s"]]
    assert max(speeds) > 100 and min(speeds) < 8
    # altitude for radius: the axis is no longer the mean of the two radii
    assert bad["transfer_a_km"] == pytest.approx((bad["park_alt_km"] + bad["target_alt_km"]) / 2)
    assert bad["transfer_a_km"] < (bad["park_r_km"] + bad["target_r_km"]) / 2 - 6000
    # Kepler: the two orbits disagree on T^2 / r^3
    k1 = orbits.kepler_ratio(bad["park_r_km"], bad["park_T_min"])
    k2 = orbits.kepler_ratio(bad["target_r_km"], bad["target_T_min"])
    assert abs(k1 / k2 - 1) > 0.3
    # mass ratio: full over empty no longer equals the ratio on the sheet
    assert bad["full_mass_kg"] / bad["empty_mass_kg"] < bad["mass_ratio"] - 0.2


def test_same_seed_same_sheet():
    assert sheet.make_sheet(11)["sheet"] == sheet.make_sheet(11)["sheet"]


def test_seal_round_trip_hides_plain_text():
    result = sheet.make_sheet(7)
    sealed = sheet.seal(result)
    assert "unit_slip" not in sealed
    key = sheet.unseal(sealed)
    assert key["seed"] == 7 and len(key["planted"]) == 4
    assert key["correct"]["park_v_km_s"] == "7.669"


def test_markdown_has_18_rows_and_says_it_is_made_up():
    md = sheet.to_markdown(sheet.make_sheet(7)["sheet"], 7)
    assert "Not a real mission" in md
    assert len([ln for ln in md.splitlines() if ln.startswith("| ") and ln[2].isdigit()]) == 18


def test_unit_slip_is_the_square_root_of_1000():
    result = sheet.make_sheet(7)
    cell = result["planted"][0]["cells"][0]
    assert result["sheet"][cell] / result["correct"][cell] == pytest.approx(math.sqrt(1000))
    assert MU_EARTH > 0 and R_EARTH > 0
