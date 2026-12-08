"""The link budget from a satellite to your antenna (Lesson 3).

The same line as Lesson 1, with two more losses and the noise floor:

  received = EIRP - free space loss - polarization loss - other losses + your antenna gain
  SNR      = received - noise floor in the signal's bandwidth
"""

from __future__ import annotations

from dataclasses import dataclass

from . import linkbudget as lb
from . import orbit


@dataclass(frozen=True)
class SatLink:
    elevation_deg: float
    range_km: float
    fspl_db: float
    rx_dbm: float
    noise_dbm: float
    snr_db: float


def downlink(eirp_dbm: float, freq_mhz: float, altitude_km: float, elevation_deg: float,
             rx_gain_dbi: float, bandwidth_hz: float, noise_figure_db: float,
             polarization_loss_db: float = 3.0, other_losses_db: float = 0.0) -> SatLink:
    """EIRP is the satellite's transmit power plus its antenna gain, in dBm.

    polarization_loss_db is 3 for a straight (linear) antenna receiving a
    circularly polarized signal: it catches half the power.
    """
    rng = orbit.slant_range_km(altitude_km, elevation_deg)
    loss = lb.fspl_db(rng * 1000.0, freq_mhz)
    rx = lb.received_dbm(eirp_dbm, 0.0, rx_gain_dbi, loss, polarization_loss_db + other_losses_db)
    noise = lb.noise_floor_dbm(bandwidth_hz, noise_figure_db)
    return SatLink(elevation_deg, rng, loss, rx, noise, rx - noise)
