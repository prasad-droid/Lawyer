"""Creates optimised website copies of the firm-supplied logo and portraits.

Source images are in assets/images/ alongside this website. Optimised copies
are written with the lowercase filenames referenced by js/data.js.
Run: python tools/import_photos.py
"""
import os
from PIL import Image, ImageOps

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(SITE, "assets", "images")

PHOTOS = {
    "pathan.jpeg": "pathan.jpeg",
    "Roshani.jpeg": "roshani.jpeg",
    "dharmesh.jpeg": "sangani.jpeg",
    "Harish.jpeg": "harish.jpeg",
    "ravi.jpeg": "ravi.jpeg",
    "sonu.jpeg": "sonu.jpeg",
    "Rakshanda.jpeg": "rakshanda.jpeg",
    "Shagufta.jpeg": "shagufta.jpeg",
}


def optimise(src, dst, max_width, max_height, quality):
    image = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
    image.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    print("optimised", os.path.relpath(dst, SITE), image.size)


for source_name, target_name in PHOTOS.items():
    src = os.path.join(IMAGES, "team", source_name)
    dst = os.path.join(IMAGES, "team", target_name)
    if not os.path.exists(src):
        print("missing", src)
        continue
    optimise(src, dst, 900, 1200, 85)

logo_src = os.path.join(IMAGES, "logo", "logo.jpeg")
logo_dst = os.path.join(IMAGES, "logo", "iustitia-logo.jpeg")
if os.path.exists(logo_src):
    optimise(logo_src, logo_dst, 512, 512, 92)
else:
    print("missing", logo_src)

print("Photo import complete.")
