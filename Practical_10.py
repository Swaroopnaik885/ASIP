import matplotlib.pyplot as plt
import numpy as np
from skimage import io, color, feature, transform

img = color.rgb2gray(io.imread("sample.jpg"))

corners = feature.corner_harris(img)
_, hog = feature.hog(img, pixels_per_cell=(16, 16),
                     cells_per_block=(1, 1), visualize=True)
blobs = feature.blob_log(img, max_sigma=30, threshold=0.1)

small_img = transform.resize(img, (32, 32))
integral = transform.integral_image(small_img)
coords, types = feature.haar_like_feature_coord(
    32, 32, feature_type="type-2-x"
)
n = min(16, len(coords))
haar = feature.haar_like_feature(
    integral, 0, 0, 32, 32,
    feature_type=types[:n], feature_coord=coords[:n]
)

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(img, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(corners, cmap="gray")
plt.title("Harris Corners")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(hog, cmap="gray")
plt.title("HoG Features")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(img, cmap="gray")
for y, x, r in blobs:
    plt.gca().add_patch(
        plt.Circle((x, y), r * np.sqrt(2), fill=False, color="red", linewidth=1.5)
    )
plt.title("LoG Blob Detection")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(small_img, cmap="gray")
plt.title("Haar Input Image")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.bar(range(n), haar)
plt.title("Haar Feature Values")
plt.xlabel("Feature Number")

plt.tight_layout()
plt.show()
