# Visuals — الصور والمشاهد

## إيه اللي بيتعمل هنا
صور أو لقطات للمشاهد اللي اتقسمت في `Scripts/prompts/03_scenes.md`.

## الأدوات
| الأداة | الشغلانة | الترخيص | اللينك |
|---|---|---|---|
| ComfyUI | توليد صور بالذكاء الاصطناعي على جهازك (الأقوى للمشاهد) | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| Stable Diffusion WebUI | نفس الفكرة بواجهة أسهل | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| rembg | شيل الخلفية | MIT | https://github.com/danielgatis/rembg |
| Pillow | قص/تصغير/كتابة على الصورة | MIT-CMU | https://github.com/python-pillow/Pillow |
| ImageMagick | نفس الشغل من سطر أوامر | ImageMagick | https://github.com/ImageMagick/ImageMagick |
| Real-ESRGAN | تكبير الصورة | BSD-3 | https://github.com/xinntao/Real-ESRGAN |
| OpenCV | معالجة برمجية | Apache-2.0 | https://github.com/opencv/opencv |
| Blender | مشاهد 3D متحركة | GPL-3.0 | https://github.com/blender/blender |

## السكربتات الجاهزة
```bash
# شيل خلفية صورة (محتاج rembg)
python Visuals/remove_bg.py scene01.png

# جهّز صورة/مجلد صور لمقاس الشورتس 1080×1920
python Visuals/prep_images.py images/ --size 1080x1920
```

## القاعدة
أي صورة داخلة الفيديو لازم تكون **طولية 1080×1920** أو هتتحط في نص الشاشة بسواد حوالينها. `prep_images.py` بيعمل ده تلقائي، وبيحط الناتج في `images/ready/` — و`build.sh` بياخد المجلد ده لو موجود.
