"""Capstone 1 exercise: the rocket equation stage by stage, and a staged simulator.

Write the loop yourself, starting from your own exercises/my_sim.py. You may
import rocketlab.motors and rocketlab.cluster for thrust and motor mass, and
nothing else from rocketlab.
Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k staging
passes: your burnout speeds and peak altitude agree with the reference within 1%.
"""


def delta_v(isp_s, m_start, m_end):
    """Ideal speed gain of one burn, in m/s. Masses in any one unit."""
    # TODO(learner): Isp * g0 * ln(m_start / m_end), g0 = 9.80665
    raise NotImplementedError("Capstone 1: write delta_v")


def stack_delta_v(rows):
    """Total ideal speed gain. rows is a list of (isp_s, m_start, m_end), one per stage."""
    # TODO(learner)
    raise NotImplementedError("Capstone 1: write stack_delta_v")


def fly_stack(phases, rho=1.225, dt=0.001):
    """Fly a staged rocket straight up with no recovery system.

    phases is a list, booster first. Each is a dict:
        "motor"        thrust_n(t), mass_kg(t), burn_time_s, with t counted from that stage's own ignition
        "carried_kg"   everything else still attached while it burns
        "diameter_mm"  the widest tube still attached
        "cd"           drag coefficient of that configuration
    Each stage lights the instant the one before burns out.
    Return a dict with at least: "burnout_speeds_ms" (a list, one per stage) and "apogee_m".
    """
    # TODO(learner): the same four lines of physics, in a loop over the stages.
    raise NotImplementedError("Capstone 1: write fly_stack")
