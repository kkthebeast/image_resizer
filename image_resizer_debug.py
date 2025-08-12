import sys
from PIL import Image
import os

MAX_SIZE = (800, 600)

def resize_image(image_path):
    try:
        print(f"\nOpening image: {image_path}")  # Debugging message with newline at the beginning
        img = Image.open(image_path)

        print(f"\nChecking size for: {image_path}")  # Debugging message with newline
        if img.size[0] > MAX_SIZE[0] or img.size[1] > MAX_SIZE[1]:
            print(f"\nResizing image: {image_path}")  # Debugging message with newline
            img.thumbnail(MAX_SIZE)
            img.save(image_path, optimize=True, quality=85)  # Adjust quality for file size
            print(f"\n{image_path} resized and saved successfully.")
        else:
            print(f"\n{image_path} does not need resizing.")
    except Exception as e:
        print(f"\nError processing {image_path}: {e}")

if __name__ == "__main__":
    print("\nScript started.")  # Debugging message with newline
    if len(sys.argv) < 2:
        print("\nNo image files provided. Usage: python image_resizer.py <image_file_1> <image_file_2> ...")
    else:
        print(f"\nImage files to process: {sys.argv[1:]}")  # Debugging message with newline
        for image_path in sys.argv[1:]:
            resize_image(image_path)

    input("\nPress Enter to exit...")  # Pause at the end for diagnostics with newline

