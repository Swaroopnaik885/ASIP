import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft

fs = 100
t = np.linspace(0, 1, fs, endpoint=False)
signal = np.sin(2 * np.pi * 5 * t)

downsampled_signal = signal[::2]

upsampled_signal = np.zeros(len(signal) * 2)
upsampled_signal[::2] = signal

N = len(signal)
fft_spectrum = fft(signal)
frequencies = np.fft.fftfreq(N, d=1/fs)

plt.figure(figsize=(10, 8))

plt.subplot(4, 1, 1)
plt.plot(t, signal, color="tab:blue", alpha=0.5, label="Continuous Waveform")
plt.stem(t, signal, linefmt="C0-", markerfmt="C0o", basefmt="k-", label="Samples (100 Hz)")
plt.title("Original Signal (5 Hz Sine Wave @ 100 Hz fs)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.legend(loc="upper right")

plt.subplot(4, 1, 2)
plt.stem(np.arange(len(downsampled_signal)), downsampled_signal,
         linefmt="C1-", markerfmt="C1o", basefmt="k-", label="Downsampled (x2)")
plt.title("Downsampled Signal (Every 2nd sample retained, 50 samples total)")
plt.xlabel("Sample Index [n]")
plt.ylabel("Amplitude")
plt.legend(loc="upper right")

plt.subplot(4, 1, 3)
plt.stem(np.arange(len(upsampled_signal)), upsampled_signal,
         linefmt="C2-", markerfmt="C2o", basefmt="k-", label="Upsampled (Zero-Inserted)")
plt.title("Upsampled Signal (Zero-Inserted, 200 samples total)")
plt.xlabel("Sample Index [n]")
plt.ylabel("Amplitude")
plt.legend(loc="upper right")

plt.subplot(4, 1, 4)
plt.plot(frequencies[:N // 2], np.abs(fft_spectrum[:N // 2]),
         color="tab:red", label="Magnitude Spectrum")
plt.title("FFT Frequency Spectrum (Identifies active frequencies)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.legend(loc="upper right")

plt.tight_layout()
plt.show()
