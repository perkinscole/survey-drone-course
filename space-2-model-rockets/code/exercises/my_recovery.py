"""Lesson 3 exercise: descent rate under a parachute.

Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k recovery
passes.
"""


def descent_rate_ms(mass_kg, canopy_diameter_mm, cd=0.8, rho=1.225):
    """Steady descent speed of mass_kg under a round canopy."""
    # TODO(learner): weight = drag. Solve for v.
    raise NotImplementedError("Lesson 3: write descent_rate_ms")


def diameter_for_rate_mm(mass_kg, rate_ms, cd=0.8, rho=1.225):
    """Round canopy diameter that gives the chosen descent rate."""
    # TODO(learner)
    raise NotImplementedError("Lesson 3: write diameter_for_rate_mm")
