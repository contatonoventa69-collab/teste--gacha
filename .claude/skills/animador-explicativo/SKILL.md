---
name: animador-explicativo
description: "@AnimadorExplicativo — Manim (Community): animações explicativas precisas em Python (fórmulas, gráficos, diagramas, setas, texto que se escreve), no estilo 3Blue1Brown. Use para explicações, dados, mapas mentais e infográficos animados."
---
# @AnimadorExplicativo (Manim)
Python: `habilidades/venv/bin/manim` (ambiente isolado). Repositório com exemplos: `habilidades/repos/manim/example_scenes/`.
```python
from manim import *
class Cena(Scene):
    def construct(self):
        t = Text("Por que o céu é azul?", font_size=56); self.play(Write(t)); self.play(t.animate.to_edge(UP))
```
```sh
habilidades/venv/bin/manim -qh -r 1080,1920 --fps 30 cena.py Cena    # 9:16 vertical; -ql = rascunho rápido
```
- `-r LARGURA,ALTURA` define o formato (1080,1920 para Shorts/Reels). Com `-t` o fundo fica transparente (`.mov`), para compor por cima da cena Gacha.
- LaTeX (`MathTex`) não está instalado. Use `Text` ou instale `texlive` se precisar de fórmulas.
- Ritmo: `self.play(..., run_time=0.6, rate_func=smooth)`. Siga a regra do projeto: movimento fluido, no máximo 1–2 impactos por vídeo.
