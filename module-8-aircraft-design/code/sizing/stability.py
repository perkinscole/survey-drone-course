"""Pitch stability: tail volumes, neutral point and static margin.

Positions are measured aft of the leading edge of the wing's mean chord,
and given as a fraction of that chord unless the name ends in _m.

The neutral point estimate is the standard wing plus tail one. It ignores
the fuselage and any propeller, which both move the neutral point forward
a little, so treat the result as slightly optimistic.
"""

import math

WING_AC = 0.25          # a wing's own lift acts about a quarter chord back
TAIL_EFFICIENCY = 0.9   # the tail sits in slowed air behind the wing


def lift_slope(aspect):
    """Lift coefficient gained per radian of angle of attack, for a finite wing.

    2 x pi x AR / (AR + 2). A long thin wing gains lift faster than a stubby one.
    """
    if aspect <= 0:
        raise ValueError("aspect ratio must be positive")
    return 2.0 * math.pi * aspect / (aspect + 2.0)


def downwash_gradient(wing_aspect):
    """How much of each degree of angle of attack the wing's downwash hides from the tail."""
    return 2.0 * lift_slope(wing_aspect) / (math.pi * wing_aspect)


def tail_volume_h(tail_area_m2, tail_arm_m, wing_area_m2, mean_chord_m):
    """Horizontal tail volume coefficient: (tail area x tail arm) / (wing area x mean chord)."""
    if wing_area_m2 <= 0 or mean_chord_m <= 0:
        raise ValueError("wing area and chord must be positive")
    return tail_area_m2 * tail_arm_m / (wing_area_m2 * mean_chord_m)


def tail_volume_v(fin_area_m2, fin_arm_m, wing_area_m2, span_m):
    """Vertical tail volume coefficient: (fin area x fin arm) / (wing area x span)."""
    if wing_area_m2 <= 0 or span_m <= 0:
        raise ValueError("wing area and span must be positive")
    return fin_area_m2 * fin_arm_m / (wing_area_m2 * span_m)


def tail_area_for_volume_h(volume, tail_arm_m, wing_area_m2, mean_chord_m):
    if tail_arm_m <= 0:
        raise ValueError("tail arm must be positive")
    return volume * wing_area_m2 * mean_chord_m / tail_arm_m


def fin_area_for_volume_v(volume, fin_arm_m, wing_area_m2, span_m):
    if fin_arm_m <= 0:
        raise ValueError("fin arm must be positive")
    return volume * wing_area_m2 * span_m / fin_arm_m


def neutral_point(wing_aspect, tail_aspect, volume_h, tail_efficiency=TAIL_EFFICIENCY):
    """Neutral point as a fraction of mean chord aft of its leading edge.

    0.25 for the wing alone, moved aft by the tail:
        tail efficiency x tail volume x (tail lift slope / wing lift slope) x (1 - downwash gradient)
    """
    shift = (tail_efficiency * volume_h
             * lift_slope(tail_aspect) / lift_slope(wing_aspect)
             * (1.0 - downwash_gradient(wing_aspect)))
    return WING_AC + shift


def static_margin(neutral_point_frac, cg_frac):
    """Positive when the center of gravity is ahead of the neutral point."""
    return neutral_point_frac - cg_frac


def cg_for_margin(neutral_point_frac, margin):
    """Where the center of gravity must sit for a wanted static margin."""
    return neutral_point_frac - margin
