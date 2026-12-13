# Image Steganography Using LSB

## Project Overview

Image Steganography Using LSB is a beginner-friendly Python command-line mini project that hides a secret text message inside a PNG image.

The project uses the **Least Significant Bit (LSB)** technique. It stores the message length and message data in the least significant bits of the image's RGB colour values. A small identification signature (`STG1`) is added so the program can check whether an image was created by this project.

## Features

- Hide a text message inside a PNG image.
- Extract a hidden message from a PNG image created by this program.
- Choose the input image and output filename through the command line.
- Check whether the image has enough capacity for the message.
- Detect images that do not contain the project's identification signature.
- Keep displaying the menu until the user chooses Exit.

## Requirements

- Python 3
- Pillow


## How to Run

Run the program from the terminal:

```bash
python steganography.py
```

The menu will appear:

```text
===== IMAGE STEGANOGRAPHY =====
1. Hide a message
2. Extract a message
3. Exit
```

### Hide a message

1. Select option `1`.
2. Enter the path of the PNG image you want to use.
3. Type the secret sentence.
4. Enter an output filename, for example `hidden_image.png`.
5. The program saves a new PNG image containing the hidden message.

### Extract a message

1. Select option `2`.
2. Enter the path of the PNG image created by the program.
3. The program checks for the `STG1` signature.
4. If the signature is found and the data is valid, the hidden sentence is displayed. Otherwise, the program reports that no valid hidden message was found.

### Exit

Select option `3` to close the program.

## How LSB Steganography Works

A colour image is made up of pixels. Each pixel has three colour values: Red, Green and Blue. Each colour value is represented by 8 bits.

The LSB method stores one message bit in the last bit of a colour value. Changing this bit usually makes only a very small difference to the colour.

The program:

1. Converts the message into UTF-8 bytes.
2. Converts the message data into binary.
3. Adds the `STG1` signature and the message length.
4. Stores the bits in the image's RGB values.
5. Reads those bits back to reconstruct the message during extraction.

## Important Notes and Limitations

- **Use PNG images.** The hidden output must remain in PNG format.
- Do not convert the generated image to JPG/JPEG, resize it, or edit and resave it. Lossy compression and image changes can destroy the hidden data.
- The image must have enough pixels to store the signature, message length and message.
- This project demonstrates **steganography, not encryption**. The message is hidden, but it is not encrypted. Someone who knows the extraction method may be able to read it.
- The `STG1` signature helps identify images made with this program; it is not a security or authenticity guarantee.

## Project Files

```text
Image_Steganography/
│
├── steganography.py
└── README.md
├── embed.jpg
├── hidden.jpg
```

## Possible Future Improvements

- Add AES encryption before hiding the message.
- Add password-based message protection.
- Improve error handling and image validation.
- Support hiding files as well as text messages.

## Learning Outcomes

By completing this project, students practise:

- Python functions, loops and conditional statements.
- Binary and byte conversion.
- Basic image processing with Pillow.
- Least Significant Bit (LSB) steganography.
- Encoding and extracting hidden text.

## Installation

1. Install Python 3 if it is not already installed.
2. Open a terminal in the project folder.
3. Install Pillow:

```bash
python -m pip install Pillow
```

