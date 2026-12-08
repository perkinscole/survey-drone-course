"""Four small pieces for you to write. Each says what done looks like.

    LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -v

Do each one on paper first, in the lesson that asks for it.
"""


def max_slope_deg(mass_kg, wheel_diameter_m, driven_wheels, stall_torque_nm, friction_coefficient):
    """Lesson 1. The steepest slope your rover should climb: the LOWER of the
    torque limit (use half of stall torque) and the grip limit.

    Torque limit: sin(slope) = wheels x 0.5 x stall torque / (wheel radius x mass x 9.81)
    Grip limit:   tan(slope) = friction coefficient
    Done when: for 0.75 kg, 0.063 m wheels, 4 wheels, 0.0589 N.m and friction
    0.4 it returns about 21.8 degrees (grip decides), with friction 0.9 it
    returns about 30.5 degrees (torque decides), and the test passes.
    """
    raise NotImplementedError("TODO(learner): return degrees")


def ticks_for_distance(distance_m, wheel_diameter_m, ticks_per_rev):
    """Lesson 2. How many encoder ticks the rover should count over a
    distance, rounded to the nearest whole tick. Rearrange
    distance = ticks / ticks per turn x pi x diameter.

    Done when: 1.0 m on a 0.063 m wheel with 20 ticks per turn returns 101,
    and the test passes.
    """
    raise NotImplementedError("TODO(learner): return an int")


def plans_per_window(window_s, uplink_bytes, downlink_bytes, bits_per_second, one_way_delay_s, execute_s):
    """Lesson 3. How many complete plan, uplink, execute, downlink cycles fit
    in a contact window of window_s seconds. A cycle that does not finish
    does not count.

    Done when: a 1 hour window, 60 bytes up, 200 down, 100 bit/s, 240 s
    delay and 90 s of driving returns 6, the same with a 1320 s delay
    returns 1, and the test passes.
    """
    raise NotImplementedError("TODO(learner): return an int")


def should_trip(samples, limit, persistence_s):
    """Lesson 4. A fault monitor with persistence. `samples` is a list of
    (time in seconds, value) in time order. Return True if the value stayed
    ABOVE `limit` for at least `persistence_s` seconds without a break.

    Done when: one spike does not trip it, a steady excursion does, two short
    excursions with a gap do not, and the test passes.
    """
    raise NotImplementedError("TODO(learner): return True or False")
