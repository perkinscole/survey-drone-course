"""Lesson 1: motion with constant acceleration, the drop test and the pendulum."""
import math

from .constants import TWO_PI


def velocity(v0, a, t):
    """Speed after time t: v = v0 + a t."""
    return v0 + a * t


def position(x0, v0, a, t):
    """Position after time t: x = x0 + v0 t + (1/2) a t^2."""
    return x0 + v0 * t + 0.5 * a * t * t


def fall_time(height, g):
    """Time to fall from rest through a height, with no air: t = sqrt(2 h / g)."""
    return math.sqrt(2.0 * height / g)


def g_from_drop(height, t):
    """g from a timed drop from rest: g = 2 h / t^2."""
    return 2.0 * height / (t * t)


def pendulum_period(length, g):
    """Time for one full swing, there and back, for small swings: T = 2 pi sqrt(L / g)."""
    return TWO_PI * math.sqrt(length / g)


def g_from_pendulum(length, period):
    """g from a pendulum: g = 4 pi^2 L / T^2."""
    return TWO_PI ** 2 * length / (period * period)


def weight(mass, g):
    """Weight is a force in newtons: W = m g."""
    return mass * g


def local_gravity(latitude_deg):
    """Sea level gravity at a latitude, from the 1980 international gravity formula.

    9.780 m/s^2 at the equator, 9.832 at the poles. It leaves out your height
    above sea level and the rock under you, which change the fourth digit.
    """
    s = math.sin(math.radians(latitude_deg))
    s2 = math.sin(math.radians(2.0 * latitude_deg))
    return 9.780327 * (1.0 + 0.0053024 * s * s - 0.0000058 * s2 * s2)


def pendulum_error_budget(length, d_length, total_time, d_time, swings):
    """Error budget for g measured with a pendulum.

    length, d_length: string length to the middle of the bob, and how wrong it could be (m)
    total_time, d_time: stopwatch time for all the swings, and how wrong it could be (s)
    swings: number of full swings timed

    g depends on L once and on T twice (T is squared), so a 1 percent error
    in time is a 2 percent error in g. Returns a dict of fractions (0.01 is 1 percent).
    The total adds the two in the worst case. A shop would often combine them
    as the root of the sum of squares, which is the 'rss' entry.
    """
    period = total_time / swings
    g = g_from_pendulum(length, period)
    from_length = d_length / length
    from_time = 2.0 * d_time / total_time
    return {
        "period_s": period,
        "g": g,
        "from_length": from_length,
        "from_time": from_time,
        "worst_case": from_length + from_time,
        "rss": math.hypot(from_length, from_time),
        "g_low": g * (1.0 - from_length - from_time),
        "g_high": g * (1.0 + from_length + from_time),
    }


def drop_error_budget(height, d_height, frames, d_frames, fps):
    """Error budget for g from a dropped object timed by counting video frames."""
    t = frames / fps
    g = g_from_drop(height, t)
    from_height = d_height / height
    from_time = 2.0 * d_frames / frames
    return {
        "time_s": t,
        "g": g,
        "from_height": from_height,
        "from_time": from_time,
        "worst_case": from_height + from_time,
        "rss": math.hypot(from_height, from_time),
        "g_low": g * (1.0 - from_height - from_time),
        "g_high": g * (1.0 + from_height + from_time),
    }
