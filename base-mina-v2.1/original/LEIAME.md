# Base Mina V2.1 (06/12/2026) — personagens e animação

## Como usar
```python
import sys; sys.path.insert(0, "<esta pasta>")
import pers_n, pers_nina, pers_caio, pers_lucia, pers_mina_n, pers_val, pers_kenzo, pers_trio, pers_rock, pers_vovo, pers_cav
import lshots as L
from sheet_n import svg_png
svg = L.FIG("helena", "sorrindo", x=300, y=870, s=1.0, T=0.0,       # pés em (x,y), escala s, tempo T
            ar=(a1, a2), al=(a1, a2),                                # braços: ombro, cotovelo (graus)
            hr=L.HI(svg_objeto, escala, rot, dx, dy, behind),        # objeto na mão direita / hl esquerda
            front_arm="r"|"l"|"both", walkph=fase, runf=fase, sit=True)
png = svg_png(svg, 600, 900, largura_px)
```
- `armfix.ik(lado, (x, y))` → ângulos para a mão chegar num ponto (ex.: guitarra, espada).
- Close-up: `L.CU(nome, expressao, cx, cy, escala)`.
- Expressões: sorriso, sorrindo, rindo, feliz, triste, bravo, surpreso, admirado, pensativo, determinado, sly…

## Padrão (o que todo personagem tem)
- braços em cápsula girando na ponta do ombro (`armfix.py`), mãos com polegar/dedos; acessórios de braço em `armfix.DECOR`
- olhos V2.2 (`olho_v22.py`, C["v22"]=True): anel na íris, sombra do cílio, brilho em estrela; femininos com dobra e cílios inferiores
- nariz padrão (`nariz_padrao`) — falha se faltar o nariz
- formato de rosto próprio (`ROSTOS` / `aplicar_rosto`); masculinos com `masculino(C)` e só maxilar médio ou normal
- sem orelhas; mechas saem da massa do cabelo; calça termina acima do calçado; sombreamento e degradê sutis
- cada personagem com combinação de cores única

## Animação
`animacao/`: pipeline do curta "Ogro? Não, Ciclope!" — `ogshots.py` (planos, câmera, legendas 50 px a 23% da base),
`render_c.py` (quadros SVG → rsvg → ffmpeg em partes, concat -c copy), `audio_c.py` + `synth.py` (SFX/música com ducking sob a voz).
