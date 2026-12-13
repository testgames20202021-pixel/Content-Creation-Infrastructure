#!/usr/bin/env bash
# تنظيف الصوت: شيل الترددات الواطية والضوضاء + تسوية المستوى لمعيار النشر.
# الاستخدام: bash Audio/clean_audio.sh voice.mp3 voice_clean.wav
set -euo pipefail

in="${1:?الاستخدام: clean_audio.sh <ملف داخل> <ملف خارج>}"
out="${2:-clean.wav}"

ffmpeg -y -hide_banner -loglevel warning -i "$in" \
  -af "highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 "$out"

echo "تم: $out"
