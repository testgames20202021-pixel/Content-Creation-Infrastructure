#!/usr/bin/env python3
"""تحويل نص عربي إلى صوت باستخدام edge-tts (مجاني، بدون مفتاح).

مثال:
    python Audio/tts_edge.py script.txt -o voice.mp3
    python Audio/tts_edge.py script.txt -v shakir -r "+5%" -o voice.mp3
"""
import argparse
import asyncio
import sys

try:
    import edge_tts
except ImportError:
    sys.exit("محتاج تثبت المكتبة الأول: pip install edge-tts")

VOICES = {
    "salma": "ar-EG-SalmaNeural",    # صوت بنت مصري
    "shakir": "ar-EG-ShakirNeural",  # صوت ولد مصري
}


async def synth(text: str, voice: str, rate: str, out: str) -> None:
    tts = edge_tts.Communicate(text, voice, rate=rate)
    await tts.save(out)


def main() -> None:
    p = argparse.ArgumentParser(description="نص عربي -> صوت mp3")
    p.add_argument("text_file", help="ملف فيه النص")
    p.add_argument("-o", "--out", default="voice.mp3", help="ملف الصوت الناتج")
    p.add_argument("-v", "--voice", default="salma", choices=sorted(VOICES), help="الصوت")
    p.add_argument("-r", "--rate", default="+0%", help="السرعة: +5%% أسرع، -5%% أهدى")
    a = p.parse_args()

    try:
        with open(a.text_file, encoding="utf-8") as f:
            text = f.read().strip()
    except FileNotFoundError:
        sys.exit(f"مش لاقي الملف: {a.text_file}")

    if not text:
        sys.exit("الملف فاضي.")

    asyncio.run(synth(text, VOICES[a.voice], a.rate, a.out))
    print(f"تم: {a.out}  (الصوت: {a.voice})")


if __name__ == "__main__":
    main()
