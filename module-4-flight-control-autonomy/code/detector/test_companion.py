"""End to end: companion.py against the fake autopilot (not ArduPilot)."""
import csv
import json
import os
import threading
import time

import pytest

pytest.importorskip("pymavlink")

import survey_grid as sg  # noqa: E402
from detector import companion  # noqa: E402
from detector.state_machine import Config, State  # noqa: E402
from sitl_helpers.fake_autopilot import FakeAutopilot  # noqa: E402
from sitl_helpers.fly_mission import upload_and_start  # noqa: E402
from sitl_helpers.link import Link  # noqa: E402
from sitl_helpers.mission_file import read_wpl  # noqa: E402

PORT = [14620]
HOME = (42.2, -71.4)
CORNER = (42.2005, -71.4)


def start(tmp_path, speedup=4.0):
    PORT[0] += 1
    fake = FakeAutopilot(PORT[0], home=HOME, speedup=speedup).start()
    gcs = Link(f"udpout:127.0.0.1:{PORT[0]}")
    items = sg.build_mission(*HOME, *CORNER, 0.0, 150.0, 20.0)
    p = tmp_path / "m.waypoints"
    p.write_text(sg.to_wpl(items))
    upload_and_start(gcs, read_wpl(str(p)), arm_timeout=10)
    return fake, gcs


def run_companion(fake, gcs, tmp_path, seconds, during=None, cfg=None):
    """The fake has one UDP peer, so the companion shares the test's link."""
    tarp = sg.offset_latlon(*CORNER, 75.0, 0.0)          # halfway along the first line
    frames = companion.SimFrames(tarp)
    events_path = tmp_path / "events.csv"
    end = time.monotonic() + seconds
    fired = []

    def stop():
        if during and not fired and during(gcs.state):
            fired.append(True)
        return time.monotonic() > end or (not gcs.state.armed and time.monotonic() > end - seconds + 3)

    cfg = cfg or Config(cooldown_s=3.0, mode_timeout_s=2.0)
    sm = companion.run(gcs, frames, cfg, companion.EventLog(str(events_path)), stop=stop)
    rows = list(csv.DictReader(open(events_path)))
    return sm, rows


def test_pause_burst_resume_at_same_height(tmp_path):
    fake, gcs = start(tmp_path)
    try:
        sm, rows = run_companion(fake, gcs, tmp_path, 40)
    finally:
        fake.stop()
    cmds = [r["text"] for r in rows if r["event"] == "command"]
    assert cmds[:2] == ["set mode BRAKE", "set mode AUTO"]
    assert set(cmds) == {"set mode BRAKE", "set mode AUTO"}
    modes = [m for _, m, _ in fake.mode_log]
    i = modes.index("BRAKE")
    assert modes[i + 1] == "AUTO"                        # mission carried on
    assert any(r["event"] == "burst" for r in rows)
    # every row written during the pause is at survey height
    paused = [float(r["alt_m"]) for r in rows if r["mode"] == "BRAKE"]
    assert paused and all(abs(a - 60.0) < 1.0 for a in paused)
    assert sm.events >= 1


def test_pilot_switch_during_pause_wins(tmp_path):
    fake, gcs = start(tmp_path)
    try:
        def pilot(state):
            if state.mode == "BRAKE":
                fake.pilot_switch("LOITER")
                return True
            return False
        sm, rows = run_companion(fake, gcs, tmp_path, 25, during=pilot)
    finally:
        fake.stop()
    assert sm.state == State.STOOD_DOWN
    assert fake.mode == "LOITER"                         # nothing pulled it back
    cmds = [r["text"] for r in rows if r["event"] == "command"]
    assert cmds == ["set mode BRAKE"]


def test_enable_switch_off_means_no_commands(tmp_path):
    fake, gcs = start(tmp_path)
    fake.rc8 = 1000
    try:
        sm, rows = run_companion(fake, gcs, tmp_path, 20)
    finally:
        fake.stop()
    assert [r for r in rows if r["event"] == "command"] == []
    assert "BRAKE" not in [m for _, m, _ in fake.mode_log]


def test_logger_frames_reads_new_rows_and_requests_burst(tmp_path):
    from PIL import Image
    from detector import make_synthetic_images as synth
    d = tmp_path / "survey"
    d.mkdir()
    with open(d / "photos.csv", "w", newline="") as f:
        csv.writer(f).writerow(["seq", "time_utc", "lat", "lon", "alt_m", "filename"])
    frames = companion.LoggerFrames(str(d))
    assert frames.poll(None) == []
    Image.fromarray(synth.build()["pos_grass.jpg"]).save(d / "IMG_00001.jpg")
    with open(d / "photos.csv", "a", newline="") as f:
        csv.writer(f).writerow([1, "2027-02-01T15:00:00.000Z", 42.2, -71.4, 60.0, "IMG_00001.jpg"])
    got = frames.poll(None)
    assert len(got) == 1 and got[0][2] == 60.0 and got[0][3] == "IMG_00001.jpg"
    assert frames.poll(None) == []
    frames.start_burst(2, 7, None)
    assert json.load(open(d / "burst_request.json")) == {"count": 2, "event_id": 7}
    assert not frames.burst_done()
    with open(d / "photos.csv", "a", newline="") as f:
        w = csv.writer(f)
        w.writerow([2, "t", 42.2, -71.4, 60.0, "IMG_00002.jpg"])
        w.writerow([3, "t", 42.2, -71.4, 60.0, "IMG_00003.jpg"])
    assert frames.burst_done()
