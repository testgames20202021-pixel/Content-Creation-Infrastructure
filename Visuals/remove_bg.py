#!/usr/bin/env python3
"""شيل خلفية صورة باستخدام rembg (MIT).

مثال:
    python Visuals/remove_bg.py scene01.png
    python Visuals/remove_bg.py images/
"""
import argparse
import sys
from pathlib import Path

try:
    from rembg import remove
    from PIL import Image
except ImportError:
    sys.exit("محتاج تثبت: pip install rembg pillow")

EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main() -> None:
    p = argparse.ArgumentParser(description="شيل خلفية صورة")
    p.add_argument("path", help="ملف صورة أو مجلد")
    a = p.parse_args()

    src = Path(a.path)
    files = [src] if src.is_file() else sorted(x for x in src.iterdir() if x.suffix.lower() in EXTS)
    if not files:
        sys.exit("مفيش صور.")

    for f in files:
        out = f.with_name(f.stem + "_nobg.png")
        with Image.open(f) as im:
            remove(im).save(out)
        print(f"تم: {out}")


if __name__ == "__main__":
    main()
