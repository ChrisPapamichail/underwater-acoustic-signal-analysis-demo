"""
Step 2: Frequency-domain analysis with the Fast Fourier Transform (FFT).

This script creates a signal made of two sine waves and identifies
its frequency components using the FFT.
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


# Time axis
t = np.arange(0, duration_s, 1 / fs)

# Create the two sine waves
sine_wave_1 = amplitude_1 * np.sin(2 * np.pi * frequency_1_hz * t)
sine_wave_2 = amplitude_2 * np.sin(2 * np.pi * frequency_2_hz * t)

# Combine them
combined_signal = sine_wave_1 + sine_wave_2


# Apply the Fast Fourier Transform
fft_values = np.fft.rfft(combined_signal)
frequencies = np.fft.rfftfreq(len(combined_signal), d=1 / fs)

# Convert FFT values to a one-sided amplitude spectrum
spectrum_amplitude = (2 / len(combined_signal)) * np.abs(fft_values)


# Print the expected frequencies
print("Expected frequency components:")
print(f"- {frequency_1_hz} Hz")
print(f"- {frequency_2_hz} Hz")


# Plot the frequency spectrum
plt.figure(figsize=(10, 4))
plt.plot(frequencies, spectrum_amplitude)

plt.xlim(0, 60)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.title("Frequency spectrum of the combined signal")
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/02_frequency_spectrum.png", dpi=180)
plt.show()