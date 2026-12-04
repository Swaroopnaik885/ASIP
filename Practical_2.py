import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

t = np.linspace(0, 3, 300)
triangle_sig = signal.sawtooth(2 * np.pi * 1 * t, width=0.5)

correlation = np.correlate(triangle_sig, triangle_sig, mode="full")
lags = np.arange(-len(triangle_sig) + 1, len(triangle_sig))

plt.figure(figsize=(10, 5))

plt.subplot(2, 1, 1)
plt.plot(t, triangle_sig, color="g")
plt.title("3-Period Triangle Wave Signal")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(lags, correlation, color="r")
plt.title("Autocorrelation of the Signal (Peaks reveal periodicity)")
plt.xlabel("Lags (Sample Shift)")
plt.ylabel("Correlation Value")
plt.grid(True)

plt.tight_layout()
plt.show()
