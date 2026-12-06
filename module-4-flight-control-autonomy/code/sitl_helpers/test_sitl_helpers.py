"""Tests for the SITL helpers, run against fake_autopilot.py.

These prove the scripts speak MAVLink correctly (heartbeat, parameters, mission
upload, mode change, arm, start). They do NOT prove ArduPilot behaves this way.
Only your SITL runs do that.
"""
import csv
import os
import sys

import pytest

pytest.importorskip("pymavlink")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import survey_grid as sg  # noqa: E402
from sitl_helpers import inject_failure, position_logger  # noqa: E402
from sitl_helpers.fake_autopilot import FakeAutopilot  # noqa: E402
from sitl_helpers.fly_mission import upload_and_start, watch  # noqa: E402
from sitl_helpers.link import Link  # noqa: E402
from sitl_helpers.mission_file import read_wpl  # noqa: E402

PORT = [14570]


@pytest.fixture
def pair():
    PORT[0] += 1
    fake = FakeAutopilot(PORT[0], speedup=40.0).start()
    link = Link(f"udpout:127.0.0.1:{PORT[0]}")
    yield fake, link
    fake.stop()
    link.mav.close()


def small_mission(tmp_path, height=60.0):
    items = sg.build_mission(42.2, -71.4, 42.2005, -71.4, 0.0, 120.0, 50.0, height_m=height,
                             min_height_m=5.0)
    path = tmp_path / "m.waypoints"
    path.write_text(sg.to_wpl(items))
    return read_wpl(str(path))


def test_read_wpl_rejects_bad_header(tmp_path):
    p = tmp_path / "bad.txt"
    p.write_text("hello\n")
    with pytest.raises(ValueError):
        read_wpl(str(p))


def test_heartbeat_and_params(pair):
    fake, link = pair
    assert link.wait_heartbeat(5)
    assert link.state.mode == "STABILIZE" and not link.state.armed
    assert link.set_param("FENCE_ALT_MAX", 100)
    assert link.get_param("FENCE_ALT_MAX") == pytest.approx(100)
    assert link.get_param("NO_SUCH_PARAM", timeout=0.5) is None
    assert link.first_existing_param(["NOPE", "SIM_RC_FAIL"]) == "SIM_RC_FAIL"


def test_upload_fly_and_land(pair, tmp_path):
    fake, link = pair
    rows = small_mission(tmp_path)
    upload_and_start(link, rows, arm_timeout=10)
    assert len(fake.mission) == len(rows)
    assert fake.mission[3].x == int(round(rows[3]["lat"] * 1e7))
    log = tmp_path / "events.csv"
    result = watch(link, 60, str(log), quiet=True)
    assert result["landed"]
    assert result["max_alt_m"] == pytest.approx(60.0, abs=1.0)
    modes = [v for _, k, v in result["events"] if k == "mode"]
    assert "AUTO" in modes and modes[-1] == "RTL"
    assert list(csv.reader(open(log)))[0] == ["seconds", "event", "value"]


def test_rc_loss_gives_rtl(pair, tmp_path):
    fake, link = pair
    upload_and_start(link, small_mission(tmp_path), arm_timeout=10)
    assert link.wait(lambda s: s.rel_alt_m > 30, 20)
    assert inject_failure.inject(link, "rc_loss") == ["SIM_RC_FAIL=1"]
    seen = inject_failure.observe(link, 2.0)
    assert ("mode", "RTL") in [(k, v) for _, k, v in seen]
    assert any(k == "statustext" for _, k, _ in seen)


def test_low_then_critical_battery(pair, tmp_path):
    fake, link = pair
    upload_and_start(link, small_mission(tmp_path), arm_timeout=10)
    assert link.wait(lambda s: s.rel_alt_m > 30, 20)
    inject_failure.inject(link, "low_battery", volts=14.3)
    assert link.wait_mode("RTL", 3)
    inject_failure.inject(link, "low_battery", volts=13.9)
    assert link.wait_mode("LAND", 3)


def test_fence_altitude(pair, tmp_path):
    fake, link = pair
    assert link.wait_heartbeat(5)
    assert link.set_param("FENCE_ENABLE", 1) and link.set_param("FENCE_ALT_MAX", 40)
    upload_and_start(link, small_mission(tmp_path), arm_timeout=10)
    assert link.wait_mode("RTL", 20)
    assert link.state.rel_alt_m < 50


def test_unknown_sim_param_is_reported(pair, monkeypatch):
    fake, link = pair
    assert link.wait_heartbeat(5)
    monkeypatch.setitem(inject_failure.CANDIDATES, "rc_fail", ["SIM_NOT_A_PARAM"])
    with pytest.raises(inject_failure.ParamNotFound):
        inject_failure.inject(link, "rc_loss")


def test_distance_trigger():
    t = position_logger.DistanceTrigger(11.5)
    assert t.update(42.2, -71.4)
    assert not t.update(42.2 + 5 / 111320, -71.4)
    assert t.update(42.2 + 12 / 111320, -71.4)


def test_position_logger_rows(pair, tmp_path):
    fake, link = pair
    upload_and_start(link, small_mission(tmp_path), arm_timeout=10)
    out = tmp_path / "photos.csv"
    n = position_logger.run(link, str(out), 11.5, 50.0, timeout_s=60)
    rows = list(csv.reader(open(out)))
    assert rows[0] == position_logger.HEADER
    assert n == len(rows) - 1
    # 2 lines of 120 m plus a 50 m crossover is 290 m, so about 25 photos
    assert 15 <= n <= 35
    assert all(float(r[3]) >= 50.0 for r in rows[1:])
