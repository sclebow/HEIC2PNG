# This is a python script that uses tkinter to allow the user to select a directory
# Then it finds all .heic files in that directory and converts them to .png files using the pillow library
import os
from concurrent.futures import ProcessPoolExecutor, as_completed
import tkinter as tk
from tkinter import filedialog
from PIL import Image
from pillow_heif import register_heif_opener
from tqdm import tqdm

# Register HEIF/HEIC format support with PIL
register_heif_opener()


def _convert_one_file(directory, filename):
    # Worker processes need to register HEIF support in their own interpreter.
    register_heif_opener()

    heic_path = os.path.join(directory, filename)
    png_path = os.path.join(directory, f"{os.path.splitext(filename)[0]}.png")

    try:
        with Image.open(heic_path) as img:
            img.save(png_path, "PNG")
        return True, f"Converted: {heic_path} to {png_path}"
    except Exception as exc:
        return False, f"Failed to convert {heic_path}: {exc}"

def convert_heic_to_png(directory):
    heic_files = [f for f in os.listdir(directory) if f.lower().endswith('.heic')]
    if not heic_files:
        print("No HEIC files found in the selected directory.")
        return

    max_workers = min(len(heic_files), os.cpu_count() or 1)

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(_convert_one_file, directory, filename) for filename in heic_files]

        os.system('cls' if os.name == 'nt' else 'clear') # TODO: Need to test this
        for future in tqdm(as_completed(futures), total=len(futures), desc="Converting HEIC to PNG"):
            _, message = future.result()
            # Clear the console and print the message
            print(message)

def select_directory():
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    directory = filedialog.askdirectory(title="Select Directory Containing HEIC Files")
    if directory:
        convert_heic_to_png(directory)

if __name__ == "__main__":
    select_directory()