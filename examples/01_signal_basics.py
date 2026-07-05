"""
Step 1: Basic signal creation and visualisation.

This script creates a simple sine wave and plots it.
"""

import numpy as np
import matplotlib.pyplot as plt


# Sampling settings
fs = 1000              # samples per second (Hz)
duration_s = 1.0       # signal duration in seconds
frequency_1_hz = 10       # first sine-wave frequency
amplitude_1 = 2		  # first sine-wave amplitude
frequency_2_hz = 25	  # second sine-wave frequency
amplitude_2 = 0.7	  # second sine-wave amplitude

# Create the time axis
t = np.arange(0, duration_s, 1 / fs)


# Create a sine wave
sine_wave_1 = amplitude_1 * np.sin(2 * np.pi * frequency_1_hz * t)
sine_wave_2 = amplitude_2 * np.sin(2 * np.pi * frequency_2_hz * t)

combined_signal = sine_wave_1 + sine_wave_2


# Print a few basic facts
print(f"Sampling rate: {fs} Hz")
print(f"Signal duration: {duration_s} s")
print(f"First sine-wave frequency: {frequency_1_hz} Hz")
print(f"Second sine-wave frequency: {frequency_2_hz} Hz")
print(f"Number of samples: {len(t)}")


# Plot the signal
plt.figure(figsize=(10, 4))

plt.plot(t, sine_wave_1, label="10 Hz sine wave", alpha=0.7)
plt.plot(t, sine_wave_2, label="25 Hz sine wave", alpha=0.7)
plt.plot(t, combined_signal, label="Combined signal", linewidth=2)

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Combination of two sine waves")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/02_combined_sine_waves.png", dpi=180)
plt.show()