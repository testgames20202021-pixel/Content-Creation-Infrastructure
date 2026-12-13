#!/usr/bin/env python3
"""تجهيز الصور لمقاس الشورتس: قص/تبطين لمقاس 1080×1920.

مثال:
    python Visuals/prep_images.py images/ --size 1080x1920
"""
import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("محتاج تثبت: pip install pillow")

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def main() -> None:
    p = argparse.ArgumentParser(description="تجهيز الصور لمقاس الفيديو")
    p.add_argument("path", help="مجلد الصور")
    p.add_argument("--size", default="1080x1920", help="المقاس، افتراضي 1080x1920")
    p.add_argument("--color", default="#000000", help="لون الفراغات")
    a = p.parse_args()

    w, h = (int(x) for x in a.size.lower().split("x"))
    src = Path(a.path)
    files = sorted(x for x in src.iterdir() if x.suffix.lower() in EXTS)
    if not files:
        sys.exit("مفيش صور في المجلد.")

    outdir = src / "ready"
    outdir.mkdir(exist_ok=True)

    for f in files:
        with Image.open(f) as im:
            im = im.convert("RGB")
            scale = min(w / im.width, h / im.height)
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
            canvas = Image.new("RGB", (w, h), a.color)
            canvas.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
            out = outdir / (f.stem + ".png")
            canvas.save(out)
        print(f"تم: {out}")

    print(f"\nالصور الجاهزة في: {outdir}")


if __name__ == "__main__":
    main()
