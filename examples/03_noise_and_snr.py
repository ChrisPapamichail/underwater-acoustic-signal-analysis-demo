"""
Step 3: Adding Gaussian noise and understanding SNR.

This script creates a clean signal made of two sine waves,
adds controlled Gaussian noise, and compares the two signals.
"""

import numpy as np
import matplotlib.pyplot as plt


# Sampling settings
fs = 1000
duration_s = 1.0


# Signal components
frequency_1_hz = 10
amplitude_1 = 2

frequency_2_hz = 25
amplitude_2 = 0.7


# Desired signal-to-noise ratio
snr_db = 0


# Create the time axis
t = np.arange(0, duration_s, 1 / fs)


# Create the clean combined signal
sine_wave_1 = amplitude_1 * np.sin(2 * np.pi * frequency_1_hz * t)
sine_wave_2 = amplitude_2 * np.sin(2 * np.pi * frequency_2_hz * t)

clean_signal = sine_wave_1 + sine_wave_2


# Calculate the required noise power from the desired SNR
signal_power = np.mean(clean_signal ** 2)
noise_power = signal_power / (10 ** (snr_db / 10))


# Create reproducible Gaussian noise
rng = np.random.default_rng(seed=42)
noise = rng.normal(
    loc=0,
    scale=np.sqrt(noise_power),
    size=clean_signal.shape
)


# Add noise to the clean signal
noisy_signal = clean_signal + noise


# Print useful information
print(f"Signal power: {signal_power:.3f}")
print(f"Noise power: {noise_power:.3f}")
print(f"Requested SNR: {snr_db} dB")


# Plot the first 0.3 seconds for easier visual comparison
plt.figure(figsize=(10, 4))

plt.plot(t, clean_signal, label="Clean signal", linewidth=2)
plt.plot(t, noisy_signal, label="Noisy signal", alpha=0.7)

plt.xlim(0, 0.3)
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title(f"Clean vs noisy signal — SNR = {snr_db} dB")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/03_clean_vs_noisy_signal.png", dpi=180)
plt.show()