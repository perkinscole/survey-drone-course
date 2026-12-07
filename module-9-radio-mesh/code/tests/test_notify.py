import os

import pytest

import photo_notify
from conftest import DATA
from meshlab import lora, my_site
from meshlab.notify import Throttle, decode_photo, encode_photo, follow_csv


def test_round_trip_keeps_position_within_a_meter_or_so():
    text = encode_photo(12, 42.2301234, -71.3401234, 60.4)
    assert text == "PH,12,42.23012,-71.34012,60"
    back = decode_photo(text)
    assert back["seq"] == 12 and abs(back["lat"] - 42.2301234) < 1e-5 and abs(back["lon"] + 71.3401234) < 1e-5


def test_longest_notice_fits_the_planned_length_and_the_payload_limit():
    worst = encode_photo(9999, -42.2301234, -171.3401234, 120)
    assert len(worst.encode()) == 32 == my_site.NOTIFY_TEXT_BYTES
    assert len(worst.encode()) < lora.DATA_PAYLOAD_LEN


@pytest.mark.parametrize("text", ["", "hello", "PH,1,2,3", "PH,a,1,2,3", "P,1,200", "PH,1,95.0,10.0,60", "PH,1,10.0,190.0,60"])
def test_decode_rejects_other_text(text):
    assert decode_photo(text) is None


def test_throttle():
    t = Throttle(25)
    assert [t.ready(x) for x in (0, 10, 24.9, 25, 30, 50)] == [True, False, False, True, False, True]
    assert t.skipped == 3
    with pytest.raises(ValueError):
        Throttle(0)


def test_follow_reads_by_column_name_and_waits_for_whole_lines(tmp_path):
    path = tmp_path / "photos.csv"
    path.write_text("seq,time_utc,lat,lon,alt_m,filename\n1,t,42.1,-71.1,60.00,IMG_00001.jpg\n2,t,42.2,-71.2")
    appended = []

    def sleep(_):
        if not appended:
            with open(path, "a") as f:
                f.write(",61.00,IMG_00002.jpg\n")
            appended.append(1)

    rows = list(follow_csv(str(path), poll_s=0.1, stop_after_idle_s=0.2, sleep=sleep))
    assert [r["seq"] for r in rows] == ["1", "2"] and rows[1]["alt_m"] == "61.00"


def test_notices_from_the_sample_log_respect_the_throttle():
    clock = iter(range(0, 1000, 5))  # a photo every 5 seconds
    rows = follow_csv(os.path.join(DATA, "sample_photos.csv"), stop_after_idle_s=0, sleep=lambda s: None)
    out = list(photo_notify.notices(rows, Throttle(20), clock=lambda: next(clock)))
    assert len(out) == 3 and out[0].startswith("PH,1,") and out[1].startswith("PH,5,")


def test_rows_without_a_position_are_skipped():
    rows = [{"seq": "1", "lat": "", "lon": "", "alt_m": ""}, {"seq": "2", "lat": "42.0", "lon": "-71.0", "alt_m": "60"}]
    assert list(photo_notify.notices(rows, Throttle(1), clock=lambda: 0)) == ["PH,2,42.00000,-71.00000,60"]


def test_dry_run_tool(capsys):
    code = photo_notify.main([os.path.join(DATA, "sample_photos.csv"), "--dry-run", "--interval", "10", "--idle-stop", "0"])
    assert code == 0 and capsys.readouterr().out.startswith("PH,1,")


def test_tool_refuses_to_run_without_an_interval(capsys):
    if my_site.NOTIFY_MIN_INTERVAL_S is not None:
        pytest.skip("the learner has set the interval")
    assert photo_notify.main([os.path.join(DATA, "sample_photos.csv"), "--dry-run"]) == 2


def test_hop_limit_option_is_range_checked():
    with pytest.raises(SystemExit):
        photo_notify.main([os.path.join(DATA, "sample_photos.csv"), "--dry-run", "--interval", "10", "--hop-limit", "8"])
    assert photo_notify.main([os.path.join(DATA, "sample_photos.csv"), "--dry-run", "--interval", "10", "--hop-limit", "0",
                              "--idle-stop", "0"]) == 0
