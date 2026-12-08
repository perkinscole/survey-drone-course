"""Lesson 2 exercise: the center of pressure of your kit.

Write this from the equations in the lesson, not from rocketlab/stability.py.
Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k barrowman
passes, and your CP for your kit is within 1 mm of tools/stability_report.py.
"""


def fin_normal_force(count, root, tip, span, sweep, body_diameter):
    """The fin set's normal force coefficient, including the body interference factor."""
    # TODO(learner)
    raise NotImplementedError("Lesson 2: write fin_normal_force")


def fin_cp_position(root, tip, sweep, le_from_nose):
    """Where the fin set's force acts, measured from the nose tip."""
    # TODO(learner)
    raise NotImplementedError("Lesson 2: write fin_cp_position")


def center_of_pressure(nose_shape, nose_length, body_diameter, count, root, tip, span, sweep, le_from_nose):
    """Weighted average of the nose term and the fin term. Returns the CP position."""
    # TODO(learner): nose coefficient is 2. Its position is 0.466 (ogive), 0.667 (cone)
    # or 0.5 (parabola) of the nose length.
    raise NotImplementedError("Lesson 2: write center_of_pressure")
