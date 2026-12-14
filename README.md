# البنية التحتية لصناعة المحتوى

مستودع واحد بيجمع كل الأدوات اللي بنحتاجها عشان نطلع فيديو من الفكرة لحد النشر، وأدوات مجانية بالكامل ومفتوحة المصدر.

**القاعدة:** كل أداة هنا مجانية 100% ومفتوحة المصدر (MIT أو Apache-2.0 أو GPL). مفيش اشتراك، مفيش أداة بفلوس، مفيش مفتاح مدفوع.

**مبنية على إيه:** قناة «خلف الكواليس». فيديوهات شرح قصيرة 15–30 ثانية، صوت عربي طبيعي، 6 فيديوهات في اليوم على تيك توك + يوتيوب شورتس + فيسبوك ريلز. كل قالب هنا مكتوب عشان يخدم الشغل ده تحديدًا، مش مثال عام.

---

## 1. الخريطة

| المجلد | مسؤول عن إيه |
|---|---|
| `Scripts/` | الفكرة، البحث، كتابة السكربت، تقسيم المشاهد |
| `Audio/` | تحويل النص لصوت، تنظيف الصوت، تحويل الصوت لنص |
| `Visuals/` | توليد الصور، شيل الخلفية، تكبير الصور، معالجة الصور |
| `Video_Automation/` | تركيب الفيديو، الكابشن المحروق، المونتاج الآلي |
| `workflows/` | خطوات الشغل الكاملة + سكربت بيفتح حلقة جديدة جاهزة |
| `episodes/` | الحلقات نفسها (كل حلقة مجلد لوحدها) |

---

## 2. الخط بيشتغل إزاي (الترتيب)

1. **فكرة + بحث** → `Scripts/` (ollama أو gpt-researcher)
2. **سكربت 15–30 ثانية** (حوالي 25–48 كلمة) → `Scripts/prompts/02_script.md`
3. **تقسيم مشاهد** → `Scripts/prompts/03_scenes.md`
4. **صوت عربي** → `Audio/tts_edge.py`
5. **تنظيف الصوت** → `Audio/clean_audio.sh`
6. **صور أو كليبات** → `Visuals/` (ComfyUI / rembg / Pillow)
7. **كابشن من الصوت** → `Audio/transcribe.py`
8. **تركيب نهائي 1080×1920** → `Video_Automation/render_episode.py`

الناتج في الآخر: `final.mp4` جاهز يترفع زي ما هو على التلات منصات.

---

## 3. الأدوات (كلها متأكدين منها)

### Scripts — الفكرة والسكربت

| الأداة | بتعمل إيه | الترخيص | اللينك |
|---|---|---|---|
| Ollama | تشغيل موديل ذكاء اصطناعي على جهازك مجانًا بدون إنترنت ولا فلوس | MIT | https://github.com/ollama/ollama |
| llama.cpp | نفس الفكرة، أخف وأسرع على الأجهزة الضعيفة | MIT | https://github.com/ggml-org/llama.cpp |
| prompts.chat | مكتبة برومبتات جاهزة (نستخدم منها قوالب الكتابة) | CC0 | https://github.com/f/prompts.chat |
| gpt-researcher | بحث تلقائي على النت وطلع تقرير مرتّب | Apache-2.0 | https://github.com/assafelovic/gpt-researcher |
| LangChain | ربط الأدوات ببعضها في سكربت واحد (خطوة متقدمة، مش شرط) | MIT | https://github.com/langchain-ai/langchain |

### Audio — الصوت

| الأداة | بتعمل إيه | الترخيص | اللينك |
|---|---|---|---|
| edge-tts | تحويل النص لصوت عربي طبيعي جدًا، مجاني وبدون مفتاح | LGPL-3.0 | https://github.com/rany2/edge-tts |
| sherpa-onnx | صوت وتحويل كلام لنص شغال أوفلاين على الجهاز | Apache-2.0 | https://github.com/k2-fsa/sherpa-onnx |
| piper1-gpl | صوت أوفلاين (بديل النسخة القديمة اللي اتقفلت) | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Whisper | تحويل الصوت لنص بدقة عالية، بيفهم عربي | MIT | https://github.com/openai/whisper |
| faster-whisper | نفس Whisper بس أسرع 4 مرات على نفس الجهاز | MIT | https://github.com/SYSTRAN/faster-whisper |
| whisper.cpp | Whisper بلغة C++، بيشتغل على أي جهاز | MIT | https://github.com/ggml-org/whisper.cpp |
| DeepFilterNet | شيل ضوضاء الخلفية من الصوت | MIT/Apache-2.0 | https://github.com/Rikorose/DeepFilterNet |
| FFmpeg | تنظيم مستوى الصوت والقص والتحويل | LGPL/GPL | https://github.com/FFmpeg/FFmpeg |

### Visuals — الصور

| الأداة | بتعمل إيه | الترخيص | اللينك |
|---|---|---|---|
| ComfyUI | توليد صور بالذكاء الاصطناعي على جهازك | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| Stable Diffusion WebUI | نفس الفكرة بواجهة أسهل للمبتدئ | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| rembg | شيل خلفية الصورة في ثانية | MIT | https://github.com/danielgatis/rembg |
| Pillow | قص، تصغير، تحويل صيغ، كتابة على الصورة (بايثون) | MIT-CMU | https://github.com/python-pillow/Pillow |
| ImageMagick | نفس الشغل من سطر أوامر | ImageMagick License | https://github.com/ImageMagick/ImageMagick |
| Real-ESRGAN | تكبير الصورة من غير ما تبوظ | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN |
| OpenCV | معالجة صور وفيديو برمجيًا | Apache-2.0 | https://github.com/opencv/opencv |

### Video_Automation — الفيديو

| الأداة | بتعمل إيه | الترخيص | اللينك |
|---|---|---|---|
| FFmpeg | العمود الفقري: تركيب، قص، كابشن، تصدير | LGPL/GPL | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج ببايثون بدل أوامر طويلة | MIT | https://github.com/Zulko/moviepy |
| auto-editor | بيقص الأجزاء الساكتة لوحده | Unlicense | https://github.com/WyattBlue/auto-editor |
| Manim | رسوم متحركة رياضية/توضيحية بالكود | MIT | https://github.com/3b1b/manim |
| Blender | موديلات و3D ومشاهد متحركة (اللي بنعمل بيه مشاهد الشرح) | GPL-3.0 | https://github.com/blender/blender |

---

## 4. إزاي تبدأ (أول مرة بس)

اقرا `SETUP.md` فيه التثبيت خطوة بخطوة على ويندوز.

بعد التثبيت، جرّب حلقة كاملة بأمر واحد:

```bash
python workflows/new_episode.py "ضغط الدم" 2026-12-20
# حط النص في episodes/2026-12-20_ضغط-الدم/script.txt وحط صورك في images/
bash workflows/build.sh episodes/2026-12-20_ضغط-الدم
```

آخر أمر بيطلعلك `final.mp4` في نفس المجلد.

---

## 5. ليه الأدوات دي بالذات

- **مجانية للأبد:** مفيش حد سحبها أو بقى بفلوس.
- **شغالة على جهاز عادي:** مش محتاجة كارت شاشة غالي (Whisper وOllama بيشتغلوا على المعالج).
- **عربي:** edge-tts فيه أصوات مصرية، Whisper بيفهم عربي، وFFmpeg بيرسم الكابشن العربي صح (مش حروف مقطّعة).
- **مجرّبة:** كل أداة هنا اتأكدنا إن المستودع شغال ومحدّث (التاريخ تحت).

## 6. سجل التحقق

آخر مراجعة: **13 ديسمبر 2026**. لكل أداة: الترخيص، عدد النجوم، آخر تحديث.

- whisper MIT · 114k · أغسطس 2026
- whisper.cpp MIT · 56k · ديسمبر 2026
- faster-whisper MIT · 27k · نوفمبر 2026
- edge-tts LGPL · 12k · ديسمبر 2026
- sherpa-onnx Apache-2.0 · 16k · ديسمبر 2026
- piper1-gpl GPL-3.0 · 6k · ديسمبر 2026
- DeepFilterNet MIT/Apache · 5k · نوفمبر 2026
- FFmpeg LGPL/GPL · 69k · ديسمبر 2026
- MoviePy MIT · 15k · أغسطس 2026
- auto-editor Unlicense · 6k · ديسمبر 2026
- ComfyUI GPL-3.0 · 151k · ديسمبر 2026
- Stable Diffusion WebUI AGPL-3.0 · 165k · مارس 2026
- rembg MIT · 26k · ديسمبر 2026
- Pillow MIT-CMU · 14k · ديسمبر 2026
- ImageMagick · 18k · ديسمبر 2026
- Real-ESRGAN BSD-3 · 38k · أغسطس 2024
- OpenCV Apache-2.0 · 92k · ديسمبر 2026
- Ollama MIT · 190k · ديسمبر 2026
- llama.cpp MIT · 139k · ديسمبر 2026
- gpt-researcher Apache-2.0 · 31k · نوفمبر 2026
- LangChain MIT · 150k · ديسمبر 2026
- prompts.chat CC0 · 180k · ديسمبر 2026
- Manim MIT · 97k · سبتمبر 2026
- Blender GPL-3.0 · 23k · ديسمبر 2026

### أدوات اتشالت من القايمة (متضيّعش وقتك ترجع لها)
- `rhasspy/piper` — المستودع اتقفل أغسطس 2025. البديل: `OHF-Voice/piper1-gpl`.
- `facebookresearch/demucs` — اتقفل أبريل 2024. البديل لفصل الصوت: sherpa-onnx أو DeepFilterNet.
- `jianfch/stable-ts` — اتقفل مايو 2026. البديل: `faster-whisper` بمواعيد الكلمات (`--word-timestamps`).
- `coqui-ai/TTS` — الشركة قفلت ومفيش تحديث من أغسطس 2024. متعتمدش عليه.

## 7. قواعد الشغل على المستودع

1. أي أداة جديدة تتضاف لازم تكون مجانية ومفتوحة المصدر، ولها سطر في الجدول وسطر في سجل التحقق.
2. مفيش أي مفتاح أو باسورد في المستودع. أبدًا.
3. القوالب في `workflows/` هي المرجع؛ لو عدّلت على أداة عدّل القالب معاها.
