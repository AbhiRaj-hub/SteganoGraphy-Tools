from PIL import Image
import sys


def binary_to_text(binary_string):
    text = ''
    for i in range(0, len(binary_string), 8):
        byte = binary_string[i:i+8]
        if len(byte) == 8:
            text += chr(int(byte, 2))
    return text


def decode_message(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    width, height = img.size
    pixels = img.load()
    binary_message = ''
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            binary_message += str(r & 1)
            binary_message += str(g & 1)
            binary_message += str(b & 1)

    decoded_text = binary_to_text(binary_message)

    delimiter = "###END###"
    end_index = decoded_text.find(delimiter)
    if end_index == -1:
        raise Exception("Could not find the message")

    message = decoded_text[:end_index]
    return message


def main():
    print("""
        █▀▄ █▀▀ █▀▀ █▀█ █▄█ █▀█ ▀█▀
        █▄▀ ██▄ █▄▄ █▀▄ ░█░ █▀▀ ░█░
        (Steganography: DECRYPT Tool)
        """)
    if len(sys.argv) != 2:
        print("Usage: python Steganography_Decode.py <encoded_image.png>")
        sys.exit(1)

    input_image = sys.argv[1]
    try:
        message = decode_message(input_image)
        print("Message Successfully Decoded\nHIdden Message: ")
        print("-"*50)
        print(message)
        print("-"*50)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
