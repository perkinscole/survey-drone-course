"""Ground planning: a route around the hazards you already know about.

Adapted from the aircraft track's Module 10 grid planner
(module-10-forest-autonomy/code/forest_sim/planners.py, GridAStar), with
numpy removed and the rover's size put in. A* searches a grid of cells for
the shortest path that stays clear of every known hazard.

The catch is the same as in Module 10: this plans around what the GROUND
knows, which is only what earlier sols downlinked. Anything new is the
rover's problem, and that is what GOTO's own avoidance is for.
"""

import heapq
import math

from .sequence import Command


def plan_route(start, goal, hazards, keepout_m=0.45, cell_m=0.10, pad_m=1.5):
    """start, goal: (x, y). hazards: list of (x, y). Returns a list of
    (x, y) points from start to goal, or None if the hazards wall it off."""
    xs = [start[0], goal[0]] + [h[0] for h in hazards]
    ys = [start[1], goal[1]] + [h[1] for h in hazards]
    x0, y0 = min(xs) - pad_m, min(ys) - pad_m
    nx = int(math.ceil((max(xs) + pad_m - x0) / cell_m))
    ny = int(math.ceil((max(ys) + pad_m - y0) / cell_m))

    def to_cell(p):
        return (int((p[0] - x0) / cell_m), int((p[1] - y0) / cell_m))

    def center(c):
        return (x0 + (c[0] + 0.5) * cell_m, y0 + (c[1] + 0.5) * cell_m)

    s, g = to_cell(start), to_cell(goal)
    grow = keepout_m + cell_m * 0.71  # a cell is judged by its center
    blocked = set()
    for hx, hy in hazards:
        reach = int(grow / cell_m) + 1
        cx, cy = to_cell((hx, hy))
        for i in range(cx - reach, cx + reach + 1):
            for j in range(cy - reach, cy + reach + 1):
                px, py = center((i, j))
                if math.hypot(px - hx, py - hy) <= grow:
                    blocked.add((i, j))
    blocked.discard(s)
    if g in blocked:
        return None
    moves = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
             (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)]

    def h(c):
        dx, dy = abs(c[0] - g[0]), abs(c[1] - g[1])
        return (dx + dy) + (1.414 - 2.0) * min(dx, dy)

    best, came, heap = {s: 0.0}, {}, [(h(s), 0.0, s)]
    while heap:
        _, cost, c = heapq.heappop(heap)
        if c == g:
            cells = [c]
            while c in came:
                c = came[c]
                cells.append(c)
            cells.reverse()
            return [tuple(start)] + [center(k) for k in cells[1:-1]] + [tuple(goal)]
        if cost > best.get(c, float("inf")):
            continue
        for dx, dy, step in moves:
            n = (c[0] + dx, c[1] + dy)
            if not (0 <= n[0] < nx and 0 <= n[1] < ny) or n in blocked:
                continue
            if dx and dy and ((c[0] + dx, c[1]) in blocked or (c[0], c[1] + dy) in blocked):
                continue
            new = cost + step
            if new < best.get(n, float("inf")):
                best[n] = new
                came[n] = c
                heapq.heappush(heap, (new + h(n), new, n))
    return None


def simplify(path, hazards, keepout_m=0.45):
    """Drop every point the rover can skip without entering a keep-out
    circle. Fewer waypoints means fewer bytes to uplink."""
    def clear(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length2 = dx * dx + dy * dy
        for hx, hy in hazards:
            t = 0.0 if length2 == 0 else max(0.0, min(1.0, ((hx - a[0]) * dx + (hy - a[1]) * dy) / length2))
            if math.hypot(hx - (a[0] + t * dx), hy - (a[1] + t * dy)) < keepout_m:
                return False
        return True

    out, i = [path[0]], 0
    while i < len(path) - 1:
        j = len(path) - 1
        while j > i + 1 and not clear(path[i], path[j]):
            j -= 1
        out.append(path[j])
        i = j
    return out


def route_to_commands(path):
    """Waypoints to GOTO commands, skipping the start point."""
    return [Command("GOTO", (round(x, 2), round(y, 2))) for x, y in path[1:]]
