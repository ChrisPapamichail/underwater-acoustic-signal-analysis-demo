"""
Step 6: Matched filtering for chirp detection and echo-delay estimation.

A known chirp is transmitted twice:
1. Direct path
2. Delayed and attenuated echo

The received signal also contains Gaussian noise.
Cross-correlation is then used to identify when copies of the
known chirp appear in the received signal.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal


# -----------------------------
# 1. Sampling and signal settings
# -----------------------------
fs = 1000
duration_s = 0.5

burst_duration_s = 0.08
f0_hz = 40
f1_hz = 120

direct_start_s = 0.05

echo_delay_s = 0.12
attenuation = 0.5

snr_db = -5


# -----------------------------
# 2. Create the time axis
# -----------------------------
t = np.arange(0, duration_s, 1 / fs)


# -----------------------------
# 3. Create a short chirp template
# -----------------------------
burst_t = np.arange(0, burst_duration_s, 1 / fs)

template = signal.chirp(
    burst_t,
    f0=f0_hz,
    f1=f1_hz,
    t1=burst_duration_s,
    method="linear"
)

# Smooth start and end of the chirp burst
template *= signal.windows.tukey(len(template), alpha=0.2)


# -----------------------------
# 4. Create a received signal
# -----------------------------
received_clean = np.zeros_like(t)

direct_start_index = int(direct_start_s * fs)
echo_start_index = direct_start_index + int(echo_delay_s * fs)

# Direct chirp arrival
received_clean[
    direct_start_index:direct_start_index + len(template)
] += template

# Delayed and weaker echo
received_clean[
    echo_start_index:echo_start_index + len(template)
] += attenuation * template


# -----------------------------
# 5. Add Gaussian noise
# -----------------------------
signal_power = np.mean(template ** 2)
noise_power = signal_power / (10 ** (snr_db / 10))

rng = np.random.default_rng(seed=42)
noise = rng.normal(
    loc=0,
    scale=np.sqrt(noise_power),
    size=received_clean.shape
)

received_signal = received_clean + noise


# -----------------------------
# 6. Matched filtering / correlation
# -----------------------------
correlation = signal.correlate(
    received_signal,
    template,
    mode="valid"
)

correlation_time = np.arange(len(correlation)) / fs


# -----------------------------
# 7. Print expected values
# -----------------------------
echo_start_s = direct_start_s + echo_delay_s

print(f"Chirp frequency sweep: {f0_hz} Hz to {f1_hz} Hz")
print(f"Direct-path expected arrival: {direct_start_s:.3f} s")
print(f"Echo expected arrival: {echo_start_s:.3f} s")
print(f"Requested SNR: {snr_db} dB")


# -----------------------------
# 8. Plot received signal
# -----------------------------
plt.figure(figsize=(10, 4))

plt.plot(t, received_clean, label="Clean received signal", linewidth=2)
plt.plot(t, received_signal, label="Noisy received signal", alpha=0.7)

plt.axvline(
    direct_start_s,
    linestyle="--",
    label="Expected direct arrival"
)

plt.axvline(
    echo_start_s,
    linestyle="--",
    label="Expected echo arrival"
)

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Noisy received chirp with delayed echo")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/06_received_chirp_with_echo.png", dpi=180)
plt.show()


# -----------------------------
# 9. Plot matched-filter output
# -----------------------------
plt.figure(figsize=(10, 4))

plt.plot(correlation_time, correlation, label="Correlation output")

plt.axvline(
    direct_start_s,
    linestyle="--",
    label="Expected direct arrival"
)

plt.axvline(
    echo_start_s,
    linestyle="--",
    label="Expected echo arrival"
)

plt.xlabel("Candidate delay / start time (s)")
plt.ylabel("Correlation strength")
plt.title("Matched-filter response")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/06_matched_filter_response.png", dpi=180)
plt.show()