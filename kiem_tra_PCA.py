from sklearn.decomposition import PCA
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng()
n = 7200
a = rng.normal(size=(n,2))

pca = PCA(whiten=True)