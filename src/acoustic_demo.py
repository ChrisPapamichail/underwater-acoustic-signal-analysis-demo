"""Learning-oriented underwater acoustic signal analysis demo.

This script creates a synthetic chirp signal and applies simplified effects:
- additive Gaussian noise
- a delayed/attenuated multipath echo
- a small time-scaling operation to illustrate Doppler-like distortion

It then generates time-domain, spectrum and spectrogram plots.
This is NOT a validated underwater acoustic channel model.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import signal


def linear_chirp(fs: int, duration_s: float, f0: float, f1: float) -> tuple[np.ndarray, np.ndarray]:
    """Generate a windowed linear chirp."""
    t = np.arange(0, duration_s, 1 / fs)
    x = signal.chirp(t, f0=f0, f1=f1, t1=duration_s, method="linear")
    x *= signal.windows.tukey(len(x), alpha=0.1)
    return t, x


def add_multipath_echo(x: np.ndarray, fs: int, delay_s: float = 0.035, attenuation: float = 0.45) -> np.ndarray:
    """Add one simple delayed/attenuated echo."""
    delay_samples = int(delay_s * fs)
    y = np.zeros(len(x) + delay_samples)
    y[: len(x)] += x
    y[delay_samples : delay_samples + len(x)] += attenuation * x
    return y


def doppler_like_resample(x: np.ndarray, scale: float = 1.003) -> np.ndarray:
    """Apply a very small time scaling to illustrate Doppler-like distortion.

    This is a visual/educational approximation, not a physical Doppler model.
    """
    new_len = max(2, int(len(x) / scale))
    y = signal.resample(x, new_len)
    if len(y) < len(x):
        y = np.pad(y, (0, len(x) - len(y)))
    return y[: len(x)]


def add_awgn(x: np.ndarray, snr_db: float, rng: np.random.Generator) -> np.ndarray:
    """Add white Gaussian noise at a requested signal-to-noise ratio."""
    signal_power = np.mean(x**2)
    noise_power = signal_power / (10 ** (snr_db / 10))
    return x + rng.normal(0, np.sqrt(noise_power), size=x.shape)


def estimate_snr_db(reference: np.ndarray, observed: np.ndarray) -> float:
    """Estimate SNR against a reference waveform."""
    n = min(len(reference), len(observed))
    ref = reference[:n]
    noise = observed[:n] - ref
    return 10 * np.log10(np.mean(ref**2) / np.mean(noise**2))


def plot_time_domain(t: np.ndarray, clean: np.ndarray, received: np.ndarray, out_path: Path) -> None:
    n = min(len(t), len(clean), len(received))
    plt.figure(figsize=(10, 4.5))
    plt.plot(t[:n], clean[:n], label="Clean chirp")
    plt.plot(t[:n], received[:n], label="Received signal", alpha=0.75)
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.title("Time-domain comparison")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=180)
    plt.close()


def plot_spectrum(x: np.ndarray, fs: int, out_path: Path) -> None:
    freqs = np.fft.rfftfreq(len(x), 1 / fs)
    magnitude = np.abs(np.fft.rfft(x))
    plt.figure(figsize=(10, 4.5))
    plt.plot(freqs, 20 * np.log10(magnitude + 1e-12))
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB, arbitrary reference)")
    plt.title("Received signal spectrum")
    plt.tight_layout()
    plt.savefig(out_path, dpi=180)
    plt.close()


def plot_spectrogram(x: np.ndarray, fs: int, out_path: Path) -> None:
    f, t, sxx = signal.spectrogram(x, fs=fs, nperseg=256, noverlap=192, scaling="spectrum")
    plt.figure(figsize=(10, 4.5))
    plt.pcolormesh(t, f, 10 * np.log10(sxx + 1e-12), shading="auto")
    plt.xlabel("Time (s)")
    plt.ylabel("Frequency (Hz)")
    plt.title("Received signal spectrogram")
    plt.colorbar(label="Power (dB, arbitrary reference)")
    plt.tight_layout()
    plt.savefig(out_path, dpi=180)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Simplified underwater acoustic signal analysis learning demo")
    parser.add_argument("--output", default="figures", help="Output directory for PNG figures")
    parser.add_argument("--snr", type=float, default=8.0, help="Requested additive-noise SNR in dB")
    args = parser.parse_args()

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    fs = 20_000
    duration_s = 0.4
    t, clean = linear_chirp(fs=fs, duration_s=duration_s, f0=1_000, f1=5_000)

    multipath = add_multipath_echo(clean, fs=fs, delay_s=0.035, attenuation=0.45)
    distorted = doppler_like_resample(multipath, scale=1.003)
    rng = np.random.default_rng(42)
    received = add_awgn(distorted, snr_db=args.snr, rng=rng)

    extended_t = np.arange(len(received)) / fs
    reference = np.pad(clean, (0, max(0, len(received) - len(clean))))[: len(received)]
    estimated = estimate_snr_db(reference, received)

    plot_time_domain(extended_t, reference, received, out_dir / "time_domain.png")
    plot_spectrum(received, fs, out_dir / "spectrum.png")
    plot_spectrogram(received, fs, out_dir / "spectrogram.png")

    print("Demo complete")
    print(f"Sampling rate: {fs} Hz")
    print(f"Signal duration: {duration_s:.2f} s")
    print(f"Requested additive-noise SNR: {args.snr:.1f} dB")
    print(f"Reference-vs-received estimated SNR: {estimated:.2f} dB")
    print(f"Figures written to: {out_dir.resolve()}")


if __name__ == "__main__":
    main()
