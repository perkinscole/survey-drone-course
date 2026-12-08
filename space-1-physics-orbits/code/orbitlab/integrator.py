"""Build Session A: the reference time-step simulator.

Do not read this file until your own steps in my_work.py pass their tests.

A state is a tuple (x, y, vx, vy) in meters and meters per second.
An acceleration function takes a state and returns (ax, ay) in m/s^2.
A step function takes (state, accel, dt) and returns the next state.
"""
import math


def euler_step(state, accel, dt):
    """Plain Euler: move with the old velocity, then change the velocity with the old acceleration."""
    x, y, vx, vy = state
    ax, ay = accel(state)
    return (x + vx * dt, y + vy * dt, vx + ax * dt, vy + ay * dt)


def symplectic_euler_step(state, accel, dt):
    """Semi-implicit Euler: change the velocity first, then move with the NEW velocity.

    One line swapped against plain Euler. For an orbit it stops the energy from running away.
    """
    x, y, vx, vy = state
    ax, ay = accel(state)
    vx, vy = vx + ax * dt, vy + ay * dt
    return (x + vx * dt, y + vy * dt, vx, vy)


def leapfrog_step(state, accel, dt):
    """Leapfrog, also called velocity Verlet: half a kick, a full move, half a kick."""
    x, y, vx, vy = state
    ax, ay = accel(state)
    vx, vy = vx + ax * dt / 2.0, vy + ay * dt / 2.0
    x, y = x + vx * dt, y + vy * dt
    ax, ay = accel((x, y, vx, vy))
    return (x, y, vx + ax * dt / 2.0, vy + ay * dt / 2.0)


STEPS = {"euler": euler_step, "symplectic": symplectic_euler_step, "leapfrog": leapfrog_step}


def gravity_accel(mu):
    """Acceleration toward a mass at the origin: size mu / r^2, pointing inward."""
    def accel(state):
        x, y = state[0], state[1]
        r = math.hypot(x, y)
        k = -mu / (r * r * r)
        return (k * x, k * y)
    return accel


def projectile_accel(g=9.81, k=0.0):
    """Flat ground gravity plus air drag. k = rho Cd A / (2 m), in 1/m. k = 0 is no air."""
    def accel(state):
        vx, vy = state[2], state[3]
        speed = math.hypot(vx, vy)
        return (-k * speed * vx, -g - k * speed * vy)
    return accel


def simulate(state, accel, dt, steps, step=leapfrog_step, every=1):
    """Run a number of steps. Returns a list of (time, state), keeping one in each 'every'."""
    out = [(0.0, state)]
    for i in range(1, steps + 1):
        state = step(state, accel, dt)
        if i % every == 0:
            out.append((i * dt, state))
    return out


def orbit_energy(state, mu):
    """Energy per kilogram of an orbiting body: v^2 / 2 - mu / r, in J/kg. Negative for a bound orbit."""
    x, y, vx, vy = state
    return 0.5 * (vx * vx + vy * vy) - mu / math.hypot(x, y)


def radius(state):
    return math.hypot(state[0], state[1])


def speed(state):
    return math.hypot(state[2], state[3])


def circular_start(mu, r, speed_factor=1.0):
    """A body at (r, 0) moving in +y at the circular speed times speed_factor."""
    return (r, 0.0, 0.0, speed_factor * math.sqrt(mu / r))


def orbit_report(mu, r0, dt, orbits, step=leapfrog_step, speed_factor=1.0):
    """Run an orbit and report what happened to its energy and its radius.

    Returns a dict: steps, energy_drift (fraction of the starting energy, signed),
    r_min, r_max, and period_s (time of the first return through the starting
    direction, found between two steps).
    """
    accel = gravity_accel(mu)
    state = circular_start(mu, r0, speed_factor)
    v0 = speed(state)
    a = 1.0 / (2.0 / r0 - v0 * v0 / mu)
    period_formula = 2.0 * math.pi * math.sqrt(a ** 3 / mu)
    steps = int(round(orbits * period_formula / dt))
    e0 = orbit_energy(state, mu)
    r_min = r_max = r0
    worst = 0.0
    period = None
    t = 0.0
    for _ in range(steps):
        new = step(state, accel, dt)
        if period is None and state[1] < 0.0 <= new[1] and new[0] > 0.0:
            period = t + dt * (-state[1]) / (new[1] - state[1])
        state = new
        t += dt
        r = radius(state)
        r_min, r_max = min(r_min, r), max(r_max, r)
        drift = (orbit_energy(state, mu) - e0) / abs(e0)
        if abs(drift) > abs(worst):
            worst = drift
    return {
        "steps": steps,
        "energy_drift": (orbit_energy(state, mu) - e0) / abs(e0),
        "worst_energy_error": worst,
        "r_min": r_min,
        "r_max": r_max,
        "period_s": period,
        "period_formula_s": period_formula,
        "final_state": state,
    }


def projectile_range(v0, angle_deg, k=0.0, dt=0.001, g=9.81, step=leapfrog_step):
    """Throw from ground level. Returns (range in m, flight time in s, highest point in m)."""
    a = math.radians(angle_deg)
    state = (0.0, 0.0, v0 * math.cos(a), v0 * math.sin(a))
    accel = projectile_accel(g, k)
    t = 0.0
    top = 0.0
    while True:
        new = step(state, accel, dt)
        top = max(top, new[1])
        if new[1] < 0.0:
            frac = state[1] / (state[1] - new[1])
            return state[0] + (new[0] - state[0]) * frac, t + dt * frac, top
        state = new
        t += dt
