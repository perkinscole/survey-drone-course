"""Small aircraft sizing library for Module 8.

SI units everywhere: meters, kilograms, seconds, newtons, watts.
Battery energy is the one exception: watt-hours, because that is what
the rest of the course uses. Function names carry the unit where a
mix-up is likely (mass_kg, weight_n, area_m2).
"""

from . import air, wing, drag, rotor, energy, stability, survey, propulsion, sheet  # noqa: F401
