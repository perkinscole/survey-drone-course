"""The satellites this module can aim at, as data (Lessons 3 and 4).

Every frequency here was read at a source on 2026-12-08. The sources and
what could not be confirmed are in ../TO-VERIFY.md. Satellites change
frequency, switch transmitters off and fail. Lesson 4 Step 1 has you check
the current state before each attempt. If a source there disagrees with
this file, the source is right: edit commslab/my_site.py, not this table.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Target:
    key: str
    name: str
    catalog_number: int | None   # NORAD catalog number, used to pick the TLE
    freq_mhz: float
    backup_freq_mhz: float | None
    mode: str
    signal_bw_hz: float          # rough width of the signal on a waterfall
    decoder: str
    status_note: str


TARGETS = {
    "meteor-m2-4": Target(
        "meteor-m2-4", "Meteor-M N2-4", 59051, 137.9, 137.1,
        "LRPT: digital, OQPSK, 72,000 symbols per second", 110_000.0,
        "SatDump pipeline 'METEOR M2-x LRPT 72k' (id meteor_m2-x_lrpt)",
        "Primary target. A hobbyist recording of 2026-11-21 decoded by SatDump was read at its source."),
    "meteor-m2-3": Target(
        "meteor-m2-3", "Meteor-M N2-3", 57166, 137.9, 137.1,
        "LRPT: digital, OQPSK, 72,000 symbols per second", 110_000.0,
        "SatDump pipeline 'METEOR M2-x LRPT 72k' (id meteor_m2-x_lrpt)",
        "Fallback. Received on 2026-09-24 per a hobbyist report read at its source. "
        "Reported to have a transmit antenna that did not fully open, so its signal is weaker and varies."),
    "iss": Target(
        "iss", "International Space Station (amateur radio)", 25544, 145.8, None,
        "FM voice, and slow scan television pictures during announced events", 12_000.0,
        "SDR++ in narrow FM mode for sound. SatDump has an SSTV decoder",
        "Occasional. Transmits only during crew contacts and announced events. "
        "Frequency read as a search summary only: check the ARISS status page."),
}


def get(key: str) -> Target:
    try:
        return TARGETS[key.lower()]
    except KeyError:
        raise ValueError(f"unknown target {key!r}. Known: {', '.join(TARGETS)}") from None
