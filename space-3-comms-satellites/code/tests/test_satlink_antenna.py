import pytest

from commslab import antenna, linkbudget as lb, satlink, targets


def test_path_loss_to_low_orbit():
    # 137.9 MHz: 133.5 dB straight up at 820 km, 142.9 dB at 10 degrees
    assert lb.fspl_db(820e3, 137.9) == pytest.approx(133.5, abs=0.1)
    k = satlink.downlink(37, 137.9, 820, 10, 2, 120e3, 6)
    assert k.range_km == pytest.approx(2407, abs=2) and k.fspl_db == pytest.approx(142.9, abs=0.1)


def test_downlink_budget_line_by_line():
    k = satlink.downlink(eirp_dbm=37, freq_mhz=137.9, altitude_km=820, elevation_deg=90, rx_gain_dbi=2,
                         bandwidth_hz=120e3, noise_figure_db=6)
    # 37 - 133.5 - 3 (polarization) + 2 = -97.5 dBm
    assert k.rx_dbm == pytest.approx(-97.5, abs=0.1)
    # -174 + 50.8 + 6 = -117.2 dBm
    assert k.noise_dbm == pytest.approx(-117.2, abs=0.1)
    assert k.snr_db == pytest.approx(19.7, abs=0.1)


def test_low_elevation_costs_about_9_db():
    up = satlink.downlink(37, 137.9, 820, 90, 2, 120e3, 6)
    low = satlink.downlink(37, 137.9, 820, 10, 2, 120e3, 6)
    assert up.snr_db - low.snr_db == pytest.approx(9.4, abs=0.2)


def test_dipole_leg_lengths():
    assert antenna.dipole_leg_cm(137.9) == pytest.approx(53.3, abs=0.1)
    assert antenna.dipole_leg_cm(145.8) == pytest.approx(50.4, abs=0.1)
    # twice the frequency, half the length
    assert antenna.dipole_leg_cm(275.8) == pytest.approx(antenna.dipole_leg_cm(137.9) / 2)
    with pytest.raises(ValueError):
        antenna.dipole_leg_cm(137.9, shortening=1.2)


def test_targets_table():
    t = targets.get("meteor-m2-4")
    assert t.freq_mhz == 137.9 and t.backup_freq_mhz == 137.1 and t.catalog_number == 59051
    assert targets.get("METEOR-M2-3").catalog_number == 57166
    with pytest.raises(ValueError):
        targets.get("noaa-19")
