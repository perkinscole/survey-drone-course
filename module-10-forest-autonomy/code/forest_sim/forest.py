"""A flat model forest: tree trunks are circles on a rectangle of ground.

Everything is in meters. x runs across the plot, y runs along it, from the
start to the goal. This is a teaching model, not a flight simulator: there is
no wind, no branches, no height and no sensor noise unless you add it.
"""

from dataclasses import dataclass

import numpy as np

# Half the tip to tip span of the course aircraft: about 500 mm motor to motor
# on the diagonal plus one 254 mm (10 inch) propeller. Rounded up.
VEHICLE_RADIUS_M = 0.40


@dataclass(frozen=True)
class Forest:
    width: float
    length: float
    trunks: np.ndarray  # shape (N, 3): x, y, radius

    @property
    def start(self):
        return np.array([self.width / 2.0, 2.0])

    @property
    def goal(self):
        return np.array([self.width / 2.0, self.length - 2.0])

    @property
    def stems_per_hectare(self):
        return len(self.trunks) / (self.width * self.length) * 10000.0


def make_forest(stems_per_hectare, seed, width=30.0, length=60.0,
                r_min=0.08, r_max=0.30, keep_clear=3.0):
    """Scatter trunks at random. Density is in stems per hectare, the unit
    foresters use. One hectare is 10,000 square meters.

    No trunk is placed within keep_clear meters of the start or the goal.
    The same seed always gives the same forest.
    """
    rng = np.random.default_rng(seed)
    n = int(round(stems_per_hectare * width * length / 10000.0))
    start = np.array([width / 2.0, 2.0])
    goal = np.array([width / 2.0, length - 2.0])
    out = []
    while len(out) < n:
        x, y = rng.uniform(0, width), rng.uniform(0, length)
        r = rng.uniform(r_min, r_max)
        p = np.array([x, y])
        if np.linalg.norm(p - start) < keep_clear + r:
            continue
        if np.linalg.norm(p - goal) < keep_clear + r:
            continue
        out.append((x, y, r))
    trunks = np.array(out, dtype=float).reshape(-1, 3)
    return Forest(width=width, length=length, trunks=trunks)


def clearance(forest, p):
    """Distance in meters from point p to the nearest trunk surface.
    Negative means p is inside a trunk. Infinity if there are no trunks."""
    if len(forest.trunks) == 0:
        return float("inf")
    d = np.hypot(forest.trunks[:, 0] - p[0], forest.trunks[:, 1] - p[1])
    return float(np.min(d - forest.trunks[:, 2]))


def sensed_trunks(forest, p, heading, sensor_range, fov_deg=360.0):
    """Trunks whose surface is within sensor_range of p and inside the field
    of view centered on heading (radians). A perfect sensor: no noise, no
    missed thin stems, and no trunk hidden behind another."""
    t = forest.trunks
    if len(t) == 0:
        return t
    dx, dy = t[:, 0] - p[0], t[:, 1] - p[1]
    d = np.hypot(dx, dy) - t[:, 2]
    keep = d <= sensor_range
    if fov_deg < 360.0:
        bearing = np.arctan2(dy, dx)
        off = np.abs((bearing - heading + np.pi) % (2 * np.pi) - np.pi)
        keep &= off <= np.radians(fov_deg) / 2.0
    return t[keep]


def ray_range(forest, p, bearing, max_range):
    """What a single beam rangefinder at p pointing along bearing (radians)
    would read: the distance to the first trunk surface, or None when nothing
    is within max_range. The beam has no width."""
    t = forest.trunks
    if len(t) == 0:
        return None
    u = np.array([np.cos(bearing), np.sin(bearing)])
    rel = t[:, :2] - np.asarray(p, dtype=float)
    along = rel @ u
    across2 = np.sum(rel * rel, axis=1) - along ** 2
    hit = (across2 <= t[:, 2] ** 2) & (along > 0)
    if not np.any(hit):
        return None
    d = along[hit] - np.sqrt(t[hit, 2] ** 2 - across2[hit])
    d = d[d >= 0]
    if len(d) == 0 or d.min() > max_range:
        return None
    return float(d.min())


def segment_clear(trunks, a, b, keep_out):
    """True if every trunk surface stays more than keep_out meters from the
    straight segment a to b."""
    if len(trunks) == 0:
        return True
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    ab = b - a
    L2 = float(ab @ ab)
    rel = trunks[:, :2] - a
    s = np.clip((rel @ ab) / L2, 0.0, 1.0) if L2 > 0 else np.zeros(len(trunks))
    closest = a + np.outer(s, ab)
    d = np.hypot(trunks[:, 0] - closest[:, 0], trunks[:, 1] - closest[:, 1])
    return bool(np.all(d - trunks[:, 2] > keep_out))
