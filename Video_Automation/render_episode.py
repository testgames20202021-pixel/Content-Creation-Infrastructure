#!/usr/bin/env python3
"""تركيب حلقة كاملة: صوت + صور أو كليبات + كابشن -> final.mp4 بمقاس 1080x1920.

مثال:
    python Video_Automation/render_episode.py --audio voice.wav --images images/ --srt captions.srt
    python Video_Automation/render_episode.py --audio voice.wav --images clips/ --out ep1.mp4 --dry-run

بيحتاج ffmpeg مثبّت على الجهاز (شوف SETUP.md).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def need_ffmpeg() -> None:
    for exe in ("ffmpeg", "ffprobe"):
        if shutil.which(exe) is None:
            sys.exit(f"مش لاقي {exe}. ثبّته الأول — شوف SETUP.md")


def font_dirs() -> list:
    dirs = [
        Path.home() / ".fonts",
        Path.home() / ".local/share/fonts",
        Path("/usr/share/fonts"),
        Path("/usr/local/share/fonts"),
        Path.home() / "Library/Fonts",
        Path("/Library/Fonts"),
        Path("/System/Library/Fonts"),
    ]
    for env, sub in (("WINDIR", "Fonts"),
                     ("LOCALAPPDATA", "Microsoft/Windows/Fonts")):
        root = os.environ.get(env)
        if root:
            dirs.append(Path(root) / sub)
    return dirs


def font_available(name: str) -> bool:
    """الخط العربي لازم يكون متثبت، وإلا الكابشن بيطلع مربعات من غير أي رسالة خطأ."""
    want = "".join(name.lower().split())
    if shutil.which("fc-list"):
        try:
            out = subprocess.run(["fc-list", ":", "family"], capture_output=True,
                                 text=True, timeout=15).stdout
            if want in "".join(out.lower().split()):
                return True
        except Exception:
            pass
    tokens = [t for t in name.lower().split() if len(t) > 2]
    for d in font_dirs():
        try:
            for f in d.rglob("*"):
                if f.suffix.lower() in {".ttf", ".otf", ".ttc"}:
                    fn = f.name.lower().replace("-", "").replace("_", "").replace(" ", "")
                    if all(t in fn for t in tokens):
                        return True
        except Exception:
            continue
    return False


def duration_of(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(json.loads(out)["format"]["duration"])


def run(cmd: list, cwd: Path, dry: bool) -> None:
    print("$", " ".join(str(c) for c in cmd))
    if dry:
        return
    subprocess.run(cmd, cwd=str(cwd), check=True)


def main() -> None:
    p = argparse.ArgumentParser(description="تركيب حلقة -> mp4 طولي")
    p.add_argument("--audio", required=True, help="ملف الصوت (voiceover)")
    p.add_argument("--images", required=True, help="مجلد فيه صور أو كليبات mp4")
    p.add_argument("--srt", help="ملف الكابشن (اختياري)")
    p.add_argument("--out", default="final.mp4", help="اسم الفايل الناتج")
    p.add_argument("--font", default="Noto Naskh Arabic", help="اسم الخط العربي المثبّت")
    p.add_argument("--font-size", type=int, default=72, help="حجم خط الكابشن بالبكسل")
    p.add_argument("--margin-v", type=int, default=280, help="بعد الكابشن عن أسفل الشاشة")
    p.add_argument("--color", default="black", help="لون خلفية الفراغات")
    p.add_argument("--no-loudnorm", action="store_true", help="اقفل تسوية الصوت")
    p.add_argument("--dry-run", action="store_true", help="اطبع الأوامر من غير تنفيذ")
    a = p.parse_args()

    need_ffmpeg()

    audio = Path(a.audio).resolve()
    media_dir = Path(a.images).resolve()
    if not audio.is_file():
        sys.exit(f"مش لاقي الصوت: {audio}")
    if not media_dir.is_dir():
        sys.exit(f"مش لاقي مجلد الصور: {media_dir}")

    media = sorted(x for x in media_dir.iterdir() if x.suffix.lower() in VIDEO_EXT | IMAGE_EXT)
    if not media:
        sys.exit(f"مفيش صور أو كليبات في: {media_dir}")

    clips = [x for x in media if x.suffix.lower() in VIDEO_EXT]
    images = [x for x in media if x.suffix.lower() in IMAGE_EXT]
    if clips and images:
        sys.exit("اختار صور بس أو كليبات بس في نفس المجلد — مش الاتنين مع بعض.")

    workdir = media_dir
    total = duration_of(audio)
    stage = audio.parent / "_stage_video.mp4"   # ملف وسيط، بيتشال في الآخر

    # 1) ملف الدمج
    lines = []
    if clips:
        for c in clips:
            lines.append(f"file '{c.name}'")
    else:
        per = total / len(images)
        for im in images:
            lines.append(f"file '{im.name}'")
            lines.append(f"duration {per:.3f}")
        lines.append(f"file '{images[-1].name}'")  # آخر صورة تفضل لحد النهاية
    concat = workdir / "concat.txt"
    concat.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"مدة الصوت: {total:.2f} ثانية | {len(images) or len(clips)} عنصر | {workdir}")

    # 2) الكابشن: نحوله لـ ass بمقاس الفيديو، وبعدين نحرقه
    vf_extra = ""
    if a.srt and not font_available(a.font):
        print(f"تحذير: الخط «{a.font}» مش متثبت على الجهاز.")
        print("الكابشن هيطلع مربعات بدل الحروف العربي. نزّل الخط من:")
        print("  https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic")
        print("وثبته (ويندوز: كليك يمين على ملف الخط -> Install)، أو شغّل بـ --font مع خط متثبت.")
        print()

    if a.srt:
        src_srt = Path(a.srt).resolve()
        if not src_srt.is_file():
            sys.exit(f"مش لاقي الكابشن: {src_srt}")
        shutil.copyfile(src_srt, workdir / "captions.srt")
        ass = workdir / "captions.ass"
        subprocess.run(
            [sys.executable, str(Path(__file__).with_name("srt_to_ass.py")),
             "captions.srt", "-o", "captions.ass",
             "--font", a.font, "--font-size", str(a.font_size),
             "--margin-v", str(a.margin_v)],
            cwd=str(workdir), check=True,
        )
        vf_extra = f",ass={ass.name}"

    # 3) الفلاتر — ملاحظتين مهمتين:
    # (أ) مفيش fps هنا. لو حطينا fps=30 قبل ass، فلتر الكابشن بيقعد يخزن
    #     فريمات في الرام (جربنا: الذاكرة عدت 1.7 جيجا والبروسيس اتقتل).
    # (ب) عشان كده بنعمل مرحلتين: الأول نحول الصور لفيديو 30 إطار/ثانية،
    #     وبعدين نحرق الكابشن على الفيديو الجاهز. ده اللي بيخلي الذاكرة تفضل معقولة.
    vf_base = (
        f"scale=1080:1920:force_original_aspect_ratio=decrease,"
        f"pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color={a.color},"
        f"fps=30,format=yuv420p"
    )

    # المرحلة الأولى: الصور/الكليبات -> فيديو 1080×1920 بـ 30 إطار من غير صوت
    cmd1 = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "concat", "-safe", "0", "-i", "concat.txt",
        "-vf", vf_base,
        "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-an", str(stage),
    ]
    run(cmd1, workdir, a.dry_run)

    # المرحلة التانية: حرق الكابشن + الصوت + التسوية
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-i", str(stage), "-i", str(audio),
    ]
    if vf_extra:
        cmd += ["-vf", vf_extra.lstrip(","), "-filter_threads", "1"]
    cmd += [
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
    ]
    if not a.no_loudnorm:
        cmd += ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11"]
    out_path = Path(a.out)
    if not out_path.is_absolute():
        out_path = audio.parent / out_path   # الناتج جنب الصوت، مش جوه مجلد الصور
    # -t مهم: الـ concat بيرمي آخر صورة لمدة زيادة، فالفيديو كان بيطلع أطول
    # من الصوت (آخر الفيديو ساكت). بنقص على مدة الصوت.
    cmd += ["-t", f"{total:.3f}",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest", "-movflags", "+faststart", str(out_path)]

    run(cmd, workdir, a.dry_run)

    if not a.dry_run:
        stage.unlink(missing_ok=True)
        out = out_path
        print(f"\nتم: {out}")
        print(f"المدة: {duration_of(out):.2f} ثانية")


if __name__ == "__main__":
    main()
