import numpy as np
import pytest

import make_practice_recording
import waterfall_report
from commslab import iq

RATE = 512_000


def test_spectrum_puts_a_tone_in_the_right_bin():
    t = np.arange(RATE // 4) / RATE
    spec = iq.spectrum_db(np.exp(2j * np.pi * 50_000 * t), 1024)
    freqs = iq.bin_freqs_hz(RATE, 1024)
    assert freqs[int(np.argmax(spec))] == pytest.approx(50_000, abs=RATE / 1024)


def test_measure_slice_finds_center_and_strength():
    s = iq.synth_signal(RATE, 1.0, 150_000 + 2500, 110_000, 10.0)
    noise, hump, snr, center, hit = iq.measure_slice(s, RATE, 150_000, 110_000)
    assert hit and snr == pytest.approx(10.0, abs=1.0)
    assert center == pytest.approx(152_500, abs=600)
    assert hump > snr           # the hump includes the noise under the signal


def test_measure_slice_reports_nothing_in_plain_noise():
    s = iq.synth_signal(RATE, 1.0, 0, 110_000, -40.0)
    _, hump, snr, _, hit = iq.measure_slice(s, RATE, 150_000, 110_000)
    assert not hit and snr is None and abs(hump) < 0.5


def test_wav_round_trip_and_recording_report(tmp_path, capsys):
    path = str(tmp_path / "p.wav")
    parts = [iq.synth_signal(RATE, 1.0, 150_000 + off, 110_000, 9.0, seed=i) for i, off in enumerate((3000, 0, -3000))]
    iq.write_wav(path, np.concatenate(parts), RATE)
    assert iq.wav_info(path) == (RATE, 2, 3 * RATE)
    rows = iq.measure_recording(path, None, 150_000, 110_000, slice_s=1.0, look_s=1.0)
    assert len(rows) == 3 and all(r.detected for r in rows)
    offsets = [r.center_offset_hz - 150_000 for r in rows]
    assert offsets[0] == pytest.approx(3000, abs=700) and offsets[2] == pytest.approx(-3000, abs=700)
    assert offsets[0] > offsets[1] > offsets[2]


def test_raw_cu8_is_read(tmp_path):
    s = iq.synth_signal(RATE, 1.0, 100_000, 110_000, 12.0)
    s = s / np.max(np.abs(s))
    raw = np.empty(2 * len(s), dtype=np.uint8)
    raw[0::2] = np.clip(s.real * 127 + 127.5, 0, 255)
    raw[1::2] = np.clip(s.imag * 127 + 127.5, 0, 255)
    path = str(tmp_path / "p.cu8")
    raw.tofile(path)
    rows = iq.measure_recording(path, RATE, 100_000, 110_000, slice_s=1.0)
    assert rows and rows[0].detected and rows[0].snr_db == pytest.approx(12.0, abs=1.5)
    with pytest.raises(ValueError):
        iq.measure_recording(path, None, 100_000, 110_000)


def test_practice_recording_and_report_tools(tmp_path, capsys):
    wav = str(tmp_path / "practice.wav")
    out = str(tmp_path / "measured.csv")
    assert make_practice_recording.main([wav, "--seconds", "6"]) == 0
    assert waterfall_report.main([wav, "--tuned", "137.75", "--signal", "137.9", "--slice", "1", "--csv", out]) == 0
    text = capsys.readouterr().out
    assert "signal seen in" in text and "Best SNR" in text
    rows = open(out).read().strip().splitlines()
    assert rows[0] == "t_s,offset_hz,snr_db" and len(rows) >= 4
    first, last = float(rows[1].split(",")[1]), float(rows[-1].split(",")[1])
    assert first > 1500 and last < -1500      # the made-up Doppler slides from high to low


def test_ordinary_audio_is_refused(tmp_path):
    import wave
    path = str(tmp_path / "mono.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(48000)
        w.writeframes(b"\0\0" * 100)
    with pytest.raises(ValueError):
        iq.wav_info(path)


def test_spike_at_the_tuned_frequency_does_not_pull_the_center():
    # recorded with the signal in the middle, where a receiver leaves a narrow spike
    s = iq.synth_signal(RATE, 1.0, 2000.0, 110_000, 8.0) + 3.0
    _, _, snr, center, hit = iq.measure_slice(s, RATE, 0.0, 110_000)
    assert hit and center == pytest.approx(2000, abs=700) and snr == pytest.approx(8.0, abs=1.5)


def test_clip_fraction_flags_too_much_gain(tmp_path):
    rng = np.random.default_rng(2)
    ok = np.clip(rng.normal(127.5, 20, 200_000), 0, 255).astype(np.uint8)
    hot = np.clip(rng.normal(127.5, 90, 200_000), 0, 255).astype(np.uint8)
    a, b = str(tmp_path / "ok.cu8"), str(tmp_path / "hot.cu8")
    ok.tofile(a)
    hot.tofile(b)
    assert iq.clip_fraction(a, 50_000) < 0.001
    assert iq.clip_fraction(b, 50_000) > 0.05
    assert iq.clip_fraction(str(tmp_path / "x.wav"), 50_000) is None
