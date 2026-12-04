# ASIP – Applied Signal and Image Processing

This repository contains the programs and practical work for **Applied Signal and Image Processing (ASIP)**.

## Practicals

| Practical No. | Practical Name / Aim |
|---:|---|
| 1 | **Upsampling, Downsampling and FFT:** To write a program to demonstrate upsampling and downsampling on image/speech signals and use Fast Fourier Transform (FFT) to compute the Discrete Fourier Transform (DFT). |
| 2 | **Triangle Wave and Correlation:** To write a program to generate and plot a three-period triangle signal and compute the autocorrelation of the signal. |
| 3 | **Convolution and Template Matching:** To write a program to demonstrate convolution operation and template matching on sound/image data. |
| 4 | **Pixel Intensity Transformations:** To write a program to implement log and power-law transformations, contrast adjustment, histogram equalization, thresholding and halftoning. |
| 5 | **Gradient and Laplacian Operations:** To write a program to enhance images using image derivatives by implementing Gradient and Laplacian operations. |
| 6 | **Linear and Nonlinear Noise Smoothing:** To write a program to implement linear and nonlinear noise smoothing techniques on a suitable image or sound signal. |
| 7 | **Image Enhancement Filters:** To write a program to perform image enhancement using smoothing, sharpening and unsharp masking filters. |
| 8 | **Edge Detection Techniques:** To write a program to apply edge detection techniques such as Sobel, Canny, Roberts, Scharr and Prewitt to extract meaningful information from images. |
| 9 | **Morphological Image Processing:** To write a program to implement various morphological image processing techniques such as erosion, dilation, opening, closing, skeletonization and boundary extraction. |
| 10 | **Image Feature Extraction:** To write a program to extract image features using corner and blob detectors, Histogram of Oriented Gradients (HoG) and Haar features. |

## Requirements

- Python
- NumPy
- Matplotlib
- SciPy
- scikit-image
- OpenCV

## Installation

Install all required Python packages at once. You do not need to install them separately for each practical.

### Windows CMD

1. Open **Command Prompt**.
2. Run:

```bat
py -m pip install --upgrade numpy matplotlib scipy scikit-image opencv-python
```

If `py` is not recognized, use:

```bat
python -m pip install --upgrade numpy matplotlib scipy scikit-image opencv-python
```

This installs the five required packages and their dependencies.

## Verify the Installation

Run the following command in Command Prompt:

```bat
python -c "import numpy, matplotlib, scipy, skimage, cv2; print('All libraries installed successfully!')"
```

If the terminal displays:

```text
All libraries installed successfully!
```

the required libraries are available in that Python environment.

## Important Notes

- Install the packages only once in the Python environment you will use for the practicals.
- All 10 practical programs can use the installed packages.
- If you use a different Python environment or virtual environment, install the packages in that environment as well.

---
