#!/usr/bin/env bash
# يبني حلقة كاملة من مجلدها: صوت + تنظيف + كابشن + تركيب.
# الاستخدام: bash workflows/build.sh episodes/2026-12-20_اسم-الحلقة [--render-only]
set -euo pipefail

dir="${1:?الاستخدام: build.sh <مجلد الحلقة> [--render-only]}"
mode="${2:-all}"
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
voice="${VOICE:-salma}"

cd "$root"
[ -d "$dir" ] || { echo "مش لاقي المجلد: $dir"; exit 1; }
[ -d "$dir/images" ] || { echo "مش لاقي مجلد الصور: $dir/images"; exit 1; }
# prep_images.py بيحط الصور الجاهزة في images/ready — نستخدمها لو موجودة
imgdir="$dir/images"
[ -d "$dir/images/ready" ] && imgdir="$dir/images/ready"

if [ "$mode" != "--render-only" ]; then
  [ -s "$dir/script.txt" ] || { echo "script.txt فاضي — اكتب السكربت الأول."; exit 1; }

  echo "== 1/3 الصوت"
  python3 Audio/tts_edge.py "$dir/script.txt" -v "$voice" -o "$dir/voice.mp3"

  echo "== 2/3 تنظيف الصوت"
  bash Audio/clean_audio.sh "$dir/voice.mp3" "$dir/voice_clean.wav"

  echo "== 3/3 الكابشن"
  python3 Audio/transcribe.py "$dir/voice_clean.wav" -s "$dir/script.txt" -o "$dir/captions.srt"
else
  [ -f "$dir/voice_clean.wav" ] || { echo "مش لاقي $dir/voice_clean.wav"; exit 1; }
fi

echo "== التركيب"
python3 Video_Automation/render_episode.py \
  --audio "$dir/voice_clean.wav" \
  --images "$imgdir" \
  --srt "$dir/captions.srt" \
  --out final.mp4

echo
echo "خلصت. الناتج: $dir/final.mp4"
