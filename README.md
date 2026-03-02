# WhatsApp .enc to .png Converter

A simple Python script to convert WhatsApp's encrypted image files (`.enc`) to standard PNG format.

## What it does

WhatsApp stores media files with a `.enc` extension in certain directories. Despite the extension, these are often just regular image files. This script:

- Scans a folder for all `.enc` files
- Converts them to `.png` format (lossless, no compression)
- Saves the converted images in the same folder

## Requirements

- Python 3.x
- Pillow (PIL)

Install Pillow:
```bash
pip install Pillow
```

## Usage

1. **Configure the input folder** - Edit the `input_folder` path in the script:
```python
   input_folder = r"C:/Users/YourName/Downloads/enc-to-png"
```

2. **Run the script**:
```bash
   python convert.py
```

3. Your converted PNG files will appear in the same folder as the original `.enc` files.

## Notes

- The script uses `compress_level=0` for lossless conversion
- Original `.enc` files are not deleted automatically
- Files that can't be converted will show an error message but won't stop the script
