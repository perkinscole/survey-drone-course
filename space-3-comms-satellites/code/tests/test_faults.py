import io
import random
from types import SimpleNamespace

import pytest

import plant_fault
from commslab import faults

BASE = {"preset": "LONG_FAST", "channel_url": "https://meshtastic.org/e/#CgMSAQESBggBQANIAQ",
        "nodes": {"A": {"role": "CLIENT"}, "B": {"role": "CLIENT"}, "M": {"role": "CLIENT"}}}


def test_no_fault_touches_power_or_leaves_the_us_band():
    for f in faults.FAULTS.values():
        joined = " ".join(f.args)
        assert "tx_power" not in joined and "override" not in joined
        if "lora.region" in joined:
            assert joined.endswith("UNSET")


def test_choose_uses_different_nodes_and_mutes_only_the_relay():
    for seed in range(200):
        plan = faults.choose(BASE, 2, random.Random(seed))
        assert len({node for _, node in plan}) == 2 and len({key for key, _ in plan}) == 2
        for key, node in plan:
            assert node in faults.FAULTS[key].nodes
            if key == "relay_muted":
                assert node == "M"
    with pytest.raises(ValueError):
        faults.choose(BASE, 4, random.Random(0))


def test_seal_hides_and_unseal_restores():
    plan = [("tx_off", "A"), ("relay_muted", "M")]
    sealed = faults.seal(plan)
    assert "tx_off" not in sealed and faults.unseal(sealed) == plan


def test_restore_commands_put_back_every_setting_a_fault_can_change():
    text = " ".join(" ".join(a) for a in faults.restore_args(BASE, "M"))
    for needle in ("lora.region US", "--seturl https://meshtastic.org/e/#", "lora.modem_preset LONG_FAST",
                   "lora.tx_enabled true", "device.role CLIENT"):
        assert needle in text


def test_validate_baseline():
    faults.validate_baseline(BASE)
    for bad in ({}, {**BASE, "channel_url": "LongFast"}, {**BASE, "nodes": {}}):
        with pytest.raises(ValueError):
            faults.validate_baseline(bad)


def test_plant_reveal_restore_with_a_fake_command_runner(tmp_path):
    calls = []

    def runner(cmd, **kwargs):
        calls.append(cmd)
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    sealed = str(tmp_path / "sealed")
    out = io.StringIO()
    assert plant_fault.plant(BASE, 2, random.Random(3), "/dev/ttyACM0", runner, lambda _: "", out, sealed) == 0
    assert len(calls) == 3 and all(c[:3] == ["meshtastic", "--port", "/dev/ttyACM0"] for c in calls)
    assert sum(1 for c in calls if c[3:] == ["--get", "lora.region"]) == 1  # the healthy node is touched too
    assert plant_fault.plant(BASE, 1, random.Random(3), None, runner, lambda _: "", out, sealed) == 1  # already planted

    shown = io.StringIO()
    assert plant_fault.reveal(shown, sealed) == 0
    assert len(shown.getvalue().splitlines()) == 2

    calls.clear()
    assert plant_fault.restore(BASE, None, runner, lambda _: "", out, sealed) == 0
    assert len(calls) == 9 and calls[0][:2] == ["meshtastic", "--seturl"]
    assert calls[1][1:4] == ["--set", "lora.region", "US"] and calls[2][1:] == ["--set", "device.role", "CLIENT"]
    assert plant_fault.reveal(io.StringIO(), sealed) == 1  # nothing left


def test_restore_reports_a_failed_command(tmp_path):
    runner = lambda cmd, **k: SimpleNamespace(returncode=1, stdout="", stderr="no device")
    assert plant_fault.restore(BASE, None, runner, lambda _: "", io.StringIO(), str(tmp_path / "s")) == 1
