"""Constants used across Space 1. SI units.

These are standard published values. tests/test_constants.py checks that they
agree with each other (for example that Kepler's third law with MU_SUN and the
Earth's distance gives the length of the year).
"""
import math

G = 6.67430e-11              # gravitational constant, N m^2 / kg^2
G0 = 9.80665                 # standard gravity, m/s^2. A defined value, used for specific impulse
MU_EARTH = 3.986004418e14    # G times the Earth's mass, m^3/s^2
MU_SUN = 1.32712440018e20    # G times the Sun's mass, m^3/s^2
R_EARTH = 6378137.0          # Earth's equatorial radius, m
M_EARTH = MU_EARTH / G       # about 5.972e24 kg
MOON_MASS_RATIO = 0.0123000  # Moon's mass divided by the Earth's
MOON_DISTANCE = 384400e3     # mean Earth to Moon distance, center to center, m
AU = 1.495978707e11          # mean Earth to Sun distance, m
MARS_ORBIT_AU = 1.523679     # Mars's mean distance from the Sun, in AU

DAY = 86400.0                # one solar day, s
SIDEREAL_DAY = 86164.0905    # one turn of the Earth against the stars, s
SIDEREAL_MONTH_DAYS = 27.321661   # one orbit of the Moon against the stars, days
EARTH_YEAR_DAYS = 365.256363      # one orbit of the Earth against the stars, days
MARS_YEAR_DAYS = 686.980          # one orbit of Mars against the stars, days

AIR_DENSITY = 1.2            # air near sea level at room temperature, kg/m^3 (rounded)

TWO_PI = 2.0 * math.pi
