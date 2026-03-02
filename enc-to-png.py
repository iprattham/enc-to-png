import os
from PIL import Image

# ====== CONFIGURE THIS ======
input_folder = r"C:/Users/Javin System/Downloads/enc-to-png"
# ============================

def convert_enc_to_png(folder_path):
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".enc"):
            enc_path = os.path.join(folder_path, filename)
            png_filename = os.path.splitext(filename)[0] + ".png"
            png_path = os.path.join(folder_path, png_filename)

            try:
                # Open the image
                with Image.open(enc_path) as img:
                    # Convert to PNG with no compression (lossless)
                    img.save(
                        png_path,
                        format="PNG",
                        compress_level=0  # 0 = no compression, 9 = max compression
                    )

                print(f"Converted: {filename} -> {png_filename}")

            except Exception as e:
                print(f"Failed to convert {filename}: {e}")

if __name__ == "__main__":
    convert_enc_to_png(input_folder)
