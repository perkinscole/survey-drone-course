"""The answer key for the Build Session B design review.

Do not open this file until your five slips are written. tools/review_key.py
prints it for you.
"""

# design number -> (check id the fault must trip, what was changed, what would have happened)
KEY = {
    1: ("ejection-speed",
        "The motor is a C6-3. Burnout to peak is about 6 s, so a 3 s delay fires the ejection charge while the "
        "rocket is still climbing at over 30 m/s.",
        "The parachute opens at high speed. Expect a torn canopy, a snapped shock cord or a body tube split by the cord."),
    2: (None,
        "Nothing. This is the control: a sound design.",
        "A review that finds a fault in every design is not a review."),
    3: ("stability",
        "The fins were cut down to a 14 mm span. The center of pressure moved forward to about 171 mm, ahead of the "
        "center of gravity at about 204 mm.",
        "The rocket tumbles or loops as soon as it leaves the rod. It must not fly."),
    4: ("descent-fast",
        "The parachute is 120 mm across in place of 300 mm. Area falls with the square of diameter, so the descent "
        "rate rises from about 3.8 to about 9.4 m/s.",
        "It lands like a fall from about 4.5 m. Expect broken fins."),
    5: ("slow-off-rod",
        "An 85 g payload bay was added and the motor is an A8-3. Liftoff mass is about 141 g.",
        "It leaves the rod at about 7 m/s, peaks near 9 m and is back on the ground before the ejection charge fires. "
        "The large margin and the late ejection are symptoms of the same cause: too much mass for this motor. "
        "Once you fill in the maker's maximum liftoff weight for an A8-3, that check fails as well."),
}
