import check_log
from payload_logger.app import PayloadLogger
from payload_logger.camera import FakeCamera
from payload_logger.clock import SimClock
from payload_logger.geo import offset_latlon
from payload_logger.sources import SyntheticSource
from payload_logger.trigger import DistanceTrigger

START = (42.2, -71.43)


def run(tmp_path, distance, **kw):
    clock = SimClock(wall_s=1804341600.0)
    camera = kw.pop("camera", FakeCamera())
    src = SyntheticSource(clock=clock, length_m=200.0, **kw.pop("source", {}))
    logger = PayloadLogger(src, camera, DistanceTrigger(distance), str(tmp_path), clock=clock, **kw)
    logger.run()
    return logger.csv_path


def line_arg(length=200.0):
    end = offset_latlon(*START, 0.0, length)
    return f"{START[0]},{START[1]},{end[0]},{end[1]}"


def test_good_log_passes(tmp_path, capsys):
    csv = run(tmp_path, 10.0)
    assert check_log.main([csv, "--photos", str(tmp_path), "--line", line_arg()]) == 0
    out = capsys.readouterr().out
    assert "FAIL" not in out and "NOT CHECKED" not in out


def test_position_error_not_checked_without_reference(tmp_path, capsys):
    csv = run(tmp_path, 10.0)
    assert check_log.main([csv]) == 0
    assert "NOT CHECKED" in capsys.readouterr().out


def test_photos_too_far_apart_fail_mr5(tmp_path, capsys):
    csv = run(tmp_path, 23.0)
    assert check_log.main([csv]) == 1
    assert "FAIL        MR-5" in capsys.readouterr().out


def test_exact_quarter_footprint_fails_because_of_overshoot(tmp_path):
    # 25% of the 45.9 m footprint is 11.48 m. The trigger always fires a little late.
    csv = run(tmp_path, 11.48)
    assert check_log.main([csv]) == 1


def test_pi_clock_stamp_fails_mr6(tmp_path, capsys):
    csv = run(tmp_path, 10.0, time_source="pi")
    assert check_log.main([csv]) == 1
    assert "FAIL        MR-6 time source" in capsys.readouterr().out


def test_off_line_fails_mr6(tmp_path):
    csv = run(tmp_path, 10.0)
    a = offset_latlon(*START, 8.0, 0.0)       # reference line 8 m to the east
    b = offset_latlon(*START, 8.0, 200.0)
    assert check_log.main([csv, "--line", f"{a[0]},{a[1]},{b[0]},{b[1]}"]) == 1


def test_missing_photo_file_fails(tmp_path):
    csv = run(tmp_path, 10.0)
    (tmp_path / "IMG_00003.jpg").unlink()
    assert check_log.main([csv, "--photos", str(tmp_path)]) == 1


def test_long_exposure_fails(tmp_path, capsys):
    csv = run(tmp_path, 10.0, camera=FakeCamera(exposure_us=20000))
    assert check_log.main([csv]) == 1
    assert "motion blur" in capsys.readouterr().out


def test_unreadable_file(tmp_path):
    assert check_log.main([str(tmp_path / "nope.csv")]) == 2
