# This is a python script that uses tkinter to allow the user to select a directory
# Then it finds all .heic files in that directory and converts them to .png files using the pillow library
import os
import tkinter as tk
from tkinter import filedialog
from PIL import Image
from pillow_heif import register_heif_opener
from tqdm import tqdm

# Register HEIF/HEIC format support with PIL
register_heif_opener()

def convert_heic_to_png(directory):
    heic_files = [f for f in os.listdir(directory) if f.lower().endswith('.heic')]
    for filename in tqdm(heic_files, desc="Converting HEIC to PNG"):
        heic_path = os.path.join(directory, filename)
        png_path = os.path.join(directory, f"{os.path.splitext(filename)[0]}.png")
        try:
            with Image.open(heic_path) as img:
                img.save(png_path, 'PNG')
            print(f"Converted: {heic_path} to {png_path}")
        except Exception as e:
            print(f"Failed to convert {heic_path}: {e}")

def select_directory():
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    directory = filedialog.askdirectory(title="Select Directory Containing HEIC Files")
    if directory:
        convert_heic_to_png(directory)

if __name__ == "__main__":
    select_directory()