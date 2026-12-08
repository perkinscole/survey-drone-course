"""Capstone 2 exercise: the odds that every motor of a cluster lights.

Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k ignition
passes.
"""


def all_light(p_one, n):
    """Chance that all n motors light, if each lights with chance p_one, independently."""
    # TODO(learner)
    raise NotImplementedError("Capstone 2: write all_light")


def exactly_one_fails(p_one, n):
    """Chance that exactly one of the n motors fails to light."""
    # TODO(learner): one particular motor failing and the rest lighting, times the number of motors it could be.
    raise NotImplementedError("Capstone 2: write exactly_one_fails")


def p_needed(target_all, n):
    """The per motor chance needed for all n to light with chance target_all."""
    # TODO(learner): undo the power.
    raise NotImplementedError("Capstone 2: write p_needed")
