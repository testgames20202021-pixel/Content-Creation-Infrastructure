#!/usr/bin/env python3
"""تحويل الصوت إلى نص وكابشن .srt باستخدام faster-whisper (MIT).

مثال:
    python Audio/transcribe.py voice_clean.wav -o captions.srt
    python Audio/transcribe.py voice_clean.wav -m medium -o captions.srt
"""
import argparse
import sys

try:
    from faster_whisper import WhisperModel
except ImportError:
    sys.exit("محتاج تثبت المكتبة الأول: pip install faster-whisper")


def ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    p = argparse.ArgumentParser(description="صوت -> كابشن srt")
    p.add_argument("audio", help="ملف الصوت")
    p.add_argument("-o", "--out", default="captions.srt", help="ملف الكابشن")
    p.add_argument("-m", "--model", default="small",
                   help="حجم الموديل: tiny / base / small / medium (أكبر = أدق وأبطأ)")
    p.add_argument("-l", "--language", default="ar", help="اللغة (افتراضي ar)")
    p.add_argument("--max-chars", type=int, default=38,
                   help="أقصى عدد حروف في سطر الكابشن (الافتراضي 38)")
    a = p.parse_args()

    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        a.audio, language=a.language, vad_filter=True, word_timestamps=True
    )

    lines, idx = [], 0
    for seg in segments:
        # نقسم كل مقطع لأسطر قصيرة عشان الكابشن يبان حلو على الموبايل
        text = seg.text.strip()
        if not text:
            continue
        words = text.split()
        chunk, chunks = [], []
        for w in words:
            if sum(len(x) + 1 for x in chunk) + len(w) > a.max_chars and chunk:
                chunks.append(" ".join(chunk))
                chunk = [w]
            else:
                chunk.append(w)
        if chunk:
            chunks.append(" ".join(chunk))

        span = (seg.end - seg.start) / max(len(chunks), 1)
        for i, c in enumerate(chunks):
            idx += 1
            start = seg.start + i * span
            end = start + span
            lines.append(f"{idx}\n{ts(start)} --> {ts(end)}\n{c}\n")

    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"تم: {a.out}  ({idx} سطر، اللغة: {info.language})")


if __name__ == "__main__":
    main()
