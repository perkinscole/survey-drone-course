"""What is the smallest clearing a sensor can show? (Module 11, Lesson 1)

Standard library only. The rule of thumb used here is deliberately simple:
a feature must be some number of pixels across before an analyst or a
classifier can call it. You choose that number and say why.
"""

from __future__ import annotations


def pixel_area_ha(pixel_m: float) -> float:
    """Ground area of one square pixel, in hectares."""
    if pixel_m <= 0:
        raise ValueError("pixel size must be positive")
    return pixel_m * pixel_m / 10000.0


def pixels_across(feature_m: float, pixel_m: float) -> float:
    """How many pixels span a feature of a given width."""
    if pixel_m <= 0:
        raise ValueError("pixel size must be positive")
    return feature_m / pixel_m


def smallest_square_clearing_ha(pixel_m: float, pixels_needed: float) -> float:
    """Area of the smallest square clearing that is pixels_needed pixels across."""
    if pixels_needed <= 0:
        raise ValueError("pixels_needed must be positive")
    side_m = pixel_m * pixels_needed
    return side_m * side_m / 10000.0


def side_of_square_m(area_ha: float) -> float:
    """Side of a square with the given area in hectares, in meters."""
    if area_ha < 0:
        raise ValueError("area must be zero or more")
    return (area_ha * 10000.0) ** 0.5


def stack_table(pixel_sizes_m: dict[str, float], clearing_ha: float) -> list[tuple[str, float, float]]:
    """For each sensor: (name, pixel size in m, pixels across a square clearing)."""
    side = side_of_square_m(clearing_ha)
    return [(name, p, pixels_across(side, p)) for name, p in pixel_sizes_m.items()]


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="Pixels across a square clearing, per sensor.")
    ap.add_argument("clearing_ha", type=float, help="clearing area in hectares, for example 1")
    ap.add_argument("sensors", nargs="+", help="NAME=PIXEL_M pairs, for example coarse=250 medium=30")
    a = ap.parse_args()
    sizes = {}
    for s in a.sensors:
        name, _, value = s.partition("=")
        sizes[name] = float(value)
    side = side_of_square_m(a.clearing_ha)
    print(f"A square clearing of {a.clearing_ha:g} ha is {side:.1f} m on a side.")
    print(f"{'sensor':<16}{'pixel (m)':>12}{'pixels across':>16}{'one pixel (ha)':>18}")
    for name, p, n in stack_table(sizes, a.clearing_ha):
        print(f"{name:<16}{p:>12.3f}{n:>16.1f}{pixel_area_ha(p):>18.6f}")
