"""Three small pieces for you to write. Each says what done looks like.

    LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -v

Do each one on paper first, in the lesson that asks for it.
"""


def max_safe_speed_m_s(sensor_range_m, margin_m, decel_m_s2, latency_s):
    """Build Session A. The highest speed from which the aircraft can still
    stop `margin_m` short of an obstacle first seen at `sensor_range_m`.

    Distance used = speed x latency + speed squared / (2 x decel).
    Done when: for a 6 m sensor, 2 m margin, 2.5 m/s/s and 0.3 s it returns
    a speed between 3.7 and 3.8 m/s, and the test passes.
    """
    raise NotImplementedError("TODO(learner): solve the quadratic for speed")


def seconds_until_drift(limit_m, accel_bias_m_s2):
    """Lesson 2. How long IMU-only position stays within `limit_m` of the
    truth when one accelerometer axis has a constant bias and nothing else
    is wrong. Position error = 1/2 x bias x time squared.

    Done when: for the 5 m of MR-6 and a bias of 0.05 m/s/s it returns
    about 14 seconds, and the test passes.
    """
    raise NotImplementedError("TODO(learner): rearrange the drift formula for time")


def reed_feature(tile):
    """Lesson 4. One number of your own design that is HIGHER for standing
    reed than for the other ground in YOUR photos. `tile` is a numpy array
    of shape (height, width, 3), red, green, blue, 0 to 255.

    Do not use brightness on its own: it changes with the light. Look at
    detect/features.py for ideas, then look at your own tiles.
    Done when: on the synthetic set it ranks a random reed tile above a
    random not-reed tile at least 75% of the time, and the test passes.
    """
    raise NotImplementedError("TODO(learner): return a float")
