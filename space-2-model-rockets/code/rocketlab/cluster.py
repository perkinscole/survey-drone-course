"""Clusters: several motors lit at the same instant, side by side.

Three things live here:

1. Cluster: a group of motors that looks like one motor to the simulator.
   Thrusts add. Impulses add. Propellant masses add.
2. Layouts: where each motor sits in the mount, so the moment from a motor
   that fails to light can be worked out.
3. Ignition odds: the probability that all N motors light, and what a short
   record of flights can and cannot tell you about it.

Only commercial certified motors and starters, used to the maker's
instructions. Nothing here says how to wire or build ignition equipment:
that is the club's range equipment and the range safety officer's decision.
"""
import math

from . import G0

SQRT3 = math.sqrt(3.0)

# Motor positions in units of the pitch, the centre to centre distance between
# neighbouring motors. (x, y) looking at the rocket from behind.
_RING = lambda n, r, start=0.0: [(r * math.cos(start + 2 * math.pi * k / n),
                                  r * math.sin(start + 2 * math.pi * k / n)) for k in range(n)]
LAYOUTS = {
    "single": [(0.0, 0.0)],
    "pair": [(-0.5, 0.0), (0.5, 0.0)],
    "inline3": [(0.0, 0.0), (-1.0, 0.0), (1.0, 0.0)],
    "triangle": _RING(3, 1.0 / SQRT3),
    "square": _RING(4, 1.0 / math.sqrt(2.0)),
    "ring6": _RING(6, 1.0),
    "center+3": [(0.0, 0.0)] + _RING(3, 1.0),
    "center+4": [(0.0, 0.0)] + _RING(4, 1.0),
    "center+6": [(0.0, 0.0)] + _RING(6, 1.0),
    "center+7": [(0.0, 0.0)] + _RING(7, 1.0 / (2.0 * math.sin(math.pi / 7.0))),
}


def positions_mm(layout, pitch_mm):
    """(x, y) of every motor in millimetres from the rocket's centreline."""
    if layout not in LAYOUTS:
        raise ValueError("layout must be one of %s" % sorted(LAYOUTS))
    if pitch_mm <= 0 and len(LAYOUTS[layout]) > 1:
        raise ValueError("pitch must be positive")
    return [(x * pitch_mm, y * pitch_mm) for x, y in LAYOUTS[layout]]


def mount_circle_mm(layout, pitch_mm, motor_diameter_mm):
    """Diameter of the smallest circle that holds every motor: the least inside diameter of the tube."""
    pts = positions_mm(layout, pitch_mm)
    return 2.0 * max(math.hypot(x, y) for x, y in pts) + motor_diameter_mm


def not_lit_from_below(lower, lower_pitch_mm, upper, upper_pitch_mm, tol_mm=1.0):
    """Indexes of the upper stage's motors that have no lower stage motor directly beneath them.

    Direct staging lights an upper motor from the booster motor directly
    below it. An upper motor with nothing below it cannot be lit that way.
    """
    low = positions_mm(lower, lower_pitch_mm)
    missing = []
    for i, (x, y) in enumerate(positions_mm(upper, upper_pitch_mm)):
        if not any(math.hypot(x - a, y - b) <= tol_mm for a, b in low):
            missing.append(i)
    return missing


class Cluster:
    """Several motors lit together. Has the same methods as motors.Motor.

    motor_list   one Motor per position, in layout order
    lit          one True or False per motor. False means it never lights:
                 it gives no thrust and keeps its full mass
    weighed_kg   optional list of your own weighed masses, one per motor
    """

    def __init__(self, motor_list, lit=None, weighed_kg=None):
        if not motor_list:
            raise ValueError("a cluster needs at least one motor")
        self.motors = list(motor_list)
        self.lit = [True] * len(self.motors) if lit is None else [bool(x) for x in lit]
        if len(self.lit) != len(self.motors):
            raise ValueError("lit needs one entry per motor")
        self.weighed_kg = weighed_kg
        if weighed_kg is not None and len(weighed_kg) != len(self.motors):
            raise ValueError("weighed_kg needs one entry per motor")

    @property
    def count(self):
        return len(self.motors)

    @property
    def lit_count(self):
        return sum(self.lit)

    def with_out(self, *indexes):
        """The same cluster with the motors at these positions failing to light."""
        lit = list(self.lit)
        for i in indexes:
            lit[i] = False
        return Cluster(self.motors, lit, self.weighed_kg)

    def thrust_n(self, t):
        """Thrusts add: the cluster's thrust is the sum over the motors that lit."""
        return sum(m.thrust_n(t) for m, on in zip(self.motors, self.lit) if on)

    def _start_kg(self, i):
        return self.motors[i].total_kg if self.weighed_kg is None else self.weighed_kg[i]

    def mass_kg(self, t, total_kg=None):
        """Mass of all the motors at time t. A motor that did not light stays full.

        total_kg, if given, replaces the summed starting mass (your own
        weighing of all the motors together).
        """
        start = sum(self._start_kg(i) for i in range(self.count))
        now = sum((m.mass_kg(t, self._start_kg(i)) if on else self._start_kg(i))
                  for i, (m, on) in enumerate(zip(self.motors, self.lit)))
        if total_kg is not None:
            return total_kg - (start - now)
        return now

    @property
    def total_kg(self):
        return self.mass_kg(0.0)

    @property
    def burn_time_s(self):
        on = [m.burn_time_s for m, lit in zip(self.motors, self.lit) if lit]
        return max(on) if on else 0.0

    @property
    def propellant_kg(self):
        """Propellant installed, lit or not. This is the number the law counts."""
        return sum(m.propellant_kg for m in self.motors)

    @property
    def burned_propellant_kg(self):
        return sum(m.propellant_kg for m, on in zip(self.motors, self.lit) if on)

    @property
    def installed_impulse_ns(self):
        """Total impulse installed, lit or not. This is the number the safety code counts."""
        return sum(m.total_impulse_ns for m in self.motors)

    @property
    def total_impulse_ns(self):
        """Impulses add: the sum over the motors that lit."""
        return sum(m.total_impulse_ns for m, on in zip(self.motors, self.lit) if on)

    @property
    def average_thrust_n(self):
        return self.total_impulse_ns / self.burn_time_s if self.burn_time_s else 0.0

    @property
    def peak_thrust_n(self):
        times = sorted({t for m in self.motors for t, _ in m.points})
        return max(self.thrust_n(t) for t in times)

    @property
    def specific_impulse_s(self):
        burned = self.burned_propellant_kg
        return self.total_impulse_ns / (burned * G0) if burned else 0.0


def thrust_line_offset_mm(points_mm, lit):
    """How far the line of the summed thrust sits from the centreline, for equal motors.

    The summed thrust acts at the average position of the motors that lit.
    Returns (x, y, distance). All lit and symmetric gives (0, 0, 0).
    """
    on = [p for p, ok in zip(points_mm, lit) if ok]
    if not on:
        return 0.0, 0.0, 0.0
    x = sum(p[0] for p in on) / len(on)
    y = sum(p[1] for p in on) / len(on)
    return x, y, math.hypot(x, y)


def offset_moment_nm(thrust_n, offset_mm):
    """Turning moment about the centreline: force times arm. Newtons times metres."""
    return thrust_n * offset_mm / 1000.0


def worst_single_out(points_mm):
    """Index of the one motor whose failure moves the thrust line furthest: the one furthest out."""
    return max(range(len(points_mm)), key=lambda i: (math.hypot(*points_mm[i]), -i))


# ---------------------------------------------------------------- ignition odds

def p_all_light(p_one, n):
    """Probability that all n motors light, if each lights with probability p_one on its own.

    P = p_one ** n. Assumes the motors fail independently. A weak launch
    battery breaks that assumption: it makes them fail together.
    """
    _check_p(p_one)
    if n < 1:
        raise ValueError("n must be 1 or more")
    return p_one ** n


def p_exactly_k_fail(p_one, n, k):
    """Probability that exactly k of n motors fail to light (binomial)."""
    _check_p(p_one)
    if not 0 <= k <= n:
        raise ValueError("k must be between 0 and n")
    return math.comb(n, k) * (1.0 - p_one) ** k * p_one ** (n - k)


def p_at_least_one_fails(p_one, n):
    return 1.0 - p_all_light(p_one, n)


def p_needed_per_motor(target_all, n):
    """The per motor reliability needed for all n to light with probability target_all."""
    _check_p(target_all)
    if n < 1:
        raise ValueError("n must be 1 or more")
    return target_all ** (1.0 / n)


def failure_rate_upper_bound(trials, failures=0, confidence=0.95):
    """The highest per motor failure rate still consistent with your record.

    You lit `trials` motors and `failures` of them did not light. The true
    failure rate could be this high and you would still have seen a record
    this good at least (1 - confidence) of the time. With zero failures the
    answer is close to 3 / trials: the "rule of three".
    """
    if trials < 1 or not 0 <= failures <= trials:
        raise ValueError("need trials of 1 or more and failures between 0 and trials")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1")
    if failures == trials:
        return 1.0

    def p_this_good(q):  # chance of seeing `failures` or fewer when the true failure rate is q
        return sum(math.comb(trials, k) * q ** k * (1.0 - q) ** (trials - k) for k in range(failures + 1))

    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if p_this_good(mid) > 1.0 - confidence:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def p_flight_as_planned(stage_counts, p_pad, p_staging):
    """Probability that every motor in a staged rocket lights.

    stage_counts  motors per stage, booster first, for example [7, 3]
    p_pad         per motor reliability of the electrical starters on the pad
    p_staging     per motor reliability of each in-flight staging ignition
    """
    _check_p(p_pad)
    _check_p(p_staging)
    if not stage_counts:
        raise ValueError("at least one stage")
    return p_pad ** stage_counts[0] * p_staging ** sum(stage_counts[1:])


def _check_p(p):
    if not 0.0 <= p <= 1.0:
        raise ValueError("a probability is between 0 and 1")
