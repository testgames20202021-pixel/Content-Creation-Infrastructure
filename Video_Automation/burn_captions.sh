#!/usr/bin/env bash
# حرق الكابشن العربي على فيديو موجود (لو عندك فيديو جاهز وعايز تضيف الكابشن بس).
# الاستخدام: bash Video_Automation/burn_captions.sh in.mp4 captions.srt out.mp4
set -euo pipefail

in="${1:?الاستخدام: burn_captions.sh <فيديو> <srt> <ناتج>}"
srt="${2:?محتاج ملف الكابشن}"
out="${3:-final.mp4}"
font="${FONT:-Noto Naskh Arabic}"

style="FontName=${font},FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=140"

ffmpeg -y -hide_banner -loglevel warning -i "$in" \
  -vf "subtitles=${srt}:force_style='${style}'" \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p \
  -c:a copy -movflags +faststart "$out"

echo "تم: $out"
