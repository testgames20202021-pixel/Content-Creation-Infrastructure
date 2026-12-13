# Video_Automation — التركيب النهائي

## السكربت الأساسي
`render_episode.py` — بياخد الصوت + الصور (أو الكليبات) + الكابشن، وبيطلع `final.mp4` بمقاس 1080×1920 جاهز للنشر.

```bash
python Video_Automation/render_episode.py \
  --audio voice_clean.wav \
  --images images/ \
  --srt captions.srt \
  --out final.mp4
```
أو من غير كابشن:
```bash
python Video_Automation/render_episode.py --audio voice.wav --images images/ --out final.mp4
```
لو عايز تشوف الأمر اللي هيتنفذ من غير ما يشغّله: زوّد `--dry-run`.

## خيارات
| الخيار | معناه |
|---|---|
| `--audio` | ملف الصوت (مطلوب) |
| `--images` | مجلد فيه صور أو كليبات mp4 (مطلوب) |
| `--srt` | ملف الكابشن (اختياري) |
| `--out` | اسم الفايل الناتج (افتراضي final.mp4) |
| `--font` | اسم الخط العربي (افتراضي Noto Naskh Arabic) |
| `--color` | لون الخلفية لو فيه فراغات (افتراضي black) |

## أدوات تانية
| الأداة | الشغلانة | الترخيص |
|---|---|---|
| FFmpeg | التركيب والقص والكابشن والتصدير | LGPL/GPL |
| MoviePy | مونتاج ببايثون (بديل أسهل للقراءة) | MIT |
| auto-editor | بيقص السكوت تلقائي | Unlicense |
| Manim | رسوم توضيحية بالكود | MIT |
| Blender | مشاهد 3D | GPL-3.0 |

## إعدادات التصدير اللي بنستخدمها
- المقاس: 1080×1920 (طولية)
- 30 إطار/ثانية
- H.264 + AAC — مقبول على التلات منصات من غير إعادة معالجة
- الصوت: −16 LUFS
