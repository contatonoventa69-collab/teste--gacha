# Vitrine das 22 habilidades

Um vídeo vertical (1080×1920, 30 fps) de 110 s: 22 segmentos de 5 s, um por habilidade, cada um feito do zero.

- `seg/*.html`: segmentos de navegador. Cada um expõe `window.renderAt(t)` e é renderizado quadro a quadro por `render.mjs`.
- `remotion/` (@CenarioAnime), `manim/` (@AnimadorExplicativo), `motioncanvas/` (@QuadroAnimado), `nitidez/` (@SuperNitidez): esses usam o motor de verdade.
- `cinetic/src/films/vitrine/` (@Cinetico): o filme vem do kit Cinetic. Copie o kit de `habilidades/` para cá antes de renderizar.
- `audio/trilha.py`: trilha e efeitos sintetizados com numpy, mais as vozes do espeak-ng. Os tempos da boca vêm do Rhubarb (`fala.json`).
- `legendas/gerar.py` gera as faixas de legenda. `montar.sh` junta tudo em `vitrine_22_habilidades.mp4`.

Para renderizar: `./par.sh s01_fluido s02_gaussiano ...` e depois `./montar.sh`.
