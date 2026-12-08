"""Link budget arithmetic for Lesson 1.

All powers are in dBm (decibels relative to one milliwatt), all gains and
losses in dB, distances and heights in meters, frequencies in megahertz.

Two path loss models are here:

free space   Nothing but distance between the antennas. Loss grows by
             6 dB for each doubling of distance.
flat ground  One direct ray and one ray reflected off flat ground. Far
             enough out, loss grows by 12 dB for each doubling of
             distance and falls by 6 dB each time one antenna height
             doubles. It is the textbook "two-ray" or "plane earth" model.

Neither model knows about trees, banks or buildings. They give the best
case. Your own range walk (Lesson 2) gives the real case.

The last part of the file is the receiver's side: the noise floor in a
bandwidth, and the signal to noise ratio. Lesson 3 uses it for the link
from a satellite.
"""

from __future__ import annotations

import math

SPEED_OF_LIGHT_M_S = 299_792_458.0


def wavelength_m(freq_mhz: float) -> float:
    """Wavelength in meters. About 300 / freq_mhz."""
    if freq_mhz <= 0:
        raise ValueError("frequency must be above zero")
    return SPEED_OF_LIGHT_M_S / (freq_mhz * 1e6)


def dbm_to_mw(dbm: float) -> float:
    return 10.0 ** (dbm / 10.0)


def mw_to_dbm(mw: float) -> float:
    if mw <= 0:
        raise ValueError("power must be above zero")
    return 10.0 * math.log10(mw)


def fspl_db(distance_m: float, freq_mhz: float) -> float:
    """Free space path loss between two antennas with 0 dBi gain."""
    if distance_m <= 0:
        raise ValueError("distance must be above zero")
    return 20.0 * math.log10(4.0 * math.pi * distance_m / wavelength_m(freq_mhz))


def flat_ground_loss_db(distance_m: float, h_tx_m: float, h_rx_m: float) -> float:
    """Two-ray loss over flat ground, valid beyond break_distance_m()."""
    if min(distance_m, h_tx_m, h_rx_m) <= 0:
        raise ValueError("distance and heights must be above zero")
    return 40.0 * math.log10(distance_m) - 20.0 * math.log10(h_tx_m * h_rx_m)


def break_distance_m(h_tx_m: float, h_rx_m: float, freq_mhz: float) -> float:
    """Distance where the free space line and the flat ground line cross.

    Closer than this, use free space. Further, use flat ground.
    """
    return 4.0 * math.pi * h_tx_m * h_rx_m / wavelength_m(freq_mhz)


def path_loss_db(distance_m: float, freq_mhz: float,
                 h_tx_m: float | None = None, h_rx_m: float | None = None) -> float:
    """Best-case path loss. Free space if no heights are given.

    With heights, the larger of free space and flat ground, which is free
    space inside the break distance and flat ground beyond it.
    """
    free = fspl_db(distance_m, freq_mhz)
    if h_tx_m is None or h_rx_m is None:
        return free
    return max(free, flat_ground_loss_db(distance_m, h_tx_m, h_rx_m))


def received_dbm(tx_dbm: float, tx_gain_dbi: float, rx_gain_dbi: float,
                 loss_db: float, other_losses_db: float = 0.0) -> float:
    """The link budget in one line: start with power, add gains, take away losses."""
    return tx_dbm + tx_gain_dbi + rx_gain_dbi - loss_db - other_losses_db


def margin_db(rx_dbm: float, sensitivity_dbm: float) -> float:
    """How far the received signal stands above the weakest the receiver can decode."""
    return rx_dbm - sensitivity_dbm


def max_range_m(allowed_loss_db: float, freq_mhz: float,
                h_tx_m: float | None = None, h_rx_m: float | None = None) -> float:
    """Largest distance whose best-case path loss is still within allowed_loss_db."""
    lo, hi = 0.01, 1.0e8
    if path_loss_db(lo, freq_mhz, h_tx_m, h_rx_m) > allowed_loss_db:
        return 0.0
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if path_loss_db(mid, freq_mhz, h_tx_m, h_rx_m) <= allowed_loss_db:
            lo = mid
        else:
            hi = mid
    return lo


def fresnel_radius_m(d1_m: float, d2_m: float, freq_mhz: float) -> float:
    """Radius of the first Fresnel zone at a point d1 from one end and d2 from the other."""
    if d1_m <= 0 or d2_m <= 0:
        raise ValueError("both distances must be above zero")
    return math.sqrt(wavelength_m(freq_mhz) * d1_m * d2_m / (d1_m + d2_m))


def fresnel_clearance_m(distance_m: float, freq_mhz: float, fraction: float = 0.6) -> float:
    """Clear height wanted at the midpoint. The usual planning rule is 60 percent of the radius."""
    half = distance_m / 2.0
    return fraction * fresnel_radius_m(half, half, freq_mhz)


def noise_floor_dbm(bandwidth_hz: float, noise_figure_db: float = 0.0) -> float:
    """Thermal noise power in a bandwidth, plus what the receiver adds.

    -174 dBm is the noise in 1 Hz at room temperature (290 K). Ten times the
    bandwidth is ten times the noise, so add 10 * log10(bandwidth).
    """
    if bandwidth_hz <= 0:
        raise ValueError("bandwidth must be above zero")
    return -174.0 + 10.0 * math.log10(bandwidth_hz) + noise_figure_db


def snr_db(rx_dbm: float, bandwidth_hz: float, noise_figure_db: float = 0.0) -> float:
    """Signal to noise ratio: received level minus the noise floor."""
    return rx_dbm - noise_floor_dbm(bandwidth_hz, noise_figure_db)


def fit_exponent(distances_m: list[float], levels_dbm: list[float]) -> tuple[float, float]:
    """Fit level = level_at_1m - 10 * n * log10(distance).

    Returns (n, level_at_1m_dbm). n is 2 in free space and about 4 over flat
    ground beyond the break distance. Needs at least two different distances.
    """
    if len(distances_m) != len(levels_dbm) or len(distances_m) < 2:
        raise ValueError("need two or more matching points")
    xs = [math.log10(d) for d in distances_m]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(levels_dbm) / len(levels_dbm)
    sxx = sum((x - mean_x) ** 2 for x in xs)
    if sxx == 0:
        raise ValueError("all distances are the same")
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, levels_dbm)) / sxx
    return -slope / 10.0, mean_y - slope * mean_x


def predict_dbm(distance_m: float, level_at_1m_dbm: float, exponent: float) -> float:
    """Level at a distance from a fitted exponent."""
    return level_at_1m_dbm - 10.0 * exponent * math.log10(distance_m)
