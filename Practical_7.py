import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color, filters

img = color.rgb2gray(io.imread("sample.jpg"))

smoothed = filters.gaussian(img, sigma=5)

sharpened = np.clip(img + filters.laplace(img), 0, 1)

amount = 5
detail = img - smoothed
unsharp = np.clip(img + amount * detail, 0, 1)

images = [img, smoothed, sharpened, unsharp]
titles = ["Original", "Smoothing", "Sharpening", "Unsharp Masking"]

plt.figure(figsize=(15, 9))
for i in range(len(images)):
    plt.subplot(1, 4, i + 1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
