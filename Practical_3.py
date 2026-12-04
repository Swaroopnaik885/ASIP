import cv2
import numpy as np
import matplotlib.pyplot as plt

image = np.zeros((100, 100), dtype=np.uint8)
image[30:70, 30:70] = 255

kernel_sobel_v = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
], dtype=np.float32)

convolved_image = cv2.filter2D(src=image, ddepth=-1, kernel=kernel_sobel_v)

scene = np.zeros((200, 200), dtype=np.uint8)
cv2.circle(scene, (50, 50), 20, 180, -1)
cv2.rectangle(scene, (120, 120), (160, 160), 255, -1)

template = scene[120:160, 120:160].copy()
match_result = cv2.matchTemplate(scene, template, cv2.TM_CCOEFF_NORMED)
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(match_result)

top_left = max_loc
h, w = template.shape
bottom_right = (top_left[0] + w, top_left[1] + h)

matched_scene = scene.copy()
cv2.rectangle(matched_scene, top_left, bottom_right, 255, 2)

fig, axes = plt.subplots(2, 3, figsize=(12, 8))

axes[0, 0].imshow(image, cmap='gray')
axes[0, 0].set_title("1. Original Image")

axes[0, 1].imshow(convolved_image, cmap='gray')
axes[0, 1].set_title("2. Convolved (Edge Output)")

axes[0, 2].imshow(convolved_image > 0, cmap='gray')
axes[0, 2].set_title("3. Post-Convolution Binary Edges")

axes[1, 0].imshow(template, cmap='gray')
axes[1, 0].set_title("4. Search Template")

axes[1, 1].imshow(scene, cmap='gray')
axes[1, 1].set_title("5. Input Scene")

axes[1, 2].imshow(matched_scene, cmap='gray')
axes[1, 2].set_title(f"6. Matched Target (Score: {max_val:.2f})")

for ax in axes.ravel():
    ax.axis('off')

plt.tight_layout()
plt.show()
