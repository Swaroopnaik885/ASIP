import matplotlib.pyplot as plt
from skimage import io, color, morphology

img = color.rgb2gray(io.imread("sample.jpg"))
binary = img > 0.4

footprint = morphology.disk(5)

eroded = morphology.erosion(binary, footprint)
dilated = morphology.dilation(binary, footprint)
opened = morphology.opening(binary, footprint)
closed = morphology.closing(binary, footprint)

white_tophat = morphology.white_tophat(binary, footprint)
black_tophat = morphology.black_tophat(binary, footprint)

skeleton = morphology.skeletonize(binary)
convex_hull = morphology.convex_hull_image(binary)
small_objects_removed = morphology.remove_small_objects(
    binary, max_size=499, connectivity=1
)
boundary = binary & ~morphology.erosion(binary)

rectangular_footprint = morphology.footprint_rectangle((3, 3))
beucher_gradient = morphology.dilation(
    img, footprint=rectangular_footprint
) - morphology.erosion(img, footprint=rectangular_footprint)

images = [
    binary, eroded, dilated, convex_hull, closed, opened,
    skeleton, white_tophat, black_tophat, small_objects_removed,
    boundary, beucher_gradient
]
titles = [
    "Original Image", "Erosion", "Dilation", "Convex Hull",
    "Closing", "Opening", "Skeletonized", "White Top Hat",
    "Black Top Hat", "Small Objects Removed", "Boundary Extracted",
    "Beucher Gradient"
]

plt.figure(figsize=(12, 16))
for i in range(len(images)):
    plt.subplot(4, 3, i + 1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
