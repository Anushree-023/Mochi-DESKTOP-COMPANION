import os
from rembg import remove
from PIL import Image

folder = os.path.expanduser("~/Mochi")
input_folder = os.path.join(folder, "frames")
output_folder = os.path.join(folder, "transparent_frames")

os.makedirs(output_folder, exist_ok=True)

for filename in sorted(os.listdir(input_folder)):
    if filename.lower().endswith(".png"):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        with open(input_path, "rb") as image_file:
            input_data = image_file.read()

        output_data = remove(input_data)

        with open(output_path, "wb") as output_file:
            output_file.write(output_data)

        print(f"Finished {filename}!")

print("All video frames are now transparent!")
