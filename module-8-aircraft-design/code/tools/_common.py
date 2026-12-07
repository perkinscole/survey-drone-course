"""Shared helpers for the Module 8 command line tools."""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
if CODE not in sys.path:
    sys.path.insert(0, CODE)

MY_NUMBERS = os.path.join(CODE, "my_numbers.json")
GUESSES = os.path.join(CODE, "data", "numbers_course_guesses.json")
# Your own file if you have made it, otherwise the course guesses.
DEFAULT_NUMBERS = MY_NUMBERS if os.path.exists(MY_NUMBERS) else GUESSES


def load_numbers(path=DEFAULT_NUMBERS):
    """Read my_numbers.json. Returns (values, names of entries not yet measured)."""
    with open(path) as handle:
        raw = json.load(handle)
    values = {key: entry["value"] for key, entry in raw.items()}
    unmeasured = [key for key, entry in raw.items() if not entry.get("measured")]
    return values, unmeasured


def warn_unmeasured(unmeasured):
    if unmeasured:
        return ("NOTE: these inputs are still course guesses, not your measurements: %s.\n"
                "Copy data/numbers_course_guesses.json to my_numbers.json, put your own values in,\n"
                "and set \"measured\": true on each one you replace." % ", ".join(unmeasured))
    return "All inputs are marked as measured."
