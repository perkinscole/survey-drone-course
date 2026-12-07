"""Put counts from different sources on one scale. (Module 11, Lesson 2)

Two reports that count "the same thing" over different periods cannot be
compared until both are turned into a rate. Standard library only.
"""

from __future__ import annotations

from datetime import date


def months_between(start: date, end: date) -> float:
    """Length of a period in months, counting both end days, using 30.44 days per month."""
    if end < start:
        raise ValueError("end is before start")
    return ((end - start).days + 1) / 30.44


def per_month(count: float, months: float) -> float:
    """Average events per month."""
    if months <= 0:
        raise ValueError("months must be positive")
    return count / months


def ratio(a: float, b: float) -> float:
    """How many times larger a is than b."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def percent_increase(old: float, new: float) -> float:
    """Percent increase from old to new. 100 means doubled."""
    if old <= 0:
        raise ValueError("old must be positive")
    return (new - old) / old * 100.0


def factor_from_percent_increase(pct: float) -> float:
    """A 445% increase means the new value is 5.45 times the old one."""
    return 1.0 + pct / 100.0
