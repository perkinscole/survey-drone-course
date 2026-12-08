"""Capstone 2 exercise: thrusts add, and a missing motor makes a moment.

Write these from the equations in the session, not from rocketlab/cluster.py
or rocketlab/motor_out.py.
Done looks like: LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k cluster
passes.
"""


def summed_thrust_n(motor_list, lit, t):
    """Thrust of the cluster at time t. motor_list holds Motor objects, lit holds True or False for each."""
    # TODO(learner)
    raise NotImplementedError("Capstone 2: write summed_thrust_n")


def summed_impulse_ns(motor_list, lit):
    """Total impulse delivered by the motors that lit."""
    # TODO(learner)
    raise NotImplementedError("Capstone 2: write summed_impulse_ns")


def moment_nm(thrust_out_n, offset_mm):
    """Turning moment when a motor giving thrust_out_n at offset_mm from the centreline is missing."""
    # TODO(learner): force times arm. Mind the millimetres.
    raise NotImplementedError("Capstone 2: write moment_nm")


def trim_angle_deg(thrust_out_n, offset_mm, speed_ms, cna_per_rad, ref_diameter_mm, arm_mm, rho=1.225):
    """The angle of attack, in degrees, where the fins' moment balances the missing motor's."""
    # TODO(learner): moment from the missing motor = 0.5 * rho * v^2 * A * CNa * angle * arm. Solve for angle.
    raise NotImplementedError("Capstone 2: write trim_angle_deg")
