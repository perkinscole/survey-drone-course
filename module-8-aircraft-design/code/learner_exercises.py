"""Your part of the Module 8 code. Four small functions for Lessons 1, 3 and 4.

Each one is marked TODO(learner). The tests for them are in
tests/test_learner_exercises.py and are skipped until you run

    LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py

Done looks like: that command reports no failures and no skips.
"""


def crossover_site_ha(flights_for_site, packs, largest_ha=200):
    """Lesson 1. The smallest site, in whole hectares, that needs more flights than you have packs.

    flights_for_site is a function: give it a site size in hectares and it returns
    the number of flights your quadcopter needs. packs is how many batteries you own.
    Return None if no site up to largest_ha needs more flights than packs.

    TODO(learner): write it. Start at 1 hectare and step up.
    """
    raise NotImplementedError("TODO(learner): Lesson 1")


def cg_limits_mm(neutral_point_frac, mean_chord_m, most_margin=0.20, least_margin=0.05):
    """Lesson 3. The allowed range for the center of gravity, as (forward_mm, aft_mm).

    Both are millimeters aft of the leading edge of the wing's mean chord.
    The forward limit is where the static margin is most_margin, the aft limit
    where it is least_margin. neutral_point_frac is a fraction of the chord.

    TODO(learner): write it. One line each. Round to the nearest millimeter.
    """
    raise NotImplementedError("TODO(learner): Lesson 3")


def cg_from_items(items):
    """Lesson 3. Where the center of gravity is, from a list of (mass_g, station_mm) pairs.

    station_mm is how far each item's own middle sits aft of the wing leading edge.
    Items ahead of the leading edge have a negative station.
    The answer is the sum of mass x station, divided by the sum of mass.

    TODO(learner): write it. Raise ValueError if the list is empty or the masses add to zero.
    """
    raise NotImplementedError("TODO(learner): Lesson 3")


def hybrid_energy_wh(hover_w, hover_time_s, cruise_w, cruise_time_s):
    """Lesson 4. Watt-hours one quadplane flight uses: hover plus cruise.

    TODO(learner): write it. Mind the seconds.
    """
    raise NotImplementedError("TODO(learner): Lesson 4")
