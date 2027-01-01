import os
import math
import zipfile
from PIL import Image

os.makedirs("RP/textures/blocks", exist_ok=True)
os.makedirs("dist", exist_ok=True)

W, H = 128, 256
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pixels = img.load()

cx = (W - 1) * 0.5
max_half = W * 0.5 - 6.0
feather = 2.5

for y in range(H):
    t = 1.0 - (y / float(H - 1))
    half_w = max_half * math.pow(max(0.0, 1.0 - t), 1.15)
    # Grayscale brightness calibrated for Minecraft Bedrock grass biome tinting
    lum = int(235 + 20 * t)
    for x in range(W):
        dist = abs(x - cx)
        cov = max(0.0, min(1.0, (half_w + feather * 0.5 - dist) / feather))
        if cov > 0.05 and 3 <= x < W - 3 and y >= 2:
            a = int(cov * 255)
            pixels[x, y] = (lum, lum, lum, a)

img.save("RP/textures/blocks/dense_grass_blade.png")

with zipfile.ZipFile("dist/DenseGrass-Bedrock-v1.0.mcaddon", "w", zipfile.ZIP_DEFLATED) as zf:
    for folder in ["RP", "BP"]:
        for root, _, files in os.walk(folder):
            for f in files:
                full_path = os.path.join(root, f)
                zf.write(full_path, full_path)

print("Built dist/DenseGrass-Bedrock-v1.0.mcaddon successfully!")
