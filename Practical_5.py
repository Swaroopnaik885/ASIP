import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color
from scipy.signal import convolve2d

img = color.rgb2gray(io.imread("sample.jpg"))

kx = np.array([[-1, 1]])
ky = np.array([[-1], [1]])

gx = convolve2d(img, kx, mode="same", boundary="symm")
gy = convolve2d(img, ky, mode="same", boundary="symm")
gradient = np.hypot(gx, gy)

kernel = np.array([[0, -1, 0],
                   [-1, 4, -1],
                   [0, -1, 0]])
laplacian = convolve2d(img, kernel, mode="same", boundary="symm")

images = [img, gx, gy, gradient, laplacian]
titles = ["Original", "Gradient X", "Gradient Y",
          "Gradient Magnitude", "Laplacian"]

plt.figure(figsize=(15, 10))
for i in range(len(images)):
    plt.subplot(2, 3, i + 1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
