import pytest

from payload_logger.geo import offset_latlon
from payload_logger.messages import GpsStatus, Position, SystemTime
from payload_logger.timesync import TimeSync, format_utc, parse_utc
from payload_logger.trigger import DistanceTrigger

FIX = GpsStatus(0.0, 3, 12, 0.9)


def pos(t, north_m, height=60.0):
    lat, lon = offset_latlon(42.2, -71.43, 0.0, north_m)
    return Position(t, lat, lon, 100.0 + height, height)


def test_first_photo_then_every_distance():
    trig = DistanceTrigger(10.0)
    fired = []
    for i in range(0, 101):  # 1 m steps, 0.2 s apart
        p = pos(i * 0.2, float(i))
        if trig.should_fire(p, FIX, p.mono_s):
            trig.fired(p)
            fired.append(i)
    assert fired[0] == 0
    gaps = [b - a for a, b in zip(fired, fired[1:])]
    assert all(10 <= g <= 11 for g in gaps)  # never short, at most one step long
    assert len(fired) in (10, 11)


def test_no_fix_no_photo():
    trig = DistanceTrigger(10.0)
    p = pos(0.0, 0.0)
    assert not trig.should_fire(p, None, 0.0)
    assert not trig.should_fire(p, GpsStatus(0.0, 2, 4, 5.0), 0.0)


def test_stale_position_is_skipped():
    trig = DistanceTrigger(10.0)
    assert not trig.should_fire(pos(0.0, 0.0), FIX, now_mono_s=1.0)


def test_min_height_and_min_interval():
    trig = DistanceTrigger(10.0, min_interval_s=2.0, min_height_m=50.0)
    assert not trig.should_fire(pos(0.0, 0.0, height=10.0), FIX, 0.0)
    p0 = pos(1.0, 0.0)
    assert trig.should_fire(p0, FIX, 1.0)
    trig.fired(p0)
    assert not trig.should_fire(pos(2.0, 20.0), FIX, 2.0)   # far enough, too soon
    assert trig.should_fire(pos(3.5, 20.0), FIX, 3.5)


def test_bad_distance_rejected():
    with pytest.raises(ValueError):
        DistanceTrigger(0)


def test_timesync_ignores_zero_then_tracks():
    ts = TimeSync()
    ts.update(SystemTime(1.0, 0))
    assert not ts.valid and ts.utc_at(2.0) is None
    ts.update(SystemTime(5.0, 1804341600_000_000))
    assert ts.valid
    assert ts.utc_at(7.5) == pytest.approx(1804341602.5)
    assert ts.offset_s(7.5, 1804341000.0) == pytest.approx(602.5)


def test_time_format_round_trip():
    text = format_utc(1804341602.3)
    assert text == "2027-03-06T14:00:02.300Z"
    assert parse_utc(text) == pytest.approx(1804341602.3)
