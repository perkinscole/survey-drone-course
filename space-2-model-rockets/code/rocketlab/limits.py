"""Where a model rocket ends and a high power rocket begins.

Sources, read on 2026-12-08:

- 14 CFR 101.22, 101.25, 101.27 and 101.29, through the eCFR API. Confirmed.
- NAR Model Rocket Safety Code, in a reprint marked "Revision of August
  2012": rule 7 (size) and the launch site table. Confirmed in the reprint
  only, not on nar.org.
- The high power triggers of NFPA 1127 as NAR's own page lists them. Read as
  a web search summary only. See ../../TO-VERIFY.md.

This file does arithmetic. It is not legal advice, and the club's range
safety officer decides what flies.
"""

CLASS_1_MAX_PROPELLANT_G = 125.0      # 14 CFR 101.22(a)(1)
CLASS_1_MAX_LIFTOFF_G = 1500.0        # 14 CFR 101.22(a)(5)
NAR_MODEL_MAX_IMPULSE_NS = 320.0      # safety code rule 7, all motors together
MODEL_MOTOR_MAX_IMPULSE_NS = 160.0    # one motor. Search summary only
MODEL_MOTOR_MAX_AVG_THRUST_N = 80.0   # one motor. Search summary only
CLASS_2_MAX_IMPULSE_NS = 40960.0      # 14 CFR 101.22(b)

# NAR Model Rocket Safety Code launch site table: (up to this installed total
# impulse in N s, equivalent motor type, minimum site dimension in feet).
SITE_TABLE = [
    (1.25, "1/4A, 1/2A", 50),
    (2.50, "A", 100),
    (5.00, "B", 200),
    (10.00, "C", 400),
    (20.00, "D", 500),
    (40.00, "E", 1000),
    (80.00, "F", 1000),
    (160.00, "G", 1000),
    (320.00, "Two Gs", 1500),
]
FT = 0.3048


def site_dimension(total_impulse_ns):
    """(equivalent motor type, minimum site dimension in feet, the same in metres).

    Uses the total impulse of every motor installed, all stages together.
    Returns None above 320 N s: that is not a model rocket.
    """
    if total_impulse_ns <= 0:
        raise ValueError("total impulse must be positive")
    for top, kind, feet in SITE_TABLE:
        if total_impulse_ns <= top:
            return kind, feet, feet * FT
    return None


def classify(liftoff_g, propellant_g, total_impulse_ns, largest_motor_impulse_ns=None,
             largest_motor_avg_thrust_n=None):
    """Which side of the line a rocket is on, and every limit it crosses.

    Returns (is_model_rocket, list of sentences). The materials rules
    (paper, wood or breakable plastic, no substantial metal, slow-burning
    propellant) cannot be checked by arithmetic: they are yours to keep.
    """
    over = []
    if propellant_g > CLASS_1_MAX_PROPELLANT_G:
        over.append("propellant %.1f g is over 125 g: not FAA Class 1 (14 CFR 101.22)" % propellant_g)
    if liftoff_g > CLASS_1_MAX_LIFTOFF_G:
        over.append("liftoff mass %.0f g is over 1,500 g: not FAA Class 1 (14 CFR 101.22)" % liftoff_g)
    if total_impulse_ns > NAR_MODEL_MAX_IMPULSE_NS:
        over.append("total impulse %.0f N s is over 320 N s: outside the NAR Model Rocket Safety Code"
                    % total_impulse_ns)
    if largest_motor_impulse_ns is not None and largest_motor_impulse_ns > MODEL_MOTOR_MAX_IMPULSE_NS:
        over.append("one motor of %.0f N s is over 160 N s: a high power motor" % largest_motor_impulse_ns)
    if largest_motor_avg_thrust_n is not None and largest_motor_avg_thrust_n > MODEL_MOTOR_MAX_AVG_THRUST_N:
        over.append("one motor averaging %.0f N is over 80 N: a high power motor" % largest_motor_avg_thrust_n)
    return (not over), over


def propellant_headroom_g(propellant_g):
    """Grams of propellant left before the 125 g line. Negative means over it."""
    return CLASS_1_MAX_PROPELLANT_G - propellant_g
