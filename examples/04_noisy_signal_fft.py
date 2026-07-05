"""
Step 4: Frequency-domain analysis of a noisy signal.

This script creates a signal with two known frequencies,
adds Gaussian noise, and compares the clean and noisy FFT spectra.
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


# Noise setting
snr_db = 0


# Create the time axis
t = np.arange(0, duration_s, 1 / fs)


# Create the clean signal
sine_wave_1 = amplitude_1 * np.sin(2 * np.pi * frequency_1_hz * t)
sine_wave_2 = amplitude_2 * np.sin(2 * np.pi * frequency_2_hz * t)

clean_signal = sine_wave_1 + sine_wave_2


# Calculate noise power from the requested SNR
signal_power = np.mean(clean_signal ** 2)
noise_power = signal_power / (10 ** (snr_db / 10))


# Create reproducible Gaussian noise
rng = np.random.default_rng(seed=42)
noise = rng.normal(
    loc=0,
    scale=np.sqrt(noise_power),
    size=clean_signal.shape
)

noisy_signal = clean_signal + noise


# Perform FFT on both signals
fft_clean = np.fft.rfft(clean_signal)
fft_noisy = np.fft.rfft(noisy_signal)

frequencies = np.fft.rfftfreq(len(clean_signal), d=1 / fs)


# Convert FFT results to amplitude spectra
spectrum_clean = (2 / len(clean_signal)) * np.abs(fft_clean)
spectrum_noisy = (2 / len(noisy_signal)) * np.abs(fft_noisy)


# Print useful information
print(f"Requested SNR: {snr_db} dB")
print(f"Expected signal frequencies: {frequency_1_hz} Hz and {frequency_2_hz} Hz")


# Plot both spectra
plt.figure(figsize=(10, 4))

plt.plot(
    frequencies,
    spectrum_clean,
    label="Clean signal spectrum",
    linewidth=2
)

plt.plot(
    frequencies,
    spectrum_noisy,
    label="Noisy signal spectrum",
    alpha=0.75
)

plt.xlim(0, 60)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.title(f"FFT comparison — clean vs noisy signal, SNR = {snr_db} dB")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/04_noisy_signal_fft.png", dpi=180)
plt.show()