"""Your work. Each session has you fill in part of this file.

Run the checks with:   LEARNER=1 python3 -m pytest tests/test_learner_exercises.py

Rule for this file: write the equations yourself. Import math, and the
numbers in orbitlab.constants if you want them, but do not call the other
orbitlab modules. The tests compare your functions with the library.
"""
import math  # noqa: F401

# --- Lesson 1: your pendulum -----------------------------------------------
# TODO(learner): replace each None with your own measurement.
PENDULUM_LENGTH_M = None         # pivot to the middle of the bob
PENDULUM_LENGTH_ERROR_M = None   # how wrong that length could be, for example 0.005
PENDULUM_SWINGS = None           # full swings timed, for example 20
PENDULUM_TIME_S = None           # stopwatch time for all of them
PENDULUM_TIME_ERROR_S = None     # how wrong that time could be, for example 0.2


def my_g_from_pendulum(length_m, swings, total_time_s):
    """TODO(learner): return g in m/s^2.

    Done looks like: the Lesson 1 learner tests pass, and the value this
    returns for your own numbers is the one in your build record.
    """
    raise NotImplementedError


# --- Lesson 2: one step of a fall with drag --------------------------------
def my_fall_step(v, y, dt, g, k):
    """TODO(learner): advance a falling object by one time step dt.

    v is its downward speed (m/s), y the distance fallen so far (m).
    The drag deceleration is k * v * v, where k = rho * Cd * A / (2 * m), in 1/m.
    Return the new (v, y).

    Done looks like: started from rest and stepped for long enough, v settles
    at sqrt(g / k), and the Lesson 2 learner tests pass.
    """
    raise NotImplementedError


# --- Build Session A: your simulator ---------------------------------------
# A state is a tuple (x, y, vx, vy). accel(state) returns (ax, ay).

def my_euler_step(state, accel, dt):
    """TODO(learner): plain Euler. Move with the old velocity, change velocity with the old acceleration."""
    raise NotImplementedError


def my_better_step(state, accel, dt):
    """TODO(learner): a step that keeps an orbit's energy from running away.

    Either semi-implicit Euler (update velocity first, then move with the new
    velocity) or leapfrog (half kick, move, half kick).

    Done looks like: 10 orbits at 400 km with dt = 10 s end with the energy
    within 0.01 percent of where it started, and the Build Session A learner
    tests pass.
    """
    raise NotImplementedError


# --- Lesson 3: periods from altitude, and a TLE's mean motion --------------
def my_period_minutes(altitude_km):
    """TODO(learner): period in minutes of a circular orbit at this altitude above the Earth.

    Done looks like: within 1 percent of the published periods of the Space
    Station, the GPS satellites and a geostationary satellite.
    """
    raise NotImplementedError


def my_altitude_from_mean_motion(rev_per_day):
    """TODO(learner): mean altitude in km of an orbit with this many revolutions per day."""
    raise NotImplementedError


# --- Lesson 4: transfers and the rocket equation ---------------------------
def my_hohmann(mu, r1, r2):
    """TODO(learner): return (dv1, dv2, transfer_time) in m/s, m/s and seconds.

    Circular orbit of radius r1 to circular orbit of radius r2, both in meters
    from the center, around a body with gravitational parameter mu.
    """
    raise NotImplementedError


def my_propellant_fraction(dv, ve):
    """TODO(learner): share of the starting mass that must be propellant, from 0 to 1."""
    raise NotImplementedError
