"""LoRa modem arithmetic for Lesson 2.

The preset table is copied from the Meshtastic documentation page
"Radio Settings" (docs/about/overview/radio-settings.mdx in the
meshtastic/meshtastic repository), read on 2026-12-07. The link budget
column there assumes 22 dBm transmit power and 0 dBi antennas.

The airtime formula is the standard Semtech one for LoRa packets. It was
written from memory of the SX1276 data sheet and could not be checked at
its source, so treat airtime_s() as an estimate. tests/test_lora.py checks
the data rates against the Meshtastic table, which was read at its source.
"""

from __future__ import annotations

import math

# name: (spreading factor, bandwidth in kHz, coding rate denominator, link budget in dB)
PRESETS = {
    "SHORT_TURBO": (7, 500, 5, 140.0),
    "SHORT_FAST": (7, 250, 5, 143.0),
    "SHORT_SLOW": (8, 250, 5, 145.5),
    "MEDIUM_TURBO": (9, 500, 5, 145.0),
    "MEDIUM_FAST": (9, 250, 5, 148.0),
    "MEDIUM_SLOW": (10, 250, 5, 150.5),
    "LONG_TURBO": (11, 500, 8, 150.0),
    "LONG_FAST": (11, 250, 5, 153.0),
    "LONG_MODERATE": (11, 125, 8, 156.0),
}

TABLE_TX_DBM = 22.0          # transmit power the Meshtastic table assumes
MESHTASTIC_HEADER_BYTES = 16  # packet header, sent unencrypted
MESHTASTIC_PREAMBLE_SYMBOLS = 16  # below 1 GHz, from the mesh algorithm page
DATA_PAYLOAD_LEN = 233       # largest payload the Python library accepts


def preset(name: str) -> tuple[int, int, int, float]:
    try:
        return PRESETS[name.upper()]
    except KeyError:
        raise ValueError(f"unknown preset {name!r}. Known: {', '.join(PRESETS)}") from None


def symbol_time_s(sf: int, bw_khz: float) -> float:
    """One chirp lasts 2^SF / bandwidth."""
    return (2 ** sf) / (bw_khz * 1000.0)


def bit_rate_bps(sf: int, bw_khz: float, cr_denominator: int) -> float:
    """Raw data rate: SF bits per chirp, less the error-correction overhead."""
    return sf * (4.0 / cr_denominator) / symbol_time_s(sf, bw_khz)


def airtime_s(payload_bytes: int, sf: int, bw_khz: float, cr_denominator: int,
              preamble_symbols: int = MESHTASTIC_PREAMBLE_SYMBOLS) -> float:
    """Time on air for one packet of payload_bytes (header included by the caller).

    Assumes an explicit LoRa header and a CRC, and turns on low data rate
    optimization when one chirp lasts 16 ms or longer.
    """
    if payload_bytes < 0:
        raise ValueError("payload cannot be negative")
    t_sym = symbol_time_s(sf, bw_khz)
    low_rate = 1 if t_sym >= 0.016 else 0
    numerator = 8 * payload_bytes - 4 * sf + 28 + 16
    blocks = max(math.ceil(numerator / (4 * (sf - 2 * low_rate))), 0)
    payload_symbols = 8 + blocks * cr_denominator
    return (preamble_symbols + 4.25 + payload_symbols) * t_sym


def text_airtime_s(text_bytes: int, preset_name: str, overhead_bytes: int = 8) -> float:
    """Estimated airtime of a Meshtastic text message on a preset.

    overhead_bytes is an allowance for the protobuf wrapper around the text.
    """
    sf, bw, cr, _ = preset(preset_name)
    return airtime_s(MESHTASTIC_HEADER_BYTES + overhead_bytes + text_bytes, sf, bw, cr)


def sensitivity_dbm(preset_name: str) -> float:
    """Weakest signal the table says a preset can decode: 22 dBm minus the link budget."""
    return TABLE_TX_DBM - preset(preset_name)[3]


def duty_percent(airtime: float, interval_s: float) -> float:
    """Share of the time one sender keeps the channel busy."""
    if interval_s <= 0:
        raise ValueError("interval must be above zero")
    return 100.0 * airtime / interval_s


def min_interval_s(airtime: float, max_percent: float, transmissions: int = 1) -> float:
    """Shortest send interval that keeps the channel under max_percent.

    transmissions counts every time the packet goes on air: 1 for the
    sender alone, 2 when one relay repeats it, and so on.
    """
    if max_percent <= 0:
        raise ValueError("max_percent must be above zero")
    return 100.0 * airtime * transmissions / max_percent
