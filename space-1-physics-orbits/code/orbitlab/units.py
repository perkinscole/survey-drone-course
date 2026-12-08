"""Check an equation by its units.

A Unit is a set of powers of meter, kilogram and second. Multiply and divide
them the way you would on paper. If both sides of an equation do not come out
as the same Unit, the equation is wrong, whatever the numbers say.

    >>> from orbitlab.units import M, S, KG
    >>> g = M / S**2
    >>> ((M / g) ** 0.5) == S      # the pendulum formula gives seconds
    True
"""


class Unit:
    def __init__(self, m=0, kg=0, s=0):
        self.powers = (float(m), float(kg), float(s))

    def __mul__(self, other):
        return Unit(*(a + b for a, b in zip(self.powers, other.powers)))

    def __truediv__(self, other):
        return Unit(*(a - b for a, b in zip(self.powers, other.powers)))

    def __pow__(self, n):
        return Unit(*(a * n for a in self.powers))

    def __eq__(self, other):
        return all(abs(a - b) < 1e-9 for a, b in zip(self.powers, other.powers))

    def __hash__(self):
        return hash(tuple(round(a, 9) for a in self.powers))

    def __repr__(self):
        parts = []
        for name, p in zip(("m", "kg", "s"), self.powers):
            if abs(p) < 1e-9:
                continue
            parts.append(name if abs(p - 1) < 1e-9 else "%s^%g" % (name, p))
        return " ".join(parts) or "no unit"


NONE = Unit()
M = Unit(m=1)
KG = Unit(kg=1)
S = Unit(s=1)

SPEED = M / S
ACCEL = M / S**2
NEWTON = KG * M / S**2          # force
JOULE = NEWTON * M              # energy and work
WATT = JOULE / S                # power
MOMENTUM = KG * M / S           # the same unit as impulse, N s
MU = M**3 / S**2                # gravitational parameter
G_UNIT = NEWTON * M**2 / KG**2  # the gravitational constant


def same(a, b):
    """True if two Units are the same. Use it as: assert same(left_side, right_side)."""
    return a == b
