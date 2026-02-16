Lightweight Python LSB Steganography tools for hiding and revealing messages in PNG images.

## Setup
1. Install Python 3.x
2. Install Pillow: `pip install Pillow`

## Usage
- **Encode**: `python Steganography_Encode.py input.png "Secret" output.png`
- **Decode**: `python Steganography_Decode.py output.png`

## How it works
The tool modifies the Least Significant Bit (LSB) of the RGB channels in each pixel.
Changes are mathematically minute, making the modification invisible.
