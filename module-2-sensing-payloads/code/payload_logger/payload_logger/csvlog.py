"""The photo log: one CSV row per photo. README.md documents every column."""

from __future__ import annotations

import csv
import os

COLUMNS = (
    "seq",
    "time_utc",
    "lat",
    "lon",
    "alt_m",
    "alt_msl_m",
    "heading_deg",
    "groundspeed_m_s",
    "fix_type",
    "satellites",
    "hdop",
    "dist_from_prev_m",
    "pos_age_s",
    "clock_offset_s",
    "time_source",
    "exposure_us",
    "analogue_gain",
    "lens_position",
    "filename",
    "burst_event",
)

# The columns Module 6 and Module 7 depend on. Do not rename them.
REQUIRED_COLUMNS = ("time_utc", "lat", "lon", "alt_m", "filename")


def _fmt(value, places: int) -> str:
    return "" if value is None else f"{value:.{places}f}"


class PhotoLog:
    """Appends rows and forces each one to the SD card before returning.

    A row that only exists in memory is lost when the battery is unplugged.
    """

    def __init__(self, path: str):
        self.path = path
        new = not os.path.exists(path) or os.path.getsize(path) == 0
        self._file = open(path, "a", newline="", encoding="utf-8")
        self._writer = csv.DictWriter(self._file, fieldnames=COLUMNS)
        if new:
            self._writer.writeheader()
            self._sync()

    def _sync(self) -> None:
        self._file.flush()
        os.fsync(self._file.fileno())

    def write(
        self,
        *,
        seq: int,
        time_utc: str,
        lat: float,
        lon: float,
        alt_m: float,
        alt_msl_m: float,
        heading_deg: float | None,
        groundspeed_m_s: float,
        fix_type: int,
        satellites: int,
        hdop: float | None,
        dist_from_prev_m: float | None,
        pos_age_s: float,
        clock_offset_s: float | None,
        time_source: str,
        exposure_us: int | None,
        analogue_gain: float | None,
        lens_position: float | None,
        filename: str,
        burst_event: str = "",
    ) -> None:
        self._writer.writerow(
            {
                "seq": seq,
                "time_utc": time_utc,
                "lat": f"{lat:.7f}",
                "lon": f"{lon:.7f}",
                "alt_m": f"{alt_m:.2f}",
                "alt_msl_m": f"{alt_msl_m:.2f}",
                "heading_deg": _fmt(heading_deg, 1),
                "groundspeed_m_s": f"{groundspeed_m_s:.2f}",
                "fix_type": fix_type,
                "satellites": satellites,
                "hdop": _fmt(hdop, 2),
                "dist_from_prev_m": _fmt(dist_from_prev_m, 2),
                "pos_age_s": f"{pos_age_s:.3f}",
                "clock_offset_s": _fmt(clock_offset_s, 3),
                "time_source": time_source,
                "exposure_us": "" if exposure_us is None else int(exposure_us),
                "analogue_gain": _fmt(analogue_gain, 2),
                "lens_position": _fmt(lens_position, 2),
                "burst_event": burst_event,
                "filename": filename,
            }
        )
        self._sync()

    def close(self) -> None:
        self._file.close()


def read_rows(path: str) -> tuple[list[str], list[dict]]:
    """Return (column names, rows) from a photo log."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        return list(reader.fieldnames or []), rows
