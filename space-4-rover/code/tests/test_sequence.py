import pytest

from roverlab.config import RoverConfig
from roverlab.sequence import (Command, Sequence, SequenceError, decode, encode,
                               estimate_seconds, parse, validate)

TEXT = "SEQ 7\n# out and back\nDRIVE 1.50\nTURN -90   # right\nGOTO 2 1\nWAIT 5\nSCAN 12\nPHOTO\nEND\n"


def test_parse_and_text_round_trip():
    seq = parse(TEXT)
    assert seq.seq_id == 7 and len(seq.commands) == 6
    assert seq.commands[1] == Command("TURN", (-90.0,))
    assert parse(seq.text()) == seq


@pytest.mark.parametrize("bad, why", [
    ("DRIVE 1\nEND\n", "SEQ"),
    ("SEQ 1\nDRIVE 1\n", "END"),
    ("SEQ 1\nDRIVE\nEND\n", "takes 1"),
    ("SEQ 1\nDRIVE one\nEND\n", "numbers"),
    ("SEQ 1\nFLY 3\nEND\n", "unknown"),
    ("SEQ 1\nEND\nDRIVE 1\n", "after END"),
])
def test_parse_rejects(bad, why):
    with pytest.raises(SequenceError, match=why):
        parse(bad)


def test_validator_catches_a_plan_written_in_centimeters():
    cfg = RoverConfig()
    problems = validate(parse("SEQ 3\nDRIVE 150\nTURN 90\nDRIVE 100\nEND\n"), cfg)
    assert len(problems) == 2 and "Centimeters" in problems[0]
    assert validate(parse(TEXT), cfg) == []


def test_validator_cannot_catch_radians():
    # TURN 1.57 is a legal 1.57 degree turn. Only the simulator shows it is wrong.
    assert validate(parse("SEQ 5\nDRIVE 1\nTURN 1.57\nDRIVE 1\nEND\n"), RoverConfig()) == []


def test_validator_limits():
    cfg = RoverConfig()
    for line in ("TURN 400", "GOTO 50 0", "WAIT 0", "WAIT 9999", "SCAN 3", "SCAN 12.5", "DRIVE 0.001"):
        assert validate(parse(f"SEQ 1\n{line}\nEND\n"), cfg), line
    assert validate(Sequence(1, ()), cfg) == ["no commands"]


def test_encode_is_small_and_round_trips():
    seq = parse(TEXT)
    data = encode(seq)
    assert len(data) == 4 + (3 + 3 + 5 + 3 + 3 + 1) + 2 == 24
    assert len(data) < len(TEXT) / 3
    assert decode(data) == seq


def test_any_flipped_bit_is_caught():
    data = bytearray(encode(parse(TEXT)))
    for i in range(len(data)):
        damaged = bytearray(data)
        damaged[i] ^= 0x04
        with pytest.raises(SequenceError):
            decode(bytes(damaged))
    with pytest.raises(SequenceError):
        decode(bytes(data[:-3]))


def test_estimate_gives_one_time_per_command():
    seq = parse(TEXT)
    est = estimate_seconds(seq, RoverConfig())
    assert len(est) == 6 and est[3] == 5.0 and all(e > 0 for e in est)


def test_setpose_round_trips_and_moves_only_the_estimate():
    from roverlab.executive import Executive
    from roverlab.sim import SimRover
    cfg = RoverConfig()
    seq = parse("SEQ 9\nSETPOSE 2.5 -1.25 90\nDRIVE 0.5\nEND\n")
    assert decode(encode(seq)) == seq and validate(seq, cfg) == []
    assert validate(parse("SEQ 9\nSETPOSE 2 1 270\nEND\n"), cfg)
    hw = SimRover(cfg)
    r = Executive(hw, cfg).run(seq)
    assert abs(r.pose.x - 2.5) < 0.03 and abs(r.pose.y - (-1.25 + 0.5)) < 0.05
    assert abs(hw.truth_pose().y) < 0.05 or abs(hw.truth_pose().x - 0.5) < 0.1
