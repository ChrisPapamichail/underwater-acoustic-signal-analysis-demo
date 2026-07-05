\# Learning Workflow and Technical Notes



This document summarises the signal-processing concepts explored in the accompanying Python examples.



The purpose of the project is educational: to build practical understanding of basic acoustic signal analysis, noise effects, multipath propagation, and template-based detection.



\---



\## 1. Sinusoidal Signals



A sinusoidal signal can be expressed as:



```text

x(t) = A × sin(2πft)

```



where:



\- `A` is the amplitude

\- `f` is the frequency in Hertz

\- `t` is time



Frequency describes how many cycles occur per second:



```text

1 Hz = 1 cycle per second

```



Amplitude describes the magnitude of the oscillation.



The first examples demonstrate that changing frequency changes how rapidly the waveform oscillates, while changing amplitude changes the height of the waveform without changing its frequency.



\---



\## 2. Signal Superposition



A more complex waveform can be created by adding simpler signals together.



For example:



```text

combined signal = sine wave at 10 Hz + sine wave at 25 Hz

```



In the time domain, the resulting waveform may not resemble a simple sine wave. However, frequency-domain analysis can reveal the individual frequency components.



This principle is known as superposition.



\---



\## 3. Fast Fourier Transform



The Fast Fourier Transform, or FFT, converts a signal from the time domain into the frequency domain.



```text

Time domain:

How does amplitude change with time?



Frequency domain:

Which frequencies are present in the signal?

```



For a signal composed of 10 Hz and 25 Hz sine waves, the FFT produces peaks at:



\- 10 Hz

\- 25 Hz



The height of each peak is related to the amplitude of the corresponding frequency component.



\---



\## 4. Gaussian Noise and Signal-to-Noise Ratio



Gaussian noise is a random signal component that can distort a measured waveform.



The Signal-to-Noise Ratio, or SNR, compares useful signal power with noise power:



```text

SNR (dB) = 10 × log10(signal power / noise power)

```



Interpretation:



\- High SNR: the useful signal is much stronger than the noise.

\- 0 dB SNR: signal and noise have approximately equal average power.

\- Negative SNR: noise power is greater than signal power.



In the examples, decreasing SNR makes the time-domain signal more difficult to interpret. However, the original frequency components may remain identifiable through FFT analysis because structured signal energy concentrates around specific frequencies, while random noise is distributed more broadly.



\---



\## 5. Multipath Propagation



In an acoustic environment, a transmitted waveform may reach a receiver through more than one propagation path.



A simplified representation is:



```text

received signal = direct signal + delayed and attenuated echo

```



In underwater environments, delayed paths may arise from reflections from:



\- the water surface

\- the seabed

\- underwater structures or objects



The effect of the delayed echo depends on:



\- echo delay

\- attenuation

\- relative phase



When direct and delayed signals arrive in phase, they may reinforce one another. This is constructive interference.



When they arrive out of phase, they may partially cancel. This is destructive interference.



\---



\## 6. Chirp Signals



A chirp is a signal whose frequency changes with time.



In this project, a linear chirp is used:



```text

frequency increases gradually from an initial value to a final value

```



For example:



```text

40 Hz → 120 Hz

```



A chirp has a recognisable time-frequency signature and is useful for demonstrating signal detection, timing, and delay-estimation concepts.



\---



\## 7. Cross-Correlation and Matched Filtering



Matched filtering uses a known transmitted waveform as a template.



The known template is compared with the received signal at many possible time positions.



```text

Known chirp template

&#x20;       ↓

Compare with received signal at different candidate delays

&#x20;       ↓

Calculate correlation strength

&#x20;       ↓

Strong correlation peak = possible waveform arrival

```



When the received signal contains a copy of the known chirp, the correlation output produces a strong peak near the corresponding arrival time.



In the controlled examples:



\- a direct chirp arrival is inserted at approximately 50 ms

\- a delayed echo is inserted at approximately 170 ms

\- the correlation output reveals peaks near both expected arrival times



\---



\## 8. Automatic Peak Detection



The final example performs a simplified automatic detection workflow:



```text

Known chirp

→ Noisy received waveform

→ Cross-correlation

→ Candidate peaks

→ Selection of strongest peaks

→ Direct-arrival and echo-delay estimates

```



Candidate peaks are detected using a minimum correlation threshold and a minimum separation distance.



This prevents nearby oscillations in the correlation output from being interpreted as multiple independent arrivals.



In low-SNR conditions, false candidates may still appear. This highlights an important practical point:



> A real detection workflow would require additional criteria, such as adaptive thresholds, timing windows, repeated measurements, and physical constraints.



\---



\## 9. Delay Estimation



Once direct and echo arrival times are identified, the echo delay can be estimated as:



```text

estimated echo delay = echo arrival time − direct arrival time

```



In the controlled example:



```text

Direct arrival: approximately 0.050 s

Echo arrival: approximately 0.169–0.170 s

Expected echo delay: 0.120 s

```



With a sampling rate of 1000 Hz:



```text

time resolution = 1 / 1000 s = 1 ms

```



Therefore, an error of approximately 1 ms corresponds to one sample interval and is consistent with the temporal resolution of the simplified simulation.



\---



\## Scope and Limitations



The examples use simplified assumptions to focus on the underlying signal-processing concepts.



They do not include:



\- validated underwater acoustic propagation physics

\- real hydrophone measurements

\- variable sound-speed profiles

\- surface motion or seabed effects

\- realistic Doppler modelling

\- adaptive detection thresholds

\- source classification

\- localisation or tracking algorithms



The project should therefore be understood as a transparent learning exercise in acoustic signal analysis, not as a deployable underwater detection or communication system.

