# workflows — خط الشغل الكامل

## حلقة واحدة من الصفر للنشر

```
1. python workflows/new_episode.py "اسم الحلقة" 2026-12-20
   → بيعمل مجلد فيه كل حاجة فاضية جاهزة

2. اكتب السكربت في: episodes/2026-12-20_اسم-الحلقة/script.txt
   (بمساعدة القوالب في Scripts/prompts/)

3. الصوت:
   python Audio/tts_edge.py episodes/.../script.txt -o episodes/.../voice.mp3
   bash Audio/clean_audio.sh episodes/.../voice.mp3 episodes/.../voice_clean.wav

4. الصور أو الكليبات → episodes/.../images/

5. الكابشن:
   python Audio/transcribe.py episodes/.../voice_clean.wav -o episodes/.../captions.srt

6. التركيب:
   bash workflows/build.sh episodes/2026-12-20_اسم-الحلقة

7. الناتج: episodes/.../final.mp4
```

## مجلد الحلقة
```
episodes/2026-12-20_اسم-الحلقة/
├── brief.md          ورقة الحلقة
├── script.txt        السكربت النهائي
├── voice.mp3         الصوت من edge-tts
├── voice_clean.wav   بعد التنظيف
├── captions.srt      الكابشن
├── images/           الصور أو الكليبات
└── final.mp4         الناتج
```

## أوامر سريعة
| الأمر | بيعمل إيه |
|---|---|
| `python workflows/new_episode.py "الاسم" 2026-12-20` | يفتح حلقة جديدة |
| `bash workflows/build.sh episodes/المجلد` | يعمل كل خطوات 3 و5 و6 مرة واحدة |
| `bash workflows/build.sh episodes/المجلد --render-only` | التركيب بس (لو الصوت والكابشن جاهزين) |
