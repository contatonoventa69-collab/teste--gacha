"""FOGO × RAIO — A FINAL. ~60 s de ação, 9:16, traço grosso. Reaproveita motor, efeitos e rig de fogo_raio.py.

Kenzo: manoplas de fogo e capa (rasgada no meio da luta). Bruno: martelo de raios e elmo alado nórdico.
Suprema do Bruno: FÚRIA DO TROVÃO (olhos azuis acesos, raios nas mãos, sobe aos céus, coluna de raio).
Suprema do Kenzo: PUNHO DO VULCÃO (olhos em brasa, aura de fogo, punho gigante de chamas que atravessa o raio).
Final: Bruno se rende. Kenzo vence.

Atos (tempo da animação):
  0.0 macro da manopla · 1.6 close no elmo, raio no martelo · 3.0 plano geral, corrida
  5.0 troca 1 (choque, socos, chute no elmo, martelo no chão, gancho)
  9.0 bolas de fogo rebatidas (estátua explode), martelo arremessado (arco desaba) e volta nas costas do Kenzo
 13.0 chuva de raios (árvore partida, capa rasgada) · 15.8 investida de fogo, Bruno atravessa o muro
 18.5 choque de feixes · 23.5 luta na fumaça, Kenzo cai de joelhos
 29.0 FÚRIA DO TROVÃO · 38.0 PUNHO DO VULCÃO · 44.0 poeira · 48.0 Kenzo caminha · 52.8 Bruno se rende · 55.5 vencedor
Uso: python demos/fogo_raio_final.py saida.mp4 | still T saida.png | som saida.wav
"""
import sys, os, math, random, functools
A_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A_)); sys.path.insert(0, A_)
import numpy as np
import fogo_raio as FR
from motor.nucleo import W, H, clamp, eout, eio, seg
from motor import render as R, traco as TR, rig2d as RG, fx as FX, coreo as CO, nucleo as NU

TINTA, FLOOR, K, mix, ein, eo4 = FR.TINTA, FR.FLOOR, FR.K, FR.mix, FR.ein, FR.eo4
chama, halo, raio, arcos, fumaca, explosao, estrela = FR.chama, FR.halo, FR.raio, FR.arcos, FR.fumaca, FR.explosao, FR.estrela
brasas_em, linhas_foco, linhas_horiz, chuva, PAL, DEFS, _bloco = FR.brasas_em, FR.linhas_foco, FR.linhas_horiz, FR.chuva, FR.PAL, FR.DEFS, FR._bloco
GK, GB = FR.GK, FR.GB

# ================================================================== tempo
GOLPES = [  # (tempo anim, quem apanha, força, congela quadros)
    (5.05, "", .7, 3), (5.5, "bruno", .5, 2), (5.75, "bruno", .5, 2), (6.45, "bruno", .7, 3), (7.6, "", .8, 3),
    (8.2, "bruno", .7, 3), (9.45, "", .4, 1), (9.75, "", .4, 1), (10.05, "bruno", .6, 2), (11.5, "", .6, 2),
    (12.35, "kenzo", .8, 3), (14.4, "", .5, 1), (15.2, "kenzo", .8, 3), (16.35, "bruno", .9, 4), (16.6, "bruno", .6, 2),
    (22.5, "", 1.0, 3), (24.05, "bruno", .5, 2), (24.45, "kenzo", .5, 2), (24.85, "bruno", .5, 2), (25.25, "", .6, 2),
    (25.75, "kenzo", .8, 3), (26.1, "kenzo", .9, 3), (34.0, "kenzo", 1.0, 5), (42.6, "bruno", 1.0, 7), (43.55, "bruno", .6, 2)]
NEGATIVO = (34.0, 42.6)
TEMPO = CO.Tempo(congelas=[(t, n) for t, _, _, n in GOLPES],
                 lentos=[(6.32, 6.45, .4), (15.1, 15.2, .4), (33.85, 34.0, .4), (42.35, 42.6, .3)], fim=70)
@functools.lru_cache(maxsize=None)
def rt(ta): return TEMPO.real(ta)
FR.TEMPO, FR.rt = TEMPO, rt
OFF = 1.1                                # gancho de trailer antes da história
DUR = 58.9                               # história (real); total ≈ 60 s
END_A = TEMPO(DUR)

# ================================================================== coreografia (u: unidades do rig; mundo x = ±2·hx)
KZ = FR.chaves([
    (0.0, "h", dict(hx=-430, sink=14, bend=8, **GK)), (3.0, "h", {}),
    (4.2, "o", dict(sink=22, bend=14, ga=80, gr=55, fa=70, fr=45)),
    (5.0, "r", dict(hx=-150, bend=24)),
    (5.05, "o", dict(hx=-140, sink=20, bend=16, ga=93, gr=72, fa=40, fr=30, f0=-210, f1=-80)),
    (5.3, "s", dict(hx=-165, sink=14, bend=8, **GK)),
    (5.5, "o", dict(hx=-140, ga=45, gr=35, fa=94, fr=72, f0=-205, f1=-78)),
    (5.75, "o", dict(hx=-135, ga=93, gr=72, fa=40, fr=30, f0=-200, f1=-75)),
    (5.95, "s", dict(hx=-150, **GK)),
    (6.2, "o", dict(jy=150, sink=0, bend=4, f0y=-30, f1y=-12)),
    (6.45, "o", dict(jy=250, ga=120, gr=60, f0=-200, f1=-45, f0y=-20, f1y=-150, nod=-8)),
    (6.75, "o", dict(jy=180, f0=None, f1=None, f0y=-25, f1y=-25, nod=0, **GK)),
    (7.0, "i", dict(hx=-170, jy=0, sink=34, bend=18, f0y=0, f1y=0)),
    (7.3, "s", dict(sink=14, bend=6)),
    (7.5, "o", dict(hx=-330, sink=22, bend=-10)),
    (7.75, "s", dict(sink=16, bend=6, **GK)),
    (8.05, "r", dict(hx=-165, bend=24)),
    (8.2, "o", dict(sink=10, bend=-6, nod=-10, ga=150, gr=72, fa=50, fr=35, f0=-230, f1=-95)),
    (8.5, "s", dict(hx=-180, sink=14, bend=6, nod=0, **GK)),
    (9.0, "s", dict(hx=-380)),
    (9.2, "o", dict(ga=95, gr=72, bend=14)), (9.4, "o", dict(ga=60, gr=45, fa=95, fr=72)),
    (9.7, "o", dict(ga=95, gr=72, fa=55, fr=38)), (10.1, "s", dict(bend=6, **GK)),
    (11.2, "o", dict(sink=55, bend=40, nod=10)), (11.6, "s", dict(sink=14, bend=6, nod=0)),
    (12.1, "s", dict(nod=-10, bend=-6)),
    (12.35, "o", dict(hx=-120, jy=40, sink=30, bend=40, nod=20)),
    (12.7, "i", dict(hx=-70, jy=0, sink=56, bend=36)),
    (13.0, "s", dict(sink=30, bend=10)), (13.4, "s", dict(sink=14, bend=6, nod=0, **GK)),
    (13.75, "o", dict(hx=-220, jy=90)), (13.9, "i", dict(hx=-260, jy=0, sink=30)),
    (14.15, "o", dict(hx=-420, jy=110, sink=8)), (14.3, "i", dict(hx=-460, jy=0, sink=30)),
    (14.55, "o", dict(hx=-600, jy=120, sink=8)), (14.7, "i", dict(hx=-640, jy=0, sink=30)),
    (15.0, "s", dict(sink=16)),
    (15.25, "o", dict(hx=-680, sink=24, bend=-16, nod=-14)),
    (15.55, "s", dict(sink=20, bend=14, nod=0, **GK)),
    (15.85, "o", dict(sink=28, bend=24, ga=330, gr=45)),
    (16.25, "r", dict(hx=-195, bend=26)),
    (16.35, "o", dict(hx=-170, sink=24, bend=14, ga=93, gr=72, fa=40, fr=30, f0=-240, f1=-100)),
    (16.8, "s", dict(hx=-200, sink=14, bend=6, **GK)),
    (18.2, "s", {}), (18.5, "o", dict(hx=-480, jy=80)), (18.75, "i", dict(hx=-520, jy=0, sink=30)),
    (19.0, "o", dict(sink=26, bend=10, ga=92, gr=70, fa=92, fr=66, f0=-600, f1=-450)),
    (20.0, "s", dict(hx=-490, sink=28, bend=16, f0=-580, f1=-430)),
    (21.0, "s", dict(hx=-550, sink=30, bend=4, f0=-640, f1=-490)),
    (21.8, "s", dict(hx=-500, sink=30, bend=14, f0=-610, f1=-460)),
    (22.5, "o", dict(hx=-640, sink=20, bend=-10, ga=150, gr=50, fa=160, fr=50, f0=-720, f1=-590)),
    (23.2, "s", dict(hx=-620, sink=16, bend=6, **GK)),
    (23.85, "r", dict(hx=-185, bend=24)),
    (24.05, "o", dict(hx=-170, sink=20, bend=14, ga=93, gr=72, fa=40, fr=30, f0=-240, f1=-100)),
    (24.45, "o", dict(hx=-185, bend=-6, ga=110, gr=40, fa=100, fr=40)),
    (24.85, "o", dict(hx=-170, bend=14, ga=45, gr=35, fa=94, fr=72)),
    (25.25, "o", dict(ga=93, gr=72, fa=40, fr=30)),
    (25.75, "i", dict(sink=42, bend=6, ga=160, gr=45, fa=165, fr=45)),
    (26.1, "o", dict(hx=-400, jy=110, sink=10, bend=-30, nod=-20, ga=120, gr=50, fa=130, fr=45)),
    (26.5, "i", dict(hx=-560, jy=0, sink=52, bend=30, nod=12, ga=60, gr=40, fa=50, fr=40, f0=-640, f1=-500)),
    (28.0, "s", dict(sink=48, bend=26, nod=14)),
    (33.6, "s", dict(nod=-10, bend=14)),
    (34.0, "h", {}), (34.1, "o", dict(sink=60, bend=40, nod=20, ga=170, gr=40, fa=175, fr=40)),
    (36.5, "s", dict(sink=58, bend=34, nod=16, ga=60, gr=40, fa=50, fr=40)),
    (38.5, "s", dict(nod=-6)),
    (40.0, "s", dict(sink=28, bend=8, nod=-4, f0=-650, f1=-470, ga=70, gr=48, fa=55, fr=38)),
    (41.0, "o", dict(sink=24, bend=22, ga=330, gr=45)),
    (42.0, "h", {}),
    (42.45, "r", dict(hx=-215, bend=28)),
    (42.6, "o", dict(hx=-190, sink=24, bend=14, ga=93, gr=72, fa=40, fr=30, f0=-260, f1=-120)),
    (43.4, "s", dict(sink=20, bend=8)),
    (44.5, "s", dict(sink=16, bend=4, ga=80, gr=60, fa=30, fr=45, f0=None, f1=None)),
    (48.5, "s", dict(sink=12, bend=6, ga=30, gr=55, fa=20, fr=50)),
    (52.3, "r", dict(hx=860, bend=8)),
    (52.6, "o", dict(sink=18, bend=10, ga=150, gr=60)),
    (54.0, "s", dict(sink=10, bend=0, nod=8, ga=25, gr=55, fa=20, fr=50)),
    (55.5, "o", dict(nod=-12, bend=-6, ga=178, gr=72)),
    (59.0, "h", {}),
], FR.BASE)
BR = FR.chaves([
    (0.0, "h", dict(hx=-430, sink=10, bend=2, ga=150, gr=40, sa=205)), (1.9, "h", {}),
    (2.25, "o", dict(ga=178, gr=70, sa=180, nod=-10)), (3.0, "s", dict(nod=0, **GB)),
    (4.2, "o", dict(sink=20, bend=12)),
    (5.0, "r", dict(hx=-180, bend=24)),
    (5.05, "o", dict(hx=-175, sink=20, bend=6, ga=92, gr=66, sa=95)),
    (5.3, "s", dict(hx=-195, sink=14, **GB)),
    (5.5, "o", dict(hx=-200, ga=70, gr=40, sa=175, bend=-4)), (5.75, "o", dict(hx=-210, bend=-8)),
    (6.0, "o", dict(ga=300, gr=45, sa=262, bend=4)),
    (6.25, "o", dict(ga=100, gr=66, sa=40, sink=30, bend=20)),
    (6.5, "o", dict(hx=-230, sink=14, bend=-20, nod=-20)),
    (6.8, "s", dict(nod=0, bend=4, **GB)),
    (7.3, "o", dict(ga=300, gr=45, sa=262, jy=40, sink=6)),
    (7.6, "i", dict(jy=0, sink=32, bend=34, ga=60, gr=66, sa=28)),
    (7.9, "s", dict(sink=14, bend=8, **GB)),
    (8.2, "o", dict(hx=-230, jy=60, bend=-30, nod=-20)),
    (8.5, "o", dict(hx=-420, jy=0, sink=30, bend=10, nod=0)),
    (8.9, "s", dict(sink=12, bend=4, **GB)),
    (9.35, "o", dict(ga=150, sa=200)), (9.45, "o", dict(ga=100, gr=66, sa=110)),
    (9.65, "o", dict(ga=160, gr=45, sa=175)), (9.75, "o", dict(ga=100, gr=66, sa=110)),
    (10.1, "o", dict(hx=-470, bend=-20, nod=-16)),
    (10.5, "s", dict(nod=0, bend=4, **GB)),
    (10.8, "o", dict(ga=300, gr=45, sa=262, bend=-6)),
    (11.0, "o", dict(ga=95, gr=70, sa=95, bend=16)),
    (11.4, "s", dict(ga=60, gr=45, bend=6)),
    (12.45, "o", dict(ga=110, gr=60, sa=150)), (12.8, "s", dict(**GB)),
    (13.0, "s", dict(ga=178, gr=70, sa=180, sink=16, bend=-6, nod=-14)),
    (15.3, "h", {}), (15.6, "s", dict(nod=0, bend=4, **GB)),
    (16.4, "o", dict(hx=-560, jy=60, bend=-30, nod=-20)),
    (16.6, "l", dict(hx=-650, jy=30, bend=-36)),
    (16.8, "o", dict(hx=-640, jy=0, sink=40, bend=10, nod=10)),
    (17.4, "s", dict(sink=16, bend=4, nod=0, **GB)),
    (18.5, "s", dict(hx=-500)),
    (19.0, "o", dict(ga=92, gr=66, sa=92, sink=26, bend=12, f0=-590, f1=-440)),
    (20.0, "s", dict(hx=-520, sink=28, bend=4, f0=-610, f1=-460)),
    (21.0, "s", dict(hx=-470, sink=30, bend=16, f0=-570, f1=-420)),
    (21.8, "s", dict(hx=-500, sink=30, bend=12, f0=-600, f1=-450)),
    (22.5, "o", dict(hx=-640, sink=20, bend=-12, ga=150, gr=50, sa=200, f0=-720, f1=-590)),
    (23.2, "s", dict(hx=-620, sink=16, bend=4, f0=None, f1=None, **GB)),
    (23.85, "r", dict(hx=-200, bend=24)),
    (24.1, "o", dict(hx=-215, bend=-8)),
    (24.3, "o", dict(ga=300, gr=45, sa=262)), (24.45, "o", dict(ga=100, gr=66, sa=95, bend=12)),
    (24.9, "o", dict(hx=-220, bend=-10)),
    (25.25, "o", dict(ga=92, gr=66, sa=92, bend=8)),
    (25.5, "o", dict(jy=30, ga=300, gr=45, sa=262)),
    (25.75, "i", dict(jy=0, sink=32, bend=34, ga=60, gr=66, sa=28)),
    (26.1, "o", dict(sink=12, bend=-8, ga=178, gr=66, sa=200)),
    (26.6, "s", dict(hx=-260, sink=12, bend=2, **GB)),
    (29.0, "s", {}),
    (30.0, "o", dict(ga=150, gr=60, sa=180, fa=150, fr=60, nod=-10)),
    (31.8, "s", dict(jy=300, ga=165, fa=165)),
    (33.0, "s", dict(jy=420, ga=178, gr=70, sa=180, fa=178, fr=70, nod=-16)),
    (33.6, "o", dict(ga=95, gr=70, sa=95, fa=95, fr=70, nod=10, bend=20)),
    (35.4, "s", dict(jy=400)),
    (36.0, "i", dict(jy=0, sink=30, bend=10, nod=0, fa=None, **GB)),
    (36.6, "s", dict(sink=12, bend=2)),
    (41.6, "s", dict(sink=18, bend=-6)),
    (42.2, "o", dict(ga=95, gr=70, sa=95, fa=95, fr=70, bend=16)),
    (42.65, "o", dict(hx=-400, jy=120, bend=-35, nod=-25, fa=None, ga=200, gr=60)),
    (43.4, "l", dict(hx=-1080, jy=80, bend=-40)),
    (43.6, "o", dict(hx=-1120, jy=0, sink=60, bend=32, nod=22, ga=40, gr=40)),
    (48.0, "s", {}),
    (50.0, "s", dict(sink=50, bend=22, nod=8, ga=100, gr=62)),
    (51.5, "s", dict(sink=46, bend=14, nod=-6, ga=80, gr=55)),
    (52.8, "o", dict(sink=52, bend=14, nod=16, ga=160, gr=62, fa=150, fr=55)),
    (59.0, "h", {}),
], FR.BASE)
FR.KZ, FR.BR = KZ, BR; FR._CP.clear()
pose, mundo, punho_w, martelo_w, hip_w, head_w = FR.pose, FR.mundo, FR.punho_w, FR.martelo_w, FR.hip_w, FR.head_w

EXPR = {"kenzo": [(0, "determinado"), (4.2, "grito"), (5.4, "furioso"), (6.3, "grito"), (7.4, "choque"), (7.9, "furioso"),
                  (9.1, "grito"), (10.6, "determinado"), (11.1, "choque"), (12.35, "dor"), (13.2, "irritado"), (15.2, "dor"),
                  (15.5, "furioso"), (15.9, "grito"), (16.8, "determinado"), (19.0, "grito"), (22.5, "choque"), (23.4, "furioso"),
                  (25.7, "dor"), (26.6, "cansada"), (33.6, "choque"), (34.1, "dor"), (36.5, "cansada"), (38.6, "determinado"),
                  (39.0, "grito"), (40.2, "furioso"), (42.0, "grito"), (43.4, "determinado"), (48.5, "serio"), (54.0, "sorrindo"),
                  (55.5, "feliz")],
        "bruno": [(0, "serio"), (2.1, "grito"), (3.0, "determinado"), (4.2, "grito"), (5.5, "irritado"), (6.45, "dor"),
                  (6.8, "furioso"), (7.3, "grito"), (8.2, "dor"), (8.9, "irritado"), (10.05, "dor"), (10.5, "furioso"),
                  (12.45, "sorrindo"), (13.0, "grito"), (16.35, "dor"), (17.4, "furioso"), (19.0, "grito"), (22.5, "choque"),
                  (23.4, "furioso"), (24.85, "dor"), (25.2, "grito"), (26.6, "feliz"), (28.0, "sorrindo"), (29.0, "serio"),
                  (29.8, "furioso"), (30.8, "grito"), (36.6, "sorrindo"), (39.2, "choque"), (41.6, "furioso"), (42.2, "grito"),
                  (42.6, "dor"), (43.6, "nocaute"), (49.5, "dor"), (51.5, "choque"), (52.8, "cansada")]}
def expr(kind, ta):
    e = "neutro"
    for t, x in EXPR[kind]:
        if ta >= t: e = x
    return e

# ================================================================== estados
SUP_B = (29.6, 36.5)                       # olhos acesos do Bruno
SUP_K = (38.5, 46.0)
T_RASGO = 15.2
def fogo_k(ta):
    k = .5 + .5*any(h - .25 < ta < h + .2 for h in (5.05, 5.5, 5.75, 8.2, 9.2, 9.5, 9.8, 16.35, 24.05, 24.85, 25.25))
    if 15.8 < ta < 16.5: k = 1.4
    if 38.8 < ta < 44.0: k = 1.6 + .6*seg(ta, 40.5, 42.4)
    if ta > 44.0: k = mix(1.6, .35, seg(ta, 44.0, 47.0))
    if 55.5 < ta: k = 1.3
    return k
def carga_b(ta):
    c = .25
    if 1.9 < ta < 3.0 or 13.0 < ta < 15.4 or 19.0 < ta < 22.5: c = 1.0
    if SUP_B[0] < ta < 34.2: c = 1.4
    if 41.8 < ta < 42.6: c = 1.2
    return c
def martelo_na_mao(ta): return not (11.0 <= ta < 12.45 or ta >= 42.6)
def elmo_na_cabeca(ta): return ta < 42.7

# ================================================================== elmo alado, olhos, capa
def elmo_svg(cx, cy, r, rachado=False):
    o = ""
    for k, (cor, s) in enumerate((("#C9CED6", .82), ("#EEF1F5", 1.0))):          # asas (trás → frente)
        bx, by = cx - .34*r - k*.06*r, cy - .62*r
        d = (f"M{bx:.0f} {by:.0f} C{bx - .3*r*s:.0f} {by - .5*r*s:.0f} {bx - .7*r*s:.0f} {by - .95*r*s:.0f} {bx - 1.05*r*s:.0f} {by - 1.15*r*s:.0f} "
             f"Q{bx - .95*r*s:.0f} {by - .8*r*s:.0f} {bx - 1.1*r*s:.0f} {by - .7*r*s:.0f} Q{bx - .85*r*s:.0f} {by - .5*r*s:.0f} {bx - .98*r*s:.0f} {by - .35*r*s:.0f} "
             f"Q{bx - .6*r*s:.0f} {by - .2*r*s:.0f} {bx - .7*r*s:.0f} {by + .02*r*s:.0f} Q{bx - .3*r*s:.0f} {by + .05*r:.0f} {bx + .05*r:.0f} {by + .12*r:.0f}Z")
        o += f'<path d="{d}" fill="{cor}" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'
    dome = f"M{cx - 1.05*r:.0f} {cy - .16*r:.0f} A{1.05*r:.0f} {1.1*r:.0f} 0 0 1 {cx + 1.05*r:.0f} {cy - .16*r:.0f}Z"
    o += f'<path d="{dome}" fill="#8E98A6" stroke="{TINTA}" stroke-width="11"/>'
    o += f'<path d="M{cx - .55*r:.0f} {cy - .8*r:.0f} A{.9*r:.0f} {.9*r:.0f} 0 0 1 {cx + .4*r:.0f} {cy - 1.02*r:.0f}" fill="none" stroke="#C3CBD6" stroke-width="{.1*r:.0f}" stroke-linecap="round"/>'
    o += f'<path d="M{cx + .05*r:.0f} {cy - 1.12*r:.0f} L{cx + .05*r:.0f} {cy - .3*r:.0f}" stroke="#6E7886" stroke-width="{.09*r:.0f}"/>'
    o += f'<rect x="{cx - 1.08*r:.0f}" y="{cy - .34*r:.0f}" width="{2.16*r:.0f}" height="{.22*r:.0f}" rx="6" fill="#C9A24A" stroke="{TINTA}" stroke-width="9"/>'
    for i in range(6): o += f'<circle cx="{cx - .9*r + i*.36*r:.0f}" cy="{cy - .23*r:.0f}" r="{.035*r:.1f}" fill="#7A5A1E"/>'
    o += f'<rect x="{cx + .26*r:.0f}" y="{cy - .2*r:.0f}" width="{.13*r:.0f}" height="{.42*r:.0f}" rx="5" fill="#8E98A6" stroke="{TINTA}" stroke-width="8"/>'
    if rachado:
        o += f'<polyline points="{cx - .1*r:.0f},{cy - 1.08*r:.0f} {cx + .05*r:.0f},{cy - .8*r:.0f} {cx - .12*r:.0f},{cy - .6*r:.0f} {cx + .08*r:.0f},{cy - .34*r:.0f}" fill="none" stroke="{TINTA}" stroke-width="8"/>'
    return o

def olhos_acesos(cor, k, tr):
    """brilho por cima dos olhos (coordenadas locais da cabeça: cx 205, cy 222)."""
    if k <= 0: return ""
    o = ""; fl = .85 + .15*math.sin(tr*40)
    for ex, s in ((210.6, .86), (283.4, 1.0)):
        o += (f'<ellipse cx="{ex:.0f}" cy="225" rx="{60*s*k:.0f}" ry="{40*s*k:.0f}" fill="{cor}" opacity="{.35*k*fl:.2f}"/>'
              f'<path d="M{ex + 18*s:.0f} 225 L{ex - 150*k:.0f} {215 - 20*k:.0f} L{ex - 140*k:.0f} {232:.0f}Z" fill="{cor}" opacity="{.55*k:.2f}"/>'
              f'<ellipse cx="{ex:.0f}" cy="225" rx="{18*s:.0f}" ry="{20*s:.0f}" fill="{cor}"/><ellipse cx="{ex:.0f}" cy="223" rx="{8*s:.0f}" ry="{9*s:.0f}" fill="#FFFFFF"/>')
    return o

def capa_u(p, ta, tr):
    """capa presa no pescoço, esvoaçando para trás. Depois de T_RASGO: metade de baixo arrancada, borda queimando."""
    nx, ny = p["neck"]; L = 112.0
    if ta >= T_RASGO: L *= .52
    vel = p["mola"]; lift = .28 + .035*abs(vel) + .1*math.sin(tr*4.3) + .25*seg(ta, 38.8, 40) + .35*(15.8 < ta < 16.5)
    lift = min(lift, 1.25)
    n = 7; frente, tras = [], []
    for i in range(n + 1):
        u = i/n; a = lift*u**1.2 + .05*math.sin(tr*8 - u*5)
        x = nx - 6 - math.sin(a)*L*u - 10*u; y = ny - 2 + math.cos(a)*L*u
        w = 8 + 30*u
        frente.append((x + math.cos(a)*w*.35, y + math.sin(a)*w*.35)); tras.append((x - math.cos(a)*w*.65, y - math.sin(a)*w*.65))
    barra = []
    if ta >= T_RASGO:   # bainha rasgada em zigue-zague
        a, b = frente[-1], tras[-1]
        for j in range(1, 6): u = j/6; barra.append((mix(a[0], b[0], u) + (9 if j % 2 else -6), mix(a[1], b[1], u) + (14 if j % 2 else -4)))
    pts = frente + barra + tras[::-1]
    pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    o = f'<polygon points="{pp}" fill="#5C0F1A" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round"/>'
    pp2 = " ".join(f"{x:.1f},{y:.1f}" for x, y in frente + barra + [(mix(f[0], t[0], .45), mix(f[1], t[1], .45)) for f, t in zip(frente[::-1], tras[::-1])])
    o += f'<polygon points="{pp2}" fill="#A3202E"/>'
    o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in frente)}" fill="none" stroke="#E8A040" stroke-width="3.5"/>'
    if T_RASGO <= ta < T_RASGO + 2.5 and barra:
        q = clamp(1 - (ta - T_RASGO)/2.5)
        o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in [frente[-1]] + barra + [tras[-1]])}" fill="none" stroke="#FF9A30" stroke-width="{6*q:.1f}" opacity="{q:.2f}"/>'
        for x, y in barra[::2]: o += chama(x, y, 9*q, tr, int(x), "fogo", .9)
    return o

def pedaco_capa(ta, tr):
    """a metade arrancada voa queimando."""
    e = ta - T_RASGO
    if not 0 <= e < 2.2: return ""
    p0 = mundo("kenzo", pose("kenzo", T_RASGO)["neck"]); x = p0[0] - 160 - 380*e; y = p0[1] + 160 - 520*e + 260*e*e
    s = 1 - .45*e/2.2; ang = 40*e + 15*math.sin(tr*6); q = clamp(1 - e/2.2)
    d = f"M-70 -40 Q0 -60 70 -40 L80 30 L50 10 L30 40 L0 15 L-25 45 L-45 12 L-75 35Z"
    o = (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s*1.6:.2f})"><path d="{d}" fill="#A3202E" stroke="{TINTA}" stroke-width="6"/>'
         f'<path d="M-70 -40 Q0 -60 70 -40" fill="none" stroke="#FF9A30" stroke-width="{7*q:.1f}"/></g>')
    return o + chama(x, y - 40*s, 50*q*s, tr, 4, "fogo", 1.0) + brasas_em(x, y, tr, 8, 21, 90)

# ================================================================== boneco (com capa e elmo)
def boneco(kind, ta, tr, branco=False, ta_exp=None):
    te = ta if ta_exp is None else ta_exp
    p = pose(kind, ta); f = FR.FACE[kind]; ex = expr(kind, te); pisc = (ta % 3.3) < .08
    o = ""
    if kind == "kenzo":
        o += capa_u(p, te, tr)
        far = p["far"]; o += TR._linha(far, RG.LW) + FR.manopla_u(far, fogo_k(te)*.85, "fogo", tr, 3)
    else:
        far = p["far"]; o += TR._linha(far, RG.LW) + f'<circle cx="{far[2][0]:.1f}" cy="{far[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    for j in (0, 1):
        fx_, fy_, fa = p["feet"][j]
        o += TR._linha([p["hip"], p["knees"][j], (fx_, fy_)], RG.LW) + RG._sapato(fx_, fy_, fa)
    o += TR._linha([p["hip"], p["neck"]], RG.LW)
    hx, hy = p["head"]; k = RG.CAB_R/TR.R_CAB
    cab = TR._cabeca(kind, 205, 222, "lado", ex, pisc, p["mola"])
    if kind == "bruno":
        if elmo_na_cabeca(te): cab += elmo_svg(205, 222, 140)
        cab += olhos_acesos("#7FE8FF", clamp(seg(te, SUP_B[0], SUP_B[0] + .25)*(1 - seg(te, SUP_B[1] - .4, SUP_B[1]))), tr)
    else:
        cab += olhos_acesos("#FFB040", clamp(seg(te, SUP_K[0], SUP_K[0] + .25)*(1 - seg(te, SUP_K[1] - .6, SUP_K[1]))), tr)
    o += f'<g transform="translate({hx:.2f},{hy:.2f}) rotate({p["head_rot"]:.1f}) scale({k:.4f}) translate(-205,-222)">{cab}</g>'
    near = p["near"]
    if kind == "kenzo":
        o += TR._linha(near, RG.LW) + FR.manopla_u(near, fogo_k(te), "fogo", tr, 9)
    else:
        if martelo_na_mao(te): o += FR.martelo_u(p["grip"], p["sa"], carga_b(te), tr)
        o += TR._linha(near, RG.LW) + f'<circle cx="{near[2][0]:.1f}" cy="{near[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    sx = f*K*p["hip"][0]; ss = 1/(1 + p["jy"]/250)
    sombra = f'<ellipse cx="{sx:.0f}" cy="{FLOOR + 6}" rx="{110*ss:.0f}" ry="{16*ss:.0f}" fill="#000" opacity="{.4*ss:.2f}"/>'
    filt = ' filter="url(#branco)"' if branco else ""
    dx = tremor_golpe(kind, tr); sx_, sy_ = estica(kind, te); pe = sx
    return sombra + (f'<g transform="translate({pe + dx:.1f},{FLOOR}) scale({sx_:.3f},{sy_:.3f}) translate({-pe:.1f},0)">'
                     f'<g transform="scale({f*K},{K})"{filt}>{o}</g></g>')

def tremor_golpe(kind, tr):
    for h, quem, k, _ in GOLPES:
        age = tr - rt(h)
        if quem == kind and 0 <= age < .2: return 14*k*(1 - age/.2)*(1 if int(age*30) % 2 else -1)
    return 0.0
def estica(kind, ta):
    q = 0.0
    if kind == "kenzo":
        q += .10*math.sin(math.pi*seg(ta, 6.05, 6.2)) - .12*math.sin(math.pi*seg(ta, 6.2, 6.4)) + .14*math.sin(math.pi*seg(ta, 7.0, 7.25))
        for a in (13.9, 14.3, 14.7): q += .12*math.sin(math.pi*seg(ta, a, a + .15))
        q += .1*math.sin(math.pi*seg(ta, 26.5, 26.8)) + .12*math.sin(math.pi*seg(ta, 41.0, 42.0))
    else:
        q += .12*math.sin(math.pi*seg(ta, 7.6, 7.8)) + .16*math.sin(math.pi*seg(ta, 16.7, 16.95)) + .14*math.sin(math.pi*seg(ta, 36.0, 36.3))
        q += .14*math.sin(math.pi*seg(ta, 43.6, 43.9))
    return 1 + q*.6, 1 - q

EM3 = [(4.0, 4.2), (10.75, 11.0), (12.7, 13.4), (26.6, 29.6), (29.6, 30.8), (36.6, 38.4), (38.4, 41.0), (44.5, 48.0), (49.5, 52.0)]
def ta_desenho(tr):
    ta = TEMPO(tr)
    for a, b in EM3:
        if a <= ta < b: return max(a, TEMPO(math.floor(tr*30/3)*3/30))
    return ta

# ================================================================== objetos destrutíveis
class Dest:
    """objeto montado de blocos; quebra em ta=t: blocos voam do ponto de impacto, quicam no chão e assentam."""
    def __init__(s, pecas, t, origem, forca=1.0, vies=(0, 0), cor="#4A525C", seed=0, alt=None):
        s.pecas, s.t, s.o, s.f, s.vies, s.cor, s.seed, s.alt = pecas, t, origem, forca, vies, cor, seed, alt
        s.sim = [s._simula(i, pc) for i, pc in enumerate(pecas)]
    def _simula(s, i, pc):
        r = random.Random(s.seed*100 + i); x, y, w, h = pc; cx, cy = x + w/2, y + h/2
        dx, dy = cx - s.o[0], cy - s.o[1]; L = math.hypot(dx, dy) or 1
        v = s.f*r.uniform(500, 1300)*(1.2 - min(1, L/900)*.5)
        vx = dx/L*v + s.vies[0]*s.f + r.uniform(-120, 120); vy = dy/L*v - r.uniform(250, 700)*s.f + s.vies[1]*s.f
        ang, w_ = 0.0, r.uniform(-700, 700); tam = (w + h)/2*1.1; out = []; dt = 1/60
        for k in range(300):
            out.append((cx, cy, ang)); vy += 2600*dt; cx += vx*dt; cy += vy*dt; ang += w_*dt
            chao = FLOOR - tam*.3
            if cy > chao:
                cy = chao; vy = -vy*.3 if abs(vy) > 150 else 0; vx *= .55; w_ *= .5
        return out, tam
    def svg(s, ta):
        if ta < s.t:
            o = ""
            for i, (x, y, w, h) in enumerate(s.pecas):
                o += (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="{s.cor}" stroke="{TINTA}" stroke-width="8"/>'
                      f'<rect x="{x + 6:.0f}" y="{y + 5:.0f}" width="{w - 12:.0f}" height="7" fill="#FFFFFF" opacity=".14"/>')
            if s.alt: o += s.alt
            return o
        e = ta - s.t; k = min(299, int(e*60)); o = ""
        for i, (tr_, tam) in enumerate(s.sim):
            cx, cy, ang = tr_[k]; o += _bloco(cx, cy, tam, ang, s.seed*31 + i, s.cor)
        return o
    def poeira(s, ta):
        e = ta - s.t
        if not 0 <= e < 2.2: return ""
        x = sum(p[0] + p[2]/2 for p in s.pecas)/len(s.pecas)
        return fumaca(x, FLOOR - 120, e, 12, 1.6*s.f, s.seed + 7, 2.2, "#5E5A66") + FX.poeira(x, FLOOR, e, n=14, s=2.4*s.f, dur=1.4)

def _estatua(x):
    return [(x - 90, FLOOR - 120, 180, 120), (x - 55, FLOOR - 300, 110, 180), (x - 75, FLOOR - 470, 150, 170),
            (x + 75, FLOOR - 460, 50, 150), (x - 125, FLOOR - 460, 50, 130), (x - 42, FLOOR - 570, 84, 100)]
def _arco(x):
    o = []
    for j in range(5): o += [(x - 200, FLOOR - 110*(j + 1), 100, 110), (x + 100, FLOOR - 110*(j + 1), 100, 110)]
    return o + [(x - 220, FLOOR - 640, 150, 90), (x - 70, FLOOR - 660, 140, 110), (x + 70, FLOOR - 640, 150, 90)]
def _arvore(x):
    return [(x - 30, FLOOR - 170, 60, 170), (x - 28, FLOOR - 340, 56, 170), (x - 24, FLOOR - 480, 48, 140),
            (x - 140, FLOOR - 470, 120, 28), (x + 20, FLOOR - 410, 110, 26), (x - 100, FLOOR - 560, 80, 22)]
def _muro(x):
    o = []
    for j in range(4):
        for i in range(3): o.append((x + i*90 + (45 if j % 2 else 0), FLOOR - 95*(j + 1), 90, 95))
    return o
def _coluna(x):
    return [(x - 80, FLOOR - 115*(j + 1), 160, 115) for j in range(7)] + [(x - 105, FLOOR - 860, 210, 60)]
ESTATUA = Dest(_estatua(1550), 9.62, (1550, FLOOR - 420), 1.0, (500, 0), seed=1)
ARCO = Dest(_arco(-1750), 11.5, (-1700, FLOOR - 520), 1.1, (-600, 0), seed=2)
ARVORE = Dest(_arvore(-860), 14.4, (-860, FLOOR - 350), .8, (0, 0), cor="#4A3A30", seed=3)
MURO = Dest(_muro(1330), 16.6, (1300, FLOOR - 200), 1.0, (700, -100), seed=4)
COL_L = Dest(_coluna(-2350), 34.15, (-1120, FLOOR - 100), 1.3, (-500, -200), seed=5)
COL_R = Dest(_coluna(2420), 43.55, (2250, FLOOR - 250), 1.2, (700, -100), seed=6)
DESTRUT = [ESTATUA, ARCO, ARVORE, MURO, COL_L, COL_R]

# ================================================================== chão: crateras e rachaduras (ficam)
MARCAS = [(5.05, lambda: 20.0, .4, "raio", False, 1.5), (7.6, lambda: martelo_w(7.6)[0], .9, "raio", True, 2.0),
          (13.6, lambda: -200, .7, "raio", True, 2.0), (14.0, lambda: -520, .7, "raio", True, 2.0), (14.8, lambda: -1150, .7, "raio", True, 2.0),
          (15.2, lambda: -1250, .7, "raio", True, 2.0), (22.5, lambda: 40.0, 1.0, "fogo", True, 2.0), (25.75, lambda: hip_w("kenzo", 25.75)[0], .8, "raio", True, 2.0),
          (34.0, lambda: hip_w("kenzo", 34.0)[0], 2.4, "raio", True, 4.0), (39.0, lambda: hip_w("kenzo", 39.0)[0], 1.6, "fogo", False, 9.0),
          (42.6, lambda: 300.0, 2.0, "fogo", True, 8.0)]
_MX = {}
def marcas_chao(ta):
    o = ""
    for n, (t0, fx_, s_, pal, cratera, dur) in enumerate(MARCAS):
        if ta < t0: continue
        if n not in _MX: _MX[n] = fx_()
        x = _MX[n]; g = eout(clamp((ta - t0)/.15)); calor = clamp(1 - (ta - t0)/dur); r = random.Random(100 + n)
        if cratera:
            rx, ry = 230*s_*g, 34*s_*g
            o += f'<ellipse cx="{x:.0f}" cy="{FLOOR + 22:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#12161C" stroke="{TINTA}" stroke-width="8"/>'
            o += f'<path d="M{x - rx:.0f} {FLOOR + 22:.0f} A{rx:.0f} {ry:.0f} 0 0 0 {x + rx:.0f} {FLOOR + 22:.0f}" fill="none" stroke="#6A7480" stroke-width="8"/>'
            if calor > 0: o += f'<ellipse cx="{x:.0f}" cy="{FLOOR + 24:.0f}" rx="{rx*.7:.0f}" ry="{ry*.55:.0f}" fill="{PAL[pal][1]}" opacity="{.8*calor:.2f}"/>'
            for k in range(8):
                a = k/8*math.pi; bx = x + math.cos(a)*rx*1.05; by = FLOOR + 22 - math.sin(a)*ry*.4 - 6
                o += _bloco(bx, by, (26 + 12*(k % 3))*min(s_, 1.4)*g, k*40, 200 + n*10 + k)
        for k in range(7 + int(3*s_)):
            lado = 1 if k % 2 else -1; L = r.uniform(160, 420)*s_*g; pts = [(x, FLOOR + 14)]
            for st in range(5): pts.append((pts[-1][0] + lado*L/5*r.uniform(.6, 1.3), pts[-1][1] + r.uniform(-6, 26)))
            pp = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
            o += f'<polyline points="{pp}" fill="none" stroke="{TINTA}" stroke-width="{9*min(s_, 1.6):.1f}" stroke-linejoin="round"/>'
            if calor > 0: o += f'<polyline points="{pp}" fill="none" stroke="{PAL[pal][2]}" stroke-width="{3.5*min(s_, 1.6):.1f}" opacity="{calor:.2f}" stroke-linejoin="round"/>'
    return o

# ================================================================== céu e cenário
FLASH = [(2.3, 1.0), (3.6, .4), (13.6, .8), (14.0, .7), (14.4, .9), (14.8, .7), (15.2, 1.0), (19.0, .5), (31.0, .6), (32.2, .7),
         (33.0, .6), (34.0, 1.0), (42.3, .8)]
def clarao(ta):
    k = 0.0
    for t0, a in FLASH:
        d = ta - t0
        if 0 <= d < .5: k = max(k, a*(math.exp(-d*9) + .4*(d > .12)*math.exp(-(d - .12)*14)))
    if SUP_B[0] + 1.2 < ta < 34.0: k = max(k, .25 + .2*math.sin(ta*23)*math.sin(ta*7))
    return k
def fundo(cam, tr, ta):
    fl = clarao(ta); sol = seg(ta, 54.5, 57.5)
    o = cam.paral(tr, '<defs><linearGradient id="ceuT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070C14"/>'
                      '<stop offset=".6" stop-color="#16283A"/><stop offset="1" stop-color="#3A5468"/></linearGradient>'
                      '<linearGradient id="ceuS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3A5C"/><stop offset=".6" stop-color="#C07A5A"/>'
                      '<stop offset="1" stop-color="#F2C27A"/></linearGradient></defs>'
                      '<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuT)"/>'
                      + (f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuS)" opacity="{sol:.2f}"/>' if sol > 0 else ""), 0.0)
    if sol > 0:   # nuvens abrem: raios de sol
        for i in range(6):
            a = -.5 + i*.2; o += cam.paral(tr, f'<polygon points="540,-300 {540 + math.sin(a)*3000:.0f},2600 {540 + math.sin(a + .08)*3000:.0f},2600" fill="#FFE2A0" opacity="{.12*sol:.2f}"/>', 0.0)
    if SUP_B[0] + .8 < ta < 35.0:   # vórtice de nuvens da Fúria do Trovão
        k = seg(ta, SUP_B[0] + .8, 32.0)*(1 - seg(ta, 34.4, 35.0)); g = ""
        for i in range(16):
            a = i/16*6.28 + ta*1.4; rr = 300 + 90*(i % 4)
            g += f'<ellipse cx="{540 + math.cos(a)*rr*1.6:.0f}" cy="{80 + math.sin(a)*rr*.45:.0f}" rx="{260:.0f}" ry="70" fill="#0C1626" opacity="{.8*k:.2f}" transform="rotate({math.degrees(a)*.3:.0f} 540 80)"/>'
        g += f'<circle cx="540" cy="80" r="{160*k:.0f}" fill="url(#gRa)" opacity="{.8*k:.2f}"/>'
        o += cam.paral(tr, DEFS + g, 0.0)
    if fl > 0:
        o += cam.paral(tr, f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="#BFE4FF" opacity="{.55*fl:.2f}"/>', 0.0)
        o += cam.paral(tr, raio((300 + 400*math.sin(ta*7), -600), (200 + 300*math.cos(ta*5), 900), int(ta*10), 1.2, 3), .2)
    o += cam.paral(tr, f'<g transform="translate({-40*tr:.0f},0)">{FR.NUV1}</g>', .15)
    o += cam.paral(tr, FR.SERRA, .3) + cam.paral(tr, f'<g transform="translate({-80*tr:.0f},0)">{FR.NUV2}</g>', .4)
    o += cam.paral(tr, FR.RUINAS, .65)
    o += FR.CHAO + marcas_chao(ta) + "".join(d.svg(ta) for d in DESTRUT)
    if fl > 0: o += f'<rect x="-6000" y="{FLOOR}" width="12000" height="4000" fill="#BFE4FF" opacity="{.18*fl:.2f}"/>'
    return DEFS + o

# ================================================================== efeitos por momento
def _p_golpe(h):
    """onde cada golpe acontece (mundo)."""
    tab = {5.05: lambda: ((punho_w(5.05)[0] + martelo_w(5.05)[0])/2, punho_w(5.05)[1]), 5.5: lambda: punho_w(5.5, 1),
           5.75: lambda: punho_w(5.75), 6.45: lambda: head_w("bruno", 6.45), 7.6: lambda: (martelo_w(7.6)[0], FLOOR - 20),
           8.2: lambda: punho_w(8.2), 10.05: lambda: hip_w("bruno", 10.05), 12.35: lambda: hip_w("kenzo", 12.35),
           16.35: lambda: punho_w(16.35), 16.6: lambda: (1300, FLOOR - 250), 24.05: lambda: punho_w(24.05),
           24.45: lambda: martelo_w(24.45), 24.85: lambda: punho_w(24.85, 1), 25.25: lambda: punho_w(25.25),
           25.75: lambda: martelo_w(25.75), 26.1: lambda: martelo_w(26.1)}
    return tab[h]() if h in tab else None
PAL_G = {6.45: "raio", 7.6: "raio", 12.35: "raio", 24.45: "raio", 25.75: "raio", 26.1: "raio", 16.6: "fogo"}
def fx_golpes(ta, tr):
    o = ""
    for h, _, k, _ in GOLPES:
        age = tr - rt(h)
        if not -0.01 <= age < 1.6: continue
        p = _p_golpe(h)
        if p is None: continue
        pal = PAL_G.get(h, "fogo")
        o += explosao(p, age, .35 + .45*k, pal, int(h*10)) + estrela(p, age, .6 + .6*k, .22, "#FFF4D0" if pal == "fogo" else "#E0FAFF")
        if h == 6.45 and age < .3: o += FX.faiscas(p[0], p[1], age, n=30, seed=7, cor="#FFFFFF", vel=1500, g=1200, dur=.4)   # clang no elmo
    return o

BOLAS = [(9.2, 9.45, 0, "estatua"), (9.5, 9.75, 1, "arco_alto"), (9.8, 10.05, 0, "peito")]
def bolas_fogo(ta, tr):
    o = ""
    for t0, t1, q, dest in BOLAS:
        if t0 <= ta < t1:
            p0 = punho_w(t0, q); p1 = martelo_w(t1) if dest != "peito" else hip_w("bruno", t1); u = seg(ta, t0, t1)
            x, y = mix(p0[0], p1[0], u), mix(p0[1], p1[1], u)
        elif dest != "peito" and t1 <= ta < t1 + .4:   # rebatida
            p0 = martelo_w(t1); p1 = (1550, FLOOR - 420) if dest == "estatua" else (900, -600); u = seg(ta, t1, t1 + (.17 if dest == "estatua" else .4))
            if u >= 1: continue
            x, y = mix(p0[0], p1[0], u), mix(p0[1], p1[1], u)
        else: continue
        for i in range(1, 6):
            o += f'<circle cx="{x - i*28:.0f}" cy="{y + i*4:.0f}" r="{60 - i*8}" fill="#FF7A20" opacity="{.5 - i*.08:.2f}"/>'
        o += halo(x, y, 200, "gFo") + chama(x, y, 70, tr, q*5, "fogo", .6)
    o += explosao((1550, FLOOR - 420), tr - rt(9.62), 1.4, "fogo", 61)
    return o

def martelo_voo(ta):
    """11.0 → arremessado girando, arrebenta o arco (11.5), volta e acerta as costas do Kenzo (12.35), mão do Bruno (12.45)."""
    g0 = mundo("bruno", pose("bruno", 11.0)["grip"]); arco = (-1700, FLOOR - 520)
    if ta < 11.5: u = eio(seg(ta, 11.0, 11.5)); x, y = mix(g0[0], arco[0], u), mix(g0[1], arco[1], u) - 260*math.sin(math.pi*u)
    elif ta < 12.35:
        u = seg(ta, 11.5, 12.35); kc = hip_w("kenzo", 12.35); x, y = mix(arco[0], kc[0], ein(u)), mix(arco[1], kc[1], u) - 200*math.sin(math.pi*u)
    else:
        u = seg(ta, 12.35, 12.45); kc = hip_w("kenzo", 12.35); g1 = mundo("bruno", pose("bruno", 12.45)["grip"]); x, y = mix(kc[0], g1[0], u), mix(kc[1], g1[1], u)
    return x, y, ta*1500 % 360
def martelo_mundo(ta, tr):
    if 11.0 <= ta < 12.45:
        x, y, a = martelo_voo(ta); return FR.martelo_solto(x, y, a, 1.0, tr) + halo(x, y, 180, "gRa", .6)
    if ta >= 42.6:   # voa da mão e crava no chão
        g0 = mundo("bruno", pose("bruno", 42.6)["grip"]); u = seg(ta, 42.6, 43.3); alvo = (1650, FLOOR + 20)
        x, y = mix(g0[0], alvo[0], u), mix(g0[1], alvo[1], u) - 500*math.sin(math.pi*u); a = mix(0, 1080 + 160, eout(u))
        return FR.martelo_solto(x, y, a, .2*(u < 1), tr)
    return ""
def elmo_mundo(ta, tr):
    """o elmo rachado voa da cabeça (42.7) e cai rolando."""
    if ta < 42.7: return ""
    h0 = head_w("bruno", 42.7); u = seg(ta, 42.7, 44.0); x = mix(h0[0], h0[0] + 900, eout(u)); y = min(FLOOR - 60, h0[1] - 700*u + 1300*u*u)
    a = 720*eout(u); s = K*RG.CAB_R/TR.R_CAB
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({-s:.3f},{s:.3f}) translate(-205,-222)">{elmo_svg(205, 222, 140, True)}</g>'

CHUVA_RAIOS = [(13.6, -200), (14.0, -520), (14.4, -860), (14.8, -1150), (15.2, -1250)]
def chuva_raios(ta, tr):
    o = ""
    for t0, x in CHUVA_RAIOS:
        age = ta - t0
        if -.25 <= age < 0:    # aviso: brilho no chão
            o += halo(x, FLOOR, 200*(1 + age*4), "gRa", .6)
        if 0 <= age < .35:
            o += raio((x + 300, -2200), (x, FLOOR - 10), int(tr*30) + int(x), 3.2, 5) + halo(x, FLOOR - 200, 700, "gRa", 1 - age/.35)
        o += explosao((x, FLOOR - 30), tr - rt(t0), 1.0, "raio", int(-x))
    return o

def investida(ta, tr):
    o = ""
    if 15.85 <= ta < 16.4:   # rastro de fogo do dash
        for i in range(8):
            q = punho_w(ta - i*.03); o += chama(q[0] - 30*i, q[1], 70 - 7*i, tr, i, "fogo", .5)
    return o

def choque(ta, tr):
    """choque de feixes 19.0–22.5."""
    if not 19.0 <= ta < 22.55: return ""
    u = seg(ta, 19.0, 19.18); pf = punho_w(ta, 0); pm = martelo_w(ta)
    K_ = [(19.0, 0), (19.4, 0), (20.0, 300), (20.8, -320), (21.6, 120), (22.5, 0)]
    mx_ = 0
    for (a, xa), (b, xb) in zip(K_, K_[1:]):
        if a <= ta < b: mx_ = mix(xa, xb, eio(seg(ta, a, b)))
    M = (mx_, (pf[1] + pm[1])/2 - 10); o = ""
    fx_ = mix(pf[0], M[0], u); n = 14; topo, base = [], []
    for i in range(n + 1):
        s = i/n; x = mix(pf[0], fx_, s); y = mix(pf[1], M[1], s); w = (40 + 40*s)*(1 + .18*math.sin(20*s - 30*tr))
        topo.append((x, y - w)); base.append((x, y + w))
    for cor, k in (("#FF4A10", 1.0), ("#FFA030", .7), ("#FFE27A", .42), ("#FFFFFF", .18)):
        pts = [(x, M[1] + (y - M[1])*k) for x, y in topo] + [(x, M[1] + (y - M[1])*k) for x, y in reversed(base)]
        o += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{cor}" opacity=".92"/>'
    for i in range(6):
        s = (tr*2.4 + i/6) % 1; o += chama(mix(pf[0], fx_, s), mix(pf[1], M[1], s) + 18*math.sin(i*3 + tr*10), 34 + 10*math.sin(i + tr*9), tr, i, "fogo", .4)
    rx = mix(pm[0], M[0], u)
    for k in range(3): o += raio(pm, (rx, M[1] + 30*math.sin(tr*20 + k)), int(tr*30)*7 + k, 1.1 - k*.25, 2, "raio", .14)
    if u >= 1:
        g = seg(ta, 19.2, 22.4); R0 = 70 + 220*g + 14*math.sin(tr*40)
        o += halo(M[0], M[1], R0*2.6, "gRa", .7) + halo(M[0], M[1], R0*2.2, "gFo", .6) + f'<circle cx="{M[0]:.0f}" cy="{M[1]:.0f}" r="{R0:.0f}" fill="#FFFFFF"/>'
        o += arcos(M[0], M[1], R0*1.1, tr, 4, 3, .7) + brasas_em(M[0], M[1], tr, 14, 4, R0)
        o += FX.faiscas(M[0], M[1], (tr*3) % .5, n=16, seed=int(tr*6), cor="#FFFFFF", vel=1400, g=800, dur=.5)
    # pedras flutuando
    r = random.Random(12)
    for i in range(14):
        x = r.uniform(-1100, 1100); s_ = r.uniform(30, 80); sub = r.uniform(.3, 1.0)
        h = 520*sub*eout(seg(ta, 19.3 + i*.08, 20.8 + i*.05)) + 20*math.sin(tr*2 + i)
        o += _bloco(x, FLOOR - h, s_*1.3, tr*40*(i % 3 - 1) + i*20, 300 + i)
    return o
def choque_fim(ta, tr):
    o = explosao((40, FLOOR - 380), tr - rt(22.5), 2.4, "fogo", 9) + explosao((40, FLOOR - 380), tr - rt(22.5) - .08, 1.8, "raio", 10)
    r = random.Random(12)
    if 22.5 <= ta < 23.6:
        for i in range(14):
            x = r.uniform(-1100, 1100); s_ = r.uniform(30, 80); sub = r.uniform(.3, 1.0); e = ta - 22.5
            o += _bloco(x + (x - 40)*e*2.5, FLOOR - 520*sub - 900*e*sub + 2600*e*e, s_*1.3, e*500, 300 + i)
    return o

def fumaca_luta(ta, tr, frente=False):
    """nuvem de fumaça da luta (23.5–29): camadas que passam na frente e atrás."""
    k = seg(ta, 22.6, 23.6)*(1 - seg(ta, 28.0, 29.5))
    if k <= 0: return ""
    o = ""; r = random.Random(5 if frente else 6)
    for i in range(9 if frente else 14):
        x = r.uniform(-1600, 1600) + (90 if frente else 40)*(ta - 22.5)*(1 if i % 2 else -1); y = FLOOR - r.uniform(0 if frente else 100, 300 if frente else 900)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(180, 380):.0f}" fill="url(#gFu)" opacity="{(.55 if frente else .85)*k:.2f}"/>'
    return o

# ---- FÚRIA DO TROVÃO (Bruno)
def furia(ta, tr):
    if not SUP_B[0] <= ta < 36.6: return ""
    o = ""; g = mundo("bruno", pose("bruno", ta)["grip"]); f2 = mundo("bruno", pose("bruno", ta)["fist2"]); hb = hip_w("bruno", ta)
    k = seg(ta, 30.0, 30.6)*(1 - seg(ta, 35.8, 36.6))
    if k > 0:   # raios nas mãos + aura elétrica
        for p in (g, f2): o += arcos(p[0], p[1], 70 + 50*k, tr, int(3 + 4*k), int(p[0]), .9) + halo(p[0], p[1], 180*k, "gRa", .9)
    if 30.8 <= ta < 34.0:   # raios caindo em volta enquanto sobe
        r = random.Random(int(tr*10))
        if r.random() < .5:
            x = hb[0] + r.uniform(-1400, 1400); o += raio((x + r.uniform(-200, 200), -2000), (x, FLOOR), int(tr*30), 1.6, 3)
    if 32.2 <= ta < 34.0:   # carga da coluna: esfera acima das mãos
        c = seg(ta, 32.2, 33.9); M = ((g[0] + f2[0])/2, min(g[1], f2[1]) - 120)
        o += halo(M[0], M[1], 400 + 500*c, "gRa", .9) + f'<circle cx="{M[0]:.0f}" cy="{M[1]:.0f}" r="{60 + 140*c + 10*math.sin(tr*50):.0f}" fill="#FFFFFF"/>'
        o += arcos(M[0], M[1], 160 + 200*c, tr, 6, 5, 1.1)
    kx = hip_w("kenzo", 34.0)[0]
    if 34.0 <= ta < 34.9:   # coluna de raio gigante
        e = seg(ta, 34.0, 34.9); w = 260*(1 - e)
        o += f'<rect x="{kx - w:.0f}" y="-3000" width="{2*w:.0f}" height="{3000 + FLOOR:.0f}" fill="#9FF0FF" opacity="{.6*(1 - e):.2f}"/>'
        o += f'<rect x="{kx - w*.4:.0f}" y="-3000" width="{.8*w:.0f}" height="{3000 + FLOOR:.0f}" fill="#FFFFFF" opacity="{1 - e:.2f}"/>'
        for j in range(4): o += raio((kx + 200*(j - 1.5), -2600), (kx + 80*(j - 1.5), FLOOR), int(tr*30)*3 + j, 3.0, 4)
    o += explosao((kx, FLOOR - 100), tr - rt(34.0), 3.4, "raio", 77) + explosao((kx, FLOOR - 60), tr - rt(34.0) - .1, 2.6, "fogo", 78)
    return o

# ---- PUNHO DO VULCÃO (Kenzo)
def vulcao(ta, tr):
    if not 38.6 <= ta < 46.0: return ""
    o = ""; hk = hip_w("kenzo", ta); pf = punho_w(ta)
    k = seg(ta, 38.8, 39.3)*(1 - seg(ta, 43.4, 45.0))
    if k > 0: o += brasas_em(hk[0], hk[1] + 80, tr, 26, 13, 500*k)
    if 39.0 <= ta < 42.6:   # pedras subindo do chão
        r = random.Random(14)
        for i in range(12):
            x = hk[0] + r.uniform(-700, 700); h = 420*r.uniform(.3, 1)*eout(seg(ta, 39.0 + i*.06, 40.5)) + 18*math.sin(tr*3 + i)
            o += _bloco(x, FLOOR - h, r.uniform(40, 90), tr*30*(i % 3 - 1), 500 + i) + chama(x, FLOOR - h + 30, 22, tr, i, "fogo", .8)
    if 40.6 <= ta < 43.0:   # punho gigante de fogo
        c = eout(seg(ta, 40.6, 41.8)); s = (1.0 + 2.6*c)*K; a = math.atan2(pf[1] - hk[1], pf[0] - hk[0])
        o += halo(pf[0], pf[1], 380*c + 60, "gFo", .9)
        o += chama(pf[0] - 20, pf[1], 150*c + 20, tr, 3, "fogo", 1.6)
        o += (f'<g transform="translate({pf[0]:.0f},{pf[1]:.0f}) rotate({math.degrees(a):.0f}) scale({s:.2f})">'
              f'<rect x="-34" y="-30" width="62" height="60" rx="20" fill="#FFB040" stroke="#FF5A10" stroke-width="6"/>'
              + "".join(f'<circle cx="26" cy="{-22 + j*15}" r="9" fill="#FFE27A" stroke="#FF5A10" stroke-width="4"/>' for j in range(4))
              + '<rect x="-22" y="-14" width="34" height="28" rx="10" fill="#FFFFFF" opacity=".85"/></g>')
    if 42.0 <= ta < 42.65:   # rastro do avanço
        for i in range(10):
            q = punho_w(ta - i*.025); o += chama(q[0] - 40*i, q[1], 150 - 12*i, tr, i, "fogo", .4)
    if 42.2 <= ta < 42.62:   # raio de contra-ataque do Bruno, furado pelo punho
        g = martelo_w(ta); o += raio(g, pf, int(tr*30), 2.2, 3) + halo(pf[0], pf[1], 500, "gRa", .6)
    o += explosao(pf if ta < 42.6 else punho_w(42.6), tr - rt(42.6), 3.6, "fogo", 88) + explosao(punho_w(42.6), tr - rt(42.6) - .12, 2.4, "roxo", 89)
    return o

def aura_atras(ta, tr):
    """auras desenhadas ATRÁS dos corpos (não escondem os personagens)."""
    o = ""
    k = seg(ta, 38.8, 39.3)*(1 - seg(ta, 43.4, 45.0))
    if k > 0:
        hk = hip_w("kenzo", ta); o += halo(hk[0], hk[1] - 160, 700*k, "gFo", .7*k)
        for j in range(3): o += chama(hk[0] - 60 + (j - 1)*90, hk[1] + 80, (150 + 40*j)*k, tr + j, j + 2, "fogo", 2.2)
    k = seg(ta, 30.0, 30.6)*(1 - seg(ta, 35.8, 36.6))
    if k > 0:
        hb = hip_w("bruno", ta); o += halo(hb[0], hb[1] - 150, 600*k, "gRa", .6*k) + arcos(hb[0], hb[1] - 150, 280*k, tr, 4, 9, .8)
    return o

def brasas_ceu(ta, tr):
    """chuva de brasas depois do Punho do Vulcão."""
    k = seg(ta, 43.0, 44.0)*(1 - seg(ta, 49.0, 52.0))
    if k <= 0: return ""
    r = random.Random(3); o = ""
    for i in range(50):
        x0, y0, v = r.uniform(-1600, 2600), r.uniform(-1200, 1400), r.uniform(120, 260)
        y = (y0 + v*ta) % 2600 - 1200; x = x0 + 60*math.sin(ta + i)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 9):.1f}" fill="#FFB040" opacity="{.8*k:.2f}"/>'
    return o

def fim_fogo(ta, tr):
    o = ""
    if ta >= 55.5:   # punho erguido em chamas
        p = punho_w(ta); o += halo(p[0], p[1], 300, "gFo", .8) + chama(p[0], p[1] - 10, 60, tr, 5, "fogo", 1.6) + brasas_em(p[0], p[1], tr, 10, 3, 160)
    return o

# ================================================================== câmera única (chaves)
def hb_(a): return hip_w("bruno", a)
def hk_(a): return hip_w("kenzo", a)
def hkx(a): return hk_(a)[0]
def meio(a): return (hk_(a)[0] + hb_(a)[0])/2
cy_ = FR.cy_chao
CAMK = [  # (t, cx, cy, z, rol, easing para a próxima) — cx/cy podem ser funções do tempo
    (1.6, lambda a: head_w("bruno", a)[0] - 30, lambda a: head_w("bruno", a)[1] + 30, 2.3, 4, "s"),
    (2.1, lambda a: head_w("bruno", a)[0], lambda a: head_w("bruno", a)[1] + 220, 1.0, -3, "s"),
    (3.0, 0, cy_(.4) - 1500, .4, -4, "s"), (4.2, 0, cy_(.5) - 40, .5, 0, "s"),
    (4.6, meio, cy_(.62) - 40, .62, -2, "h"),
    (5.0, meio, FLOOR - 380, 1.05, 4, "s"), (5.35, meio, cy_(.8) - 40, .8, -3, "s"),
    (6.1, meio, FLOOR - 520, .72, 2, "h"),
    (6.35, lambda a: head_w("bruno", a)[0] - 60, lambda a: head_w("bruno", a)[1] + 40, 1.6, -6, "h"),
    (6.6, meio, cy_(.7) - 40, .7, 3, "s"), (7.5, meio, cy_(.6) - 40, .6, -2, "h"),
    (8.1, lambda a: head_w("bruno", a)[0] - 100, lambda a: head_w("bruno", a)[1] + 140, 1.15, 5, "h"),
    (8.35, meio, cy_(.6) - 40, .6, -2, "s"),
    (9.0, 380, cy_(.45) - 40, .45, 0, "s"), (9.6, 700, cy_(.47) - 40, .47, 2, "s"), (10.2, 250, cy_(.5) - 40, .5, -1, "s"),
    (10.9, 0, cy_(.45) - 40, .45, 0, "s"),
    (11.0, lambda a: martelo_voo(a)[0] * .6 - 300, lambda a: cy_(.45) - 60, .45, -3, "s"),
    (11.6, -1300, cy_(.45) - 40, .45, -4, "s"),
    (12.0, lambda a: martelo_voo(a)[0], cy_(.5) - 40, .5, 2, "h"),
    (12.3, hkx, FLOOR - 420, .95, 5, "s"), (12.8, meio, cy_(.6) - 40, .6, 0, "h"),
    (13.0, lambda a: hb_(a)[0] - 80, FLOOR - 420, .85, -6, "h"),
    (13.5, -500, cy_(.45) - 40, .45, 2, "s"), (15.05, lambda a: hk_(a)[0] + 150, cy_(.55) - 40, .55, -2, "h"),
    (15.2, hkx, FLOOR - 450, 1.0, 5, "s"), (15.7, hkx, cy_(.75) - 40, .75, -3, "s"),
    (16.2, meio, FLOOR - 420, .9, 2, "h"), (16.45, 1150, cy_(.62) - 40, .62, -4, "s"), (17.4, 550, cy_(.55) - 40, .55, 0, "s"),
    (18.5, 0, cy_(.5) - 40, .5, 0, "s"),
    (19.0, 0, cy_(.55) - 60, .55, -3, "s"), (20.0, 120, cy_(.8, 1150) - 60, .8, 5, "h"),
    (20.8, -150, FLOOR - 400, 1.2, -6, "s"), (21.7, 0, cy_(.62) - 60, .62, 2, "s"), (22.4, 40, cy_(.5) - 60, .5, 0, "s"),
    (23.5, meio, cy_(.65) - 40, .65, 2, "h"),
    (24.0, lambda a: punho_w(a)[0], FLOOR - 450, 1.0, -5, "h"), (24.4, lambda a: martelo_w(a)[0], FLOOR - 450, .95, 6, "h"),
    (24.8, meio, FLOOR - 430, 1.05, -4, "h"), (25.2, meio, FLOOR - 420, 1.25, 3, "h"),
    (25.6, hkx, cy_(.8) - 40, .8, -2, "s"), (26.05, hkx, cy_(.6) - 40, .6, 4, "s"),
    (27.0, lambda a: head_w("bruno", a)[0] - 80, lambda a: head_w("bruno", a)[1] + 300, .9, -2, "s"),
    (28.0, lambda a: head_w("kenzo", a)[0] + 80, lambda a: head_w("kenzo", a)[1] + 250, 1.0, 3, "h"),
    (29.0, lambda a: head_w("bruno", a)[0] - 20, lambda a: head_w("bruno", a)[1] + 20, 2.4, -3, "s"),
    (29.9, lambda a: hb_(a)[0], lambda a: hb_(a)[1] - 200, 1.0, 4, "s"),
    (30.8, lambda a: hb_(a)[0] - 200, lambda a: hb_(a)[1] - 50, .45, 0, "s"),
    (33.0, lambda a: hb_(a)[0] - 250, lambda a: hb_(a)[1] + 100, .42, -3, "s"),
    (33.7, lambda a: hk_(a)[0], lambda a: FLOOR - 350, .8, 6, "h"),
    (34.0, -800, cy_(.4) - 60, .4, 0, "s"), (35.5, -700, cy_(.45) - 40, .45, 0, "s"),
    (36.6, hkx, FLOOR - 380, .8, -3, "s"),
    (38.0, lambda a: punho_w(a)[0], lambda a: punho_w(a)[1], 2.0, -4, "h"),
    (38.5, lambda a: head_w("kenzo", a)[0] + 20, lambda a: head_w("kenzo", a)[1] + 20, 2.3, 3, "s"),
    (39.1, hkx, FLOOR - 500, .6, -3, "s"), (40.4, -300, cy_(.5) - 40, .5, 0, "s"),
    (41.0, lambda a: punho_w(a)[0] + 150, lambda a: punho_w(a)[1], .85, 4, "s"),
    (42.0, lambda a: punho_w(a)[0] + 200, FLOOR - 450, .65, -2, "s"),
    (42.6, lambda a: punho_w(a)[0] + 60, lambda a: punho_w(a)[1], 1.1, 5, "s"),
    (43.0, lambda a: hb_(a)[0] - 300, cy_(.45) - 40, .45, -3, "s"),
    (43.7, 2000, cy_(.5) - 40, .5, 2, "s"), (44.6, 900, cy_(.4) - 60, .4, 0, "s"), (47.5, 1000, cy_(.48) - 40, .48, 0, "s"),
    (48.3, lambda a: hk_(a)[0] + 200, cy_(.55) - 40, .55, 0, "s"),
    (50.0, lambda a: head_w("bruno", a)[0] - 60, lambda a: head_w("bruno", a)[1] + 260, 1.0, 3, "h"),
    (51.2, lambda a: hk_(a)[0] + 250, cy_(.6) - 40, .6, -2, "s"),
    (52.6, lambda a: head_w("bruno", a)[0] - 100, lambda a: head_w("bruno", a)[1] + 260, 1.2, -3, "s"),
    (54.0, lambda a: head_w("kenzo", a)[0] + 60, lambda a: head_w("kenzo", a)[1] + 300, 1.1, 2, "s"),
    (55.5, lambda a: hk_(a)[0] + 150, lambda a: cy_(.7) - 160, .7, 0, "s"),
    (58.0, lambda a: hk_(a)[0] + 250, lambda a: cy_(.42) - 500, .42, 0, "s"),
]
def _v(v, a): return v(a) if callable(v) else v
EZ = dict(s=eio, h=lambda u: 0.0, o=eout, l=lambda u: u)
def cam_fn(a, t):
    for (t0, x0, y0, z0, r0, e), (t1, x1, y1, z1, r1, _) in zip(CAMK, CAMK[1:]):
        if t0 <= a < t1:
            u = EZ[e](seg(a, t0, t1)); ax, ay = _v(x0, a), _v(y0, a)
            if e == "h": return ax, ay, z0*(1 + .03*(a - t0)), r0
            return mix(ax, _v(x1, a), u), mix(ay, _v(y1, a), u), mix(z0, z1, u), mix(r0, r1, u)
    t0, x0, y0, z0, r0, _ = CAMK[-1]; return _v(x0, a), _v(y0, a), z0, r0
CAM = FR.Cam(cam_fn, tremores=[(rt(h), 14 + 26*k) for h, _, k, _ in GOLPES] + [(rt(t0), 18) for t0, _ in CHUVA_RAIOS] + [(rt(31.0), 10), (rt(32.5), 14)],
             punch=[(rt(h), .08 + .2*k) for h, _, k, _ in GOLPES if k >= .5], mao=6)

# ================================================================== pós (separação de cor, negativo, calor)
def _desloca(img, s):
    if s <= 0: return img
    out = img.copy(); out[:, :, 0] = np.roll(img[:, :, 0], s, 1); out[:, :, 2] = np.roll(img[:, :, 2], -s, 1); return out
def _calor(img, tr, amp):
    h, w = img.shape[:2]; y = np.arange(h); peso = np.clip(np.sin(np.pi*y/h)*1.4, 0, 1)
    sh = (amp*NU.ESC*peso*np.sin(y*.045/NU.ESC + tr*23)*np.sin(y*.011/NU.ESC - tr*7)).astype(int)
    return img[y[:, None], (np.arange(w)[None, :] - sh[:, None]) % w]
def pos_fx(tr):
    ta = TEMPO(tr)
    def f(img):
        k = max(.8*(19.0 <= ta < 22.5), 1.2*seg(ta, 38.8, 39.5)*(ta < 44.0), .6*(55.5 <= ta))
        if k > 0: img = _calor(img, tr, 3.0*k)
        for h, _, forca, _ in GOLPES:
            age = tr - rt(h)
            if 0 <= age < 4/30:
                img = _desloca(img, int(round(16*forca*NU.ESC*(1 - age*30/4))) + 1)
                if h in NEGATIVO and int(age*30) in (1, 3): img = 1 - img
        if ta >= DUR_FIM: img = img*(1 - seg(tr, DUR - .6, DUR))
        return img
    return f
DUR_FIM = 57.0

# ================================================================== plano
def plano(tr):
    ta = TEMPO(tr)
    if ta < 1.6: return FR.macro_A(tr)
    td = ta_desenho(tr)
    ck = boneco("kenzo", td, tr, False, ta); cb = boneco("bruno", td, tr, False, ta)
    corpos = aura_atras(ta, tr) + cb + ck + martelo_mundo(ta, tr) + elmo_mundo(ta, tr)
    fx = (fx_golpes(ta, tr) + bolas_fogo(ta, tr) + chuva_raios(ta, tr) + investida(ta, tr) + choque(ta, tr) + choque_fim(ta, tr)
          + furia(ta, tr) + vulcao(ta, tr) + brasas_ceu(ta, tr) + fim_fogo(ta, tr) + pedaco_capa(ta, tr)
          + "".join(d.poeira(ta) for d in DESTRUT) + fumaca_luta(ta, tr, True))
    fx += FX.poeira(hk_(7.0)[0], FLOOR, ta - 7.0, n=10, s=1.5) + FX.poeira(hk_(26.5)[0], FLOOR, ta - 26.5, n=12, s=1.8) + FX.poeira(hb_(36.0)[0], FLOOR, ta - 36.0, n=14, s=2.2)
    if 1.9 <= ta < 2.75:   # raio do céu no martelo erguido
        p = martelo_w(ta); b = ta - 2.3
        if 0 <= b < .45: fx += raio((p[0] + 200, p[1] - 2600), p, int(tr*30), 2.8, 5) + halo(p[0], p[1], 700, "gRa", 1 - b/.45)
    if 13.0 <= ta < 15.4:   # martelo erguido chama os raios
        p = martelo_w(ta); fx += arcos(p[0], p[1], 120, tr, 4, 6, .9) + halo(p[0], p[1], 300, "gRa", .7)
    tela = chuva(tr, 1 - seg(ta, 54.0, 56.5)) + linhas_horiz(tr, .8*(15.85 < ta < 16.35 or 42.0 < ta < 42.6 or 23.6 < ta < 23.85 or 26.1 < ta < 26.4))
    for h, _, k, _ in GOLPES:
        age = tr - rt(h)
        if k >= .7 and 0 <= age < .12: tela += linhas_foco(540, 900, tr, 1 - age/.12)
        if 0 <= age < 1/30: tela += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{.35 + .5*(k >= .9):.2f}"/>'
    if 34.0 <= ta < 34.6: tela += f'<rect width="1080" height="1920" fill="#E8FAFF" opacity="{.9*(1 - seg(ta, 34.0, 34.6)):.2f}"/>'
    if 42.6 <= ta < 43.2: tela += f'<rect width="1080" height="1920" fill="#FFF0D0" opacity="{.9*(1 - seg(ta, 42.6, 43.2)):.2f}"/>'
    lz = FR.luz_tela(CAM, tr, punho_w(ta), "#FF8A30", 600, .1*fogo_k(ta))
    if SUP_B[0] < ta < 36.5: lz += FR.luz_tela(CAM, tr, hb_(ta), "#3AA0FF", 900, .25)
    mb = 2 if any(h - .12 < ta < h for h, _, _, _ in GOLPES) or 11.0 < ta < 12.45 or 42.0 < ta < 42.6 else 1
    return dict(fundo=(10, 16, 24), chao=dict(y=9000, cor=(0, 0, 0)), fundo_svg=fundo(CAM, tr, ta), corpos=[(DEFS, corpos)],
                fx=DEFS + fx, fx_tela=tela + lz, cam=CAM, luz=None, grade="neutro", bloom=.42, vinheta=.38, grao=.025, pes_y=[],
                mb=mb, pos=pos_fx(tr))

GANCHO = [rt(34.0) + 1/30, rt(25.25) + 1/30, rt(42.6) + 3/30]
def gancho(T):
    if T >= .9:
        p = plano(rt(3.0)); p["pos"] = lambda img: img*0; return p
    i = min(2, int(T/.3)); lt = T - i*.3; t0 = GANCHO[i]
    p = plano(t0 + lt*.5); base = pos_fx(t0 + lt*.5); z = 1.0 + .05*lt/.3 + .06*(i == 2)
    def f(img, z=z):
        img = base(img); h, w = img.shape[:2]; ch, cw = int(h/z), int(w/z); y0, x0 = (h - ch)//2, (w - cw)//2
        return img[(y0 + np.arange(h)*ch/h).astype(int)[:, None], (x0 + np.arange(w)*cw/w).astype(int)]
    p["pos"] = f; return p

LEG = FR.LegSobe([(OFF + rt(.3), OFF + rt(1.55), "Um roubou o fogo do *vulcão*."),
                  (OFF + rt(1.7), OFF + rt(2.95), "O outro domou a *tempestade*."),
                  (OFF + rt(29.9), OFF + rt(31.6), "Fúria do *Trovão*!"),
                  (OFF + rt(39.0), OFF + rt(40.6), "Punho do *Vulcão*!"),
                  (OFF + rt(52.9), OFF + rt(54.6), "…Eu me *rendo*."),
                  (OFF + rt(55.6), OFF + DUR - .7, "Vencedor: *Kenzo*")])
FILME = R.Filme([(OFF, gancho), (DUR, plano)], legendas=LEG)

# ================================================================== som
def som(saida):
    from motor.som2 import (Mix2, gravar, impacto, whoosh, fogo_sopro, fogo_lp, bola_fogo, explosao as expl, raio_estalo,
                            eletrico, trovao, chuva as chuva_s, riser, reverso, silencio_tinido, taiko, caixa, metal, ostinato, pad,
                            click, sub_drop, amostra)
    M = Mix2(DUR + OFF, rev_dec=2.4); KZ_, BR_ = -.4, .4
    _add = M.add; M.add = lambda t, *a, **kw: _add(t + OFF, *a, **kw)
    def junta(*xs):
        n = max(len(x) for x in xs); o = np.zeros(n, np.float32)
        for x in xs: o[:len(x)] += x
        return o
    FOGO = ("260555", "244926", "412558"); SOCO = ("348246", "535362", "770176"); EXPL = ("568877", "621003", "336011")
    sopro = lambda d=.8, k=1.0, s=5: junta(fogo_sopro(d, k*.55, s), amostra(FOGO[s % 3], d + .5, 0, k*.9))
    bum = lambda d=2.4, k=1.0, s=8: junta(expl(d, k*.6, s), amostra(EXPL[s % 3], d, 0, k*.95))
    estalo = lambda d=2.2, k=1.0, s=9: junta(raio_estalo(d, k*.55, s), amostra("195439", d, s % 3, k*.9), amostra(("512471", "136542")[s % 2], None, 0, k*.6))
    trov = lambda d=4.0, k=1.0, s=12: junta(trovao(d, k*.6, s), amostra("475094", d, 0, k*.7))
    soco = lambda k=1.0, peso=1.0, s=0: junta(impacto(k*.6, peso, s), amostra(SOCO[s % 3], .9, 0, k*.95))
    clang = lambda k=1.0: junta(soco(k, .6, 1), (np.sin(2*np.pi*np.arange(int(.9*44100))/44100*1870)*np.exp(-np.arange(int(.9*44100))/44100*5)*.35*k).astype(np.float32))
    desmorona = lambda k=1.0: junta(amostra("391919", None, 0, k), amostra("262118", None, 0, k*.7, tom=.8))
    rt_ = rt
    # ambiente
    M.add(0, chuva_s(rt_(56.0)), .55, largura=1, rev=0, pista="amb")
    for t0, k in ((0, .6), (3.6, .5), (19.0, .4), (31.0, .7), (32.2, .7), (33.0, .6)): M.add(rt_(t0), trov(4, k), .8, pan=(-.5 if t0 % 2 else .5), largura=.8, rev=.4, pista="amb")
    # abertura
    M.add(rt_(.3), eletrico(.8, 70, .5), .35); M.add(rt_(1.0), sopro(1.3, 1.2), 1.0, largura=.9, rev=.25); M.add(rt_(1.0), sub_drop(.9, 80, 30), .9, chave=True)
    M.add(rt_(1.6), eletrico(.9, 110, .7), .5, largura=.5); M.add(rt_(2.3) - .45, reverso(.45), .8); M.add(rt_(2.3), estalo(2.6, 1.2), 1.1, largura=.9, rev=.35, chave=True)
    M.add(rt_(4.2), whoosh(.5, 1.0, 300, 2000), .6, largura=1)
    # golpes (automático, pela tabela)
    for n, (h, quem, k, _) in enumerate(GOLPES):
        t = rt_(h); pan = KZ_*.5 if quem == "kenzo" else (BR_*.5 if quem == "bruno" else 0)
        M.add(t - .14, whoosh(.18, .9, 600, 4000), .7, pan=-pan, largura=.4)
        if h == 6.45: M.add(t, clang(1.0), 1.0, pan=pan, rev=.3, chave=True); continue
        if h in (9.45, 9.75): M.add(t, clang(.6), .8, pan=BR_*.5, rev=.3); continue
        if h in (34.0, 42.6): continue
        M.add(t, soco(.8 + .4*k, .6 + .8*k, n), 1.0, pan=pan, largura=.3, rev=.18, chave=True)
        if PAL_G.get(h, "fogo") == "raio": M.add(t, estalo(1.2, .6 + .4*k, n), .7, pan=pan, largura=.6, rev=.3)
        else: M.add(t, sopro(.5, .5 + .5*k, n), .6, pan=pan, largura=.5)
    # pontuais
    M.add(rt_(5.05), bum(1.6, .7, 20), .8, largura=1, rev=.3)
    M.add(rt_(6.2), whoosh(.4, 1.1, 300, 3000), .8, pan=KZ_*.3, largura=.6); M.add(rt_(7.6), bum(1.8, .8, 21), .8, largura=1, rev=.3)
    M.add(rt_(7.6), amostra("262118", None, 0, .7), .7, rev=.25)
    for t0, _, q, d in BOLAS: M.add(rt_(t0), bola_fogo(.35, 1.0), .9, pan=KZ_*.6, largura=.4)
    M.add(rt_(9.62), bum(2.2, 1.0, 22), 1.0, pan=.6, largura=1, rev=.4, chave=True); M.add(rt_(9.62), desmorona(1.0), .9, pan=.6, rev=.4)
    M.add(rt_(11.0), whoosh(1.4, 1.0, 200, 1200), .8, largura=1)
    for i in range(10): M.add(rt_(11.0) + i*.14, whoosh(.14, .7, 500, 2500), .5, pan=-.6 + .12*i)
    M.add(rt_(11.5), desmorona(1.2), 1.0, pan=-.6, largura=1, rev=.45, chave=True); M.add(rt_(11.5), bum(1.5, .7, 23), .7, pan=-.6, rev=.3)
    M.add(rt_(12.45), click(1.2), .8, pan=BR_)
    M.add(rt_(13.0), eletrico(2.4, 110, 1.0), .6, pan=BR_, largura=.6); M.add(rt_(13.0), riser(.6, .7), .6)
    for t0, x in CHUVA_RAIOS: M.add(rt_(t0) - .2, reverso(.2, .8), .6); M.add(rt_(t0), estalo(2.0, 1.0, int(-x) % 7), 1.1, pan=x/1600, largura=.9, rev=.35, chave=True)
    M.add(rt_(14.4), amostra("262118", None, 0, .9, tom=1.2), .9, pan=-.5, rev=.3)
    M.add(rt_(15.2), sopro(1.6, .8, 7), .7, pan=KZ_, largura=.6)                           # capa rasgando e pegando fogo
    M.add(rt_(15.85), sopro(.6, 1.2, 8), 1.0, pan=KZ_, largura=.8); M.add(rt_(15.85), whoosh(.5, 1.2, 300, 5000), .9, largura=.6)
    M.add(rt_(16.6), desmorona(1.2), 1.0, pan=BR_*.8, largura=1, rev=.45)
    d = rt_(22.5) - rt_(19.0)
    M.add(rt_(19.0), bum(1.2, .8, 40), .9, largura=1, rev=.3, chave=True); M.add(rt_(19.0), fogo_lp(d, 1.5, 8), .9, pan=KZ_*.7, largura=1)
    M.add(rt_(19.0), eletrico(d, 140, 1.2), .6, pan=BR_*.7, largura=1); M.add(rt_(19.0), riser(d, 1.0, 41), .8, largura=1, rev=.2)
    for i in range(16): M.add(rt_(19.0) + i*d/16, click(.7, i), .5, pan=math.sin(i*2.1)*.6)
    M.add(rt_(22.5) - .35, reverso(.35, 1.2), .9, largura=1); M.add(rt_(22.5), bum(3.0, 1.5, 42), 1.2, largura=1, rev=.45, chave=True)
    M.add(rt_(22.65), desmorona(.9), .8, largura=1, rev=.35); M.add(rt_(22.5) + .5, silencio_tinido(1.6), 1.0)
    M.add(rt_(23.6), whoosh(.3, 1.0), .8, largura=.6)
    # Fúria do Trovão
    M.add(rt_(29.0), sub_drop(1.5, 60, 25, 1.0), .8, chave=True); M.add(rt_(29.6), estalo(1.0, .6, 30), .7, largura=.6)
    M.add(rt_(29.6), amostra("136542", None, 0, .8, tom=.7), .8)
    M.add(rt_(30.0), eletrico(rt_(34.0) - rt_(30.0), 90, 1.3), .8, largura=1); M.add(rt_(30.0), eletrico(rt_(34.0) - rt_(30.0), 135, 1.0), .5, largura=1)
    M.add(rt_(30.6), riser(rt_(34.0) - rt_(30.6), 1.3, 31), .9, largura=1, rev=.3)
    for i in range(9): M.add(rt_(30.9) + i*.33, estalo(1.2, .6, 31 + i), .6, pan=math.sin(i*1.7)*.8, largura=.8, rev=.4)
    M.add(rt_(34.0) - .5, reverso(.5, 1.4), 1.0, largura=1)
    M.add(rt_(34.0), estalo(3.0, 1.6, 50), 1.3, largura=1, rev=.5, chave=True); M.add(rt_(34.0), bum(3.0, 1.6, 51), 1.2, largura=1, rev=.5, chave=True)
    M.add(rt_(34.15), desmorona(1.2), 1.0, pan=-.8, largura=1, rev=.5); M.add(rt_(34.0) + .7, silencio_tinido(2.0, 1.2), 1.0)
    M.add(rt_(36.0), soco(.8, 1.2, 3), .8, pan=BR_)
    # Punho do Vulcão
    M.add(rt_(38.0), sub_drop(1.2, 50, 22, 1.0), .9, chave=True); M.add(rt_(38.5), amostra("412558", None, 0, 1.0, tom=.7), 1.0, pan=KZ_)
    M.add(rt_(39.0), sopro(2.0, 1.4, 9), 1.1, pan=KZ_*.5, largura=1, rev=.35, chave=True)
    M.add(rt_(39.0), fogo_lp(rt_(43.0) - rt_(39.0), 1.6, 10), .9, pan=KZ_*.5, largura=1)
    M.add(rt_(39.0), desmorona(.6), .6, largura=1, rev=.4)
    M.add(rt_(40.6), riser(rt_(42.6) - rt_(40.6), 1.4, 32), 1.0, largura=1, rev=.3)
    M.add(rt_(42.0), whoosh(.6, 1.4, 200, 5000), 1.0, largura=1); M.add(rt_(42.2), estalo(.8, .9, 33), .8, pan=BR_)
    M.add(rt_(42.6) - .3, reverso(.3, 1.4), 1.0, largura=1)
    M.add(rt_(42.6), soco(1.4, 2.0, 4), 1.2, largura=.6, chave=True); M.add(rt_(42.6), bum(3.0, 1.7, 52), 1.3, largura=1, rev=.5, chave=True)
    M.add(rt_(42.6), sopro(2.0, 1.4, 11), 1.0, largura=1, rev=.4)
    M.add(rt_(43.3), clang(.6), .6, pan=.6, rev=.4); M.add(rt_(43.55), desmorona(1.3), 1.1, pan=.7, largura=1, rev=.5)
    M.add(rt_(42.6) + .9, silencio_tinido(2.4, 1.3), 1.0)
    # fim
    M.add(rt_(52.6), sopro(.8, .6, 12), .6, pan=-.2); M.add(rt_(53.2), click(.6), .4, pan=.3)
    M.add(rt_(55.5), sopro(1.4, 1.0, 13), .9, largura=1, rev=.4)
    # música
    b = 60/140; D_ = [73.4, 73.4, 87.3, 73.4, 110.0, 73.4, 98.0, 87.3]
    for a0, a1, k in ((3.0, 9.0, 1.0), (9.0, 13.0, .8), (13.0, 18.5, 1.0), (19.0, 22.5, 1.0), (23.5, 26.6, 1.0), (30.0, 34.0, 1.2), (39.0, 42.6, 1.3)):
        t0 = rt_(a0); fim = rt_(a1)
        while t0 < fim:
            M.add(t0, taiko(k, 58), .55, pan=-.2, rev=.25, pista="mus"); M.add(t0 + b*.75, taiko(.5*k, 72), .35, pan=.25, rev=.25, pista="mus")
            M.add(t0 + b*1.5, taiko(.7*k, 64), .45, pan=-.1, rev=.25, pista="mus"); M.add(t0 + b, caixa(.6*k), .3, pan=.15, rev=.3, pista="mus")
            t0 += b*2
        M.add(rt_(a0), ostinato(D_, b/4, int((fim - rt_(a0))/(b/4))), .55*k, largura=.6, rev=.15, pista="mus")
    for t0, f in ((3.0, 146.8), (9.62, 174.6), (13.0, 146.8), (16.35, 220.0), (19.0, 146.8), (29.6, 110.0), (34.0, 98.0), (38.5, 146.8), (42.6, 220.0)):
        M.add(rt_(t0), metal(f, 1.2), .6, largura=.8, rev=.4, pista="mus")
    M.add(rt_(26.6), pad([73.4, 110, 146.8], rt_(29.6) - rt_(26.6)), .6, largura=1, rev=.5, pista="mus")
    M.add(rt_(44.5), pad([65.4, 98.0, 130.8, 155.6], rt_(52.6) - rt_(44.5)), .6, largura=1, rev=.5, pista="mus")
    M.add(rt_(55.5), pad([146.8, 220.0, 293.7, 370.0], DUR - rt_(55.5)), 1.0, largura=1, rev=.6, pista="mus")    # vitória (Ré maior)
    for i, f in enumerate((293.7, 370.0, 440.0, 587.3)): M.add(rt_(55.5) + i*.12, metal(f, 1.6), .55, largura=.8, rev=.5, pista="mus")
    # gancho
    _add(0.0, estalo(.3, 1.0, 3), 1.0, largura=1, chave=True); _add(0.0, soco(1.0, 1.2, 1), .9)
    _add(.3, clang(1.0), 1.0, largura=.6); _add(.6, soco(1.2, 1.6, 2), 1.1, chave=True); _add(.6, sopro(.3, 1.0, 2), .9, largura=1)
    gravar(saida, M.final())

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[1] + ".wav"; som(wav); FILME.render(sys.argv[1], audio=wav)
