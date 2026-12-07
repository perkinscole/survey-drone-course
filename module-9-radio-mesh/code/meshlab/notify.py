"""Photo notices: short text messages the Pi sends over the mesh (Lesson 4).

One notice says "photo number N was taken here". It is a progress report
for a person on the ground. It is not a control link and carries no image.

Format:  PH,<seq>,<lat>,<lon>,<alt_m>
Example: PH,12,42.23012,-71.34012,60

Five decimal places of a degree is about 1.1 m of latitude, well inside
the 5 m of MR-6, and keeps the message short. Airtime is the scarce thing.
"""

from __future__ import annotations

import csv
import time
from typing import Iterator


def encode_photo(seq: int, lat: float, lon: float, alt_m: float) -> str:
    return f"PH,{int(seq)},{lat:.5f},{lon:.5f},{round(alt_m):d}"


def decode_photo(text: str) -> dict[str, float] | None:
    """The reverse of encode_photo. None for any text that is not a photo notice."""
    parts = text.strip().split(",")
    if len(parts) != 5 or parts[0] != "PH":
        return None
    try:
        out = {"seq": int(parts[1]), "lat": float(parts[2]), "lon": float(parts[3]), "alt_m": float(parts[4])}
    except ValueError:
        return None
    if not (-90 <= out["lat"] <= 90 and -180 <= out["lon"] <= 180):
        return None
    return out


class Throttle:
    """Lets one message through per min_interval_s and counts what it held back."""

    def __init__(self, min_interval_s: float):
        if min_interval_s <= 0:
            raise ValueError("min_interval_s must be above zero")
        self.min_interval_s = min_interval_s
        self._last: float | None = None
        self.skipped = 0

    def ready(self, now_s: float) -> bool:
        if self._last is None or now_s - self._last >= self.min_interval_s:
            self._last = now_s
            return True
        self.skipped += 1
        return False


def follow_csv(path: str, poll_s: float = 0.5, stop_after_idle_s: float | None = None,
               sleep=time.sleep) -> Iterator[dict[str, str]]:
    """Yield each row of a growing CSV file once, by column name.

    Reads the payload logger's photos.csv without touching it. Stops after
    stop_after_idle_s with no new row, or never if that is None.
    """
    idle = 0.0
    with open(path, newline="", encoding="utf-8") as f:
        header: list[str] | None = None
        buffer = ""
        while True:
            chunk = f.readline()
            if chunk:
                buffer += chunk
                if not buffer.endswith("\n"):
                    continue  # the logger is in the middle of a line
                line, buffer = buffer, ""
                values = next(csv.reader([line]))
                if header is None:
                    header = values
                    continue
                idle = 0.0
                yield dict(zip(header, values))
            else:
                if stop_after_idle_s is not None and idle >= stop_after_idle_s:
                    return
                sleep(poll_s)
                idle += poll_s
