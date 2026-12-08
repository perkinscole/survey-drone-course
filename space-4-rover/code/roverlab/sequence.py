"""The command sequence: what the ground sends and the rover obeys.

A sequence is a short text file, one command per line. The ground validates
it, runs it in the simulator, packs it into a few bytes and uplinks it. The
rover checks it again before it moves, because the link can damage it and
the ground can be wrong.

    SEQ 7              sequence number, 0 to 65535
    DRIVE 1.50         meters, negative is backward. Blind: no going around.
    TURN -90           degrees, positive is left
    GOTO 2.00 1.00     x and y of a waypoint in meters. The rover may go around hazards.
    WAIT 5             seconds
    SCAN 12            science: turn a full circle taking 12 range readings
    PHOTO              science: take one picture (needs the optional camera)
    SETPOSE 2.0 1.0 90 a position fix from the ground: x, y in meters, heading in degrees
    END

Units are fixed: meters, degrees, seconds. The validator is what catches a
plan written in centimeters.
"""

import binascii
import math
import struct
from dataclasses import dataclass

OPCODES = {"DRIVE": 1, "TURN": 2, "GOTO": 3, "WAIT": 4, "SCAN": 5, "PHOTO": 6, "SETPOSE": 7}
NAMES = {v: k for k, v in OPCODES.items()}
# What each value is multiplied by before it is packed as a whole number:
# 100 for meters (so centimeters), 10 for degrees and seconds (so tenths).
SCALES = {"DRIVE": (100,), "TURN": (10,), "GOTO": (100, 100), "WAIT": (10,), "SCAN": (1,), "PHOTO": (),
          "SETPOSE": (100, 100, 10)}
ARG_COUNT = {op: len(scales) for op, scales in SCALES.items()}
MAX_COMMANDS = 40


class SequenceError(ValueError):
    pass


@dataclass(frozen=True)
class Command:
    op: str
    args: tuple = ()

    def text(self):
        return " ".join([self.op] + [f"{a:g}" for a in self.args])


@dataclass(frozen=True)
class Sequence:
    seq_id: int
    commands: tuple

    def text(self):
        return "\n".join([f"SEQ {self.seq_id}"] + [c.text() for c in self.commands] + ["END"]) + "\n"


def parse(text):
    """Text to Sequence. Raises SequenceError with the line number."""
    seq_id, commands, ended = None, [], False
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if ended:
            raise SequenceError(f"line {n}: text after END")
        words = line.split()
        op = words[0].upper()
        if op == "SEQ":
            if seq_id is not None or commands or len(words) != 2 or not words[1].isdigit():
                raise SequenceError(f"line {n}: SEQ needs one whole number and comes first")
            seq_id = int(words[1])
        elif op == "END":
            ended = True
        elif op in OPCODES:
            if seq_id is None:
                raise SequenceError(f"line {n}: the first line must be SEQ and a number")
            try:
                args = tuple(float(w) for w in words[1:])
            except ValueError:
                raise SequenceError(f"line {n}: {op} takes numbers, got {words[1:]}") from None
            if len(args) != ARG_COUNT[op]:
                raise SequenceError(f"line {n}: {op} takes {ARG_COUNT[op]} value(s), got {len(args)}")
            commands.append(Command(op, args))
        else:
            raise SequenceError(f"line {n}: unknown command {words[0]!r}")
    if seq_id is None:
        raise SequenceError("no SEQ line")
    if not ended:
        raise SequenceError("no END line: the file may be cut short")
    return Sequence(seq_id, tuple(commands))


def validate(seq, cfg):
    """Returns a list of problems. An empty list means the sequence may be sent."""
    problems = []
    if not 0 <= seq.seq_id <= 65535:
        problems.append("sequence number must be 0 to 65535")
    if not seq.commands:
        problems.append("no commands")
    if len(seq.commands) > MAX_COMMANDS:
        problems.append(f"{len(seq.commands)} commands, limit {MAX_COMMANDS}")
    for i, c in enumerate(seq.commands, 1):
        a = c.args
        if c.op == "DRIVE" and abs(a[0]) > cfg.max_drive_m:
            problems.append(f"command {i}: DRIVE {a[0]:g} m is over the {cfg.max_drive_m:g} m limit. Centimeters by mistake?")
        elif c.op == "DRIVE" and abs(a[0]) < 0.01:
            problems.append(f"command {i}: DRIVE {a[0]:g} m is under 1 cm")
        elif c.op == "TURN" and abs(a[0]) > 360:
            problems.append(f"command {i}: TURN {a[0]:g} degrees is more than a full circle")
        elif c.op == "GOTO" and max(abs(a[0]), abs(a[1])) > cfg.max_site_m:
            problems.append(f"command {i}: GOTO {a[0]:g} {a[1]:g} is outside the {cfg.max_site_m:g} m site")
        elif c.op == "WAIT" and not 0 < a[0] <= cfg.max_wait_s:
            problems.append(f"command {i}: WAIT {a[0]:g} s is outside 0 to {cfg.max_wait_s:g} s")
        elif c.op == "SCAN" and not (a[0] == int(a[0]) and 4 <= a[0] <= 36):
            problems.append(f"command {i}: SCAN takes a whole number of readings from 4 to 36")
        elif c.op == "SETPOSE" and (max(abs(a[0]), abs(a[1])) > cfg.max_site_m or abs(a[2]) > 180):
            problems.append(f"command {i}: SETPOSE must be inside the site, heading -180 to 180 degrees")
    return problems


def crc16(data):
    """CRC-16/XMODEM. Two bytes that change if any bit of the data changes."""
    return binascii.crc_hqx(data, 0xFFFF)


def encode(seq):
    """Sequence to bytes: 'S', sequence number, count, then each command as
    one opcode byte and its values as signed 16 bit integers: distances in
    centimeters, angles in tenths of a degree, waits in tenths of a second.
    Ends with a two byte CRC."""
    out = bytearray(struct.pack(">cHB", b"S", seq.seq_id, len(seq.commands)))
    for c in seq.commands:
        out.append(OPCODES[c.op])
        for a, scale in zip(c.args, SCALES[c.op]):
            out += struct.pack(">h", int(round(a * scale)))
    out += struct.pack(">H", crc16(bytes(out)))
    return bytes(out)


def decode(data):
    """Bytes to Sequence. Raises SequenceError on any damage."""
    if len(data) < 6 or data[:1] != b"S":
        raise SequenceError("not a sequence")
    if struct.unpack(">H", data[-2:])[0] != crc16(data[:-2]):
        raise SequenceError("checksum mismatch: the sequence was damaged on the way")
    _, seq_id, count = struct.unpack(">cHB", data[:4])
    pos, commands = 4, []
    try:
        for _ in range(count):
            op = NAMES[data[pos]]
            pos += 1
            args = []
            for scale in SCALES[op]:
                args.append(struct.unpack(">h", data[pos:pos + 2])[0] / scale)
                pos += 2
            commands.append(Command(op, tuple(args)))
    except (KeyError, struct.error, IndexError):
        raise SequenceError("sequence body does not parse") from None
    if pos != len(data) - 2:
        raise SequenceError("sequence has extra bytes")
    return Sequence(seq_id, tuple(commands))


def estimate_seconds(seq, cfg):
    """Rough time for each command, used for the timeout monitor and the sol
    power budget. GOTO is measured from the previous GOTO or the origin, so
    this is only as good as the plan is simple."""
    speed = cfg.max_speed_m_s * cfg.drive_command
    turn_rate = 2.0 * speed / cfg.track_width_m * cfg.turn_scrub  # radians per second
    out, last = [], (0.0, 0.0)
    for c in seq.commands:
        if c.op == "DRIVE":
            out.append(abs(c.args[0]) / speed + 1.0)
        elif c.op == "TURN":
            out.append(math.radians(abs(c.args[0])) / turn_rate + 1.0)
        elif c.op == "GOTO":
            leg = math.hypot(c.args[0] - last[0], c.args[1] - last[1])
            last = c.args
            out.append(leg / speed + math.pi / turn_rate + 3.0)
        elif c.op == "WAIT":
            out.append(c.args[0])
        elif c.op == "SCAN":
            out.append(2.0 * math.pi / turn_rate + c.args[0] * 0.5 + 2.0)
        else:
            out.append(3.0)
    return out
