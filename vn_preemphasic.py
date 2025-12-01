import numpy as np
from matplotlib import pyplot as plt

Fmax = 5000
n = 500
f = np.linspace(0, Fmax, n)
Fs = 2 * Fmax
a = 0.98
H = np.sqrt(1 + a**2 - 2 * a * np.cos(2 * np.pi * f / Fs))
H = 20*np.log10(H)
plt.plot(f, H)

plt.plot([0, Fmax], [0, 0], 'r')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude (dB)')
plt.title('Frequency Response of Pre-emphasic')
plt.show()