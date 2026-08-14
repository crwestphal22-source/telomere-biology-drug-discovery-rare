# Batch DPI Conversion

Converts every image in `input_files/` to 300 DPI metadata (pixel data unchanged)
and writes the result to `output_files/`. Handy for meeting journal/grant figure
requirements without re-rendering plots or structures.

## Usage

```bash
pip install -r requirements.txt
python batch_dpi_conversion.py
```

Drop images (`.jpg`, `.jpeg`, `.png`, `.tiff`, `.bmp`, `.webp`) into `input_files/`
before running. Converted copies are written to `output_files/` with the same
filenames.
