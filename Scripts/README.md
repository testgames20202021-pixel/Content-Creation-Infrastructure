# Scripts — الفكرة والبحث والسكربت

الهدف: من موضوع خام → سكربت 15–30 ثانية جاهز للقراءة الصوتية.

## الأدوات
- **Ollama** (MIT) — موديل ذكاء اصطناعي شغال على جهازك، مجاني، بدون إنترنت. `https://github.com/ollama/ollama`
  - تشغيل: `ollama run qwen2.5:7b` (أو أي موديل صغير مناسب للعربي)
- **llama.cpp** (MIT) — نفس الفكرة على أي جهاز ضعيف. `https://github.com/ggml-org/llama.cpp`
- **gpt-researcher** (Apache-2.0) — بحث على النت وطلع تقرير. `https://github.com/assafelovic/gpt-researcher`
- **prompts.chat** (CC0) — مكتبة برومبتات جاهزة. `https://github.com/f/prompts.chat`
- **LangChain** (MIT) — لو حبيت تربط الخطوات ببعضها في سكربت واحد. `https://github.com/langchain-ai/langchain`

## القوالب
| الملف | بيطلع إيه |
|---|---|
| `prompts/01_idea.md` | 10 أفكار من موضوع واحد |
| `prompts/02_script.md` | سكربت 15–30 ثانية بصوت المتكلم |
| `prompts/03_scenes.md` | تقسيم السكربت لمشاهد + وصف كل مشهد |
| `episode_brief.md` | ورقة الحلقة: تتكتب مرة وتتحفظ مع الحلقة |

## الطريقة
1. اختار موضوع من قايمة الحلقات.
2. شغّل `01_idea.md` لحد ما تعجبك فكرة.
3. `02_script.md` على الفكرة → السكربت.
4. `03_scenes.md` على السكربت → المشاهد (دي اللي بتروح لـ Visuals).
5. احفظ التلاتة في مجلد الحلقة مع `episode_brief.md`.

**قاعدة:** السكربت يتقرا بصوت عالي قبل أي حاجة تانية. لو نفسه تقيل في البوق، أعد كتابته.
