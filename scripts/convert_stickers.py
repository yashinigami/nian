from pathlib import Path
from rembg import remove
from PIL import Image
from io import BytesIO

ROOT = Path(".")
files = sorted(ROOT.glob("[0-9][0-9][0-9].jpeg"))

if not files:
    raise SystemExit("No numbered JPEG sticker assets found.")

for source in files:
    target = source.with_suffix(".png")
    original = Image.open(source).convert("RGB")
    result = remove(original)
    if isinstance(result, bytes):
        result = Image.open(BytesIO(result))
    result = result.convert("RGBA")
    result.save(target, format="PNG", optimize=True)

    alpha = result.getchannel("A")
    transparent_pixels = sum(1 for value in alpha.getdata() if value < 255)
    print(f"{source.name} -> {target.name} | transparent pixels: {transparent_pixels}")

print(f"Converted {len(files)} sticker files. Original JPEGs were left untouched.")
