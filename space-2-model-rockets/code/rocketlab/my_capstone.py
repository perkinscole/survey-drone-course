"""Your capstone record. Every flight of the capstone goes here, in order.

The progression has five gates. A gate opens only when the one before it is
closed, and a gate closes on flights, not on intentions. Check where you are with:

    python3 tools/progression.py

One dict per flight, for example:

    {"date": "2027-05-15", "club": "the club's name", "rso_approved": True,
     "motors": ["B6-0", "A8-5"],       every motor installed
     "lit_first_press": 1,             motors on the pad that lit at the first press of the button
     "pad_motors": 1,                  motors on the pad
     "staged_motors": 1,               upper stage motors that should have been lit in flight
     "staged_lit": 1,                  how many of those lit
     "predicted_m": 205.0, "measured_m": 188.0,
     "all_pieces_recovered": True, "damage": "none"}
"""

FLIGHTS = {
    1: [],  # TODO(learner): your own single motor design (Build Session B)
    2: [],  # TODO(learner): a commercial two-stage kit, built and flown to its instructions
    3: [],  # TODO(learner): a three motor cluster
    4: [],  # TODO(learner): the pathfinder, your own two-stage with a clustered booster
    5: [],  # TODO(learner): the ten motor rocket
}

# Capstone 3: your written trade study.
TRADE_STUDY_FILE = None       # TODO(learner): path to your filled in trade study
CHOSEN_STACK_FILE = None      # TODO(learner): path to the stack file of the design you chose
MENTOR_NAME = None            # TODO(learner): the club member who agreed to mentor the capstone
