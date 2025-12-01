import numpy as np

x = [[1,3],[5,7],[9,11]]

x = np.array(x)
print("X = ")
print(x)



m = np.mean(x, axis=0)

print("Mean = ")
print(m)

x = x - m
print("X - Mean = ")
print(x)
