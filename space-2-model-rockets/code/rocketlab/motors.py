"""Model rocket motors: the code on the label and the published thrust curve.

The thrust curve files in data/motors are in the RASP ".eng" text format:
comment lines start with ";", then one header line

    name  diameter_mm  length_mm  delays  propellant_kg  total_kg  maker

then one "time_s thrust_N" pair per line, ending at zero thrust.
"""
import os
import re

from . import G0

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "motors")

# Total impulse classes in newton-seconds: (more than, up to and including).
# Each letter doubles the one before. Model rocket motors stop at G.
IMPULSE_CLASSES = {
    "1/4A": (0.0, 0.625),
    "1/2A": (0.625, 1.25),
    "A": (1.25, 2.5),
    "B": (2.5, 5.0),
    "C": (5.0, 10.0),
    "D": (10.0, 20.0),
    "E": (20.0, 40.0),
    "F": (40.0, 80.0),
    "G": (80.0, 160.0),
}

_CODE = re.compile(r"^\s*(1/4A|1/2A|[A-G])(\d+(?:\.\d+)?)[A-Z]?-(\d+|P)[A-Z]?\s*$")


def parse_code(code):
    """Read a motor code such as "C6-5" character by character.

    Returns a dict: letter, impulse_min_ns (exclusive), impulse_max_ns
    (inclusive), average_thrust_n, delay_s. A delay of "0" means a booster
    stage motor with no delay and no ejection charge. "P" means plugged.
    """
    m = _CODE.match(code.upper().replace(" ", ""))
    if not m:
        raise ValueError("not a model rocket motor code: %r" % (code,))
    letter, thrust, delay = m.group(1), float(m.group(2)), m.group(3)
    lo, hi = IMPULSE_CLASSES[letter]
    return {
        "letter": letter,
        "impulse_min_ns": lo,
        "impulse_max_ns": hi,
        "average_thrust_n": thrust,
        "delay_s": None if delay == "P" else float(delay),
    }


def impulse_class(total_impulse_ns):
    """The class letter for a total impulse in newton-seconds."""
    if total_impulse_ns <= 0:
        raise ValueError("total impulse must be positive")
    for letter, (lo, hi) in IMPULSE_CLASSES.items():
        if lo < total_impulse_ns <= hi:
            return letter
    raise ValueError("above G: not a model rocket motor")


class Motor:
    """A thrust curve and the masses from the file header."""

    def __init__(self, name, diameter_mm, length_mm, delays, propellant_kg, total_kg, maker, points):
        if not points or points[-1][1] != 0:
            raise ValueError("a thrust curve must end at zero thrust")
        times = [t for t, _ in points]
        if any(b <= a for a, b in zip(times, times[1:])) or times[0] <= 0:
            raise ValueError("times must be positive and increasing")
        self.name = name
        self.diameter_mm = diameter_mm
        self.length_mm = length_mm
        self.delays = delays
        self.propellant_kg = propellant_kg
        self.total_kg = total_kg
        self.maker = maker
        # The file leaves out the starting point. Thrust is zero at t = 0.
        self.points = [(0.0, 0.0)] + [(float(t), float(f)) for t, f in points]

    @property
    def burn_time_s(self):
        return self.points[-1][0]

    def thrust_n(self, t):
        """Thrust at time t, by straight lines between the published points."""
        pts = self.points
        if t <= 0 or t >= pts[-1][0]:
            return 0.0
        for (t0, f0), (t1, f1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                return f0 + (f1 - f0) * (t - t0) / (t1 - t0)
        return 0.0

    def impulse_to_ns(self, t):
        """Impulse delivered from ignition to time t: the area under the curve so far."""
        total = 0.0
        for (t0, f0), (t1, f1) in zip(self.points, self.points[1:]):
            if t <= t0:
                break
            if t >= t1:
                total += 0.5 * (f0 + f1) * (t1 - t0)
            else:
                ft = f0 + (f1 - f0) * (t - t0) / (t1 - t0)
                total += 0.5 * (f0 + ft) * (t - t0)
        return total

    @property
    def total_impulse_ns(self):
        return self.impulse_to_ns(self.burn_time_s)

    @property
    def average_thrust_n(self):
        return self.total_impulse_ns / self.burn_time_s

    @property
    def peak_thrust_n(self):
        return max(f for _, f in self.points)

    @property
    def specific_impulse_s(self):
        """Total impulse per unit weight of propellant, in seconds."""
        return self.total_impulse_ns / (self.propellant_kg * G0)

    def scaled(self, factor):
        """The same motor with every thrust value multiplied by factor.

        For asking "what if this motor delivered 10% more impulse than the
        average curve says". Masses and burn time are unchanged.
        """
        if factor <= 0:
            raise ValueError("factor must be positive")
        pts = [(t, f * factor) for t, f in self.points[1:]]
        return Motor(self.name, self.diameter_mm, self.length_mm, self.delays,
                     self.propellant_kg, self.total_kg, self.maker, pts)

    def mass_kg(self, t, total_kg=None):
        """Motor mass at time t.

        Propellant leaves in step with the impulse delivered. Pass total_kg to
        use the mass you weighed in place of the file header.
        """
        start = self.total_kg if total_kg is None else total_kg
        if t <= 0:
            return start
        fraction = min(1.0, self.impulse_to_ns(t) / self.total_impulse_ns)
        return start - self.propellant_kg * fraction


def parse_eng(text):
    """Parse the text of one RASP .eng file into a Motor."""
    header = None
    points = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(";"):
            continue
        parts = line.split()
        if header is None:
            if len(parts) < 7:
                raise ValueError("bad header line: %r" % (line,))
            header = parts
            continue
        if len(parts) != 2:
            raise ValueError("bad data line: %r" % (line,))
        points.append((float(parts[0]), float(parts[1])))
    if header is None:
        raise ValueError("no header line found")
    return Motor(
        name=header[0],
        diameter_mm=float(header[1]),
        length_mm=float(header[2]),
        delays=header[3],
        propellant_kg=float(header[4]),
        total_kg=float(header[5]),
        maker=" ".join(header[6:]),
        points=points,
    )


def load(name):
    """Load a motor by file name ("Estes_C6.eng"), short name ("C6") or path."""
    candidates = [name, os.path.join(DATA_DIR, name), os.path.join(DATA_DIR, "Estes_%s.eng" % name)]
    for path in candidates:
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                return parse_eng(f.read())
    raise FileNotFoundError("no thrust curve file for %r" % (name,))
