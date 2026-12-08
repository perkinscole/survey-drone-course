"""The capstone's five gates. Each must be flown and logged before the next opens."""

from . import cluster

GATES = {
    1: ("Your own single motor design", 1),
    2: ("A commercial two-stage kit", 2),
    3: ("A three motor cluster", 2),
    4: ("The pathfinder: your own two-stage with a clustered booster", 2),
    5: ("The ten motor rocket", 1),
}


def counts(flight):
    """A flight closes part of a gate only if it went as planned and was measured."""
    return bool(flight.get("rso_approved") and flight.get("all_pieces_recovered")
                and flight.get("predicted_m") and flight.get("measured_m")
                and flight.get("lit_first_press") == flight.get("pad_motors")
                and flight.get("staged_lit", 0) == flight.get("staged_motors", 0))


def status(flights):
    """One row per gate: (number, name, good flights, needed, 'closed' / 'open' / 'locked')."""
    rows, previous_closed = [], True
    for n, (name, need) in GATES.items():
        good = sum(1 for f in flights.get(n, []) if counts(f))
        state = "closed" if (good >= need and previous_closed) else ("open" if previous_closed else "locked")
        rows.append((n, name, good, need, state))
        previous_closed = state == "closed"
    return rows


def ignition_record(flights):
    """(pad motors tried, pad failures, staging ignitions tried, staging failures) over every logged flight."""
    pad = pad_fail = stg = stg_fail = 0
    for fl in flights.values():
        for f in fl:
            pad += f.get("pad_motors", 0)
            pad_fail += f.get("pad_motors", 0) - f.get("lit_first_press", 0)
            stg += f.get("staged_motors", 0)
            stg_fail += f.get("staged_motors", 0) - f.get("staged_lit", 0)
    return pad, pad_fail, stg, stg_fail


def planning_reliability(trials, failures):
    """The per motor chance of lighting to plan with: one minus the 95% bound on the failure rate."""
    if trials < 1:
        return None
    return 1.0 - cluster.failure_rate_upper_bound(trials, failures)
