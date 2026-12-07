"""Write the module's sample IMU log. It is SYNTHETIC: made by this script,
not recorded on an aircraft. Use it until you have your own log.

The motion is a person carrying the aircraft level around a 20 m by 10 m
rectangle: 3 s standing still, then about 57 s of walking at 1.2 m/s with
rounded corners. The IMU has a constant bias and noise on every axis.

Run:  python3 -m nav.make_sample_log        (rewrites nav/data/)
"""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RATE_HZ = 100.0
ACC_BIAS = (0.05, -0.03)   # m/s/s
ACC_NOISE = 0.05           # m/s/s, one standard deviation per sample
GYRO_BIAS = 0.002          # rad/s, about 0.11 degrees a second
GYRO_NOISE = 0.002         # rad/s


def truth(duration=60.0, still=3.0, speed=1.2):
    t = np.arange(0.0, duration, 1.0 / RATE_HZ)
    v_fwd = np.zeros_like(t)
    yaw_rate = np.zeros_like(t)
    # Speed ramps up over 1 s after the still period.
    v_fwd = np.clip((t - still) / 1.0, 0.0, 1.0) * speed
    # Left turns of 90 degrees, each taking 2 s, at the corners of a
    # rectangle walked at `speed`: legs of 20 m and 10 m.
    turn = 2.0
    legs = [20.0, 10.0, 20.0, 10.0]
    t0 = still + 0.5
    for leg in legs * 2:
        t0 += leg / speed
        yaw_rate += np.where((t >= t0) & (t < t0 + turn), (np.pi / 2) / turn, 0.0)
        t0 += turn
    dt = 1.0 / RATE_HZ
    th = np.cumsum(yaw_rate) * dt
    vx, vy = v_fwd * np.cos(th), v_fwd * np.sin(th)
    x, y = np.cumsum(vx) * dt, np.cumsum(vy) * dt
    return t, x, y, vx, vy, th, v_fwd, yaw_rate


def imu_from_truth(t, vx, vy, th, yaw_rate, seed=7):
    rng = np.random.default_rng(seed)
    awx, awy = np.gradient(vx, t), np.gradient(vy, t)
    ax = np.cos(th) * awx + np.sin(th) * awy
    ay = -np.sin(th) * awx + np.cos(th) * awy
    ax = ax + ACC_BIAS[0] + rng.normal(0, ACC_NOISE, len(t))
    ay = ay + ACC_BIAS[1] + rng.normal(0, ACC_NOISE, len(t))
    gz = yaw_rate + GYRO_BIAS + rng.normal(0, GYRO_NOISE, len(t))
    return ax, ay, gz


def flow_from_truth(t, v_fwd, rate_hz=10.0, noise=0.10, seed=11):
    """A simulated downward optical flow sensor: forward and sideways speed
    in the aircraft's own frame, 10 times a second, with noise."""
    rng = np.random.default_rng(seed)
    step = int(RATE_HZ / rate_hz)
    mt = t[::step]
    mv = np.column_stack([v_fwd[::step], np.zeros(len(mt))])
    return mt, mv + rng.normal(0, noise, mv.shape)


def main():
    t, x, y, vx, vy, th, v_fwd, yaw_rate = truth()
    ax, ay, gz = imu_from_truth(t, vx, vy, th, yaw_rate)
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    with open(os.path.join(HERE, "data", "sample_imu.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["TimeUS", "I", "GyrZ", "AccX", "AccY"])
        for i in range(len(t)):
            w.writerow([int(round(t[i] * 1e6)), 0, f"{gz[i]:.5f}", f"{ax[i]:.4f}", f"{ay[i]:.4f}"])
    with open(os.path.join(HERE, "data", "sample_truth.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time_s", "x_m", "y_m", "v_forward_m_s"])
        for i in range(0, len(t), 10):
            w.writerow([f"{t[i]:.2f}", f"{x[i]:.3f}", f"{y[i]:.3f}", f"{v_fwd[i]:.3f}"])
    print("wrote nav/data/sample_imu.csv and nav/data/sample_truth.csv")


if __name__ == "__main__":
    main()
