import cv2 as cv
import matplotlib.pyplot as plt
from skimage import io

img = io.imread("sample.jpg")
img = cv.cvtColor(img, cv.COLOR_RGB2GRAY)

linear = cv.GaussianBlur(img, (21, 21), 0)

nonlinear = cv.medianBlur(img, 21)

plt.figure(figsize=(18, 10))

plt.subplot(1, 3, 1)
plt.imshow(img, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(linear, cmap="gray")
plt.title("Linear Smoothing")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(nonlinear, cmap="gray")
plt.title("Nonlinear Smoothing")
plt.axis("off")

plt.tight_layout()
plt.show()
