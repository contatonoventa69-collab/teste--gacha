---
name: fluido-magico
description: "@FluidoMagico — WebGL Fluid Simulation: tinta/fumaça colorida que se espalha com física de fluido (com bloom e raios de sol). Use para magia, aura, fumaça colorida, transições líquidas, fundos hipnóticos e abertura de vídeo."
---
# @FluidoMagico (WebGL Fluid Simulation, PavelDoGreat)
Página pronta: `habilidades/repos/WebGL-Fluid-Simulation/index.html` (+ `script.js`). Demo: paveldogreat.github.io/WebGL-Fluid-Simulation.

Parâmetros (`config` em `script.js`): `DENSITY_DISSIPATION` (quanto a tinta some), `VELOCITY_DISSIPATION`, `CURL` (redemoinhos), `SPLAT_RADIUS`, `BLOOM`, `SUNRAYS`, `TRANSPARENT` (fundo transparente para compor), `BACK_COLOR`, `COLORFUL`.

## Gravar como vídeo 9:16
1. Copie a pasta para o seu projeto (não edite a original).
2. Na cópia, desligue `COLORFUL` e o splat aleatório inicial e crie uma função `window.splatAt(x, y, dx, dy, cor)` que chama `splat(...)`, para roteirizar os movimentos.
3. Com o Playwright (Chromium já instalado), abra em 1080×1920, chame os splats roteirizados e salve um screenshot por quadro. Junte com ffmpeg.
- A simulação usa o relógio real. Para resultados repetíveis, substitua `calcDeltaTime()` por um `dt` fixo de 1/30.
- `TRANSPARENT: true` + PNG com alfa → aura/magia por cima do personagem (modo de mesclagem *screen* ou *add*).
