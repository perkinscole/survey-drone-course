"""Lesson 1 exercise: impulse is the area under the thrust curve.

Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k impulse
passes, and your number for the C6 file is within 0.01 N s of tools/motor_report.py.
"""


def total_impulse_ns(points):
    """Total impulse of a thrust curve.

    points is a list of (time_s, thrust_N) pairs in time order. The first
    pair is (0.0, 0.0) and the last has zero thrust. Between two neighbouring
    points the thrust is a straight line, so each slice is a trapezoid:
    area = average of the two thrusts * the time between them.
    """
    # TODO(learner): add up the trapezoids.
    raise NotImplementedError("Lesson 1: write total_impulse_ns")
