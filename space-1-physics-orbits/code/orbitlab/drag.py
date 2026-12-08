"""Lesson 2: air drag, terminal speed, and a fall stepped through time."""
import math

from .constants import AIR_DENSITY


def drag_force(speed, cd_area, rho=AIR_DENSITY):
    """Air drag in newtons: F = (1/2) rho v^2 Cd A.

    cd_area is Cd times A in m^2: the drag coefficient (a number for the shape)
    times the frontal area. They always appear together, so they are one input.
    """
    return 0.5 * rho * speed * speed * cd_area


def terminal_speed(mass, cd_area, g=9.81, rho=AIR_DENSITY):
    """The speed at which drag equals weight: v = sqrt(2 m g / (rho Cd A))."""
    return math.sqrt(2.0 * mass * g / (rho * cd_area))


def cd_area_from_terminal_speed(mass, speed, g=9.81, rho=AIR_DENSITY):
    """Turn a measured terminal speed into Cd times A."""
    return 2.0 * mass * g / (rho * speed * speed)


def fall_with_drag(mass, cd_area, height, dt=0.001, g=9.81, rho=AIR_DENSITY):
    """Step a fall from rest through small time steps. Returns (time, speed at the floor).

    Each step: work out the force now, turn it into an acceleration, move the
    speed on by a * dt, move the position on by v * dt. That is all calculus
    does here, with dt shrunk toward nothing.
    """
    t = 0.0
    v = 0.0     # downward speed
    y = 0.0     # distance fallen
    while y < height:
        a = g - drag_force(v, cd_area, rho) / mass
        v_new = v + a * dt
        y_new = y + v_new * dt
        if y_new >= height:
            # the floor is inside this step: take the part of the step that reaches it
            frac = (height - y) / (y_new - y)
            return t + frac * dt, v + (v_new - v) * frac
        v, y, t = v_new, y_new, t + dt
    return t, v


def fit_cd_area(mass, height, measured_time, g=9.81, rho=AIR_DENSITY):
    """Find the Cd times A that makes the stepped fall take the measured time.

    Halves the search range 60 times. More drag means a longer fall, so the
    answer is bracketed between almost no drag and a very large drag.
    """
    no_air = math.sqrt(2.0 * height / g)
    if measured_time <= no_air:
        raise ValueError("measured time %.3f s is not longer than the no-air time %.3f s" % (measured_time, no_air))
    low, high = 1e-9, 100.0
    for _ in range(60):
        mid = math.sqrt(low * high)
        t, _v = fall_with_drag(mass, mid, height, dt=0.001, g=g, rho=rho)
        if t < measured_time:
            low = mid
        else:
            high = mid
    return math.sqrt(low * high)
