#!/usr/bin/env python3
"""تحويل الصوت إلى نص وكابشن .srt باستخدام faster-whisper (MIT).

مثال:
    python Audio/transcribe.py voice_clean.wav -o captions.srt
    python Audio/transcribe.py voice_clean.wav -m medium -o captions.srt
    python Audio/transcribe.py voice_clean.wav -s script.txt -o captions.srt

ليه فيه `-s script.txt`؟ لأن whisper small بيغلط في العربي، والكابشن بيتحرق
على الفيديو، فغلطة حرف واحد بتبان للمشاهد. لما بنعرف النص الأصلي (السكربت)
بناخد **النص** منه وبناخد **المواعيد** من الصوت، فالكابشن يطلع صح 100%.
"""
import argparse
import difflib
import re
import sys
from pathlib import Path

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


def norm(word: str) -> str:
    """نشيل التشكيل والعلامات عشان المقارنة بين السكربت وكلام whisper."""
    w = re.sub(r"[\u064B-\u0652\u0640\u0670]", "", word)
    w = re.sub(r"[^\w\u0600-\u06FF]+", "", w)
    return w.lower()


def chunk_words(words, max_chars, max_gap=0.6):
    """تقسيم لكابشن قصير: كل عنصر (نص، بداية، نهاية). بنقطع سطر جديد
    لو فيه وقفة في الكلام، عشان الكابشن ما يفضلش على الشاشة في السكات."""
    chunks, cur = [], []
    for w in words:
        too_long = cur and sum(len(x[0]) + 1 for x in cur) + len(w[0]) > max_chars
        pause = cur and (w[1] - cur[-1][2]) > max_gap
        if too_long or pause:
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    return chunks


def align(script_words, asr_words, total: float):
    """يرجّع لكل كلمة في السكربت (نص، بداية، نهاية) بمواعيد من الصوت."""
    a = [norm(w[0]) for w in asr_words]
    b = [norm(w) for w in script_words]
    times = [None] * len(script_words)

    sm = difflib.SequenceMatcher(a=b, b=a, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace"):
            for k in range(min(i2 - i1, j2 - j1)):
                w = asr_words[j1 + k]
                times[i1 + k] = (w[1], w[2])

    # نكمّل الفراغات: لو الكلمة مش متطابقة، نقسّم الوقت بين اللي حواليها
    i = 0
    while i < len(times):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(times) and times[j] is None:
            j += 1
        start = times[i - 1][1] if i > 0 else 0.0
        end = times[j][0] if j < len(times) else max(total, start + 0.4)
        # الكلمات اللي whisper ما طابقهاش بنديها مدة قصيرة بعد اللي قبلها،
        # مش بنوزع الوقفة كلها عليها — عشان الكابشن يختفي وقت السكات.
        per = min(max((end - start) / (j - i), 0.18), 0.34)
        cursor = start
        for k in range(i, j):
            dur = max(0.18, min(per, end - cursor))
            times[k] = (cursor, cursor + dur)
            cursor += dur
        i = j

    out, prev_end = [], 0.0
    for k, w in enumerate(script_words):
        s, e = times[k]
        s = max(s, prev_end)
        e = max(e, s + 0.15)
        out.append((w, s, e))
        prev_end = e
    return out


def main() -> None:
    p = argparse.ArgumentParser(description="صوت -> كابشن srt")
    p.add_argument("audio", help="ملف الصوت")
    p.add_argument("-o", "--out", default="captions.srt", help="ملف الكابشن")
    p.add_argument("-m", "--model", default="small",
                   help="حجم الموديل: tiny / base / small / medium (أكبر = أدق وأبطأ)")
    p.add_argument("-l", "--language", default="ar", help="اللغة (افتراضي ar)")
    p.add_argument("--max-chars", type=int, default=38,
                   help="أقصى عدد حروف في سطر الكابشن (الافتراضي 38)")
    p.add_argument("-s", "--script",
                   help="ملف السكربت: النص بيتاخد منه والمواعيد من الصوت (أدق عربي)")
    a = p.parse_args()

    prompt = None
    script_words = None
    if a.script:
        text = Path(a.script).read_text(encoding="utf-8").strip()
        if text:
            prompt = text
            script_words = text.split()

    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        a.audio, language=a.language, vad_filter=True, word_timestamps=True,
        initial_prompt=prompt,
    )

    asr_words, seg_text = [], []
    for seg in segments:
        if seg.text.strip():
            seg_text.append(seg.text.strip())
        for w in seg.words or []:
            wt = w.word.strip()
            if wt:
                asr_words.append((wt, w.start, w.end))

    total = max((w[2] for w in asr_words), default=0.0)

    if script_words and asr_words:
        words = align(script_words, asr_words, total)
        chunks = chunk_words(words, a.max_chars)
        lines = []
        for i, ch in enumerate(chunks, 1):
            text = " ".join(x[0] for x in ch)
            lines.append(f"{i}\n{ts(ch[0][1])} --> {ts(ch[-1][2])}\n{text}\n")
    else:
        # من غير سكربت: نستخدم كلام whisper زي ما هو
        lines, idx = [], 0
        for t in seg_text:
            ws = [(w, s, e) for (w, s, e) in asr_words]
        for seg in segments:
            if not seg.text.strip():
                continue
            if seg.words:
                chunks = chunk_words([(w.word.strip(), w.start, w.end) for w in seg.words if w.word.strip()], a.max_chars)
            else:
                span = (seg.end - seg.start) / max(len(seg.text.split()), 1)
                chunks = [[(w, seg.start + k * span, seg.start + (k + 1) * span)
                           for k, w in enumerate(seg.text.split())]]
            for ch in chunks:
                idx += 1
                text = " ".join(x[0] for x in ch)
                lines.append(f"{idx}\n{ts(ch[0][1])} --> {ts(ch[-1][2])}\n{text}\n")

    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"تم: {a.out}  ({len(lines)} سطر، اللغة: {info.language}"
          f"{'، النص من السكربت' if script_words else ''})")


if __name__ == "__main__":
    main()
