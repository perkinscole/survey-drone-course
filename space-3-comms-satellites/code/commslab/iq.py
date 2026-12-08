"""Measure a recorded radio signal (Lesson 4 and Build Session B). Needs numpy.

A software defined radio hands the computer a stream of complex numbers,
called IQ samples: sample_rate of them per second, covering a slice of
spectrum sample_rate hertz wide, centered on the frequency you tuned.
This file reads such a recording, cuts it into time slices, and for each
slice finds the average spectrum, the noise floor, the center of the
signal and its strength above the noise.

File types read:
  .wav            two channel WAV, 8 or 16 bit, as SDR++ and SatDump write
  .cu8            unsigned 8 bit pairs, as the rtl_sdr command writes
  .cs16 and .cf32 signed 16 bit and 32 bit float pairs, as SatDump writes
"""

from __future__ import annotations

import os
import wave
from dataclasses import dataclass

import numpy as np

RAW_TYPES = {".cu8": np.uint8, ".cs8": np.int8, ".cs16": np.int16, ".cf32": np.float32}


def wav_info(path: str) -> tuple[int, int, int]:
    """(sample rate, sample width in bytes, number of complex samples) of a two channel WAV."""
    with wave.open(path, "rb") as w:
        if w.getnchannels() != 2:
            raise ValueError("an IQ recording has two channels (I and Q). This file is ordinary audio")
        return w.getframerate(), w.getsampwidth(), w.getnframes()


def read_iq(path: str, start_sample: int = 0, count: int | None = None) -> np.ndarray:
    """Complex samples from a recording, scaled to about -1 to 1."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".wav":
        with wave.open(path, "rb") as w:
            if w.getnchannels() != 2:
                raise ValueError("an IQ recording has two channels (I and Q)")
            width = w.getsampwidth()
            w.setpos(min(start_sample, w.getnframes()))
            raw = w.readframes(w.getnframes() if count is None else count)
        if width == 1:
            data = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 127.5) / 127.5
        elif width == 2:
            data = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
        else:
            raise ValueError("only 8 and 16 bit WAV files are read. Record as Int16")
    elif ext in RAW_TYPES:
        dtype = RAW_TYPES[ext]
        n = -1 if count is None else 2 * count
        data = np.fromfile(path, dtype=dtype, count=n, offset=2 * start_sample * np.dtype(dtype).itemsize).astype(np.float32)
        if ext == ".cu8":
            data = (data - 127.5) / 127.5
        elif ext == ".cs8":
            data = data / 128.0
        elif ext == ".cs16":
            data = data / 32768.0
    else:
        raise ValueError(f"unknown recording type {ext!r}")
    data = data[: len(data) // 2 * 2]
    return data[0::2] + 1j * data[1::2]


def clip_fraction(path: str, sample_rate: float | None = None, seconds: float = 2.0, start_s: float = 0.0) -> float | None:
    """Share of 8 bit samples sitting at the lowest or highest value: a sign of too much gain.

    Only meaningful for .cu8 recordings, where the receiver's own numbers are kept. None for other types.
    """
    if os.path.splitext(path)[1].lower() != ".cu8" or not sample_rate:
        return None
    raw = np.fromfile(path, dtype=np.uint8, count=int(2 * seconds * sample_rate), offset=int(2 * start_s * sample_rate))
    if len(raw) == 0:
        return None
    return float(np.mean((raw == 0) | (raw == 255)))


def spectrum_db(samples: np.ndarray, fft_size: int = 1024) -> np.ndarray:
    """Average power spectrum in dB, lowest frequency first, the tuned frequency in the middle."""
    n = len(samples) // fft_size
    if n < 1:
        raise ValueError("not enough samples for one spectrum")
    blocks = samples[: n * fft_size].reshape(n, fft_size) * np.hanning(fft_size)
    power = (np.abs(np.fft.fftshift(np.fft.fft(blocks, axis=1), axes=1)) ** 2).mean(axis=0)
    return 10.0 * np.log10(power + 1e-20)


def bin_freqs_hz(sample_rate: float, fft_size: int = 1024) -> np.ndarray:
    """Offset of each spectrum bin from the tuned frequency, in hertz."""
    return (np.arange(fft_size) - fft_size // 2) * (sample_rate / fft_size)


@dataclass(frozen=True)
class SliceResult:
    t_s: float                  # start of the slice, seconds into the recording
    noise_db: float             # median of the bins outside the search window
    hump_db: float              # height of the hump on the waterfall: (signal + noise) over noise
    snr_db: float | None        # signal over noise in the signal's own width. None if not detected
    center_offset_hz: float     # center of the signal, relative to the tuned frequency
    detected: bool


def measure_slice(samples: np.ndarray, sample_rate: float, expect_offset_hz: float,
                  signal_bw_hz: float, search_hz: float = 15_000.0, fft_size: int = 1024,
                  detect_db: float = 1.0) -> tuple[float, float, float | None, float, bool]:
    """Noise, strength and center of a wide signal expected near expect_offset_hz.

    The signal is as wide as signal_bw_hz and roughly flat on top, so its
    center is found by sliding a window of that width across the spectrum
    and keeping the position that holds the most power.
    """
    spec = spectrum_db(samples, fft_size)
    lin = 10.0 ** (spec / 10.0)
    freqs = bin_freqs_hz(sample_rate, fft_size)
    bin_hz = sample_rate / fft_size
    width = max(3, int(round(signal_bw_hz / bin_hz)))
    outside = np.abs(freqs - expect_offset_hz) > (signal_bw_hz / 2.0 + search_hz + 2 * bin_hz)
    edge = np.abs(freqs) > 0.45 * sample_rate         # the filter roll-off at the edges
    dc = np.abs(freqs) < 3 * bin_hz                   # the spike at the tuned frequency
    side = (np.abs(freqs) >= 3 * bin_hz) & (np.abs(freqs) < 8 * bin_hz)
    lin[dc] = lin[side].mean()                        # paint over the spike with its neighbors
    noise_bins = lin[outside & ~edge & ~dc]
    if len(noise_bins) < 8:
        raise ValueError("the recording is too narrow to see noise beside the signal")
    noise = float(np.median(noise_bins))
    sums = np.convolve(lin, np.ones(width), mode="valid")
    centers = freqs[:len(sums)] + (width - 1) / 2.0 * bin_hz
    ok = np.abs(centers - expect_offset_hz) <= search_hz
    if not ok.any():
        raise ValueError("the expected offset is outside the recording")
    idx = np.flatnonzero(ok)
    best = idx[np.argmax(sums[idx])]
    # refine: power-weighted center of the bins above half the window's mean level
    lo, hi = best, best + width
    window = lin[lo:hi] - noise
    window[window < 0] = 0
    center = float((freqs[lo:hi] * window).sum() / window.sum()) if window.sum() > 0 else float(centers[best])
    ratio = float(sums[best] / width / noise)
    hump = 10.0 * np.log10(max(ratio, 1e-9))
    hit = bool(hump >= detect_db)
    snr = 10.0 * np.log10(ratio - 1.0) if hit else None
    return float(10.0 * np.log10(noise)), float(hump), snr, center, hit


def measure_recording(path: str, sample_rate: float | None, expect_offset_hz: float, signal_bw_hz: float,
                      slice_s: float = 10.0, look_s: float = 1.0, search_hz: float = 15_000.0,
                      fft_size: int = 1024) -> list[SliceResult]:
    """One row every slice_s seconds. Each row looks at look_s seconds of samples."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".wav":
        rate, _, total = wav_info(path)
        sample_rate = sample_rate or rate
    else:
        if not sample_rate:
            raise ValueError("give the sample rate for a raw recording")
        total = os.path.getsize(path) // (2 * np.dtype(RAW_TYPES[ext]).itemsize)
    out = []
    step, look = int(slice_s * sample_rate), int(look_s * sample_rate)
    for start in range(0, max(total - look, 0) + 1, step):
        chunk = read_iq(path, start, look)
        if len(chunk) < fft_size:
            break
        noise, hump, snr, center, hit = measure_slice(chunk, sample_rate, expect_offset_hz, signal_bw_hz, search_hz, fft_size)
        out.append(SliceResult(start / sample_rate, noise, hump, snr, center, hit))
    return out


def synth_signal(sample_rate: float, seconds: float, offset_hz: float, signal_bw_hz: float,
                 snr_db: float, seed: int = 1) -> np.ndarray:
    """A made-up wide flat signal in noise, for the tests and for practice. Not a satellite."""
    rng = np.random.default_rng(seed)
    n = int(sample_rate * seconds)
    noise = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2.0)
    spec = np.fft.fft((rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2.0))
    f = np.fft.fftfreq(n, 1.0 / sample_rate)
    spec[np.abs(f) > signal_bw_hz / 2.0] = 0
    sig = np.fft.ifft(spec)
    sig = sig / np.sqrt(np.mean(np.abs(sig) ** 2))
    # snr_db is the level inside the signal's own width, as a waterfall shows it
    density_ratio = 10.0 ** (snr_db / 10.0)
    sig = sig * np.sqrt(density_ratio * signal_bw_hz / sample_rate)
    t = np.arange(n) / sample_rate
    return noise + sig * np.exp(2j * np.pi * offset_hz * t)


def write_wav(path: str, samples: np.ndarray, sample_rate: int, scale: float = 0.2) -> None:
    """Write complex samples as a two channel 16 bit WAV, the form SDR++ records."""
    data = np.empty(2 * len(samples), dtype="<i2")
    peak = np.max(np.abs(samples)) or 1.0
    data[0::2] = np.clip(samples.real / peak * scale * 32767 * 3, -32767, 32767).astype("<i2")
    data[1::2] = np.clip(samples.imag / peak * scale * 32767 * 3, -32767, 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(int(sample_rate))
        w.writeframes(data.tobytes())
