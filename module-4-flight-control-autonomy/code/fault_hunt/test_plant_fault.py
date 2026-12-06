import random

from fault_hunt import plant_fault as pf

BASE = """#NOTE: test file
FRAME_CLASS,1
FRAME_TYPE,1
FS_THR_ENABLE,1
SERIAL2_BAUD,921
RC1_REVERSED,0
FENCE_ENABLE,1
BATT_LOW_VOLT,14.4
"""


def test_exactly_one_parameter_changes(tmp_path):
    base = tmp_path / "base.param"
    base.write_text(BASE)
    for seed in range(20):
        out = tmp_path / f"f{seed}.param"
        ans = pf.plant(str(base), str(out), random.Random(seed))
        d = pf.diff(str(base), str(out))
        assert len(d) == 1
        assert d[0] == (ans["parameter"], ans["baseline"], ans["planted"])
        assert pf.reveal(str(out) + ".answer") == ans
        assert ans["parameter"] not in open(str(out) + ".answer").read()   # not readable at a glance


def test_only_parameters_in_the_file_are_used(tmp_path):
    base = tmp_path / "base.param"
    base.write_text("FRAME_CLASS,1\nFS_THR_ENABLE,1\n")
    for seed in range(10):
        ans = pf.plant(str(base), str(tmp_path / "o.param"), random.Random(seed))
        assert ans["parameter"] == "FS_THR_ENABLE"


def test_mavproxy_format(tmp_path):
    base = tmp_path / "base.parm"
    base.write_text("FRAME_TYPE 1\nSERIAL2_BAUD 921\n")
    out = tmp_path / "o.parm"
    pf.plant(str(base), str(out), random.Random(1))
    assert len(pf.diff(str(base), str(out))) == 1
    assert "," not in out.read_text()


def test_diff_identical_is_empty(tmp_path):
    base = tmp_path / "base.param"
    base.write_text(BASE)
    assert pf.diff(str(base), str(base)) == []
