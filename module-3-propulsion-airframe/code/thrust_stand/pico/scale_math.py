"""Calibration arithmetic for the thrust stand. Runs on the Pico and on a laptop.

A load cell reading is a count. Two numbers turn counts into grams:

  offset            the count with no load (set by "tare")
  counts_per_gram   how many counts one gram adds (set by "cal")

  grams = (raw - offset) / counts_per_gram
"""


def counts_per_gram(raw_loaded, raw_empty, known_grams):
    if known_grams == 0:
        raise ValueError("known weight must not be zero")
    result = (raw_loaded - raw_empty) / known_grams
    if result == 0:
        raise ValueError("reading did not change. Is the weight on the load cell?")
    return result


def to_grams(raw, offset, cpg):
    return (raw - offset) / cpg


def parse_command(line):
    """Parse one command line from the laptop.

    "tare"       -> ("tare", None)
    "cal 500"    -> ("cal", 500.0)   a 500 g weight is hanging now
    "mark 30"    -> ("mark", 30.0)   rows from now on are the 30% throttle step
    anything else -> (None, None)
    """
    parts = line.strip().lower().split()
    if not parts:
        return (None, None)
    if parts[0] == "tare" and len(parts) == 1:
        return ("tare", None)
    if parts[0] in ("cal", "mark") and len(parts) == 2:
        try:
            return (parts[0], float(parts[1]))
        except ValueError:
            return (None, None)
    return (None, None)
