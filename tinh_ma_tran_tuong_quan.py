import numpy as np
from sklearn.decomposition import PCA
f = open("mix_01.txt", "rt")
data = f.read()
f.close()
data = data.split()
x1 = []
for value in data:
    x1.append(float(value) ) #/32768 để chuẩn hóa, +1 để tránh âm
    
f = open("mix_02.txt", "rt")
data = f.read()
f.close()
data = data.split()
x2 = []
for value in data:
    x2.append(float(value))
    
n = len(x2)
X = np.zeros((n,2), dtype='float32')

for i in range(n):
    X[i,0] = x1[i]
    X[i,1] = x2[i]
m = np.mean(X, axis=0)
X = X - m

C = np.matmul(X.T, X) / n
print("Ma trận hiệp phương sai C = ")
print(C)
pca = PCA(whiten=True)

X_white = pca.fit_transform(X)  
Cx_white = np.cov(X_white, rowvar=False)
print("Ma trận hiệp phương sai sau khi làm trắng Cx_white = ")
print(Cx_white)