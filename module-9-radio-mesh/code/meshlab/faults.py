"""The mesh faults of Build Session B, as data.

Every fault here is safe to plant: none transmits without an antenna, none
raises power, none moves a node off the US band. "Antenna left off" is in
the session as a described fault only and is deliberately not in this list.

Each fault is a list of meshtastic command line arguments. The commands
come from the Meshtastic documentation (LoRa, Device and Channel
configuration pages, Python CLI usage page). They were not run on real
nodes while this module was written.
"""

from __future__ import annotations

import base64
import json
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Fault:
    key: str
    args: tuple[str, ...]
    nodes: tuple[str, ...]      # which node names it may be planted on
    what: str                   # shown only at reveal


FAULTS = {
    "region_unset": Fault("region_unset", ("--set", "lora.region", "UNSET"), ("A", "B", "M"),
                          "lora.region is UNSET. The documentation says a node with no region does not transmit."),
    "wrong_key": Fault("wrong_key", ("--ch-index", "0", "--ch-set", "psk", "random"), ("A", "B"),
                       "The primary channel has a new random key. This node and the others can no longer read each other's channel traffic: positions, notices and acknowledgments."),
    "preset_mismatch": Fault("preset_mismatch", ("--set", "lora.modem_preset", "MEDIUM_FAST"), ("A", "B", "M"),
                             "lora.modem_preset is MEDIUM_FAST. Nodes only hear each other when they share a preset."),
    "relay_muted": Fault("relay_muted", ("--set", "device.role", "CLIENT_MUTE"), ("M",),
                         "The relay's role is CLIENT_MUTE, which never repeats packets from other nodes."),
    "tx_off": Fault("tx_off", ("--set", "lora.tx_enabled", "false"), ("A", "B", "M"),
                    "lora.tx_enabled is false. The node hears everything and says nothing."),
}


def restore_args(baseline: dict, node: str) -> list[list[str]]:
    """Commands that put one node back to the baseline, whatever was planted."""
    role = baseline["nodes"][node].get("role", "CLIENT")
    # One configuration section per command: the CLI help says --set can be less
    # reliable across sections. The URL carries the channels and the whole LoRa
    # configuration as it was when you saved it.
    return [
        ["--seturl", baseline["channel_url"]],
        ["--set", "lora.region", "US", "--set", "lora.modem_preset", baseline["preset"],
         "--set", "lora.tx_enabled", "true"],
        ["--set", "device.role", role],
    ]


def choose(baseline: dict, count: int, rng: random.Random) -> list[tuple[str, str]]:
    """Pick count different faults, each on a different node. Returns (fault key, node name)."""
    nodes = list(baseline["nodes"])
    keys = [k for k, f in FAULTS.items() if any(n in nodes for n in f.nodes)]
    if count < 1 or count > min(len(keys), len(nodes)):
        raise ValueError("count must be between 1 and the number of nodes")
    for _ in range(1000):
        picked = rng.sample(keys, count)
        used: set[str] = set()
        plan = []
        for key in picked:
            free = [n for n in FAULTS[key].nodes if n in nodes and n not in used]
            if not free:
                break
            node = rng.choice(free)
            used.add(node)
            plan.append((key, node))
        else:
            return plan
    raise RuntimeError("could not place the faults on different nodes")


def seal(plan: list[tuple[str, str]]) -> str:
    """Hide the plan from a casual glance at the file. Not a secret, only a blindfold."""
    return base64.b64encode(json.dumps(plan).encode()).decode()


def unseal(text: str) -> list[tuple[str, str]]:
    return [tuple(item) for item in json.loads(base64.b64decode(text.encode()).decode())]


def validate_baseline(baseline: dict) -> None:
    for key in ("preset", "channel_url", "nodes"):
        if key not in baseline:
            raise ValueError(f"baseline is missing {key!r}")
    if not baseline["channel_url"].startswith("https://meshtastic.org/e/"):
        raise ValueError("channel_url should be the https://meshtastic.org/e/... line that 'meshtastic --info' prints")
    if not baseline["nodes"]:
        raise ValueError("baseline lists no nodes")
