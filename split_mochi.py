
from PIL import Image
import os

image = Image.open("mochikutty.png").convert("RGBA")

width, height = image.size
columns = 3
rows = 4

os.makedirs("mochi_poses", exist_ok=True)

for row in range(rows):
    for col in range(columns):
        left = col * width // columns
        right = (col + 1) * width // columns
        top = row * height // rows
        bottom = (row + 1) * height // rows

        pose = image.crop((left, top, right, bottom))
        pose.save(f"mochi_poses/pose_{row * columns + col + 1}.png")

print("All 12 Mochi poses have been split!")
