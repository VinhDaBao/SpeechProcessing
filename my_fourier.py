import numpy as np

def DFT(x, N):
    XR = np.zeros(N, dtype='float32')
    XI = np.zeros(N, dtype='float32')
    for k in range(N):
        XI[k] = 0.0
        XR[k] = 0.0
        for n in range(N):
            angle = 2 * np.pi * k * n / N
            XR[k] += x[n] * np.cos(angle)
            XI[k] -= x[n] * np.sin(angle)
    return XR, XI
def IDFT(XR, XI, N):
    xr = np.zeros(N, dtype='float32')
    xi = np.zeros(N, dtype='float32')
    for n in range(N):
        xr[n] = 0.0
        xi[n] = 0.0
        for k in range(N):
            angle = 2 * np.pi * k * n / N
            xr[n] += XR[k] * np.cos(angle) - XI[k] * np.sin(angle)
            xi[n] += XR[k] * np.sin(angle) + XI[k] * np.cos(angle)
        xr[n] /= N
        xi[n] /= N
    return xr, xi

x = np.array([i for i  in range(1,17,1)], dtype='float32')
print(x)
XR, XI = DFT(x, len(x))
xr, xi = IDFT(XR, XI, len(x))
for i in range(len(xr)):
    print('%4.0f' % xr[i], end=' ')

for i in range(len(xi)):
    print('%4.0f' % xi[i], end=' ') 

S = XR**2 + XI**2
print('\nSpectrum')
print(np.sqrt(S))