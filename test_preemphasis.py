import matplotlib.pyplot as plt
import numpy as np
def Fourier(x):
    M = len(x)
    XR = np.zeros((M,), np.float32)
    XL = np.zeros((M,), np.float32)
    for m in range(M):
        XR[m] = 0
        XL[m] = 0
        for n in range(M):
            XR[m] += x[n] * np.cos(2 * np.pi * m * n / M)
            XL[m] -= x[n] * np.sin(2 * np.pi * m * n / M)
    Spectrum = np.sqrt(XR**2 + XL**2)
    return Spectrum

n = 500
x1 = np.linspace(0, 2*2*np.pi, n)
y1 = np.sin(x1)

x2 = np.linspace(0, 50*2*np.pi, n)
y2 = np.sin(x2)

S= Fourier(y)
L = len(S)
f = open('spectrum.txt', 'wt')
s=''
for i in range(L):
    s += "%3d -----> %10.6f\n" % (i, S[i])
f.write(s)

plt.plot(S)
plt.show()