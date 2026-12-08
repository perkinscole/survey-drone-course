"""Lesson 3 arithmetic: light time, time on a slow link, energy per sol."""

C_KM_S = 299_792.458           # speed of light
KM_PER_MILE = 1.609344


def light_time_s(distance_km):
    """One-way signal time. time = distance / speed."""
    return distance_km / C_KM_S


def link_seconds(n_bytes, bits_per_second):
    """Time to push n_bytes through a link. 8 bits to the byte."""
    return n_bytes * 8.0 / bits_per_second


def cycle_seconds(uplink_bytes, downlink_bytes, bits_per_second, one_way_delay_s, execute_s):
    """Send a plan, wait for it to arrive, let the rover run it, wait for
    the report to come back. The delay is paid twice."""
    return (link_seconds(uplink_bytes, bits_per_second) + one_way_delay_s + execute_s
            + link_seconds(downlink_bytes, bits_per_second) + one_way_delay_s)


def energy_wh(power_w, seconds):
    """energy = power x time. Watts times hours gives watt-hours."""
    return power_w * seconds / 3600.0


def sol_energy_wh(cfg, drive_s, awake_s):
    """Energy for one sol: driving for drive_s, awake but still for the rest
    of awake_s."""
    return energy_wh(cfg.drive_power_w, drive_s) + energy_wh(cfg.idle_power_w, max(0.0, awake_s - drive_s))


def sols_per_charge(cfg, drive_s, awake_s, usable_fraction=0.7):
    """How many sols one charge lasts. usable_fraction covers the losses in
    the power bank's converter and the charge you never take out."""
    return cfg.battery_wh * usable_fraction / sol_energy_wh(cfg, drive_s, awake_s)
