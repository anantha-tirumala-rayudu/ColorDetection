# Color Detection Project

This project implements a color detection application using Python and OpenCV. It allows users to identify specific colors in an image through an interactive interface.

## Prerequisites

- Python 3.x
- OpenCV (`opencv-python`)
- NumPy (`numpy`)

## Installation

1. Clone or download this project.
2. Install the required dependencies using pip:

```bash
pip install opencv-python numpy
```

## Usage

Run the script by providing an image file as an argument:

```bash
python color_detect.py --image sample.jpg
```

### Controls

Once the program is running, three windows will appear:
- **Original**: Displays the input image. **Click anywhere on this image** to automatically select the color under your cursor and update the trackbars!
- **Trackbars**: Contains sliders for Lower and Upper limits of HSV (Hue, Saturation, Value) channels.
- **Mask**: Displays the binary mask (white for matched areas, black for the rest).
- **Detected**: Displays the original image with the mask applied, revealing only the detected color.

**Interactive Feature**: You can fine-tune the detection by manually adjusting the trackbars to broaden or narrow the color range.

Press the **ESC** key to exit the application.

## Learning Outcomes
- Understanding Color spaces (RGB/HSV)
- Pixel operations
- Mouse callbacks in OpenCV
- Basic UI sliders integration
