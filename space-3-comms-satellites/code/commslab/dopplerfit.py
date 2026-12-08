"""Compare a measured Doppler curve with a predicted one (Build Session B).

Measured points are (seconds since the recording started, frequency offset
in hertz from the satellite's nominal frequency). Predicted points are the
same, from commslab/passes.py. Two things are unknown and are fitted:

  frequency error  Your receiver's own tuning error, a constant number of
                   hertz added to every measurement.
  time error       How far the measured curve is early or late against the
                   prediction. An old TLE or a wrong clock shows up here.
"""

from __future__ import annotations

import math


def interp(xs: list[float], ys: list[float], x: float) -> float | None:
    """Straight-line interpolation. None outside the table."""
    if not xs or x < xs[0] or x > xs[-1]:
        return None
    for i in range(1, len(xs)):
        if x <= xs[i]:
            x0, x1 = xs[i - 1], xs[i]
            if x1 == x0:
                return ys[i]
            return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - x0) / (x1 - x0)
    return ys[-1]


def residuals(measured: list[tuple[float, float]], predicted: list[tuple[float, float]],
              time_shift_s: float = 0.0) -> tuple[float, float, int]:
    """(mean error Hz, rms error Hz after removing the mean, points used).

    time_shift_s moves the measured points later by that many seconds.
    """
    px, py = [p[0] for p in predicted], [p[1] for p in predicted]
    diffs = []
    for t, f in measured:
        want = interp(px, py, t + time_shift_s)
        if want is not None:
            diffs.append(f - want)
    if len(diffs) < 3:
        raise ValueError("fewer than three measured points fall inside the prediction")
    mean = sum(diffs) / len(diffs)
    rms = math.sqrt(sum((d - mean) ** 2 for d in diffs) / len(diffs))
    return mean, rms, len(diffs)


def best_fit(measured: list[tuple[float, float]], predicted: list[tuple[float, float]],
             max_shift_s: float = 120.0, step_s: float = 1.0) -> dict[str, float]:
    """Try every time shift in the range and keep the one with the smallest rms error."""
    best = None
    n = int(round(max_shift_s / step_s))
    for i in range(-n, n + 1):
        shift = i * step_s
        try:
            mean, rms, used = residuals(measured, predicted, shift)
        except ValueError:
            continue
        if used < max(3, len(measured) // 2):
            continue
        if best is None or rms < best["rms_hz"]:
            best = {"time_shift_s": shift, "freq_error_hz": mean, "rms_hz": rms, "points": used}
    if best is None:
        raise ValueError("the measured points do not overlap the prediction")
    return best


def measured_span_hz(measured: list[tuple[float, float]]) -> float:
    """Highest minus lowest measured offset: the total Doppler swing you saw."""
    fs = [f for _, f in measured]
    return max(fs) - min(fs)
