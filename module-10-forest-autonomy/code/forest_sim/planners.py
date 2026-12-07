"""Two planners for the model forest.

ReactivePlanner knows only what the sensor sees right now. It is written in
the spirit of ArduPilot's BendyRuler ("probes around the vehicle in many
directions looking for open spaces and then tries to pick the direction that
is sufficiently open while also moving the vehicle towards the final
destination"), but it is NOT ArduPilot's code and does not predict what the
autopilot will do.

GridAStar is given the whole map before it starts and searches a grid for the
shortest path. That is the catch: under a real canopy nobody hands you the
map. ArduPilot's own Dijkstra planner works the same way, from fences and
stay-out zones drawn in advance, and its documentation says it does not
avoid objects sensed with lidar or proximity sensors.
"""

import heapq

import numpy as np

from .forest import VEHICLE_RADIUS_M, segment_clear, sensed_trunks


def _wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


class ReactivePlanner:
    name = "reactive"

    def __init__(self, sensor_range=6.0, lookahead=None, margin=0.5,
                 fov_deg=360.0, step_deg=5.0, max_dev_deg=120.0,
                 vehicle_radius=VEHICLE_RADIUS_M):
        self.sensor_range = sensor_range
        # How far ahead each probe reaches. It cannot be longer than the sensor sees.
        self.lookahead = sensor_range if lookahead is None else min(lookahead, sensor_range)
        self.margin = margin
        self.fov_deg = fov_deg
        self.step = np.radians(step_deg)
        self.max_dev = np.radians(max_dev_deg)
        self.vehicle_radius = vehicle_radius
        self._last_dev = 0.0

    def reset(self, forest):
        self._last_dev = 0.0

    def command(self, forest, p, v, v_max):
        """Return the velocity the planner wants, as a 2 element array."""
        goal = forest.goal
        to_goal = goal - p
        dist_goal = float(np.linalg.norm(to_goal))
        goal_bearing = float(np.arctan2(to_goal[1], to_goal[0]))
        speed = float(np.linalg.norm(v))
        heading = float(np.arctan2(v[1], v[0])) if speed > 0.2 else goal_bearing
        seen = sensed_trunks(forest, p, heading, self.sensor_range, self.fov_deg)
        keep_out = self.vehicle_radius + self.margin
        probe = min(self.lookahead, dist_goal)

        n = int(self.max_dev / self.step)
        devs = [0.0]
        for k in range(1, n + 1):
            devs += [k * self.step, -k * self.step]
        # Small cost for changing sides, so it does not flip left and right
        # in front of one trunk. ArduPilot has OA_BR_CONT_ANGLE for the same job.
        devs.sort(key=lambda d: abs(d) + 0.25 * abs(d - self._last_dev))
        for dev in devs:
            b = goal_bearing + dev
            end = p + probe * np.array([np.cos(b), np.sin(b)])
            if not (0.0 <= end[0] <= forest.width):
                continue
            if segment_clear(seen, p, end, keep_out):
                self._last_dev = dev
                return v_max * np.array([np.cos(b), np.sin(b)])
        return np.zeros(2)  # nothing open: brake


class GridAStar:
    name = "astar"

    def __init__(self, cell=0.25, margin=0.5, lookahead=1.0,
                 vehicle_radius=VEHICLE_RADIUS_M):
        self.cell = cell
        self.margin = margin
        self.lookahead = lookahead
        self.vehicle_radius = vehicle_radius
        self.path = None
        self._i = 0

    # grid helpers
    def _to_cell(self, p):
        return int(p[0] / self.cell), int(p[1] / self.cell)

    def _center(self, c):
        return np.array([(c[0] + 0.5) * self.cell, (c[1] + 0.5) * self.cell])

    def blocked_grid(self, forest):
        nx = int(np.ceil(forest.width / self.cell))
        ny = int(np.ceil(forest.length / self.cell))
        xs = (np.arange(nx) + 0.5) * self.cell
        ys = (np.arange(ny) + 0.5) * self.cell
        gx, gy = np.meshgrid(xs, ys, indexing="ij")
        blocked = np.zeros((nx, ny), dtype=bool)
        # Half a cell diagonal is added because a cell is judged by its center.
        grow = self.vehicle_radius + self.margin + self.cell * 0.71
        for x, y, r in forest.trunks:
            blocked |= np.hypot(gx - x, gy - y) <= r + grow
        return blocked

    def plan(self, forest):
        """A* over an 8 connected grid. Returns a list of points or None."""
        blocked = self.blocked_grid(forest)
        nx, ny = blocked.shape
        start, goal = self._to_cell(forest.start), self._to_cell(forest.goal)
        moves = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
                 (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)]

        def h(c):
            dx, dy = abs(c[0] - goal[0]), abs(c[1] - goal[1])
            return (dx + dy) + (1.414 - 2.0) * min(dx, dy)

        best = {start: 0.0}
        came = {}
        heap = [(h(start), 0.0, start)]
        while heap:
            _, g, c = heapq.heappop(heap)
            if c == goal:
                cells = [c]
                while c in came:
                    c = came[c]
                    cells.append(c)
                cells.reverse()
                return [forest.start] + [self._center(k) for k in cells[1:-1]] + [forest.goal]
            if g > best.get(c, float("inf")):
                continue
            for dx, dy, cost in moves:
                n = (c[0] + dx, c[1] + dy)
                if not (0 <= n[0] < nx and 0 <= n[1] < ny) or blocked[n]:
                    continue
                # A diagonal step may not squeeze between two blocked cells.
                if dx and dy and (blocked[c[0] + dx, c[1]] or blocked[c[0], c[1] + dy]):
                    continue
                ng = g + cost
                if ng < best.get(n, float("inf")):
                    best[n] = ng
                    came[n] = c
                    heapq.heappush(heap, (ng + h(n), ng, n))
        return None

    def reset(self, forest):
        self.path = self.plan(forest)
        self._i = 0

    def command(self, forest, p, v, v_max):
        if self.path is None:
            return np.zeros(2)
        # Aim at the first path point more than lookahead meters away.
        while self._i < len(self.path) - 1 and np.linalg.norm(self.path[self._i] - p) < self.lookahead:
            self._i += 1
        to = self.path[self._i] - p
        d = float(np.linalg.norm(to))
        if d < 1e-6:
            return np.zeros(2)
        return v_max * to / d
