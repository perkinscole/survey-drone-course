"""Lesson 2: energy, work, power, momentum and impulse."""
import math


def kinetic_energy(mass, speed):
    """Energy of motion in joules: KE = (1/2) m v^2."""
    return 0.5 * mass * speed * speed


def potential_energy(mass, g, height):
    """Energy of height near the ground in joules: PE = m g h."""
    return mass * g * height


def work(force, distance):
    """Work in joules: force times the distance moved along the force."""
    return force * distance


def power(energy, time):
    """Power in watts: energy per second."""
    return energy / time


def speed_from_drop(height, g):
    """Speed after falling a height from rest with no air: v = sqrt(2 g h).

    This comes from energy alone: m g h = (1/2) m v^2. The mass cancels.
    """
    return math.sqrt(2.0 * g * height)


def height_from_speed(speed, g):
    """How high something rises if thrown straight up at a speed: h = v^2 / (2 g)."""
    return speed * speed / (2.0 * g)


def momentum(mass, velocity):
    """Momentum in kg m/s: p = m v. It has a direction, so the sign matters."""
    return mass * velocity


def impulse(force, time):
    """Impulse in newton seconds: J = F t. It equals the change in momentum."""
    return force * time


def bounce(drop_height, bounce_height, mass=None, g=9.81):
    """What a bounce tells you. Heights in meters, from the floor to the bottom of the ball.

    Returns a dict:
      energy_kept     fraction of the energy that survived the bounce (h1 / h0)
      energy_lost     1 minus that
      speed_in        speed just before the floor, m/s
      speed_out       speed just after, m/s
      restitution     speed_out / speed_in
    and, if a mass is given:
      impulse         what the floor gave the ball, N s (it reversed the ball, so the two speeds add)
      energy_lost_j   joules that became heat and sound
    """
    v_in = speed_from_drop(drop_height, g)
    v_out = speed_from_drop(bounce_height, g)
    out = {
        "energy_kept": bounce_height / drop_height,
        "energy_lost": 1.0 - bounce_height / drop_height,
        "speed_in": v_in,
        "speed_out": v_out,
        "restitution": v_out / v_in,
    }
    if mass is not None:
        out["impulse"] = mass * (v_in + v_out)
        out["energy_lost_j"] = mass * g * (drop_height - bounce_height)
    return out
