"""Battery energy, endurance and range for electric aircraft."""

from .air import G


def battery_wh(volts, amp_hours):
    return volts * amp_hours


def usable_wh(total_wh, reserve_fraction=0.30):
    """Energy you may plan to use. MR-7 keeps 30% in the pack at landing."""
    if not 0 <= reserve_fraction < 1:
        raise ValueError("reserve_fraction must be from 0 up to, not including, 1")
    return total_wh * (1.0 - reserve_fraction)


def endurance_min(usable, power_w):
    """Minutes of flight to the reserve at a steady power."""
    if power_w <= 0:
        raise ValueError("power must be positive")
    return 60.0 * usable / power_w


def hover_power_from_g_per_w(mass_g, g_per_w, other_w=0.0):
    """Module 3's hover power estimate: grams over grams per watt, plus the electronics."""
    if g_per_w <= 0:
        raise ValueError("g_per_w must be positive")
    return mass_g / g_per_w + other_w


def cruise_electrical_w(aero_power_w, propulsion_efficiency, other_w=0.0):
    """Battery power in cruise: power the air takes, divided by the efficiency of
    the chain from battery to air (speed controller x motor x propeller), plus electronics."""
    if not 0 < propulsion_efficiency <= 1:
        raise ValueError("propulsion_efficiency must be between 0 and 1")
    return aero_power_w / propulsion_efficiency + other_w


def range_km(usable, propulsion_efficiency, lift_to_drag, mass_kg):
    """The Breguet range idea for a battery aircraft, still air, electronics ignored.

        range = usable energy x propulsion efficiency x (L/D) / weight

    A battery aircraft weighs the same at landing as at takeoff, so there is
    no logarithm as there is in the fuel-burning form.
    """
    if mass_kg <= 0:
        raise ValueError("mass must be positive")
    joules = usable * 3600.0
    return joules * propulsion_efficiency * lift_to_drag / (mass_kg * G) / 1000.0


def equivalent_lift_to_drag(mass_kg, speed_ms, electrical_w):
    """Weight x speed / electrical power.

    For a wing this is propulsion efficiency x L/D. For a multirotor it is the
    number to put next to it: how many newtons it carries one meter per joule.
    """
    if electrical_w <= 0:
        raise ValueError("power must be positive")
    return mass_kg * G * speed_ms / electrical_w
