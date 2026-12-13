#!/usr/bin/env python3
"""تحويل كابشن .srt إلى .ass بمقاس الفيديو الحقيقي، عشان الكابشن العربي يطلع
في مكانه صح وبحجم مقروء (الـ srt لوحده بيرسم بمقاس 384×288 فبينزل غلط).

مثال:
    python Video_Automation/srt_to_ass.py captions.srt -o captions.ass
    python Video_Automation/srt_to_ass.py captions.srt --font-size 68 --margin-v 200
"""
import argparse
import re
import sys
from pathlib import Path

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{font},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,{outline},0,2,{margin_h},{margin_h},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def parse_ts(s: str) -> float:
    m = re.match(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})", s.strip())
    if not m:
        raise ValueError(f"وقت غير مفهوم: {s}")
    h, mi, se, ms = m.groups()
    return int(h) * 3600 + int(mi) * 60 + int(se) + int(ms.ljust(3, "0")) / 1000


def ass_ts(t: float) -> str:
    cs = int(round(t * 100))
    h, cs = divmod(cs, 360000)
    mi, cs = divmod(cs, 6000)
    se, cs = divmod(cs, 100)
    return f"{h}:{mi:02d}:{se:02d}.{cs:02d}"


def main() -> None:
    p = argparse.ArgumentParser(description="srt -> ass")
    p.add_argument("srt")
    p.add_argument("-o", "--out", help="ملف ass الناتج (افتراضي نفس الاسم)")
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    p.add_argument("--font", default="Noto Naskh Arabic")
    p.add_argument("--font-size", type=int, default=72, help="حجم الخط بالبكسل")
    p.add_argument("--outline", type=int, default=4, help="تخانة الحدود السودا")
    p.add_argument("--margin-v", type=int, default=280, help="بعد الكابشن عن تحت")
    p.add_argument("--margin-h", type=int, default=60)
    a = p.parse_args()

    src = Path(a.srt)
    if not src.is_file():
        sys.exit(f"مش لاقي الملف: {src}")
    out = Path(a.out) if a.out else src.with_suffix(".ass")

    blocks = re.split(r"\n\s*\n", src.read_text(encoding="utf-8").strip())
    events = []
    for b in blocks:
        lines = [x for x in b.splitlines() if x.strip()]
        if len(lines) < 2:
            continue
        if lines[0].strip().isdigit():
            lines = lines[1:]
        if "-->" not in lines[0]:
            continue
        start, end = [x.strip() for x in lines[0].split("-->")]
        text = "\\N".join(lines[1:]).strip()
        if not text:
            continue
        events.append(
            f"Dialogue: 0,{ass_ts(parse_ts(start))},{ass_ts(parse_ts(end))},Default,,0,0,0,,{text}"
        )

    if not events:
        sys.exit("مفيش كابشن في الملف.")

    header = HEADER.format(
        w=a.width, h=a.height, font=a.font, size=a.font_size,
        outline=a.outline, margin_v=a.margin_v, margin_h=a.margin_h,
    )
    out.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"تم: {out}  ({len(events)} سطر)")


if __name__ == "__main__":
    main()
