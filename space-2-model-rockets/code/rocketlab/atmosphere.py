"""Air density, the one property of the air the drag equation needs."""

R_DRY_AIR = 287.05  # J/(kg K), specific gas constant of dry air
RHO_SEA_LEVEL = 1.225  # kg/m^3, standard atmosphere at sea level, 15 C


def density(pressure_hpa=1013.25, temperature_c=15.0):
    """Density of dry air in kg/m^3 from station pressure and temperature.

    rho = P / (R * T), with P in pascals and T in kelvin.
    """
    if pressure_hpa <= 0 or temperature_c <= -273.15:
        raise ValueError("pressure and absolute temperature must be positive")
    return pressure_hpa * 100.0 / (R_DRY_AIR * (temperature_c + 273.15))
