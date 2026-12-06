import os
import random

import plant_fault

ENV = """# test settings
PAYLOAD_DEVICE=/dev/serial0
PAYLOAD_BAUD=921600
PAYLOAD_TIME_SOURCE=gps
PAYLOAD_TRIGGER_DISTANCE_M=10.50
PAYLOAD_OUT={out}
"""


def make_env(tmp_path):
    env = tmp_path / "payload-logger.env"
    env.write_text(ENV.format(out=tmp_path / "data"))
    return str(env)


def test_plant_reveal_restore(tmp_path, capsys):
    env = make_env(tmp_path)
    before = open(env).read()
    names = ["baud", "device", "trigger", "time", "exposure"]   # not disk: keep the test machine's disk alone
    assert plant_fault.plant(env, 2, seed=7, allowed=names) == 0
    after = plant_fault.read_env(env)
    changed = [k for k, v in plant_fault.read_env(env + ".before-faults").items() if after.get(k) != v]
    added = [k for k in after if k not in plant_fault.read_env(env + ".before-faults")]
    assert len(changed) + len(added) == 2
    sealed = open(env + ".sealed-answer").read()
    assert "PAYLOAD" not in sealed                              # not readable at a glance
    assert plant_fault.plant(env, 1, seed=1, allowed=names) == 1   # refuses to stack
    capsys.readouterr()
    assert plant_fault.reveal(env) == 0
    assert capsys.readouterr().out.count("PAYLOAD_") == 2
    assert plant_fault.restore(env) == 0
    assert open(env).read() == before
    assert not os.path.exists(env + ".sealed-answer")


def test_never_picks_both_link_faults():
    for seed in range(200):
        picked = plant_fault.choose(3, random.Random(seed), sorted(plant_fault.FAULTS))
        assert len(picked) == 3
        assert not {"baud", "device"} <= set(picked)


def test_choice_varies():
    seen = {tuple(sorted(plant_fault.choose(2, random.Random(s), sorted(plant_fault.FAULTS)))) for s in range(50)}
    assert len(seen) > 5
