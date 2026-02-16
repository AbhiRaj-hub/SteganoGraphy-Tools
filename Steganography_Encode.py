from PIL import Image
import sys


def text_to_binary(text):
    return ''.join(format(ord(char), '08b')for char in text)


def encode_message(image_path,message,output_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    width, height = img.size
    pixels = img.load()
    message_with_delimiter = message + "###END###"
    binary_message = text_to_binary(message_with_delimiter)
    message_length = len(binary_message)
    max_bytes = width * height * 3
    if message_length > max_bytes:
        raise Exception("Message too long")

    binary_index = 0
    for y in range(height):
        for x in range(width):
            if binary_index >= message_length:
                break

            r, g, b = pixels[x, y]
            if binary_index < message_length:
                r = (r & 0xFE) | int(binary_message[binary_index])
                binary_index += 1
            if binary_index < message_length:
                g = (g & 0xFE) | int(binary_message[binary_index])
                binary_index += 1
            if binary_index < message_length:
                b = (b & 0xFE) | int(binary_message[binary_index])
                binary_index += 1

            pixels[x, y] = (r, g, b)
        if binary_index >= message_length:
            break

    img.save(output_path, 'PNG')
    print("Message Successfully Encoded\nSaved to " + output_path)


def main():
    print("""
        █▀▀ █▄░█ █▀▀ █▀█ █▀▄ █▀▀
        ██▄ █░▀█ █▄▄ █▄█ █▄▀ ██▄
        (Steganography: Encoder Tool)
        """)
    if len(sys.argv) != 4:
        print("Usage: python Steganography_Encode.py <image_path> <message> <output_path>")
        sys.exit(1)

    input_image = sys.argv[1]
    message = sys.argv[2]
    output_image = sys.argv[3]
    try:
        encode_message(input_image, message, output_image)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
