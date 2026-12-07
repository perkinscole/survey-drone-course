#!/usr/bin/env python3
"""Reveal the answer key for the Build Session B fault hunt.

    python3 reveal.py            prints how many faults are planted, nothing else
    python3 reveal.py --reveal   prints the key

The key is stored encoded so that you do not read it by accident while
browsing the folder. It is not a secret. Reveal it only after your findings
table is written.
"""

from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path

KEY_FILE = Path(__file__).resolve().parents[2] / "fault-hunt" / "answers.b64"


def load_key(path: Path = KEY_FILE) -> list[dict]:
    return json.loads(base64.b64decode(path.read_text(encoding="ascii")).decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--reveal", action="store_true", help="print the answer key")
    a = ap.parse_args()
    key = load_key()
    if not a.reveal:
        print(f"{len(key)} faults are planted in fault-hunt/briefing.md.")
        print("Write your findings table first, then run with --reveal.")
        return
    for item in key:
        print(f"Paragraph {item['paragraph']}: {item['kind']}")
        print(f"  Planted: {item['planted']}")
        print(f"  Check:   {item['check']}")
        print()


if __name__ == "__main__":
    main()
