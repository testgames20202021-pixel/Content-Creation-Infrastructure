# التثبيت (ويندوز) — خطوة بخطوة

مش محتاج تفهم أي كود. اعمل الخطوات بالترتيب وخلاص.

## 1) نزّل بايثون
1. افتح https://www.python.org/downloads/ واضغط الزر الأصفر **Download Python**.
2. افتح الملف اللي نزل.
3. **مهم جدًا:** في أول شاشة علّم على ✅ **Add python.exe to PATH**، وبعدين **Install Now**.
4. بعد ما يخلص، افتح **Command Prompt** (من قائمة ابدأ اكتب `cmd`) واكتب:
   ```
   python --version
   ```
   لو طلع رقم زي `Python 3.12.x` يبقى تمام.

## 2) نزّل FFmpeg
ده البرنامج اللي بيركّب الفيديو. افتح Command Prompt واكتب:
```
winget install Gyan.FFmpeg
```
اقفل الـ Command Prompt وافتحه تاني، وبعدين:
```
ffmpeg -version
```
لازم يطلع سطر فيه `ffmpeg version`. لو قال «مش معروف»، اقفل الجهاز وافتحه تاني وكرر.

## 3) نزّل خط عربي
الكابشن العربي محتاج خط مثبّت على الجهاز، وإلا هيطلع مربعات.
**مهم:** لو الخط مش متثبت، الفيديو بيطلع عادي من غير أي رسالة خطأ — بس الكابشن بيبقى مربعات. من غير ما تفتح الفيديو مش هتعرف. `render_episode.py` بيطبع تحذير دلوقتي، بس برضه اتأكد إن الخط متثبت.
1. افتح https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic
2. اضغط **Download family**.
3. فك الضغط، واختار ملف الخط، كليك يمين → **Install**.
(نفس الطريقة ينفع مع خط Amiri أو Cairo.)

## 4) نزّل مكتبات المشروع
في نفس المجلد اللي فيه المشروع:
```
pip install -r requirements.txt
```
المكتبات الثقيلة (اختيارية، مش لازم في الأول):
```
pip install -r requirements-optional.txt
```

## 5) جرّب
```
python Audio/tts_edge.py examples/test_script.txt -o test.mp3
```
لو طلع ملف `test.mp3` فيه صوت عربي، يبقى كل حاجة شغالة.

---

## على ماك أو لينكس
- FFmpeg: `brew install ffmpeg` (ماك) أو `sudo apt install ffmpeg` (لينكس)
- بايثون موجود غالبًا. لو مش موجود: `brew install python` أو `sudo apt install python3 python3-pip`
- الخط العربي: `brew install --cask font-noto-naskh-arabic` أو نزّله من جوجل وحطه في `~/.fonts`

## لو حصلت مشكلة
| المشكلة | الحل |
|---|---|
| `python مش معروف` | مكنتش علّمت على Add to PATH. أعد تثبيت بايثون وعلّم عليها. |
| `ffmpeg مش معروف` | اقفل الـ Command Prompt وافتحه تاني. لو لسه، أعد تشغيل الجهاز. |
| الكابشن طالع مربعات | الخط العربي مش مثبت. اعمل خطوة 3 — والفيديو بيطلع من غير أي خطأ، فلازم تتأكد من الخط. |
| `No module named edge_tts` | `pip install -r requirements.txt` |
| الصوت بيقطع | نت ضعيف. edge-tts محتاج نت وقت التوليد بس. |
