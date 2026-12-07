"""Dead reckoning in two dimensions, and what one velocity sensor does to it.

Dead reckoning means working out where you are from where you started and
how you have moved since, with no outside position fix. Here the "how you
moved" comes from an IMU: two accelerometer axes and the yaw gyroscope.

The model is flat: the aircraft is assumed level, so the X and Y
accelerometers read only horizontal acceleration. A real aircraft tilts, and
a tilt error of 1 degree leaks 9.81 x sin(1 degree) = 0.17 m/s/s of gravity
into a horizontal axis. That leak is the main reason real drift is worse
than this model shows.
"""

import csv

import numpy as np


def load_imu_csv(path):
    """Read a CSV with columns TimeUS (microseconds), AccX, AccY (m/s/s) and
    GyrZ (rad/s). Extra columns are ignored. A column 'I' (IMU instance), if
    present, is used to keep instance 0 only. Returns a dict of arrays with
    t in seconds from the first row."""
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"{path}: no rows")
    need = ("TimeUS", "AccX", "AccY", "GyrZ")
    missing = [k for k in need if k not in rows[0]]
    if missing:
        raise ValueError(f"{path}: missing column(s) {missing}. Found {list(rows[0])}")
    if "I" in rows[0]:
        rows = [r for r in rows if int(float(r["I"])) == 0]
    t = np.array([float(r["TimeUS"]) for r in rows]) * 1e-6
    return {
        "t": t - t[0],
        "ax": np.array([float(r["AccX"]) for r in rows]),
        "ay": np.array([float(r["AccY"]) for r in rows]),
        "gz": np.array([float(r["GyrZ"]) for r in rows]),
    }


def estimate_bias(t, values, seconds):
    """Mean of a signal over its first `seconds`. Valid only if the aircraft
    was standing still and level for that time."""
    return float(np.mean(values[t <= t[0] + seconds]))


def heading_from_gyro(t, gz, heading0=0.0):
    dt = np.diff(t, prepend=t[0])
    return heading0 + np.cumsum(gz * dt)


def integrate(t, ax, ay, gz, heading0=0.0):
    """IMU only. Turn body acceleration into world acceleration with the
    gyro heading, add it up once for velocity and again for position.
    Returns (position, velocity), each of shape (N, 2)."""
    dt = np.diff(t, prepend=t[0])
    th = heading_from_gyro(t, gz, heading0)
    awx = np.cos(th) * ax - np.sin(th) * ay
    awy = np.sin(th) * ax + np.cos(th) * ay
    v = np.column_stack([np.cumsum(awx * dt), np.cumsum(awy * dt)])
    p = np.column_stack([np.cumsum(v[:, 0] * dt), np.cumsum(v[:, 1] * dt)])
    return p, v


def fuse_velocity(t, ax, ay, gz, meas_t, meas_v_body, gain=0.2, heading0=0.0):
    """IMU plus a velocity sensor, such as optical flow.

    Between measurements the velocity estimate follows the accelerometer.
    At each measurement it is pulled toward the measured value by `gain`
    (0 ignores the sensor, 1 believes it completely). This is a fixed gain
    filter. An EKF does the same pull, but works out the gain at every step
    from how much it trusts each source.

    meas_v_body is (M, 2): forward and right velocity in the aircraft's own
    frame, which is what a downward flow sensor gives. The heading still
    comes from the gyro alone, so a heading error still bends the track.
    Returns (position, velocity), each of shape (N, 2).
    """
    n = len(t)
    th = heading_from_gyro(t, gz, heading0)
    v = np.zeros(2)
    p = np.zeros(2)
    P = np.zeros((n, 2))
    V = np.zeros((n, 2))
    j = 0
    for i in range(n):
        dt = t[i] - t[i - 1] if i else 0.0
        c, s = np.cos(th[i]), np.sin(th[i])
        v = v + dt * np.array([c * ax[i] - s * ay[i], s * ax[i] + c * ay[i]])
        while j < len(meas_t) and meas_t[j] <= t[i]:
            mb = meas_v_body[j]
            mw = np.array([c * mb[0] - s * mb[1], s * mb[0] + c * mb[1]])
            v = v + gain * (mw - v)
            j += 1
        p = p + dt * v
        P[i], V[i] = p, v
    return P, V


def error_at(t, est, truth, seconds):
    """Distance in meters between estimate and truth at the given time."""
    i = int(np.searchsorted(t, seconds))
    i = min(i, len(t) - 1)
    return float(np.hypot(*(est[i] - truth[i])))
