"""The whole logger, end to end, with no hardware."""

import os

import pytest

from payload_logger import app
from payload_logger.app import EXIT_CAMERA, EXIT_DISK, EXIT_OK, PayloadLogger
from payload_logger.camera import FakeCamera
from payload_logger.clock import SimClock
from payload_logger.csvlog import COLUMNS, REQUIRED_COLUMNS, read_rows
from payload_logger.geo import distance_m
from payload_logger.sources import ReplaySource, SyntheticSource
from payload_logger.trigger import DistanceTrigger

HERE = os.path.dirname(os.path.abspath(__file__))
RECORDING = os.path.join(HERE, "..", "data", "walk_100m.jsonl")
START_UNIX = 1804341600.0


def make(tmp_path, source=None, clock=None, camera=None, distance=10.0, **kw):
    clock = clock or SimClock(wall_s=START_UNIX)
    source = source or SyntheticSource(clock=clock, length_m=200.0)
    camera = camera or FakeCamera()
    return PayloadLogger(source, camera, DistanceTrigger(distance), str(tmp_path / "out"), clock=clock, **kw)


def test_synthetic_line_gives_one_row_per_photo(tmp_path):
    logger = make(tmp_path)
    assert logger.run() == EXIT_OK
    cols, rows = read_rows(logger.csv_path)
    assert tuple(cols) == COLUMNS
    assert set(REQUIRED_COLUMNS) <= set(cols)
    assert 19 <= len(rows) <= 21                       # 200 m at one photo per 10 m
    for r in rows:
        assert os.path.getsize(tmp_path / "out" / r["filename"]) > 0
    assert rows[0]["time_utc"] == "2027-03-06T14:00:00.000Z"
    assert [int(r["seq"]) for r in rows] == list(range(1, len(rows) + 1))
    gaps = [distance_m(float(a["lat"]), float(a["lon"]), float(b["lat"]), float(b["lon"]))
            for a, b in zip(rows, rows[1:])]
    assert min(gaps) >= 10.0 - 0.01
    assert max(gaps) <= 10.0 + 0.5 + 0.01               # one position step (5 m/s at 10 Hz) late at most
    assert float(rows[1]["dist_from_prev_m"]) == pytest.approx(gaps[0], abs=0.02)
    assert rows[0]["alt_m"] == "60.00" and rows[0]["fix_type"] == "3"


def test_recorded_stream_replays(tmp_path):
    clock = SimClock(wall_s=START_UNIX)
    logger = make(tmp_path, source=ReplaySource(RECORDING, clock=clock), clock=clock, distance=11.0)
    assert logger.run() == EXIT_OK
    _, rows = read_rows(logger.csv_path)
    assert 8 <= len(rows) <= 11                         # about 100 m at one photo per 11 m


def test_waits_for_gps_time(tmp_path):
    clock = SimClock(wall_s=START_UNIX)
    src = SyntheticSource(clock=clock, length_m=100.0, no_time_for_s=6.0)
    logger = make(tmp_path, source=src, clock=clock)
    logger.run()
    _, rows = read_rows(logger.csv_path)
    assert rows[0]["time_utc"] >= "2027-03-06T14:00:06.000Z"    # nothing stamped before time was valid


def test_wrong_pi_clock_does_not_change_gps_stamp(tmp_path):
    clock = SimClock(wall_s=START_UNIX - 3 * 86400)             # Pi clock three days behind
    logger = make(tmp_path, source=SyntheticSource(clock=clock, length_m=50.0), clock=clock)
    logger.run()
    _, rows = read_rows(logger.csv_path)
    assert rows[0]["time_utc"].startswith("2027-03-06T14:00:00")
    assert float(rows[0]["clock_offset_s"]) == pytest.approx(3 * 86400)
    assert rows[0]["time_source"] == "gps"


def test_pi_time_source_shows_the_wrong_clock(tmp_path):
    clock = SimClock(wall_s=START_UNIX - 3 * 86400)
    logger = make(tmp_path, source=SyntheticSource(clock=clock, length_m=50.0), clock=clock, time_source="pi")
    logger.run()
    _, rows = read_rows(logger.csv_path)
    assert rows[0]["time_utc"].startswith("2027-03-03")
    assert rows[0]["time_source"] == "pi"


def test_stops_when_disk_is_nearly_full(tmp_path):
    logger = make(tmp_path, free_mb=lambda: 120.0, min_free_mb=500.0)
    assert logger.run() == EXIT_DISK
    assert not os.path.exists(logger.csv_path)


def test_stops_after_repeated_camera_failures(tmp_path):
    logger = make(tmp_path, camera=FakeCamera(fail_after=3))
    assert logger.run() == EXIT_CAMERA
    _, rows = read_rows(logger.csv_path)
    assert len(rows) == 3                               # no row without a photo


def test_log_survives_restart_without_second_header(tmp_path):
    make(tmp_path).run()
    make(tmp_path).run()
    with open(tmp_path / "out" / "photos.csv", encoding="utf-8") as f:
        assert sum(1 for line in f if line.startswith("seq,")) == 1


def test_command_line_runs_without_hardware(tmp_path):
    out = tmp_path / "cli"
    code = app.main(["--source", "synthetic", "--camera", "fake", "--trigger-distance", "10", "--out", str(out)])
    assert code == EXIT_OK
    assert (out / "photos.csv").exists()


def test_command_line_new_run_folder(tmp_path):
    args = ["--source", "synthetic", "--camera", "fake", "--trigger-distance", "10",
            "--out", str(tmp_path), "--new-run-folder", "--max-photos", "2"]
    app.main(args)
    app.main(args)
    assert (tmp_path / "run_001" / "photos.csv").exists() and (tmp_path / "run_002" / "photos.csv").exists()
