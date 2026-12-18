---
name: super-nitidez
description: "@SuperNitidez — Real-ESRGAN: amplia imagens e vídeos 2×/3×/4× com nitidez (modelos próprios para anime). Use para subir a resolução de quadros, artes de referência, thumbnails ou de um vídeo inteiro."
---
# @SuperNitidez (Real-ESRGAN, versão ncnn-vulkan)
Binário: `habilidades/bin/realesrgan/realesrgan-ncnn-vulkan`, com os modelos em `habilidades/bin/realesrgan/models/`. Roda sem GPU (Vulkan por CPU, pacote `mesa-vulkan-drivers`), só que bem mais devagar: um quadro de 300×300 → 1200×1200 leva alguns segundos.

| Modelo (`-n`) | Para quê |
|---|---|
| `realesr-animevideov3` | vídeo/quadros de anime (rápido; `-s 2`, `3` ou `4`) |
| `realesrgan-x4plus-anime` | ilustração anime parada (melhor detalhe) |
| `realesrgan-x4plus` | foto/realista |

```sh
B=habilidades/bin/realesrgan/realesrgan-ncnn-vulkan
$B -i quadro.png -o quadro_4x.png -n realesrgan-x4plus-anime -s 4
# vídeo: extrair → ampliar a pasta → remontar com o áudio original
ffmpeg -i in.mp4 -qscale:v 1 q/f%05d.png
$B -i q -o q4 -n realesr-animevideov3 -s 2 -f png
ffmpeg -framerate 30 -i q4/f%05d.png -i in.mp4 -map 0:v -map 1:a? -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a copy out.mp4
```
Nos nossos vídeos em SVG não é preciso: basta renderizar o SVG maior. Use em imagens externas (referências, fotos, arte gerada) ou em vídeos prontos.
