---
name: estilos-mg
description: "@15EstilosMG — MG Styles 15: 15 estilos de motion design (do cel frame a frame ao corte de programa de variedades 9:16), cada um com filme de 10 s, notas de estilo, prompt completo e código-fonte. Use como referência e ponto de partida ao escolher ou copiar um estilo visual."
---
# @15EstilosMG (mg-styles-15)
Repositório: `habilidades/repos/mg-styles-15` (`demos/<estilo>/`: `index.html` com `window.renderAt(t)`, `audio.py` que sintetiza a trilha, notas do estilo e o prompt). Assista online: vincentwei1021.github.io/mg-styles-15.

## Como aproveitar
1. Leia `README.md` (lista dos 15 estilos) e escolha o que combina com o vídeo.
2. Abra `demos/<estilo>/` e leia as notas e o prompt: eles dizem o que define o estilo (paleta, tipografia, ritmo, transições).
3. Siga o mesmo método que já usamos: a página desenha qualquer instante `t` (`renderAt(t)`), o Chromium headless captura cada quadro, o ffmpeg junta com o áudio de `audio.py`. É igual ao nosso pipeline Python + SVG.
4. Tudo é código (SVG, Canvas, WebGL, Three.js e Blender no filme 3D), sem geração de imagem. Copie para `animacoes/`, adapte e não altere o original.
- `rubric.md` traz os critérios de qualidade usados para avaliar cada filme. É útil para revisar os nossos vídeos.
