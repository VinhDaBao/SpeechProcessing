import numpy as np
x = np.array([i for i  in range(1,17,1)], dtype='float32')
N = len(x)

X = np.fft.fft(x,N)

print(X.real)
print(X.imag)

print('Spectrum')
S = np.sqrt(X.real**2 + X.imag**2)
print(S)