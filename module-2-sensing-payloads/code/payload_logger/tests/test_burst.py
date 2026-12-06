"""Bursts: extra photos asked for through burst_request.json."""

import json
import os

from payload_logger.app import BURST_MAX_COUNT, BURST_REQUEST_FILE, EXIT_OK, PayloadLogger
from payload_logger.camera import FakeCamera
from payload_logger.clock import SimClock
from payload_logger.csvlog import read_rows
from payload_logger.geo import distance_m
from payload_logger.messages import GpsStatus, Position, SystemTime
from payload_logger.sources import SyntheticSource
from payload_logger.trigger import DistanceTrigger

START_UNIX = 1804341600.0


def hover_logger(tmp_path, **kw):
    """A logger fed by hand with an aircraft that does not move."""
    clock = SimClock(wall_s=START_UNIX)
    out = tmp_path / "out"
    out.mkdir()
    logger = PayloadLogger(None, FakeCamera(), DistanceTrigger(10.0), str(out), clock=clock, **kw)
    return logger, clock, out


def feed_hover(logger, clock, seconds, hz=10):
    """Send fix, time and then the same position at hz for some seconds."""
    for i in range(int(seconds * hz)):
        clock.advance(1.0 / hz)
        t = clock.monotonic()
        if i == 0:
            logger.handle(GpsStatus(mono_s=t, fix_type=3, satellites=12, hdop=0.8))
            logger.handle(SystemTime(mono_s=t, unix_usec=int(clock.time() * 1e6)))
        logger.handle(Position(mono_s=t, lat=42.2, lon=-71.4, alt_rel_m=60.0, alt_msl_m=110.0,
                               heading_deg=90.0))


def request(out, count, event_id=None):
    body = {"count": count}
    if event_id is not None:
        body["event_id"] = event_id
    (out / BURST_REQUEST_FILE).write_text(json.dumps(body))


def test_burst_takes_count_photos_without_moving_and_removes_the_request(tmp_path):
    logger, clock, out = hover_logger(tmp_path)
    feed_hover(logger, clock, 2.0)
    _, rows = read_rows(logger.csv_path)
    assert len(rows) == 1                               # the first fix photo, then nothing: not moving
    request(out, 5, event_id=3)
    feed_hover(logger, clock, 1.0)
    assert (out / BURST_REQUEST_FILE).exists()          # still running after 1 s at 0.5 s spacing
    feed_hover(logger, clock, 3.0)
    _, rows = read_rows(logger.csv_path)
    burst = [r for r in rows if r["burst_event"]]
    assert len(burst) == 5
    assert {r["burst_event"] for r in burst} == {"3"}
    assert not (out / BURST_REQUEST_FILE).exists()
    for r in burst:
        assert os.path.getsize(out / r["filename"]) > 0
        assert distance_m(float(r["lat"]), float(r["lon"]), 42.2, -71.4) < 2.0
        assert float(r["alt_m"]) == 60.0
    assert [int(r["seq"]) for r in rows] == list(range(1, len(rows) + 1))
    feed_hover(logger, clock, 3.0)                      # no second burst from the same request
    assert len(read_rows(logger.csv_path)[1]) == len(rows)
    logger.log.close()


def test_burst_photos_are_spaced_by_the_burst_interval(tmp_path):
    logger, clock, out = hover_logger(tmp_path, burst_interval_s=1.0)
    feed_hover(logger, clock, 1.0)
    request(out, 3)
    feed_hover(logger, clock, 1.55)
    burst = [r for r in read_rows(logger.csv_path)[1] if r["burst_event"]]
    assert len(burst) == 2                              # at 0 s and 1 s, the third is due at 2 s
    assert burst[0]["burst_event"] == "burst"           # no event_id given
    logger.log.close()


def test_unreadable_or_silly_request_is_removed_and_ignored(tmp_path):
    logger, clock, out = hover_logger(tmp_path)
    feed_hover(logger, clock, 1.0)
    for text in ("not json", "{}", '{"count": 0}', '{"count": "many"}'):
        (out / BURST_REQUEST_FILE).write_text(text)
        feed_hover(logger, clock, 1.0)
        assert not (out / BURST_REQUEST_FILE).exists()
    assert not [r for r in read_rows(logger.csv_path)[1] if r["burst_event"]]
    logger.log.close()


def test_burst_count_is_capped(tmp_path):
    logger, clock, out = hover_logger(tmp_path, burst_interval_s=0.1)
    feed_hover(logger, clock, 1.0)
    request(out, 500)
    feed_hover(logger, clock, 10.0)
    assert len([r for r in read_rows(logger.csv_path)[1] if r["burst_event"]]) == BURST_MAX_COUNT
    logger.log.close()


def test_survey_photos_carry_on_after_a_burst(tmp_path):
    clock = SimClock(wall_s=START_UNIX)
    out = tmp_path / "out"
    out.mkdir()
    request(out, 2, event_id=1)
    logger = PayloadLogger(SyntheticSource(clock=clock, length_m=200.0), FakeCamera(), DistanceTrigger(10.0),
                           str(out), clock=clock)
    assert logger.run() == EXIT_OK
    rows = read_rows(logger.csv_path)[1]
    assert [bool(r["burst_event"]) for r in rows[:2]] == [True, True]
    assert len([r for r in rows if not r["burst_event"]]) >= 18
