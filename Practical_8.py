import matplotlib.pyplot as plt
from skimage import io, color, feature, filters

img = color.rgb2gray(io.imread("sample.jpg"))

sobel = filters.sobel(img)
canny = feature.canny(img, sigma=2)
roberts = filters.roberts(img)
scharr = filters.scharr(img)
prewitt = filters.prewitt(img)

images = [img, sobel, canny, roberts, scharr, prewitt]
titles = ["Original Image", "Sobel Edge Detection", "Canny Edge Detection",
          "Roberts Edge Detection", "Scharr Edge Detection", "Prewitt Edge Detection"]

plt.figure(figsize=(12, 10))
for i in range(len(images)):
    plt.subplot(2, 3, i + 1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
