"""Unit tests for the pause, burst, resume logic. No MAVLink, no camera."""
from detector.state_machine import (Config, Log, PauseBurstResume, SafetyMonitor, SetMode,
                                    Snapshot, StartBurst, State)


def snap(mode="AUTO", armed=True, alt=60.0, speed=5.0, enabled=True, hb=0.2, volts=16.0):
    return Snapshot(mode, armed, alt, speed, enabled, hb, volts)


def kinds(actions, cls):
    return [a for a in actions if isinstance(a, cls)]


def to_survey(sm, t=0.0):
    sm.tick(t, snap())
    assert sm.state == State.SURVEY
    return sm


def run_to_burst(sm, t=1.0):
    acts = sm.tick(t, snap(), candidate=True)
    assert kinds(acts, SetMode) == [SetMode("BRAKE")]
    sm.tick(t + 0.5, snap(mode="BRAKE", speed=3.0))
    assert sm.state == State.SETTLING
    acts = sm.tick(t + 2.0, snap(mode="BRAKE", speed=0.2))
    assert kinds(acts, StartBurst) == [StartBurst(5, 1)]
    assert sm.state == State.BURST


def test_full_cycle_pause_burst_resume():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm)
    acts = sm.tick(6.0, snap(mode="BRAKE", speed=0.1), burst_done=True)
    assert kinds(acts, SetMode) == [SetMode("AUTO")]
    sm.tick(6.5, snap(mode="AUTO", speed=1.0))
    assert sm.state == State.COOLDOWN
    # same target seen again straight away: ignored
    assert kinds(sm.tick(8.0, snap(), candidate=True), SetMode) == []
    sm.tick(27.0, snap())
    assert sm.state == State.SURVEY


def test_only_ever_commands_hold_and_auto():
    sm = to_survey(PauseBurstResume())
    seen = set()
    t = 1.0
    for cycle in range(5):
        for s, kw in ((snap(), dict(candidate=True)), (snap(mode="BRAKE", speed=0.0), {}),
                      (snap(mode="BRAKE", speed=0.0), {}), (snap(mode="BRAKE", speed=0.0), dict(burst_done=True)),
                      (snap(), {}), (snap(), {})):
            t += 25.0 if not kw and s.mode == "AUTO" else 0.5
            seen |= {a.name for a in kinds(sm.tick(t, s, **kw), SetMode)}
    assert seen == {"BRAKE", "AUTO"}
    assert sm.events == 3            # the per-flight limit held


def test_no_pause_below_height_floor():
    sm = to_survey(PauseBurstResume())
    acts = sm.tick(1.0, snap(alt=45.0), candidate=True)
    assert kinds(acts, SetMode) == [] and sm.state == State.SURVEY


def test_no_pause_on_low_pack():
    sm = to_survey(PauseBurstResume())
    assert kinds(sm.tick(1.0, snap(volts=14.5), candidate=True), SetMode) == []


def test_no_pause_outside_auto():
    sm = PauseBurstResume()
    assert sm.tick(0.0, snap(mode="LOITER"), candidate=True) == []
    assert sm.state == State.IDLE


def test_pilot_mode_change_during_burst_stands_down():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm)
    acts = sm.tick(4.0, snap(mode="LOITER", speed=0.0))
    assert sm.state == State.STOOD_DOWN and kinds(acts, SetMode) == []
    # nothing more, ever, even with new candidates and the burst finishing
    for t in (5.0, 6.0, 60.0):
        assert sm.tick(t, snap(mode="AUTO"), candidate=True, burst_done=True) == []


def test_failsafe_rtl_during_pause_stands_down():
    sm = to_survey(PauseBurstResume())
    sm.tick(1.0, snap(), candidate=True)
    sm.tick(1.5, snap(mode="RTL"))
    assert sm.state == State.STOOD_DOWN


def test_enable_switch_off_stands_down_without_commands():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm)
    acts = sm.tick(4.0, snap(mode="BRAKE", speed=0.0, enabled=False))
    assert sm.state == State.STOOD_DOWN and kinds(acts, SetMode) == []


def test_lost_heartbeat_stands_down():
    sm = to_survey(PauseBurstResume())
    sm.tick(1.0, snap(hb=5.0))
    assert sm.state == State.STOOD_DOWN


def test_hold_mode_never_seen_stands_down():
    sm = to_survey(PauseBurstResume())
    sm.tick(1.0, snap(), candidate=True)
    sm.tick(7.0, snap())
    assert sm.state == State.STOOD_DOWN


def test_burst_timeout_resumes():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm, t=1.0)
    acts = sm.tick(19.0, snap(mode="BRAKE", speed=0.0))
    assert kinds(acts, SetMode) == [SetMode("AUTO")]


def test_height_drift_ends_pause_without_height_command():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm)
    acts = sm.tick(4.0, snap(mode="BRAKE", speed=0.0, alt=55.0))
    assert kinds(acts, SetMode) == [SetMode("AUTO")]


def test_resume_retry_then_stand_down():
    sm = to_survey(PauseBurstResume())
    run_to_burst(sm)
    sm.tick(4.0, snap(mode="BRAKE", speed=0.0), burst_done=True)
    acts = sm.tick(10.0, snap(mode="BRAKE", speed=0.0))
    assert kinds(acts, SetMode) == [SetMode("AUTO")]
    sm.tick(16.0, snap(mode="BRAKE", speed=0.0))
    assert sm.state == State.STOOD_DOWN


def test_disarm_resets_for_next_flight():
    sm = to_survey(PauseBurstResume())
    sm.tick(1.0, snap(enabled=False))
    assert sm.state == State.STOOD_DOWN
    sm.tick(2.0, snap(armed=False))
    assert sm.state == State.IDLE and sm.events == 0


def test_config_min_height_for_test_field():
    sm = to_survey(PauseBurstResume(Config(min_height_m=10.0)))
    assert kinds(sm.tick(1.0, snap(alt=15.0), candidate=True), SetMode) == [SetMode("BRAKE")]


# ---- safety monitor ---------------------------------------------------------

def test_monitor_passes_normal_pause_and_resume():
    m = SafetyMonitor()
    assert m.filter([SetMode("BRAKE")], snap()) == [SetMode("BRAKE")]
    assert m.filter([SetMode("AUTO")], snap(mode="BRAKE")) == [SetMode("AUTO")]


def test_monitor_refuses_anything_off_the_list():
    m = SafetyMonitor()
    for bad in ("LAND", "RTL", "GUIDED", "STABILIZE", "LOITER"):
        out = m.filter([SetMode(bad)], snap())
        assert kinds(out, SetMode) == [] and kinds(out, Log)
    assert len(m.refused) == 5


def test_monitor_refuses_auto_it_did_not_pause():
    # the pilot put it in BRAKE. The program must not pull it back into AUTO.
    m = SafetyMonitor()
    assert kinds(m.filter([SetMode("AUTO")], snap(mode="BRAKE")), SetMode) == []


def test_monitor_refuses_auto_from_pilot_mode():
    m = SafetyMonitor()
    m.filter([SetMode("BRAKE")], snap())
    assert kinds(m.filter([SetMode("AUTO")], snap(mode="LOITER")), SetMode) == []


def test_monitor_refuses_low_disabled_disarmed_and_floods():
    m = SafetyMonitor()
    assert kinds(m.filter([SetMode("BRAKE")], snap(alt=30.0)), SetMode) == []
    assert kinds(m.filter([SetMode("BRAKE")], snap(enabled=False)), SetMode) == []
    assert kinds(m.filter([SetMode("BRAKE")], snap(armed=False)), SetMode) == []
    assert kinds(m.filter([SetMode("BRAKE")], snap(mode="RTL")), SetMode) == []
    m2 = SafetyMonitor(max_mode_commands=2)
    sent = sum(len(kinds(m2.filter([SetMode("BRAKE")], snap()), SetMode)) for _ in range(10))
    assert sent == 2
