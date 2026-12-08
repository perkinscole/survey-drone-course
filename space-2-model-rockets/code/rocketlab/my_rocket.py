"""Your numbers. Every TODO(learner) in the module is in this file or in exercises/.

Measure, then type. Leave a value as None until you have measured it.
Lengths in millimetres from the nose tip, masses in grams.
Check your entries with:  LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
"""

# --- Lesson 1: the kit, built to its instructions -------------------------
KIT_NAME = None                 # TODO(learner): the name printed on the package
KIT_MASS_NO_MOTOR_G = None      # TODO(learner): ready to fly (parachute, wadding), no motor, on the 0.1 g scale
KIT_LENGTH_MM = None            # TODO(learner): nose tip to the back of the body tube
KIT_DIAMETER_MM = None          # TODO(learner): body tube outside diameter (circumference / 3.1416)
KIT_CG_NO_MOTOR_MM = None       # TODO(learner): balance point with no motor
KIT_CG_LOADED_MM = None         # TODO(learner): balance point with the heaviest motor the kit allows
KIT_MOTORS_ALLOWED = []         # TODO(learner): the list printed on the package, for example ["A8-3", "B6-4"]
MOTOR_WEIGHED_G = {}            # TODO(learner): your own weighings, for example {"A8-3": 16.2}
MAKER_MAX_LIFTOFF_G = {}        # TODO(learner): from the maker's engine chart, for example {"A8-3": ...}

# --- Lesson 2: the kit's shape, for the Barrowman equations ----------------
KIT_NOSE_SHAPE = None           # TODO(learner): "ogive", "cone" or "parabola"
KIT_NOSE_LENGTH_MM = None       # TODO(learner): the part of the nose you can see
KIT_FIN_COUNT = None            # TODO(learner): 3 or 4
KIT_FIN_ROOT_MM = None          # TODO(learner)
KIT_FIN_TIP_MM = None           # TODO(learner)
KIT_FIN_SPAN_MM = None          # TODO(learner): body surface out to the tip
KIT_FIN_SWEEP_MM = None         # TODO(learner): how far the tip's front edge is behind the root's
KIT_FIN_LE_FROM_NOSE_MM = None  # TODO(learner): nose tip to the front of the root chord

# --- Build Session A: the first flights ------------------------------------
ROD_LENGTH_M = None             # TODO(learner): measured length of the launch rod above the blast deflector
FLIGHTS = []                    # TODO(learner): one dict per flight, for example
#   {"motor": "A8-3", "predicted_m": 62.0, "altimeter_m": 55.0, "tracked_m": None,
#    "pressure_hpa": 1012.0, "temperature_c": 14.0}
KIT_CD_FITTED = None            # TODO(learner): from tools/fit_cd.py
