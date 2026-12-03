
import os
from rembg import remove
from PIL import Image

folder = os.path.expanduser("~/Mochi")
output_folder = os.path.join(folder, "transparent_poses")

os.makedirs(output_folder, exist_ok=True)

for i in range(1, 13):
    input_path = os.path.join(folder, f"pose_{i}.png")
    output_path = os.path.join(output_folder, f"pose_{i}.png")

    with open(input_path, "rb") as image_file:
        input_data = image_file.read()

    output_data = remove(input_data)

    with open(output_path, "wb") as output_file:
        output_file.write(output_data)

    print(f"Finished pose {i}!")

print("All 12 poses are now transparent!")
