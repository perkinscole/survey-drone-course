"""Lesson 1 arithmetic: how fast a wheel moves the rover and what slope the
motors can hold. No calculus: every function is one line of multiplying."""

import math

G = 9.81  # m/s/s, gravity at the Earth's surface
KGCM_TO_NM = G / 100.0  # 1 kg.cm of torque is 0.0981 N.m


def wheel_speed_m_s(rpm, wheel_diameter_m):
    """Ground speed of a wheel that does not slip.
    One turn moves the rover one circumference (pi x diameter)."""
    return rpm / 60.0 * math.pi * wheel_diameter_m


def slope_force_n(mass_kg, slope_deg):
    """The part of the rover's weight that pulls it back down the slope."""
    return mass_kg * G * math.sin(math.radians(slope_deg))


def torque_per_wheel_nm(mass_kg, slope_deg, wheel_diameter_m, driven_wheels):
    """Torque each driven wheel must supply to hold the rover on the slope,
    if all wheels share the load equally."""
    return slope_force_n(mass_kg, slope_deg) * (wheel_diameter_m / 2.0) / driven_wheels


def torque_limited_slope_deg(mass_kg, wheel_diameter_m, driven_wheels, stall_torque_nm, usable_fraction=0.5):
    """Steepest slope the motors can climb. A motor at stall is not moving,
    so only a fraction of stall torque is usable for steady climbing."""
    force = driven_wheels * stall_torque_nm * usable_fraction / (wheel_diameter_m / 2.0)
    ratio = force / (mass_kg * G)
    return 90.0 if ratio >= 1.0 else math.degrees(math.asin(ratio))


def grip_limited_slope_deg(friction_coefficient):
    """Steepest slope before the wheels slide, whatever the motors can do.
    tan(slope) = friction coefficient. Mass cancels out."""
    return math.degrees(math.atan(friction_coefficient))


def tip_over_slope_deg(half_track_m, cg_height_m):
    """Slope (across the rover) at which the center of gravity passes over
    the downhill wheels."""
    return math.degrees(math.atan(half_track_m / cg_height_m))
