"""MavlinkSource against a pretend autopilot, over UDP on this machine.

Uses real pymavlink packing and parsing. Skipped if pymavlink is not installed.
"""

import socket
import threading
import time

import pytest

mavutil = pytest.importorskip("pymavlink.mavutil")

from payload_logger.app import EXIT_OK, PayloadLogger  # noqa: E402
from payload_logger.camera import FakeCamera  # noqa: E402
from payload_logger.csvlog import read_rows  # noqa: E402
from payload_logger.geo import offset_latlon  # noqa: E402
from payload_logger.sources import MavlinkSource, SourceError  # noqa: E402
from payload_logger.trigger import DistanceTrigger  # noqa: E402


def free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class PretendAutopilot(threading.Thread):
    """Sends a heartbeat, and position messages only after it is asked for them."""

    def __init__(self, port, steps=80, step_m=2.0):
        super().__init__(daemon=True)
        self.conn = mavutil.mavlink_connection(f"udpout:127.0.0.1:{port}", source_system=1, source_component=1)
        self.steps, self.step_m = steps, step_m
        self.requested = set()
        self.stop = threading.Event()

    def run(self):
        m = mavutil.mavlink
        mav = self.conn.mav
        i = 0
        t0 = time.monotonic()
        while not self.stop.is_set() and i < self.steps:
            mav.heartbeat_send(m.MAV_TYPE_QUADROTOR, m.MAV_AUTOPILOT_ARDUPILOTMEGA, 0, 0, 0)
            while True:
                cmd = self.conn.recv_match(type="COMMAND_LONG", blocking=False)
                if cmd is None:
                    break
                if cmd.command == m.MAV_CMD_SET_MESSAGE_INTERVAL:
                    self.requested.add(int(cmd.param1))
            if 33 in self.requested:
                boot_ms = int((time.monotonic() - t0) * 1000)
                mav.system_time_send(int(1804341600e6) + boot_ms * 1000, boot_ms)
                mav.gps_raw_int_send(boot_ms * 1000, 3, 0, 0, 0, 90, 120, 0, 0, 13)
                lat, lon = offset_latlon(42.2, -71.43, 0.0, i * self.step_m)
                mav.global_position_int_send(boot_ms, round(lat * 1e7), round(lon * 1e7),
                                             145000, 60000, 500, 0, 0, 0)
                i += 1
            time.sleep(0.01)
        self.conn.close()


def test_reads_positions_and_logs_photos(tmp_path):
    port = free_port()
    src = MavlinkSource(f"udpin:127.0.0.1:{port}", heartbeat_timeout_s=5.0, silence_timeout_s=0.5)
    fc = PretendAutopilot(port)
    fc.start()
    logger = PayloadLogger(src, FakeCamera(), DistanceTrigger(10.0), str(tmp_path), min_free_mb=0.0, max_photos=8)
    code = logger.run()
    fc.stop.set()
    fc.join(timeout=2)
    assert code == EXIT_OK
    assert {2, 24, 33} <= fc.requested                 # the logger asked for all three messages
    _, rows = read_rows(logger.csv_path)
    assert len(rows) == 8
    assert rows[0]["time_utc"].startswith("2027-03-06T14:00:0")
    assert rows[0]["satellites"] == "13" and rows[0]["hdop"] == "0.90"
    assert all(10.0 <= float(r["dist_from_prev_m"]) <= 12.1 for r in rows[1:])
    assert all(float(r["pos_age_s"]) < 0.3 for r in rows)


def test_no_autopilot_gives_a_useful_error():
    src = MavlinkSource(f"udpin:127.0.0.1:{free_port()}", heartbeat_timeout_s=0.5)
    with pytest.raises(SourceError, match="no heartbeat"):
        src.connect()
    src.close()
