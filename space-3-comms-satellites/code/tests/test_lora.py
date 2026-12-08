import pytest

from commslab import lora

# Data rates in kbps from the Meshtastic "Radio Settings" page, read 2026-12-07.
DOCS_KBPS = {
    "SHORT_TURBO": 21.88, "SHORT_FAST": 10.94, "SHORT_SLOW": 6.25, "MEDIUM_TURBO": 7.03, "MEDIUM_FAST": 3.52,
    "MEDIUM_SLOW": 1.95, "LONG_TURBO": 1.34, "LONG_FAST": 1.07, "LONG_MODERATE": 0.34,
}


@pytest.mark.parametrize("name", list(lora.PRESETS))
def test_data_rate_matches_the_meshtastic_table(name):
    sf, bw, cr, _ = lora.PRESETS[name]
    assert lora.bit_rate_bps(sf, bw, cr) / 1000 == pytest.approx(DOCS_KBPS[name], abs=0.006)


def test_nine_presets_and_default_is_there():
    assert len(lora.PRESETS) == 9
    assert lora.preset("long_fast") == (11, 250, 5, 153.0)
    with pytest.raises(ValueError):
        lora.preset("VERY_LONG_SLOW")


def test_each_spreading_factor_step_doubles_the_chirp_and_adds_2_5_db():
    assert lora.symbol_time_s(8, 250) == pytest.approx(2 * lora.symbol_time_s(7, 250))
    assert lora.PRESETS["SHORT_SLOW"][3] - lora.PRESETS["SHORT_FAST"][3] == 2.5
    assert lora.PRESETS["MEDIUM_SLOW"][3] - lora.PRESETS["MEDIUM_FAST"][3] == 2.5


def test_doubling_bandwidth_costs_3_db():
    assert lora.PRESETS["SHORT_FAST"][3] - lora.PRESETS["SHORT_TURBO"][3] == 3.0
    assert lora.PRESETS["MEDIUM_FAST"][3] - lora.PRESETS["MEDIUM_TURBO"][3] == 3.0


def test_long_fast_symbol_and_sensitivity():
    assert lora.symbol_time_s(11, 250) == pytest.approx(0.008192)
    assert lora.sensitivity_dbm("LONG_FAST") == -131.0
    assert lora.sensitivity_dbm("SHORT_TURBO") == -118.0


def test_airtime_grows_with_payload_and_with_slower_presets():
    assert lora.airtime_s(60, 11, 250, 5) > lora.airtime_s(20, 11, 250, 5)
    order = ["SHORT_TURBO", "SHORT_FAST", "SHORT_SLOW", "MEDIUM_FAST", "MEDIUM_SLOW", "LONG_FAST", "LONG_MODERATE"]
    times = [lora.text_airtime_s(30, n) for n in order]
    assert times == sorted(times)
    with pytest.raises(ValueError):
        lora.airtime_s(-1, 11, 250, 5)


def test_long_fast_text_takes_over_half_a_second():
    t = lora.text_airtime_s(30, "LONG_FAST")
    assert 0.5 < t < 0.9
    # empty packet: preamble and LoRa header only
    assert lora.airtime_s(0, 11, 250, 5) == pytest.approx((16 + 4.25 + 8) * 0.008192)


def test_duty_and_min_interval_are_inverse():
    t = lora.text_airtime_s(30, "LONG_FAST")
    interval = lora.min_interval_s(t, 5.0, transmissions=2)
    assert lora.duty_percent(2 * t, interval) == pytest.approx(5.0)
    with pytest.raises(ValueError):
        lora.min_interval_s(t, 0)
    with pytest.raises(ValueError):
        lora.duty_percent(t, 0)
