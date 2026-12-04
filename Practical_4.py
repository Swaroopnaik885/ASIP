import numpy as np
import matplotlib.pyplot as plt
from skimage import io, exposure
from skimage.color import rgb2gray

img = io.imread("sample.jpg")
if img.ndim == 3:
    img = rgb2gray(img)

max_pixel = img.max()
if max_pixel > 1:
    img = img / 255.0

log_img = np.log1p(img) / np.log1p(img.max())
power_img = img ** 0.5
contrast_img = exposure.rescale_intensity(img)
hist_img = exposure.equalize_hist(img)
threshold_img = img > 0.5

pixels = img * 255
random_values = np.random.randint(0, 256, img.shape)
halftone_img = pixels > random_values

images = [img, log_img, power_img, contrast_img, hist_img, threshold_img, halftone_img]
titles = ["Original", "Log", "Power-law", "Contrast",
          "Histogram Equalization", "Thresholding", "Halftoning"]

plt.figure(figsize=(15, 11))
for i in range(len(images)):
    plt.subplot(3, 3, i + 1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
