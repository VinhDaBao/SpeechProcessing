import numpy as np
np.random.seed(100)
rng  = np.random.default_rng()
n = 7200
a = rng.normal(size=(n,2))
U, S, Vh = np.linalg.svd(a, full_matrices=True)
print("U = ")
print(U.shape)
print("S = ")
print(S.shape)
print("Vh = ")
print(Vh.shape)
X_white = np.dot(a, Vh)

Vt = Vh.T
y = np.matmul(a, Vt)
C = np.zeros((2,2), dtype='float32')
for i in range(n):
    C[0,0] += y[i,0]*y[i,0]
    C[0,1] += y[i,0]*y[i,1]
    C[1,0] += y[i,1]*y[i,0]
    C[1,1] += y[i,1]*y[i,1]
C /= n
Cx =np.matmul(a.T, a) / n
print("C_x = ")
print(Cx)