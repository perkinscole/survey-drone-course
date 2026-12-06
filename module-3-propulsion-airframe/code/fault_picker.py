#!/usr/bin/env python3
"""Pick the faults for Build Session B and seal the answer.

You work alone, so you cannot be surprised by a fault you chose. This
script does the choosing. It shows the planting cards one at a time, then
writes the answer to a file you do not open until the hunt is over. A
decoy card tells you to open a location and close it again unchanged, so
that a handled part is not proof of a fault.

  python3 fault_picker.py plant            pick, show cards, write the sealed answer
  python3 fault_picker.py reveal           print the answer after the hunt

The answer file is base64 text, enough to stop you reading it by accident.
"""

import argparse
import base64
import json
import random
import sys

ANSWER_FILE = "fault_answer.sealed"
MOTORS = [1, 2, 3, 4]

# Every fault is reversible, needs no power to plant and damages nothing.
# "needs" names what your build must have for the card to be usable.
FAULTS = [
    {"id": "signal-swap",
     "plant": "At the Pixhawk, swap the ESC signal leads (W9) of motor {m} and motor {n}.",
     "restore": "Put the W9 leads of motors {m} and {n} back on their own outputs. Repeat the motor order test."},
    {"id": "phase-swap",
     "needs": "bullet connectors between ESC and motor",
     "plant": "On motor {m}, swap any two of the three motor phase wires at the bullet connectors.",
     "restore": "Swap the same two phase wires on motor {m} back. Repeat the direction test."},
    {"id": "wrong-prop",
     "needs": "a prop hub that physically fits the wrong motor (the kit hubs twist on by thread, so it may not)",
     "plant": "Battery disconnected. Fit a propeller of the wrong rotation on motor {m}.",
     "restore": "Battery disconnected. Remove the propeller from motor {m}. Props stay off."},
    {"id": "loose-arm",
     "plant": "On the arm of motor {m}, back one arm locknut off by one full turn.",
     "restore": "Tighten the arm locknut on arm {m} and renew its witness mark."},
    {"id": "loose-gear",
     "plant": "Loosen one landing gear clamp screw by one full turn. Choose the side by coin toss.",
     "restore": "Tighten the landing gear clamp screw and renew its witness mark."},
    {"id": "loose-pod",
     "plant": "Remove one payload pod mounting screw and put it in the parts tray.",
     "restore": "Refit the pod mounting screw with thread locker if the joint is metal to metal."},
    {"id": "cracked-print",
     "needs": "the cracked spare pod clamp cap from Lesson 4",
     "plant": "Swap the pod clamp cap nearest motor {m} for the cracked spare cap from Lesson 4.",
     "restore": "Refit the good cap near motor {m} with its locknuts and witness marks. Put the cracked cap in the reject bag."},
    {"id": "gps-arrow",
     "plant": "Turn the GPS on its mast so its arrow points 90 degrees away from the nose.",
     "restore": "Point the GPS arrow at the nose and tighten the mast."},
]

DECOY = {"id": "decoy",
         "plant": "DECOY. Loosen and retighten one motor mount screw on motor {m} to the same feel. Change nothing.",
         "restore": "Nothing to restore for the decoy on motor {m}."}


def pick(rng, available_ids, count):
    """Choose count faults from the available ones and fill in motor numbers."""
    pool = [f for f in FAULTS if f["id"] in available_ids]
    if count > len(pool):
        raise ValueError("asked for %d faults but only %d are available" % (count, len(pool)))
    chosen = rng.sample(pool, count)
    cards = []
    for fault in chosen + [DECOY]:
        m, n = rng.sample(MOTORS, 2)
        cards.append({
            "id": fault["id"],
            "plant": fault["plant"].format(m=m, n=n),
            "restore": fault["restore"].format(m=m, n=n),
        })
    rng.shuffle(cards)
    return cards


def seal(cards):
    return base64.b64encode(json.dumps(cards).encode("utf-8")).decode("ascii")


def unseal(text):
    return json.loads(base64.b64decode(text.encode("ascii")).decode("utf-8"))


def ask_available():
    available = []
    for fault in FAULTS:
        if "needs" in fault:
            answer = input("Does your build have %s? [y/n] " % fault["needs"]).strip().lower()
            if answer != "y":
                continue
        available.append(fault["id"])
    return available


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["plant", "reveal"])
    parser.add_argument("--seed", type=int, default=None, help="for tests only")
    args = parser.parse_args(argv)

    if args.command == "reveal":
        with open(ANSWER_FILE) as f:
            cards = unseal(f.read())
        for number, card in enumerate(cards, 1):
            print("%d. [%s] %s" % (number, card["id"], card["plant"]))
            print("   Restore: %s" % card["restore"])
        return 0

    rng = random.Random(args.seed)
    available = ask_available()
    count = min(rng.choice([2, 3]), len(available))
    cards = pick(rng, available, count)
    with open(ANSWER_FILE, "w") as f:
        f.write(seal(cards))
    print("\nBattery disconnected and in its box. Props off. Do each card, then press Enter.")
    print("You are not told how many cards are real.\n")
    for card in cards:
        input("Card: %s\n[Enter when done] " % card["plant"])
        print("\n" * 40)
    print("Planting finished. The answer is sealed in %s. Take a 10 minute break before the hunt." % ANSWER_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
