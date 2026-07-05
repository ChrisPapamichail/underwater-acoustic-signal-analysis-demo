"""
Step 7: Automatic candidate detection from matched-filter peaks.

This script:
1. Creates a noisy received chirp with one delayed echo.
2. Computes cross-correlation with the known chirp template.
3. Finds candidate correlation peaks automatically.
4. Selects the two strongest candidates as simplified direct/echo detections.

This is a learning-oriented demonstration, not a validated
underwater-acoustic detection system.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal


# -------------------------------------------------
# 1. Sampling and chirp settings
# -------------------------------------------------
fs = 1000
duration_s = 0.5

burst_duration_s = 0.08
f0_hz = 40
f1_hz = 120

direct_start_s = 0.05
echo_delay_s = 0.12
attenuation = 0.5

# Try changing this later: 0, -5, -10
snr_db = -5


# -------------------------------------------------
# 2. Create time axis and chirp template
# -------------------------------------------------
t = np.arange(0, duration_s, 1 / fs)

burst_t = np.arange(0, burst_duration_s, 1 / fs)

template = signal.chirp(
    burst_t,
    f0=f0_hz,
    f1=f1_hz,
    t1=burst_duration_s,
    method="linear"
)

# Smooth the start and end of the chirp burst
template *= signal.windows.tukey(len(template), alpha=0.2)


# -------------------------------------------------
# 3. Create direct arrival and delayed echo
# -------------------------------------------------
received_clean = np.zeros_like(t)

direct_start_index = int(direct_start_s * fs)
echo_start_index = direct_start_index + int(echo_delay_s * fs)

received_clean[
    direct_start_index:direct_start_index + len(template)
] += template

received_clean[
    echo_start_index:echo_start_index + len(template)
] += attenuation * template


# -------------------------------------------------
# 4. Add Gaussian noise
# -------------------------------------------------
signal_power = np.mean(template ** 2)
noise_power = signal_power / (10 ** (snr_db / 10))

rng = np.random.default_rng(seed=42)

noise = rng.normal(
    loc=0,
    scale=np.sqrt(noise_power),
    size=received_clean.shape
)

received_signal = received_clean + noise


# -------------------------------------------------
# 5. Matched filtering / cross-correlation
# -------------------------------------------------
correlation = signal.correlate(
    received_signal,
    template,
    mode="valid"
)

correlation_time = np.arange(len(correlation)) / fs


# -------------------------------------------------
# 6. Detect correlation-peak candidates
# -------------------------------------------------
# height=10 keeps only relatively strong positive peaks.
# distance=0.06 s prevents nearby oscillations from being treated
# as separate detections.
candidate_indices, properties = signal.find_peaks(
    correlation,
    height=10,
    distance=int(0.06 * fs)
)

candidate_times = correlation_time[candidate_indices]
candidate_strengths = correlation[candidate_indices]


# -------------------------------------------------
# 7. Select the two strongest candidate peaks
# -------------------------------------------------
if len(candidate_indices) >= 2:
    strongest_order = np.argsort(candidate_strengths)[-2:]
    selected_indices = candidate_indices[strongest_order]

    # Sort selected detections by time:
    # earliest = simplified direct-path candidate
    # later = simplified echo candidate
    selected_indices = selected_indices[np.argsort(correlation_time[selected_indices])]

    detected_direct_time = correlation_time[selected_indices[0]]
    detected_echo_time = correlation_time[selected_indices[1]]

else:
    selected_indices = np.array([], dtype=int)
    detected_direct_time = None
    detected_echo_time = None


# -------------------------------------------------
# 8. Print results
# -------------------------------------------------
expected_echo_time = direct_start_s + echo_delay_s
# Calculate delay-estimation metrics
if detected_direct_time is not None:
    estimated_echo_delay_s = detected_echo_time - detected_direct_time

    direct_arrival_error_ms = (
        detected_direct_time - direct_start_s
    ) * 1000

    echo_arrival_error_ms = (
        detected_echo_time - expected_echo_time
    ) * 1000

    echo_delay_error_ms = (
        estimated_echo_delay_s - echo_delay_s
    ) * 1000

print(f"Requested SNR: {snr_db} dB")
print(f"Expected direct arrival: {direct_start_s:.3f} s")
print(f"Expected echo arrival:   {expected_echo_time:.3f} s")
print()

print("All candidate peaks above the selected threshold:")
for time_value, strength_value in zip(candidate_times, candidate_strengths):
    print(f"- Time: {time_value:.3f} s | Correlation strength: {strength_value:.2f}")

print()

if detected_direct_time is not None:
    print(f"Selected direct-path candidate: {detected_direct_time:.3f} s")
    print(f"Selected echo candidate:        {detected_echo_time:.3f} s")
    print()

    print(f"Estimated echo delay: {estimated_echo_delay_s:.3f} s")
    print(f"Expected echo delay:  {echo_delay_s:.3f} s")
    print()

    print(
        f"Direct-arrival error: {direct_arrival_error_ms:.1f} ms"
    )
    print(
        f"Echo-arrival error:   {echo_arrival_error_ms:.1f} ms"
    )
    print(
        f"Echo-delay error:     {echo_delay_error_ms:.1f} ms"
    )

else:
    print("Fewer than two strong candidate peaks were detected.")


# -------------------------------------------------
# 9. Plot matched-filter response and detections
# -------------------------------------------------
plt.figure(figsize=(10, 4))

plt.plot(
    correlation_time,
    correlation,
    label="Correlation output"
)

plt.axvline(
    direct_start_s,
    linestyle="--",
    label="Expected direct arrival"
)

plt.axvline(
    expected_echo_time,
    linestyle="--",
    label="Expected echo arrival"
)

if len(candidate_indices) > 0:
    plt.scatter(
        candidate_times,
        candidate_strengths,
        label="Candidate peaks",
        zorder=3
    )

if len(selected_indices) > 0:
    plt.scatter(
        correlation_time[selected_indices],
        correlation[selected_indices],
        marker="x",
        s=100,
        linewidths=3,
        label="Selected detections",
        zorder=4
    )

plt.xlabel("Candidate delay / start time (s)")
plt.ylabel("Correlation strength")
plt.title(f"Automatic peak detection — SNR = {snr_db} dB")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("figures/07_automatic_peak_detection.png", dpi=180)
plt.show()