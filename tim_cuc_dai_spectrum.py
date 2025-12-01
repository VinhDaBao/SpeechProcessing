from itertools import product
import numpy as np
N=8
x = np.zeros((N,), dtype='float32')
xS = np.zeros((N,N), dtype='float32')
maxS =[0.0]*N
print(maxS)
def run():
    for a, b, c, d, e, f, g, h in product(range(-4,4), repeat=8):
        x[:] = [a, b, c, d, e, f, g, h]
        X = np.fft.fft(x, N)  # Phép biến đổi Fourier nhanh (FFT)
        S = np.sqrt(X.real**2 + X.imag**2)  # Biên độ phổ
        for i in range(N):
            if S[i] > maxS[i]:
                maxS[i] = S[i]
                xS[i] = x.copy()

run()

for i in range(8):
    print(f"Max S[{i}] = {maxS[i]:10.2f}")
    for j in range(8):
        print('%4.0f' % xS[i][j], end=' ') 
    print()