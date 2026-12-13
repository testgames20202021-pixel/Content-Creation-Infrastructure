# Audio — الصوت

## 1. تحويل النص لصوت (TTS)
`tts_edge.py` — بيستخدم **edge-tts** (LGPL، مجاني، بدون مفتاح، أصوات عربية).

```bash
python Audio/tts_edge.py episodes/2026-12-20_x/script.txt -o episodes/2026-12-20_x/voice.mp3
python Audio/tts_edge.py script.txt -v shakir -r "+5%" -o voice.mp3
```
- الأصوات: `salma` (بنت، ar-EG) و `shakir` (ولد، ar-EG).
- `-r "+5%"` أسرع شوية، `-r "-5%"` أهدى. الافتراضي طبيعي.

بدائل أوفلاين لو النت مقطوع: **piper1-gpl** (GPL-3.0) أو **sherpa-onnx** (Apache-2.0).

## 2. تنظيف الصوت
`clean_audio.sh` — بيقص الترددات الواطية، بيشيل ضوضاء، وبيساوي المستوى لمعيار النشر (−16 LUFS).

```bash
bash Audio/clean_audio.sh voice.mp3 voice_clean.wav
```

## 3. تحويل الصوت لنص (كابشن)
`transcribe.py` — بيستخدم **faster-whisper** (MIT) وبيطلع ملف `.srt` بمواعيد دقيقة.

```bash
python Audio/transcribe.py voice_clean.wav -o captions.srt
python Audio/transcribe.py voice_clean.wav -m medium -o captions.srt
```
- `-m tiny` سريع جدًا بس غلط في العربي. استخدم `small` (الافتراضي) أو `medium`.
- أول مرة بس بينزّل الموديل من النت، بعد كده بيشتغل أوفلاين.

## الأدوات
| الأداة | الشغلانة | الترخيص |
|---|---|---|
| edge-tts | نص → صوت عربي | LGPL-3.0 |
| faster-whisper | صوت → نص + كابشن | MIT |
| Whisper / whisper.cpp | نفس الحاجة، خيارات تانية | MIT |
| sherpa-onnx | TTS + STT أوفلاين | Apache-2.0 |
| piper1-gpl | TTS أوفلاين | GPL-3.0 |
| DeepFilterNet | شيل ضوضاء | MIT/Apache-2.0 |
| FFmpeg | تسوية الصوت والتحويل | LGPL/GPL |
