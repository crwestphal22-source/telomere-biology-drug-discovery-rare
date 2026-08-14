"""Batch-convert images in input_files/ to 300 DPI metadata, saved to output_files/.

Pixel data is left untouched; only the DPI metadata tag is rewritten. Useful for
preparing figures (gels, structures, plots) for journal or grant submission
requirements that mandate a minimum DPI.
"""

import os

from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FOLDER = os.path.join(SCRIPT_DIR, "input_files")
OUTPUT_FOLDER = os.path.join(SCRIPT_DIR, "output_files")
TARGET_DPI = (300, 300)
JPEG_QUALITY = 95

VALID_EXTENSIONS = (".jpg", ".jpeg", ".png", ".tiff", ".bmp", ".webp")


def convert_folder(input_folder=INPUT_FOLDER, output_folder=OUTPUT_FOLDER):
    os.makedirs(output_folder, exist_ok=True)

    print(f"Starting batch {TARGET_DPI[0]} DPI conversion...")

    for filename in os.listdir(input_folder):
        if not filename.lower().endswith(VALID_EXTENSIONS):
            continue

        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        try:
            with Image.open(input_path) as img:
                save_kwargs = {"dpi": TARGET_DPI}
                if img.format == "JPEG":
                    save_kwargs["quality"] = JPEG_QUALITY
                img.save(output_path, **save_kwargs)
                print(f"{filename} -> converted to {TARGET_DPI[0]} DPI")
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    print("Finished! Check the output_files folder.")


if __name__ == "__main__":
    convert_folder()
