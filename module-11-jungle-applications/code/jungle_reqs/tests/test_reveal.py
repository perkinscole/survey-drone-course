import re
from pathlib import Path

from jungle_reqs import reveal

BRIEFING = Path(__file__).resolve().parents[3] / "fault-hunt" / "briefing.md"


def test_key_loads_and_has_eight_faults():
    key = reveal.load_key()
    assert len(key) == 8
    for item in key:
        assert set(item) == {"paragraph", "kind", "planted", "check"}


def test_every_fault_points_at_a_real_paragraph():
    text = BRIEFING.read_text(encoding="utf-8")
    numbered = {int(n) for n in re.findall(r"^\*\*(\d+)\. ", text, flags=re.M)}
    assert numbered == set(range(1, 13))
    assert {item["paragraph"] for item in reveal.load_key()} <= numbered
