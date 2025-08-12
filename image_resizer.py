import sys
from PIL import Image
import os
import shutil
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

MAX_SIZE = (800, 600)

def create_output_dir():
    base_path = os.path.dirname(sys.executable)  # Change to sys.argv[0] if running script directly
    output_dir = os.path.join(base_path, "Output", datetime.now().strftime("%Y-%m-%d"))
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def resize_image(image_path, output_dir):
    try:
        print(f"Opening image: {image_path}")  # Debugging message
        img = Image.open(image_path)

        print(f"Checking size for: {image_path}")  # Debugging message
        output_path = os.path.join(output_dir, os.path.basename(image_path))

        if img.size[0] > MAX_SIZE[0] or img.size[1] > MAX_SIZE[1]:
            print(f"Resizing image: {image_path}")  # Debugging message
            img.thumbnail(MAX_SIZE)
            img.save(output_path, optimize=True, quality=85)  # Adjust quality for file size
            print(f"{output_path} resized and saved successfully.")
        else:
            print(f"{image_path} is under the max size, copying without resizing.")
            shutil.copy2(image_path, output_path)  # Copy the image to the output directory

    except Exception as e:
        print(f"Error processing {image_path}: {e}")

def confirm_conversion():
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    message_text = "\nDo you want to convert the selected pictures?\n"
    return messagebox.askyesno("Confirm Conversion - Author: Keith King - Year: 2024", message_text)

def show_completion_message():
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showinfo("Process Complete", "Image processing is completed.")

if __name__ == "__main__":
    print("Script started.")  # Debugging message
    if len(sys.argv) < 2:
        print("No image files provided. Usage: python image_resizer.py <image_file_1> <image_file_2> ...")
        messagebox.showinfo("Information", "This program is designed to be used by dragging and dropping images or via command line.")
    else:
        output_dir = create_output_dir()
        if confirm_conversion():  # Show confirmation dialog
            print(f"Image files to process: {sys.argv[1:]}")  # Debugging message
            for image_path in sys.argv[1:]:
                print("\n")
                resize_image(image_path, output_dir)
            show_completion_message()
        else:
            print("Conversion canceled by the user.")
