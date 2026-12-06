# Teste de 5 s: abertura de "A Guardiã" com câmera fluida

- `teste-5s-camera-fluida.mp4`: 1080×1920, 30 fps, 150 quadros, com som sintetizado.
- `cena01.html`: a cena inteira. `renderAt(t)` desenha o instante t (0–5 s); a câmera é uma spline Catmull-Rom (velocidade contínua).
- `personagens-lib.js`: funções de desenho extraídas de `../personagens/personagens.html`.
- `render-frames.js`: gera os quadros com Playwright (`mkdir frames && node render-frames.js`).

Estilo: câmera fluida e **nenhum zoom de impacto** (ver `../../biblioteca/01_CAMERA_E_DIRECAO/README.md` §7 e `../../biblioteca/10_RETENCAO_E_NARRATIVA/METODO_ABERTURA_5S.md`).

Montagem final (o som é gerado com `ffmpeg aevalsrc` + ruído rosa):
```
ffmpeg -framerate 30 -i frames/f%04d.png -i som.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -shortest teste-5s-camera-fluida.mp4
```
