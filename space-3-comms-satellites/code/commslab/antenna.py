"""Antenna dimensions from the wavelength (Lesson 4)."""

from __future__ import annotations

from .linkbudget import wavelength_m


def dipole_leg_cm(freq_mhz: float, shortening: float = 0.98) -> float:
    """Length of each of the two legs of a half wave dipole, in centimeters.

    Each leg is a quarter of a wavelength, times a shortening factor a little
    under 1, because a wave travels slightly slower along a rod than in open
    air. With 0.98 this gives 53.3 cm at 137.9 MHz. The published V-dipole
    design for 137 MHz uses 53.4 cm.
    """
    if not 0.8 <= shortening <= 1.0:
        raise ValueError("the shortening factor is between 0.8 and 1.0")
    return 100.0 * wavelength_m(freq_mhz) / 4.0 * shortening
