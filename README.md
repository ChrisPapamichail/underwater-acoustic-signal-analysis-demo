# Underwater Acoustic Signal Analysis – Learning Demo

A Python-based, learning-oriented project exploring fundamental acoustic signal-processing concepts relevant to simplified underwater communication, ranging, and signal-detection workflows.

The project progresses from basic sinusoidal signals to frequency-domain analysis, noise modelling, multipath echoes, matched filtering, and automatic correlation-peak detection.

> **Important:** This repository is an educational demonstration. It is not a validated underwater acoustic channel model, sonar system, or deployable detection tool.

---

## Objectives

This project was developed to build practical familiarity with:

- Signal amplitude and frequency
- Superposition of sinusoidal signals
- Fast Fourier Transform (FFT)
- Time-domain and frequency-domain analysis
- Gaussian noise and Signal-to-Noise Ratio (SNR)
- Simplified multipath propagation and delayed echoes
- Constructive and destructive interference
- Cross-correlation and matched filtering
- Automatic detection of direct and delayed chirp arrivals

---

## Learning Workflow

### 1. Signal basics

Creates sinusoidal signals and explores the difference between:

- **Frequency:** how quickly a signal oscillates
- **Amplitude:** the size of the oscillation

```text
examples/01_signal_basics.py
```

---

### 2. Frequency-domain analysis

Combines two sine waves and applies the Fast Fourier Transform to identify their frequency components.

```text
examples/02_frequency_domain.py
```

Expected frequency components:

- 10 Hz
- 25 Hz

---

### 3. Gaussian noise and SNR

Adds controlled Gaussian noise to a known signal and compares the clean and noisy waveforms.

```text
examples/03_noise_and_snr.py
```

This example introduces the Signal-to-Noise Ratio:

```text
SNR (dB) = 10 × log10(signal power / noise power)
```

---

### 4. FFT of a noisy signal

Shows that a structured signal can remain identifiable in the frequency domain even when its time-domain waveform is strongly affected by noise.

```text
examples/04_noisy_signal_fft.py
```

---

### 5. Simplified multipath echo

Creates a short transmitted sinusoidal burst and a delayed, attenuated echo.

```text
examples/05_multipath_echo.py
```

The received waveform is represented as:

```text
Received signal = Direct signal + Delayed echo
```

This illustrates how delayed propagation paths can produce constructive or destructive interference depending on the relative phase between signal components.

---

### 6. Matched filtering and delay detection

Creates a known chirp waveform, inserts a direct arrival and delayed echo into noisy received data, and applies cross-correlation to detect possible arrivals.

```text
examples/06_matched_filter_delay_detection.py
```

The correlation output produces strong peaks where the received waveform best matches the known chirp template.

---

### 7. Automatic peak detection

Extends the matched-filter workflow by automatically identifying candidate correlation peaks and selecting simplified direct-path and echo detections.

```text
examples/07_automatic_peak_detection.py
```

In the controlled example:

- Direct chirp arrival: approximately 50 ms
- Delayed echo arrival: approximately 170 ms
- Expected echo delay: 120 ms

The example also demonstrates how lower-SNR conditions can generate false candidate peaks, motivating thresholding and additional validation criteria in practical workflows.

---

## Example Outputs

### Frequency-domain analysis

The FFT reveals the two known frequency components of the combined signal.

![Frequency spectrum of the combined signal](figures/02_frequency_spectrum.png)

---

### Simplified multipath echo

A delayed and attenuated echo overlaps with the direct signal, illustrating constructive and destructive interference effects.

![Simplified multipath echo demonstration](figures/05_multipath_echo.png)

---

### Automatic matched-filter peak detection

Cross-correlation with a known chirp template identifies candidate arrivals. In this controlled example, the two strongest detected peaks correspond to the direct chirp and delayed echo.

![Automatic matched-filter peak detection](figures/07_automatic_peak_detection.png)

---

## Repository Structure

```text
underwater-acoustic-signal-analysis-demo/
│
├── README.md
├── requirements.txt
├── LICENSE
│
├── src/
│   └── acoustic_demo.py
│
├── examples/
│   ├── 01_signal_basics.py
│   ├── 02_frequency_domain.py
│   ├── 03_noise_and_snr.py
│   ├── 04_noisy_signal_fft.py
│   ├── 05_multipath_echo.py
│   ├── 06_matched_filter_delay_detection.py
│   └── 07_automatic_peak_detection.py
│
├── figures/
│   └── Generated plots
│
└── docs/
    └── Additional technical notes
```

---

## Installation

Create and activate a Python environment:

```bash
conda create -n underwater-demo python=3.11 -y
conda activate underwater-demo
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

---

## Running the Examples

Run an individual learning example from the project root folder:

```bash
python examples/01_signal_basics.py
python examples/02_frequency_domain.py
python examples/03_noise_and_snr.py
python examples/04_noisy_signal_fft.py
python examples/05_multipath_echo.py
python examples/06_matched_filter_delay_detection.py
python examples/07_automatic_peak_detection.py
```

Run the original compact demo:

```bash
python src/acoustic_demo.py
```

Generated figures are saved in the `figures/` directory.

---

## Key Observations

- Frequency-domain analysis can reveal structured signal components that are difficult to distinguish in noisy time-domain data.
- Multipath propagation can alter a received waveform through delayed and attenuated signal copies.
- The effect of an echo depends on delay, attenuation, and relative phase.
- Matched filtering can identify known waveforms in noisy received signals.
- In lower-SNR conditions, false correlation peaks may emerge; practical detection workflows require thresholding, timing constraints, and additional validation criteria.

---

## Limitations

This repository uses simplified assumptions:

- Gaussian additive noise
- A single delayed echo
- Simplified time-domain multipath representation
- No validated underwater propagation model
- No environmental effects such as depth-dependent sound-speed profiles, surface dynamics, seabed properties, Doppler physics, or real hydrophone data

The project is intended as a transparent learning exercise in basic acoustic signal analysis rather than a real-world underwater communication or detection system.

---

## Tools Used

- Python
- NumPy
- SciPy
- Matplotlib

---

## Author

**Chrysostomos Papamichail**  
Physicist and Materials Scientist  
Experimental R&D, Scientific Data Analysis and Technology Development