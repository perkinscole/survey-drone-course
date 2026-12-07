"""Air and gravity constants. Sea level standard values."""

RHO = 1.225        # air density, kg per cubic meter, at sea level and 15 degrees C
G = 9.80665        # standard gravity, m/s/s
NU = 1.46e-5       # kinematic viscosity of air, square meters per second, at 15 degrees C


def weight_n(mass_kg):
    """Weight in newtons of a mass in kilograms."""
    if mass_kg <= 0:
        raise ValueError("mass must be positive")
    return mass_kg * G
