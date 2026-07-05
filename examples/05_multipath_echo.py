"""
Step 5: A simple delayed echo / multipath demonstration.

This script creates a short transmitted sinusoidal burst and adds
a delayed, weaker copy to represent a simplified multipath echo.
"""

import numpy as np
import matplotlib.pyplot as plt


# Sampling settings
fs = 1000
duration_s = 0.5

# Signal settings
carrier_frequency_hz = 40
burst_start_s = 0.05
burst_end_s = 0.15

# Echo settings
delay_s = 0.0125
attenuation = 0.5


# Create the time axis
t = np.arange(0, duration_s, 1 / fs)


# Create an empty transmitted signal
transmitted_signal = np.zeros_like(t)

# Select the time interval where the burst exists
burst_mask = (t >= burst_start_s) & (t < burst_end_s)

# Create a short sinusoidal burst only inside that interval
transmitted_signal[burst_mask] = np.sin(
    2 * np.pi * carrier_frequency_hz * t[burst_mask]
)


# Convert echo delay from seconds to samples
delay_samples = int(delay_s * fs)

# Create an empty echo signal
echo_signal = np.zeros_like(transmitted_signal)

# Add a delayed and weaker copy of the transmitted signal
echo_signal[delay_samples:] = (
    attenuation * transmitted_signal[:-delay_samples]
)


# The received signal contains the direct signal plus the echo
received_signal = transmitted_signal + echo_signal


# Print useful information
print(f"Carrier frequency: {carrier_frequency_hz} Hz")
print(f"Burst duration: {burst_end_s - burst_start_s:.2f} s")
print(f"Echo delay: {delay_s:.2f} s")
print(f"Echo attenuation: {attenuation}")


# Plot transmitted signal, echo, and received signal
plt.figure(figsize=(10, 4))

plt.plot(t, transmitted_signal, label="Direct transmitted signal", linewidth=2)
plt.plot(t, echo_signal, label="Delayed echo", linewidth=2)
plt.plot(t, received_signal, label="Received signal", linewidth=2)

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Simplified multipath echo demonstration")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/05_multipath_echo.png", dpi=180)
plt.show()