"""Center of gravity, center of pressure and the stability margin.

Every position is a distance from the tip of the nose, measured back along
the rocket. Lengths go in and come out in the same unit (the lessons use mm).
"""
import math

# Center of pressure of the nose, as a fraction of nose length from the tip.
NOSE_CP_FRACTION = {"cone": 2.0 / 3.0, "ogive": 0.466, "parabola": 0.5}


def center_of_gravity(items):
    """Balance point of a list of (mass, position) pairs.

    CG = sum(mass * position) / sum(mass). The units of mass cancel.
    """
    total = sum(m for m, _ in items)
    if total <= 0:
        raise ValueError("total mass must be positive")
    return sum(m * x for m, x in items) / total


def nose_term(shape, length):
    """(normal force coefficient, CP position) of the nose. The coefficient is 2 for every shape."""
    if shape not in NOSE_CP_FRACTION:
        raise ValueError("nose shape must be one of %s" % sorted(NOSE_CP_FRACTION))
    if length <= 0:
        raise ValueError("nose length must be positive")
    return 2.0, NOSE_CP_FRACTION[shape] * length


def fin_term(count, root, tip, span, sweep, le_from_nose, body_diameter):
    """(normal force coefficient, CP position) of a set of trapezoid fins.

    count          number of fins, 3 or 4
    root           chord where the fin meets the body
    tip            chord at the outer edge (0 for a triangle)
    span           distance from the body surface out to the tip
    sweep          how far the tip's leading edge sits behind the root's
    le_from_nose   nose tip to the front of the root chord
    body_diameter  body tube diameter at the fins
    """
    if count not in (3, 4):
        raise ValueError("the Barrowman fin term as written here is for 3 or 4 fins")
    if min(root, span, body_diameter) <= 0 or tip < 0:
        raise ValueError("root, span and diameter must be positive, tip zero or more")
    radius = body_diameter / 2.0
    # Length of the line from the middle of the root chord to the middle of the tip chord.
    mid_chord = math.hypot(span, sweep + tip / 2.0 - root / 2.0)
    plain = 4.0 * count * (span / body_diameter) ** 2 / (1.0 + math.sqrt(1.0 + (2.0 * mid_chord / (root + tip)) ** 2))
    interference = 1.0 + radius / (span + radius)
    cn = interference * plain
    x = (
        le_from_nose
        + sweep / 3.0 * (root + 2.0 * tip) / (root + tip)
        + (root + tip - root * tip / (root + tip)) / 6.0
    )
    return cn, x


def barrowman_cp(nose_shape, nose_length, body_diameter, fins):
    """Center of pressure of a nose, a constant diameter body and one fin set.

    fins is a dict with the fin_term arguments except body_diameter. A body
    tube of constant diameter adds no normal force at small angles, so it has
    no term. Returns (cp position, total normal force coefficient).
    """
    cn_n, x_n = nose_term(nose_shape, nose_length)
    cn_f, x_f = fin_term(body_diameter=body_diameter, **fins)
    total = cn_n + cn_f
    return (cn_n * x_n + cn_f * x_f) / total, total


def margin_calibers(cg, cp, body_diameter):
    """Stability margin: how far the CP is behind the CG, in body diameters.

    Positive is stable. One caliber is one body diameter.
    """
    if body_diameter <= 0:
        raise ValueError("diameter must be positive")
    return (cp - cg) / body_diameter


def cutout_cp(nose_shape, nose_length, body_length, body_diameter, fins):
    """Center of the side view area: what the cardboard cutout method finds.

    The side view shows two fins edge on to the viewer's line of sight as
    full trapezoids, one each side of the body. The nose is treated as a
    triangle for a cone and as two thirds of its bounding box for an ogive
    or parabola.
    """
    if nose_shape == "cone":
        a_n, x_n = 0.5 * nose_length * body_diameter, 2.0 / 3.0 * nose_length
    else:
        a_n, x_n = 2.0 / 3.0 * nose_length * body_diameter, 0.6 * nose_length
    a_b, x_b = body_length * body_diameter, nose_length + body_length / 2.0
    root, tip, span, sweep = fins["root"], fins["tip"], fins["span"], fins["sweep"]
    a_f = 2.0 * 0.5 * (root + tip) * span
    # Centroid of a trapezoid measured back from the front of the root chord.
    x_local = (root * root + root * tip + tip * tip + sweep * (root + 2.0 * tip)) / (3.0 * (root + tip))
    x_f = fins["le_from_nose"] + x_local
    return (a_n * x_n + a_b * x_b + a_f * x_f) / (a_n + a_b + a_f)
