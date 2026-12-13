#!/usr/bin/env python3
"""يفتح حلقة جديدة بمجلدها وملفاتها الفاضية.

مثال:
    python workflows/new_episode.py "ليه الطفاية الحمرا" 2026-12-20
"""
import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EPISODES = ROOT / "episodes"


def main() -> None:
    p = argparse.ArgumentParser(description="حلقة جديدة")
    p.add_argument("title", help="اسم الحلقة")
    p.add_argument("date", nargs="?", default=dt.date.today().isoformat(),
                   help="التاريخ YYYY-MM-DD (افتراضي النهارده)")
    a = p.parse_args()

    slug = re.sub(r"[^\w\u0600-\u06FF]+", "-", a.title).strip("-")[:40]
    folder = EPISODES / f"{a.date}_{slug}"
    if folder.exists():
        sys.exit(f"المجلد موجود بالفعل: {folder}")

    (folder / "images").mkdir(parents=True)

    brief = ROOT / "Scripts" / "episode_brief.md"
    text = brief.read_text(encoding="utf-8")
    text = text.replace("| اسم الحلقة | |", f"| اسم الحلقة | {a.title} |")
    text = text.replace("| التاريخ | |", f"| التاريخ | {a.date} |")
    (folder / "brief.md").write_text(text, encoding="utf-8")

    (folder / "script.txt").write_text("", encoding="utf-8")
    (folder / "README.txt").write_text(
        "خطوات الحلقة:\n"
        "1. اكتب السكربت في script.txt\n"
        "2. حط الصور أو الكليبات في images/\n"
        "3. شغّل: bash workflows/build.sh " + str(folder.relative_to(ROOT)) + "\n"
        "4. الناتج: final.mp4\n",
        encoding="utf-8",
    )

    print(f"تم إنشاء الحلقة: {folder}")
    print(f"افتح: {folder / 'script.txt'} واكتب السكربت.")


if __name__ == "__main__":
    main()
