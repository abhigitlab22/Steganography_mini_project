

from PIL import Image

# Function to hide a message


def hide_message():

    image_path = input("Enter image path: ")
    message = input("Enter secret message: ")

    try:
        img = Image.open(image_path).convert("RGB")
    except Exception:
        print("Could not open image!")
        return

    # Convert message into binary
    message_bytes = message.encode("utf-8")

    # Add identification code
    signature = "STG1"

    signature_bits = ''.join(
        format(ord(char), "08b") for char in signature
    )

    length_bits = format(len(message_bytes), "032b")

    message_bits = ''.join(
        format(byte, "08b") for byte in message_bytes
    )

    all_bits = signature_bits + length_bits + message_bits

    # Get individual RGB values
    pixels = list(img.getdata())

    channels = [
        value for pixel in pixels for value in pixel
    ]

    # Check image capacity
    if len(all_bits) > len(channels):
        print("Image is too small for this message!")
        return

    # Hide message using LSB
    for i, bit in enumerate(all_bits):
        channels[i] = (channels[i] & 254) | int(bit)

    # Rebuild image pixels
    new_pixels = [
        tuple(channels[i:i+3])
        for i in range(0, len(channels), 3)
    ]

    img.putdata(new_pixels)

    output_path = input("Enter output image name: ")

    if not output_path.lower().endswith(".png"):
        output_path += ".png"

    try:
        img.save(output_path, format="PNG")
        print("\nMessage hidden successfully!")
        print("Saved as:", output_path)

    except Exception:
        print("Could not save the image!")


# Function to extract a message
def extract_message():

    image_path = input("Enter hidden image path: ")

    try:
        img = Image.open(image_path).convert("RGB")
    except Exception:
        print("Could not open image!")
        return

    # Get individual RGB values instead of pixel tuples
    pixels = list(img.getdata())

    channels = [
        value for pixel in pixels for value in pixel
    ]

    # Check image size
    if len(channels) < 64:
        print("No hidden message found!")
        return

    # Extract identification code
    signature_bits = ''.join(
        str(value & 1) for value in channels[:32]
    )

    signature = ''.join(
        chr(int(signature_bits[i:i+8], 2))
        for i in range(0, 32, 8)
    )

    # Check identification code
    if signature != "STG1":
        print("\nNo hidden message found!")
        return

    # Extract message length
    length_bits = ''.join(
        str(value & 1) for value in channels[32:64]
    )

    message_length = int(length_bits, 2)

    total_bits = 64 + message_length * 8

    if message_length == 0 or total_bits > len(channels):
        print("\nNo valid hidden message found!")
        return

    # Extract message
    message_bits = ''.join(
        str(value & 1)
        for value in channels[64:total_bits]
    )

    message_bytes = bytes(
        int(message_bits[i:i+8], 2)
        for i in range(0, len(message_bits), 8)
    )

    try:
        message = message_bytes.decode("utf-8")
        print("\nHidden message:", message)

    except UnicodeDecodeError:
        print("\nNo valid hidden message found!")



# Main program
while True:

    print("\n===== IMAGE STEGANOGRAPHY =====")
    print("1. Hide a message")
    print("2. Extract a message")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hide_message()

    elif choice == "2":
        extract_message()

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
