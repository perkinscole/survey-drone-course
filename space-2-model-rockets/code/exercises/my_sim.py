"""Build Session A exercise: your own flight simulator.

Write the loop yourself. You may import rocketlab.motors for thrust and motor
mass, and nothing else from rocketlab.
Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k sim
passes: your peak altitude and burnout speed agree with the reference within 1%.
"""


def fly(motor, dry_mass_kg, diameter_mm, cd, rho=1.225, dt=0.001):
    """Fly straight up with no recovery system.

    motor has thrust_n(t), mass_kg(t) and burn_time_s.
    Return a dict with at least these keys:
        "burnout_speed_ms", "apogee_m", "apogee_time_s"
    """
    # TODO(learner): the four lines of physics from the session, inside a while loop.
    raise NotImplementedError("Build Session A: write fly")
