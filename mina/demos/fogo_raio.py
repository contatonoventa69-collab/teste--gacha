"""FOGO × RAIO — curta de ação ~24 s, 9:16, traço grosso. Kenzo: manoplas de fogo. Bruno: martelo de raios.

Planos (tempo da animação):
  A  0.0  macro: a manopla fecha o punho, as runas acendem e o fogo explode.
  B  1.6  macro: o martelo no chão, arcos elétricos; um raio do céu cai nele.
  C  3.0  plano geral sob a tempestade (grua descendo), os dois se encaram.
  D  4.6  investida: 3 socos de fogo no cabo do martelo; o martelo varre e Kenzo desliza para trás.
  E  7.0  martelo no chão: um raio corre pelo solo; Kenzo salta e lança 2 bolas de fogo; Bruno rebate as duas.
  F  9.2  carga: closes alternados, punhos crescendo em chamas, raio do céu no martelo.
  G 11.0  choque de raios: fogo contra raio no meio, a bola de energia empurra para lá e para cá, pedras flutuam.
  H 14.0  explosão branca; na fumaça, a manopla absorve o raio e fica roxa.
  I 15.2  soco roxo: o martelo voa, Bruno é arremessado contra uma coluna, que desaba.
  J 17.0  silêncio. Kenzo respira… o martelo cravado no chão começa a tremer.
  K 19.0  o martelo voa de volta para a mão de Bruno; raio do céu; os dois avançam de novo. Corte.
Uso: python demos/fogo_raio.py saida.mp4 | still T saida.png | som saida.wav
"""
import sys, os, math, random
A_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A_))
import numpy as np
from motor.nucleo import W, H, clamp, eout, eio, seg
from motor import render as R, traco as TR, rig2d as RG, fx as FX, coreo as CO, legenda as LG

TINTA = TR.TINTA
FLOOR, K = 1400, 2.0
def mix(a, b, u): return a + (b - a)*u
def ein(u): u = clamp(u); return u*u*u
def eo4(u): u = clamp(u); return 1 - (1 - u)**4
def eback(u): u = clamp(u); c = 1.9; return 1 + (c + 1)*(u - 1)**3 + c*(u - 1)**2

# ================================================================== tempo
TEMPO = CO.Tempo(congelas=[(5.12, 2), (5.36, 2), (5.62, 3), (6.15, 4), (7.35, 3), (8.15, 2), (8.40, 2), (10.0, 3),
                           (14.0, 4), (15.6, 6), (16.1, 3), (19.5, 3)],
                 lentos=[(15.40, 15.60, .3)], fim=40)
rt = TEMPO.real
END_A = 21.9
DUR = round(rt(END_A), 3)

# ================================================================== coreografia
CAMPOS = ("hx", "sink", "bend", "nod", "ga", "gr", "sa", "fa", "fr", "jy", "f0", "f1", "f0y", "f1y")
EAS = dict(s=eio, o=eo4, i=ein, b=eback, l=lambda u: clamp(u), r=lambda u: clamp(u), h=lambda u: float(u >= 1))
def chaves(lista, base):
    out, cur = [], dict(base)
    for t, e, kw in lista:
        if "hx" in kw and "f0" not in kw: kw = dict(kw, f0=None, f1=None)
        cur = dict(cur, **kw); out.append((t, e, dict(cur)))
    return out
GK = dict(ga=70, gr=48, fa=55, fr=38)                         # guarda de boxe
GB = dict(ga=60, gr=45, sa=150)                               # martelo em guarda
BASE = dict(hx=-400, sink=8, bend=6, nod=0, ga=60, gr=45, sa=150, fa=None, fr=None, jy=0, f0=None, f1=None, f0y=0, f1y=0)

KZ = chaves([
    (0.0, "h", dict(hx=-430, sink=14, bend=8, **GK)), (3.0, "h", {}),
    (4.30, "o", dict(sink=20, bend=12, ga=80, gr=55, fa=70, fr=45)),
    (4.60, "s", dict(sink=12, bend=18, ga=40, gr=40, fa=30, fr=35)),
    (5.00, "r", dict(hx=-150, bend=24)),
    (5.12, "o", dict(hx=-138, sink=20, bend=16, ga=92, gr=72, fa=40, fr=30, f0=-210, f1=-80)),
    (5.36, "o", dict(hx=-132, ga=45, gr=35, fa=94, fr=72, f0=-205, f1=-78)),
    (5.62, "o", dict(hx=-128, sink=26, bend=6, nod=-10, ga=150, gr=70, fa=45, fr=35, f0=-200, f1=-75)),
    (5.95, "s", dict(hx=-145, sink=14, bend=8, nod=0, **GK)),
    (6.15, "o", dict(hx=-150, sink=24, bend=10, ga=100, gr=42, fa=105, fr=42)),
    (6.75, "o", dict(hx=-560, sink=30, bend=14, f0=-640, f1=-500)),
    (7.10, "s", dict(hx=-540, sink=12, bend=6, **GK)),
    (7.50, "o", dict(sink=30, bend=14)),
    (7.62, "o", dict(jy=120, sink=0, bend=4, f0y=-30, f1y=-12)),
    (7.90, "o", dict(jy=330, ga=120, gr=72, fa=40, fr=35, nod=10)),
    (8.10, "o", dict(jy=340, ga=40, gr=35, fa=120, fr=72)),
    (8.55, "i", dict(hx=-500, jy=0, sink=34, bend=18, nod=0, f0y=0, f1y=0, **GK)),
    (8.90, "s", dict(sink=14, bend=6)),
    (9.40, "s", dict(sink=32, bend=14, ga=320, gr=42, fa=320, fr=40)),
    (10.80, "s", dict(sink=36, bend=18)),
    (11.00, "o", dict(sink=26, bend=10, ga=92, gr=70, fa=92, fr=66, f0=-600, f1=-450)),
    (12.00, "s", dict(hx=-480, sink=28, bend=16, f0=-590, f1=-440)),
    (12.60, "s", dict(hx=-530, sink=30, bend=4, f0=-640, f1=-490)),
    (13.40, "s", dict(hx=-500, sink=30, bend=14, f0=-610, f1=-460)),
    (14.00, "o", dict(hx=-620, sink=20, bend=-10, ga=150, gr=50, fa=160, fr=50, f0=-700, f1=-570)),
    (14.60, "s", dict(hx=-600, sink=16, bend=6, **GK)),
    (15.20, "h", dict(hx=-600, sink=20, bend=20, ga=330, gr=45, fa=60, fr=40)),
    (15.45, "r", dict(hx=-190, bend=26)),
    (15.60, "o", dict(hx=-150, sink=24, bend=14, ga=93, gr=72, fa=40, fr=30, f0=-230, f1=-90)),
    (16.30, "s", dict(sink=18, bend=8, f0=-230, f1=-90)),
    (17.00, "s", dict(hx=-160, sink=10, bend=2, nod=6, ga=25, gr=55, fa=20, fr=50)),
    (18.40, "s", dict(nod=0, bend=-2)),
    (19.10, "o", dict(nod=-6, bend=-8, sink=14, **GK)),
    (20.50, "o", dict(sink=26, bend=14, ga=80, gr=55, fa=70, fr=45)),
    (20.95, "h", {}), (21.50, "r", dict(hx=150, bend=24)),
], BASE)
BR = chaves([
    (0.0, "h", dict(hx=-430, sink=10, bend=2, ga=150, gr=40, sa=205)), (3.0, "h", {}),
    (4.10, "s", dict(ga=92, gr=66, sa=95, bend=6)),
    (4.50, "s", dict(**GB)),
    (5.00, "s", dict(hx=-170, sink=14, ga=80, gr=48, sa=175)),
    (5.12, "o", dict(hx=-178, bend=-4)), (5.36, "o", dict(hx=-186, bend=-6)), (5.62, "o", dict(hx=-196, bend=-10, nod=-8)),
    (5.92, "o", dict(hx=-180, sink=12, bend=-4, nod=0, ga=300, gr=45, sa=262)),
    (6.15, "o", dict(hx=-140, sink=24, bend=18, ga=100, gr=66, sa=95, f0=-210, f1=-80)),
    (6.70, "s", dict(hx=-170, sink=10, bend=4, **GB)),
    (7.05, "o", dict(sink=4, bend=-6, ga=178, gr=60, sa=185, jy=60)),
    (7.35, "i", dict(jy=0, sink=32, bend=34, ga=60, gr=66, sa=28, f0=-240, f1=-100)),
    (7.80, "s", dict(sink=14, bend=8, **GB)),
    (8.00, "o", dict(ga=300, gr=45, sa=262)),
    (8.15, "o", dict(sink=22, bend=16, ga=110, gr=66, sa=110)),
    (8.40, "o", dict(sink=18, bend=-4, ga=160, gr=66, sa=175)),
    (8.80, "s", dict(hx=-450, sink=10, bend=2, **GB)),
    (9.60, "s", dict(ga=178, gr=70, sa=180, sink=16, bend=-6, nod=-14)),
    (10.80, "s", dict(sink=22)),
    (11.00, "o", dict(ga=92, gr=66, sa=92, sink=26, bend=12, nod=0, f0=-560, f1=-410)),
    (12.00, "s", dict(hx=-520, sink=28, bend=4, f0=-610, f1=-460)),
    (12.60, "s", dict(hx=-470, sink=30, bend=16, f0=-570, f1=-420)),
    (13.40, "s", dict(hx=-500, sink=30, bend=12, f0=-600, f1=-450)),
    (14.00, "o", dict(hx=-620, sink=20, bend=-12, ga=150, gr=50, sa=200, f0=-700, f1=-570)),
    (14.60, "s", dict(hx=-200, **GB)),
    (15.30, "s", dict(hx=-180, sink=14, ga=80, gr=48, sa=175)),
    (15.60, "h", {}),
    (15.62, "o", dict(hx=-260, jy=60, bend=-30, nod=-20, ga=200, gr=60, fa=None)),
    (16.10, "l", dict(hx=-830, jy=40, bend=-40)),
    (16.20, "o", dict(hx=-850, jy=0, sink=40, bend=10, nod=10)),
    (19.30, "h", {}),
    (19.60, "o", dict(sink=12, bend=-4, nod=-6, ga=170, gr=66, sa=180)),
    (20.30, "s", dict(sink=16, bend=8, nod=0, **GB)),
    (20.95, "h", {}), (21.50, "r", dict(hx=-450, bend=24)),
], BASE)
EXPR = {"kenzo": [(0, "determinado"), (4.3, "grito"), (4.7, "furioso"), (6.2, "dor"), (6.8, "irritado"), (7.5, "grito"),
                  (8.6, "determinado"), (9.4, "furioso"), (11.0, "grito"), (14.0, "choque"), (14.6, "determinado"),
                  (15.4, "grito"), (16.4, "determinado"), (17.2, "cansada"), (18.2, "sorrindo"), (19.1, "choque"),
                  (20.3, "feliz"), (20.6, "grito")],
        "bruno": [(0, "serio"), (4.1, "sorrindo"), (4.6, "determinado"), (5.1, "irritado"), (6.1, "grito"), (6.6, "sorrindo"),
                  (7.0, "grito"), (7.8, "determinado"), (9.6, "grito"), (11.0, "furioso"), (14.0, "choque"),
                  (15.0, "determinado"), (15.6, "dor"), (16.3, "nocaute"), (19.4, "furioso"), (19.8, "feliz"), (20.6, "grito")]}
def expr(kind, ta):
    e = "neutro"
    for t, x in EXPR[kind]:
        if ta >= t: e = x
    return e

def chave_em(KS, t):
    if t <= KS[0][0]: return dict(KS[0][2]), None
    for (ta, _, a), (tb, e, b) in zip(KS, KS[1:]):
        if t < tb:
            u = (t - ta)/(tb - ta); w = EAS[e](u); out = {}
            for c in CAMPOS:
                va, vb = a[c], b[c]
                out[c] = (vb if u > .5 else va) if (va is None or vb is None) else mix(va, vb, w)
            return out, ((a["hx"]) if e == "r" else None)
    return dict(KS[-1][2]), None

FACE = {"kenzo": 1, "bruno": -1}
_CP = {}
def pose(kind, ta):
    key = (kind, round(ta, 5))
    if key in _CP: return _CP[key]
    KS = KZ if kind == "kenzo" else BR
    v, corre = chave_em(KS, ta)
    fase = 0.0 if kind == "kenzo" else 1.3
    v["sink"] += 1.8*math.sin(2.4*ta + fase)
    vp, _ = chave_em(KS, ta - .05); vel = (v["hx"] - vp["hx"])/.05
    hx, jy = v["hx"], v["jy"]
    if corre is not None:
        ph = (hx - corre)/76*math.pi
        feet = [(hx - 38*math.cos(ph), -max(0, math.sin(ph))*32, -18*max(0, math.sin(ph))),
                (hx - 38*math.cos(ph + math.pi), -max(0, math.sin(ph + math.pi))*32, -18*max(0, math.sin(ph + math.pi)))]
        v["sink"] += 6*abs(math.sin(ph))
    else:
        f0 = v["f0"] if v["f0"] is not None else hx - 38
        f1 = v["f1"] if v["f1"] is not None else hx + 34
        feet = [(f0, v["f0y"], -20 if v["f0y"] < -3 else 0), (f1, v["f1y"], -20 if v["f1y"] < -3 else 0)]
    h = RG.altura(hx, feet, 121.45 - v["sink"])
    hip = (hx, -h)
    nod = v["nod"] - clamp(vel/900, -1, 1)*10
    sh = RG.to(hip, RG.TORSO - 6, 180 - v["bend"]); shf = (sh[0] - 3, sh[1] + 2)
    grip = RG.to(sh, v["gr"], v["ga"])
    far = RG.to(shf, v["fr"], v["fa"]) if v["fa"] is not None else RG.to(grip, 16, v["sa"] + 180)
    p = RG.montar(hip, v["bend"], nod, feet, None, None, mao_near=grip, mao_far=far)
    if jy:
        def up(q): return (q[0], q[1] - jy)
        p = dict(p, hip=up(p["hip"]), neck=up(p["neck"]), head=up(p["head"]), feet=[(x, y - jy, a) for x, y, a in p["feet"]],
                 knees=[up(q) for q in p["knees"]], near=[up(q) for q in p["near"]], far=[up(q) for q in p["far"]])
    p["sa"] = v["sa"]; p["grip"] = p["near"][2]; p["fist2"] = p["far"][2]; p["mola"] = clamp(vel/40, -20, 20); p["jy"] = jy
    _CP[key] = p
    return p
def mundo(kind, q): return (FACE[kind]*K*q[0], FLOOR + K*q[1])
def hip_w(kind, ta): return mundo(kind, pose(kind, ta)["hip"])
def head_w(kind, ta): return mundo(kind, pose(kind, ta)["head"])
def punho_w(ta, qual=0):
    p = pose("kenzo", ta); return mundo("kenzo", p["grip"] if qual == 0 else p["fist2"])
def martelo_cab(p): return RG.to(p["grip"], 60, p["sa"])
def martelo_w(ta): return mundo("bruno", martelo_cab(pose("bruno", ta)))

# ================================================================== efeitos (mundo e tela, px)
DEFS = ('<defs>'
        '<radialGradient id="gFo"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".35" stop-color="#FFB040" stop-opacity=".8"/><stop offset="1" stop-color="#FF4A10" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="gRa"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".3" stop-color="#9FF0FF" stop-opacity=".8"/><stop offset="1" stop-color="#2A7CFF" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="gRo"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#D59BFF" stop-opacity=".85"/><stop offset="1" stop-color="#7A2CFF" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="gFu"><stop offset="0" stop-color="#8A8A94" stop-opacity=".9"/><stop offset="1" stop-color="#3A3A44" stop-opacity="0"/></radialGradient>'
        '<filter id="branco"><feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter>'
        '</defs>')
PAL = {"fogo": ("#FF4A10", "#FF9A20", "#FFD050", "#FFF6D0"), "roxo": ("#6A1CFF", "#A050FF", "#E0A8FF", "#FFFFFF"),
       "raio": ("#1E6CFF", "#5AD2FF", "#BFF6FF", "#FFFFFF")}

def chama(x, y, r, t, seed=0, pal="fogo", alto=1.25):
    """chama viva: contorno de tinta + 4 camadas suaves + núcleo branco + línguas que se soltam e sobem."""
    if r <= 1: return ""
    o = ""; cores = PAL[pal]
    def contorno(k, fase):
        pts = []
        for i in range(36):
            th = i/36*2*math.pi
            rr = r*k*(1 + .2*math.sin(3*th + 9*t + seed + fase) + .12*math.sin(5*th - 13*t + seed*2) + .07*math.sin(11*th + 21*t))
            up = max(0.0, -math.sin(th))
            px = x + math.cos(th)*rr + math.sin(7*t + th*3 + seed)*r*.1*up
            py = y + math.sin(th)*rr*.8 - r*k*alto*up**2.2*(.75 + .35*math.sin(8*t + th*4 + seed))
            pts.append((px, py))
        # curva suave (Catmull-Rom → Bézier)
        d = f"M{(pts[0][0] + pts[1][0])/2:.0f} {(pts[0][1] + pts[1][1])/2:.0f}"
        for a, b in zip(pts[1:] + pts[:1], pts[2:] + pts[:2]):
            d += f" Q{a[0]:.0f} {a[1]:.0f} {(a[0] + b[0])/2:.0f} {(a[1] + b[1])/2:.0f}"
        return d + "Z"
    o += f'<path d="{contorno(1.06, 0)}" fill="{TINTA}" opacity=".55"/>'
    for L, (cor, k) in enumerate(zip(cores, (1.0, .8, .58, .34))):
        o += f'<path d="{contorno(k, L*.7)}" fill="{cor}" opacity="{(.8, .9, .96, 1)[L]}"/>'
    o += f'<ellipse cx="{x:.0f}" cy="{y + r*.05:.0f}" rx="{r*.2:.0f}" ry="{r*.16:.0f}" fill="#FFFFFF"/>'
    rg = random.Random(seed*13 + 1)
    for i in range(4):   # línguas soltas
        ph = (t*rg.uniform(1.6, 2.4) + rg.random()) % 1
        lx = x + rg.uniform(-.5, .5)*r + math.sin(t*6 + i)*r*.12; ly = y - r*alto*(.6 + 1.3*ph); s_ = r*.22*(1 - ph)
        if s_ > 2: o += (f'<path d="M{lx:.0f} {ly - s_*2.2:.0f} Q{lx + s_:.0f} {ly:.0f} {lx:.0f} {ly + s_:.0f} Q{lx - s_:.0f} {ly:.0f} {lx:.0f} {ly - s_*2.2:.0f}Z" '
                         f'fill="{cores[1 + (i % 2)]}" opacity="{1 - ph:.2f}"/>')
    return o

def halo(x, y, r, grad="gFo", op=1.0):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#{grad})" opacity="{op:.2f}"/>'

def brasas_em(x, y, t, n=10, seed=1, raio=120, pal="fogo"):
    """brasas: riscos brilhantes que sobem em zigue-zague (com rastro curto)."""
    r = random.Random(seed); o = ""
    for i in range(n):
        v = r.uniform(.8, 1.6); ph = (t*v + r.random()) % 1; bx = r.uniform(-raio, raio)*.6
        px = x + bx + math.sin(t*3 + i)*20; py = y - ph*raio*2.2
        qx = x + bx + math.sin((t - .05)*3 + i)*20; qy = y - max(0, ph - .05*v)*raio*2.2
        w = r.uniform(3, 7)*(1 - ph)
        if w < .6: continue
        o += (f'<line x1="{qx:.0f}" y1="{qy:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke="{PAL[pal][1]}" stroke-width="{w*2.4:.1f}" opacity="{.35*(1 - ph):.2f}" stroke-linecap="round"/>'
              f'<line x1="{qx:.0f}" y1="{qy:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke="{PAL[pal][3]}" stroke-width="{w:.1f}" opacity="{1 - ph:.2f}" stroke-linecap="round"/>')
    return o

def raio_pts(p0, p1, seed, jit=.22, nivel=5):
    r = random.Random(seed); pts = [p0, p1]
    for lv in range(nivel):
        novo = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
            off = r.uniform(-1, 1)*L*jit
            novo += [((a[0] + b[0])/2 - dy/L*off, (a[1] + b[1])/2 + dx/L*off), b]
        pts = novo
    return pts

def raio(p0, p1, seed, w=1.0, ramos=3, pal="raio", jit=.22):
    pts = raio_pts(p0, p1, seed, jit)
    r = random.Random(seed + 99); linhas = [pts]
    for k in range(ramos):
        i = r.randint(2, len(pts) - 3); a = pts[i]; L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])*r.uniform(.15, .35)
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]) + r.choice((-1, 1))*r.uniform(.4, .9)
        linhas.append(raio_pts(a, (a[0] + math.cos(ang)*L, a[1] + math.sin(ang)*L), seed + k*7, jit, 4))
    c = PAL[pal]; o = ""; fl = .75 + .25*random.Random(seed*3 + 7).random()     # cintila a cada quadro
    cam_ = (("c0", 70, .07), ("c0", 40, .16), ("c1", 20, .6), ("c2", 10, .9), ("w", 4.5, 1))
    for j, ln in enumerate(linhas):
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in ln); k = w*(1 if j == 0 else .45)
        for nome, lw, op in cam_:
            cor = "#FFFFFF" if nome == "w" else c[int(nome[1])]
            o += f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{lw*k:.1f}" opacity="{op*fl:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
    return o

def arcos(x, y, raio_, t, n=3, seed=0, w=.5, pal="raio"):
    o = ""; q = int(t*30)
    for i in range(n):
        r = random.Random(q*31 + i + seed); a0 = r.uniform(0, 6.28); a1 = a0 + r.uniform(.8, 2.2)
        p0 = (x + math.cos(a0)*raio_, y + math.sin(a0)*raio_); p1 = (x + math.cos(a1)*raio_*r.uniform(.8, 1.5), y + math.sin(a1)*raio_*r.uniform(.8, 1.5))
        o += raio(p0, p1, q*7 + i + seed, w, 0, pal, .3)
    return o

def fumaca(x, y, age, n=10, s=1.0, seed=3, dur=1.6, cor="#55535E"):
    """fumaça em cel: bolha escura + bolha clara deslocada para cima (luz) + contorno de tinta fino."""
    if not 0 <= age < dur: return ""
    r = random.Random(seed); base = ""; luz = ""; u = age/dur
    for i in range(n):
        a = r.uniform(0, 6.28); v = r.uniform(60, 220)*s
        px = x + math.cos(a)*v*eout(u)*1.6; py = y + math.sin(a)*v*eout(u)*.8 - 160*s*u
        rr = (40 + 120*eout(u))*s*r.uniform(.7, 1.3)*(1 - .35*u)
        op = .85*(1 - u**1.5)
        base += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.0f}" fill="{cor}" stroke="{TINTA}" stroke-width="{6*s:.0f}" opacity="{op:.2f}"/>'
        luz += f'<circle cx="{px - rr*.18:.0f}" cy="{py - rr*.22:.0f}" r="{rr*.68:.0f}" fill="#8A8794" opacity="{op*.8:.2f}"/>'
    return base + luz

def explosao(p, age, s=1.0, pal="fogo", seed=1):
    if not 0 <= age < 1.8: return ""
    g = "gFo" if pal == "fogo" else ("gRa" if pal == "raio" else "gRo")
    o = fumaca(p[0], p[1], age - .12, 12, s, seed, 1.6)
    u = clamp(age/.55)
    if age < .55:
        o += halo(p[0], p[1], 480*s*eout(u), g, 1 - u)
        o += chama(p[0], p[1], (70 + 230*eout(u))*s*(1 - .6*u), age*3, seed, pal, .8)
    if age < .1: o += f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{150*s:.0f}" fill="#FFFFFF"/>'
    # destroços com contorno, girando e caindo
    r = random.Random(seed + 50)
    for i in range(9):
        a = r.uniform(-math.pi*.95, -math.pi*.05); v = r.uniform(600, 1300)*s
        dx, dy = math.cos(a)*v*age, math.sin(a)*v*age + .5*2400*age**2; sz = r.uniform(14, 34)*s
        if age < 1.2: o += (f'<rect x="{p[0] + dx - sz/2:.0f}" y="{p[1] + dy - sz/2:.0f}" width="{sz:.0f}" height="{sz*.7:.0f}" rx="4" fill="#3A3E48" stroke="{TINTA}" stroke-width="5" '
                            f'transform="rotate({age*700*(1 if i % 2 else -1):.0f} {p[0] + dx:.0f} {p[1] + dy:.0f})"/>')
    o += FX.faiscas(p[0], p[1], age, n=28, seed=seed, cor=PAL[pal][2], vel=1400*s, g=1500, dur=.65)
    for k, (t0, cor, lw) in enumerate(((0, "#FFFFFF", 26), (.07, PAL[pal][1], 14))):   # onda de choque dupla
        aa = age - t0
        if 0 <= aa < .5:
            uu = eout(aa/.5); o += (f'<ellipse cx="{p[0]:.0f}" cy="{p[1]:.0f}" rx="{40 + 620*s*uu:.0f}" ry="{40 + 470*s*uu:.0f}" fill="none" '
                                    f'stroke="{cor}" stroke-width="{lw*(1 - uu)*s:.1f}" opacity="{1 - uu:.2f}"/>')
    return o

def estrela(p, age, s=1.0, dur=.22, cor="#FFFFFF"):
    if not 0 <= age < dur: return ""
    u = age/dur; r = (120 + 380*u)*s; o = ""
    for i in range(4):
        a = i*math.pi/2 + .3
        o += (f'<polygon points="{p[0]:.0f},{p[1]:.0f} {p[0] + math.cos(a + .08)*r*.12:.0f},{p[1] + math.sin(a + .08)*r*.12:.0f} '
              f'{p[0] + math.cos(a)*r:.0f},{p[1] + math.sin(a)*r:.0f} {p[0] + math.cos(a - .08)*r*.12:.0f},{p[1] + math.sin(a - .08)*r*.12:.0f}" fill="{cor}" opacity="{1 - u:.2f}"/>')
    return o + f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{60*s*(1 - u):.0f}" fill="#FFF"/>'

def linhas_foco(cx, cy, tr, k, cor="#FFFFFF"): return FX.linhas_velocidade(cx, cy, tr, k=k*.55, cor=cor, n=40, r0=520)
def linhas_horiz(tr, k, cor="#FFFFFF"):
    if k <= 0: return ""
    r = random.Random(int(tr*30)); o = ""
    for i in range(26):
        y = r.uniform(80, 1840); L = r.uniform(300, 900); x = r.uniform(-200, 1280)
        o += f'<rect x="{x:.0f}" y="{y:.0f}" width="{L:.0f}" height="{r.uniform(3, 10):.0f}" fill="{cor}" opacity="{.5*k:.2f}"/>'
    return o
def chuva(tr, k=1.0):
    r = random.Random(5); o = ""
    for i in range(80):
        x0, y0, v = r.uniform(-300, 1400), r.uniform(0, 2100), r.uniform(1800, 2600)
        y = (y0 + v*tr) % 2100 - 100; x = x0 - .25*(y + 100)
        o += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - 14:.0f}" y2="{y + 56:.0f}" stroke="#BFD8F0" stroke-width="3" opacity="{.28*k:.2f}"/>'
    return o

# ================================================================== câmera
class Cam:
    def __init__(self, fn, tremores=(), punch=(), mao=5.0):
        self.fn, self.tr, self.punch, self.mao = fn, list(tremores), list(punch), mao
    def estado(self, t):
        cx, cy, z, rol = self.fn(TEMPO(t), t)
        for t0, a in self.punch:
            if t >= t0: z *= 1 + a*math.exp(-(t - t0)*5.5)*min(1, (t - t0)*40)
        m = self.mao/z
        cx += m*(math.sin(1.3*t) + .5*math.sin(3.1*t + 1)); cy += m*(math.sin(1.7*t + 2) + .5*math.sin(2.6*t))
        rol += .05*self.mao*math.sin(.9*t)
        for t0, f in self.tr:
            if t0 <= t < t0 + .5:
                a = f*math.exp(-8*(t - t0)); cx += a*math.sin(97*t); cy += a*math.cos(71*t); rol += a*.03*math.sin(53*t)
        return cx, cy, z, rol
    def __call__(self, t): return self.estado(t)[:3]
    def g(self, t, corpo, prof=1.0):
        cx, cy, z, rol = self.estado(t)
        return f'<g transform="translate({W/2},{H/2}) rotate({rol:.2f}) scale({z:.4f}) translate({-cx:.2f},{-cy:.2f})">{corpo}</g>'
    def paral(self, t, corpo, d):
        cx, cy, z, rol = self.estado(t)
        zd = 1 + (z - 1)*d; cxd = W/2 + (cx - W/2)*d; cyd = H/2 + (cy - H/2)*d
        inv = f'translate({cx:.2f},{cy:.2f}) scale({1/z:.5f}) rotate({-rol:.2f}) translate({-W/2},{-H/2})'
        fw = f'translate({W/2},{H/2}) rotate({rol:.2f}) scale({zd:.4f}) translate({-cxd:.2f},{-cyd:.2f})'
        return f'<g transform="{inv}"><g transform="{fw}">{corpo}</g></g>'
    def tela(self, t, p):
        cx, cy, z, rol = self.estado(t); a = math.radians(rol)
        dx, dy = (p[0] - cx)*z, (p[1] - cy)*z
        return (W/2 + dx*math.cos(a) - dy*math.sin(a), H/2 + dx*math.sin(a) + dy*math.cos(a))
def cy_chao(z, tela=1080): return FLOOR - (tela - H/2)/z

# ================================================================== cenário: tempestade, ruínas
def _nuvens(seed, y0, cor, cor2, n=14):
    r = random.Random(seed); o = ""
    for i in range(n):
        x = r.uniform(-2500, 3500); y = y0 + r.uniform(-300, 200); w = r.uniform(500, 1100)
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{w*.32:.0f}" fill="{cor}"/><ellipse cx="{x - w*.15:.0f}" cy="{y - w*.12:.0f}" rx="{w*.6:.0f}" ry="{w*.2:.0f}" fill="{cor2}"/>'
    return o
NUV1 = _nuvens(3, -600, "#1A2836", "#24384A")
NUV2 = _nuvens(7, 100, "#14202C", "#1D2E3E", 10)
def _serra(base, alt, passo, cor, seed, x0=-4000, x1=5000):
    r = random.Random(seed); pts = [(x0, base + 3000), (x0, base)]; x = x0
    while x < x1:
        x += passo*(.5 + r.random()*.8); pts.append((x, base - alt*(.4 + r.random()*.6)))
        x += passo*(.4 + r.random()*.5); pts.append((x, base - alt*(.05 + r.random()*.3)))
    pts.append((x1, base + 3000))
    return f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="{cor}"/>'
SERRA = _serra(1150, 450, 260, "#18242E", 4)
def _ruinas(base, cor, seed):
    r = random.Random(seed); o = ""
    for i in range(9):
        x = -3000 + i*720 + r.uniform(-120, 120); h = r.uniform(250, 600); w = r.uniform(80, 130)
        o += f'<rect x="{x:.0f}" y="{base - h:.0f}" width="{w:.0f}" height="{h + 600:.0f}" fill="{cor}"/>'
        o += f'<rect x="{x - 18:.0f}" y="{base - h - 30:.0f}" width="{w + 36:.0f}" height="34" fill="{cor}"/>'
        if i % 3 == 0: o += f'<rect x="{x:.0f}" y="{base - h - 120:.0f}" width="{w*2.6:.0f}" height="40" fill="{cor}" transform="rotate(-8 {x:.0f} {base - h:.0f})"/>'
    return o
RUINAS = _ruinas(1320, "#111A22", 6)
def _chao():
    r = random.Random(2); o = f'<rect x="-6000" y="{FLOOR}" width="12000" height="4000" fill="#28303A"/>'
    o += f'<rect x="-6000" y="{FLOOR}" width="12000" height="14" fill="#56626E"/>'
    for i in range(60):
        x = r.uniform(-4000, 4000); y = FLOOR + r.uniform(40, 900); L = r.uniform(60, 260)
        o += f'<path d="M{x:.0f} {y:.0f} l{L:.0f} {r.uniform(-8, 8):.0f}" stroke="#1D242C" stroke-width="{r.uniform(5, 10):.0f}" stroke-linecap="round"/>'
    for i in range(14):   # poças que refletem os clarões
        x = r.uniform(-3000, 3000); y = FLOOR + r.uniform(60, 500)
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(80, 200):.0f}" ry="{r.uniform(10, 22):.0f}" fill="#3A4A5A" opacity=".7"/>'
    return o
CHAO = _chao()
COLUNA_X = 1720
def _bloco(x, y, s, ang, seed, cor="#4A525C"):
    """pedaço de pedra irregular (6 vértices) com contorno grosso e face clara."""
    r = random.Random(seed); pts = []
    for k in range(6):
        a = k/6*2*math.pi + r.uniform(-.3, .3); rr = s*r.uniform(.38, .6)
        pts.append((x + math.cos(a + math.radians(ang))*rr, y + math.sin(a + math.radians(ang))*rr*.8))
    pp = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    luz = " ".join(f"{a*.7 + x*.3 - s*.06:.0f},{b*.7 + y*.3 - s*.08:.0f}" for a, b in pts[3:] + pts[:1])
    return f'<polygon points="{pp}" fill="{cor}" stroke="{TINTA}" stroke-width="8" stroke-linejoin="round"/><polygon points="{luz}" fill="#6A7480" opacity=".7"/>'

def coluna(ta):
    """coluna de pedra: Bruno bate em 16.1 → racha, a parte de cima tomba inteira e se parte ao bater no chão (16.55)."""
    x, w, h = COLUNA_X, 170, 900; pedra = "#4A525C"; base_h = 300; topo_h = h - base_h
    def fuste(y0, hh):
        o = f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w}" height="{hh:.0f}" fill="{pedra}" stroke="{TINTA}" stroke-width="10"/>'
        for i in range(4): o += f'<line x1="{x + 30 + i*35:.0f}" y1="{y0 + 30:.0f}" x2="{x + 30 + i*35:.0f}" y2="{y0 + hh - 20:.0f}" stroke="#3A4048" stroke-width="6"/>'
        return o
    if ta < 16.1:
        return fuste(FLOOR - h, h) + f'<rect x="{x - 26:.0f}" y="{FLOOR - h - 50:.0f}" width="{w + 52}" height="56" fill="{pedra}" stroke="{TINTA}" stroke-width="10"/>'
    d = ta - 16.1; o = fuste(FLOOR - base_h, base_h)
    # rachaduras na base (crescem em 0.1 s)
    r = random.Random(31); g = clamp(d/.1)
    for k in range(5):
        y0 = FLOOR - base_h + 10; xx = x + 40 + k*25; pts = [(xx, y0)]
        for _ in range(4): pts.append((pts[-1][0] + r.uniform(-30, 30), pts[-1][1] + r.uniform(30, 70)*g))
        o += f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{TINTA}" stroke-width="7"/>'
    T_CHAO = 16.55
    if ta < T_CHAO:   # parte de cima tomba girando sobre a quina direita
        ang = 95*ein(seg(ta, 16.12, T_CHAO)); px, py = x + w, FLOOR - base_h
        topo = fuste(py - topo_h, topo_h) + f'<rect x="{x - 26:.0f}" y="{py - topo_h - 50:.0f}" width="{w + 52}" height="56" fill="{pedra}" stroke="{TINTA}" stroke-width="10"/>'
        o += f'<g transform="rotate({ang:.1f} {px:.0f} {py:.0f})">{topo}</g>'
        for i in range(6):   # lascas saindo do ponto do golpe
            a = random.Random(i).uniform(-2.6, -.4); v = 900; dd = min(d, .45)
            bx = x + 20 + math.cos(a)*v*dd; by = FLOOR - 260 + math.sin(a)*v*dd + 1800*dd*dd
            o += _bloco(bx, by, 34, d*600*(1 if i % 2 else -1), 70 + i)
        return o
    # quebrou no chão: blocos espalhados que quicam e assentam
    e = ta - T_CHAO; r = random.Random(4)
    for i in range(10):
        alvo = x + w + 80 + i*70 + r.uniform(-30, 30); s_ = r.uniform(70, 130)
        v0 = r.uniform(300, 700); hq = max(0.0, v0*e - 1400*e*e)       # um quique
        bx = mix(x + w + 100 + i*60, alvo, eout(clamp(e/.5))); by = FLOOR - s_*.32 - hq
        o += _bloco(bx, by, s_, r.uniform(-40, 40) + 200*(1 - eout(clamp(e/.5)))*(1 if i % 2 else -1), 40 + i)
    return o

def entulho(ta):
    """monte na frente de Bruno (esconde as pernas dele depois da queda)."""
    if ta < 16.15: return ""
    u = eout(seg(ta, 16.1, 16.6)); x = COLUNA_X - 30; r = random.Random(9); o = ""
    for i in range(9):
        bx = x + r.uniform(-140, 260); s = r.uniform(80, 150)*u; by = FLOOR - s*.35 - r.uniform(0, 60)*u
        o += f'<rect x="{bx - s/2:.0f}" y="{by - s/2:.0f}" width="{s:.0f}" height="{s*.7:.0f}" rx="10" fill="#4A525C" stroke="{TINTA}" stroke-width="8" transform="rotate({r.uniform(-30, 30):.0f} {bx:.0f} {by:.0f})"/>'
    return o

CEU_FLASH = [(2.3, 1.0), (3.4, .45), (8.8, .4), (10.0, 1.0), (12.5, .35), (19.8, 1.0), (21.7, .8)]
def clarão(ta):
    k = 0.0
    for t0, a in CEU_FLASH:
        d = ta - t0
        if 0 <= d < .5: k = max(k, a*(math.exp(-d*9) + .4*(d > .12)*math.exp(-(d - .12)*14)))
    return k
def fundo_mundo(cam, tr, ta):
    fl = clarão(ta)
    o = cam.paral(tr, '<defs><linearGradient id="ceuT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070C14"/>'
                      '<stop offset=".6" stop-color="#16283A"/><stop offset="1" stop-color="#3A5468"/></linearGradient></defs>'
                      '<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuT)"/>', 0.0)
    if fl > 0:
        o += cam.paral(tr, f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="#BFE4FF" opacity="{.55*fl:.2f}"/>', 0.0)
        o += cam.paral(tr, raio((300 + 400*math.sin(ta*7), -600), (200 + 300*math.cos(ta*5), 900), int(ta*10), 1.2, 3), .2)
    o += cam.paral(tr, f'<g transform="translate({-40*tr:.0f},0)">{NUV1}</g>', .15)
    o += cam.paral(tr, SERRA, .3) + cam.paral(tr, f'<g transform="translate({-80*tr:.0f},0)">{NUV2}</g>', .4)
    o += cam.paral(tr, RUINAS, .65)
    o += CHAO + marcas_chao(ta, tr) + lajes(ta) + coluna(ta)
    if fl > 0: o += f'<rect x="-6000" y="{FLOOR}" width="12000" height="4000" fill="#BFE4FF" opacity="{.18*fl:.2f}"/>'
    return DEFS + o

# ================================================================== personagens e armas (u)
def manopla_u(arm, fogo_k, pal, t, seed):
    """antebraço blindado + punho grande com runa e chama."""
    o = ""; c = arm[1]; m = arm[2]
    a0 = (mix(c[0], m[0], .25), mix(c[1], m[1], .25))
    o += TR._linha([a0, m], 19) + TR._linha([a0, m], 9, "#3C3F4C")
    cor = PAL[pal][1]
    o += TR._linha([(mix(a0[0], m[0], .3), mix(a0[1], m[1], .3)), (mix(a0[0], m[0], .8), mix(a0[1], m[1], .8))], 3.4, cor)
    o += f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="16" fill="{TINTA}"/><circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="10" fill="#3C3F4C"/>'
    o += f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="4.5" fill="{cor}"/>'
    if fogo_k > 0.02:
        o += halo(m[0], m[1], 46*fogo_k, "gFo" if pal == "fogo" else "gRo", .9)
        o += chama(m[0], m[1] - 4, 15*fogo_k, t, seed, pal, 1.4)
    return o

def martelo_u(G, sa, carga, t):
    cab = RG.to(G, 60, sa); pomo = RG.to(G, 18, sa + 180)
    o = TR._linha([pomo, cab], 9.5) + TR._linha([pomo, cab], 4, "#7A5234")
    o += f'<g transform="translate({cab[0]:.1f},{cab[1]:.1f}) rotate({-sa:.1f})">'
    o += f'<rect x="-27" y="-16" width="54" height="32" rx="4" fill="#59616E" stroke="{TINTA}" stroke-width="4.5"/>'
    o += f'<rect x="-27" y="-16" width="54" height="10" rx="3" fill="#7C8794"/>'
    o += f'<rect x="-30" y="-19" width="8" height="38" rx="2" fill="#3F4550" stroke="{TINTA}" stroke-width="3.5"/><rect x="22" y="-19" width="8" height="38" rx="2" fill="#3F4550" stroke="{TINTA}" stroke-width="3.5"/>'
    runa = "#8FEAFF" if carga > .1 else "#2E5A70"
    o += f'<path d="M-8 -9 L0 0 L-6 2 L4 10" fill="none" stroke="{runa}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
    o += '</g>'
    if carga > .05:
        o += halo(cab[0], cab[1], 70*carga, "gRa", .8)
        q = int(t*30)
        for i in range(int(2 + 3*carga)):
            r = random.Random(q*17 + i); a0 = r.uniform(0, 6.28); a1 = a0 + r.uniform(.7, 2)
            p0 = (cab[0] + math.cos(a0)*26, cab[1] + math.sin(a0)*20); p1 = (cab[0] + math.cos(a1)*(30 + 30*carga), cab[1] + math.sin(a1)*(26 + 30*carga))
            pts = raio_pts(p0, p1, q*5 + i, .3, 3); d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
            o += f'<path d="{d}" fill="none" stroke="#5AD2FF" stroke-width="5" opacity=".6"/><path d="{d}" fill="none" stroke="#FFF" stroke-width="1.8"/>'
    return o

def fogo_k(ta):
    """intensidade do fogo nas manoplas."""
    k = .25 + .75*seg(ta, 1.0, 1.3)
    if 4.3 <= ta: k = 1.0
    if 9.4 <= ta < 11.0: k = 1 + 1.6*seg(ta, 9.4, 10.8)
    if 11.0 <= ta < 14.0: k = 2.4
    if 14.0 <= ta < 15.0: k = .6
    if 16.3 <= ta: k = mix(1.2, .15, seg(ta, 16.3, 17.6))
    if 20.4 <= ta: k = mix(.15, 1.6, eout(seg(ta, 20.4, 20.7)))
    return k
def pal_k(ta): return "roxo" if 14.5 <= ta < 18.5 else "fogo"
def carga_b(ta):
    k = .35
    if 9.6 <= ta < 11.0: k = .35 + .65*seg(ta, 9.6, 10.0) + .6*(ta >= 10.0)
    if 11.0 <= ta < 14.0: k = 1.4
    if 19.3 <= ta: k = 1.0
    return k
def martelo_na_mao(ta): return not (15.6 <= ta < 19.5)

def boneco(kind, ta, tr, branco=False, ta_exp=None):
    p = pose(kind, ta); f = FACE[kind]; ex = expr(kind, ta if ta_exp is None else ta_exp); pisc = (ta % 3.3) < .08
    o = ""
    if kind == "kenzo":
        fk, pal = fogo_k(ta), pal_k(ta)
        far = p["far"]; o += TR._linha(far, RG.LW) + manopla_u(far, fk*.85, pal, tr, 3)
    else:
        far = p["far"]; o += TR._linha(far, RG.LW) + f'<circle cx="{far[2][0]:.1f}" cy="{far[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    for j in (0, 1):
        fx_, fy_, fa = p["feet"][j]
        o += TR._linha([p["hip"], p["knees"][j], (fx_, fy_)], RG.LW) + RG._sapato(fx_, fy_, fa)
    o += TR._linha([p["hip"], p["neck"]], RG.LW)
    hx, hy = p["head"]; k = RG.CAB_R/TR.R_CAB
    o += (f'<g transform="translate({hx:.2f},{hy:.2f}) rotate({p["head_rot"]:.1f}) scale({k:.4f}) translate(-205,-222)">'
          + TR._cabeca(kind, 205, 222, "lado", ex, pisc, p["mola"]) + '</g>')
    near = p["near"]
    if kind == "kenzo":
        o += TR._linha(near, RG.LW) + manopla_u(near, fogo_k(ta), pal_k(ta), tr, 9)
    else:
        if martelo_na_mao(ta): o += martelo_u(p["grip"], p["sa"], carga_b(ta), tr)
        o += TR._linha(near, RG.LW) + f'<circle cx="{near[2][0]:.1f}" cy="{near[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    sx = f*K*p["hip"][0]; ss = 1/(1 + p["jy"]/250)
    sombra = f'<ellipse cx="{sx:.0f}" cy="{FLOOR + 6}" rx="{110*ss:.0f}" ry="{16*ss:.0f}" fill="#000" opacity="{.4*ss:.2f}"/>'
    filt = ' filter="url(#branco)"' if branco else ""
    dx, sx_, sy_ = tremor_golpe(kind, tr), *estica(kind, ta)
    pe = f*K*p["hip"][0]          # achata/estica a partir do chão, sob o quadril
    return sombra + (f'<g transform="translate({pe + dx:.1f},{FLOOR}) scale({sx_:.3f},{sy_:.3f}) translate({-pe:.1f},0)">'
                     f'<g transform="scale({f*K},{K})"{filt}>{o}</g></g>')

def rastro_punho(ta, qual, pal="fogo"):
    """rastro de fogo do punho (quando ele anda rápido)."""
    a = [punho_w(ta - i*.016, qual) for i in range(7)]
    v = math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1])/.016
    if v < 900: return ""
    k = min(1, (v - 900)/2500); o = ""
    for i, q in enumerate(a[1:], 1):
        o += f'<circle cx="{q[0]:.0f}" cy="{q[1]:.0f}" r="{(34 - i*4)*(.6 + k):.0f}" fill="{PAL[pal][1 if i < 3 else 0]}" opacity="{(1 - i/7)*.8*k:.2f}"/>'
    return o
def rastro_martelo(ta):
    if not martelo_na_mao(ta): return ""
    a = [martelo_w(ta - i*.016) for i in range(7)]
    v = math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1])/.016
    if v < 1100: return ""
    k = min(1, (v - 1100)/3000); d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in a)
    return (f'<path d="{d}" fill="none" stroke="#5AD2FF" stroke-width="{90*k:.0f}" opacity="{.35*k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{24*k:.0f}" opacity="{.7*k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')

# ================================================================== objetos soltos
def martelo_solto(x, y, ang, carga, tr, s=K):
    G = (0, 0)
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.3f})">' + martelo_u(G, ang, carga, tr) + '</g>'
CRAVADO = (-1300, FLOOR + 30, 160)       # x, y da mão (cabo), ângulo: cabeça para baixo
def martelo_voo_I(ta):
    """do golpe (15.6) até cravar no chão (16.6)."""
    p0 = pose("bruno", 15.6); g0 = mundo("bruno", p0["grip"]); u = seg(ta, 15.6, 16.6)
    x = mix(g0[0], CRAVADO[0], eio(u)); y = mix(g0[1], CRAVADO[1] - 120, u) - 1300*math.sin(math.pi*u)
    if u >= 1: y = CRAVADO[1] - 120
    ang = mix(-60, 4*360 + CRAVADO[2], eout(u))
    return x, y, ang
def martelo_voo_K(ta):
    g1 = mundo("bruno", pose("bruno", 19.5)["grip"]); u = seg(ta, 19.0, 19.5)
    x = mix(CRAVADO[0], g1[0], ein(u)*.3 + .7*u); y = mix(CRAVADO[1] - 120, g1[1], u) - 260*math.sin(math.pi*u)
    ang = mix(CRAVADO[2], 3*360 + 180, u)
    return x, y, ang
def martelo_mundo(ta, tr):
    if 15.6 <= ta < 19.0:
        x, y, ang = martelo_voo_I(ta)
        tremor = 6*math.sin(tr*90)*seg(ta, 18.3, 18.5) if ta > 18.3 else 0
        c = .2 + .9*seg(ta, 18.3, 18.9) if ta > 18.3 else .1
        return martelo_solto(x + tremor, y, ang, c, tr)
    if 19.0 <= ta < 19.5:
        x, y, ang = martelo_voo_K(ta); return martelo_solto(x, y, ang, 1.2, tr) + halo(x, y, 260, "gRa", .7)
    return ""

def bolas_fogo(ta, tr):
    """2 bolas lançadas do ar (7.9 e 8.1), rebatidas pelo martelo em 8.15 e 8.40."""
    o = ""
    for t0, t1, q in ((7.9, 8.15, 0), (8.1, 8.40, 1)):
        if t0 <= ta < t1:
            p0 = punho_w(t0, q); p1 = martelo_w(t1); u = seg(ta, t0, t1)
            x, y = mix(p0[0], p1[0], u), mix(p0[1], p1[1], u)
            for i in range(1, 6):
                uu = max(0, u - i*.06); xx, yy = mix(p0[0], p1[0], uu), mix(p0[1], p1[1], uu)
                o += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{60 - i*8}" fill="#FF7A20" opacity="{.5 - i*.08:.2f}"/>'
            o += halo(x, y, 200, "gFo") + chama(x, y, 70, tr, q*5, "fogo", .6)
    return o

def raio_chao(ta, tr):
    """7.35: o raio corre pelo chão do martelo até passar por Kenzo."""
    if not 7.35 <= ta < 8.1: return ""
    x0 = martelo_w(7.35)[0]; u = eout(seg(ta, 7.35, 7.85)); x1 = mix(x0, -1500, u)
    o = f'<rect x="{x1:.0f}" y="{FLOOR - 4}" width="{x0 - x1:.0f}" height="10" fill="#8FEAFF" opacity="{.7*(1 - seg(ta, 7.85, 8.1)):.2f}"/>'
    o += raio((x0, FLOOR - 10), (x1, FLOOR - 20), int(tr*30), .9, 4, "raio", .12)
    o += halo(x1, FLOOR - 30, 240, "gRa", .9)
    return o

# ================================================================== choque de raios (G)
def ponto_m(ta):
    """meio do choque: empurra para lá e para cá."""
    K_ = [(11.0, 0), (11.4, 0), (12.0, 260), (12.6, -300), (13.2, 60), (14.0, 0)]
    for (a, xa), (b, xb) in zip(K_, K_[1:]):
        if ta < b: return mix(xa, xb, eio(seg(ta, a, b)))
    return 0
def choque(ta, tr):
    if not 11.0 <= ta < 14.05: return ""
    u = seg(ta, 11.0, 11.18)
    pf = punho_w(ta, 0); pm = martelo_w(ta)
    M = (ponto_m(ta), (pf[1] + pm[1])/2 - 10)
    fx_ = mix(pf[0], M[0], u); o = ""
    # feixe de fogo: corpo ondulado
    n = 14; topo, base = [], []
    for i in range(n + 1):
        s = i/n; x = mix(pf[0], fx_, s); y = mix(pf[1], M[1], s)
        w = (40 + 40*s)*(1 + .18*math.sin(20*s - 30*tr))
        topo.append((x, y - w)); base.append((x, y + w))
    for cor, k in (("#FF4A10", 1.0), ("#FFA030", .7), ("#FFE27A", .42), ("#FFFFFF", .18)):
        pts = [(x, M[1] + (y - M[1])*k + (pf[1] - M[1])*(1 - k)*0) for x, y in topo] + [(x, M[1] + (y - M[1])*k) for x, y in reversed(base)]
        o += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{cor}" opacity=".92"/>'
    for i in range(6):   # bolhas de fogo correndo no feixe
        s = (tr*2.4 + i/6) % 1; x = mix(pf[0], fx_, s); y = mix(pf[1], M[1], s) + 18*math.sin(i*3 + tr*10)
        o += chama(x, y, 34 + 10*math.sin(i + tr*9), tr, i, "fogo", .4)
    # feixe de raio
    rx = mix(pm[0], M[0], u)
    for k in range(3): o += raio(pm, (rx, M[1] + 30*math.sin(tr*20 + k)), int(tr*30)*7 + k, 1.1 - k*.25, 2, "raio", .14)
    if u >= 1:   # bola de energia
        g = seg(ta, 11.2, 13.9); R0 = 70 + 220*g + 14*math.sin(tr*40)
        o += halo(M[0], M[1], R0*2.6, "gRa", .7) + halo(M[0], M[1], R0*2.2, "gFo", .6)
        o += f'<circle cx="{M[0]:.0f}" cy="{M[1]:.0f}" r="{R0:.0f}" fill="#FFFFFF"/>'
        o += f'<path d="M{M[0]:.0f} {M[1] - R0:.0f} A{R0:.0f} {R0:.0f} 0 0 0 {M[0]:.0f} {M[1] + R0:.0f}" fill="none" stroke="#FF9A20" stroke-width="{18 + 10*g:.0f}"/>'
        o += f'<path d="M{M[0]:.0f} {M[1] - R0:.0f} A{R0:.0f} {R0:.0f} 0 0 1 {M[0]:.0f} {M[1] + R0:.0f}" fill="none" stroke="#5AD2FF" stroke-width="{18 + 10*g:.0f}"/>'
        o += arcos(M[0], M[1], R0*1.1, tr, 4, 3, .7) + brasas_em(M[0], M[1], tr, 14, 4, R0)
        o += FX.faiscas(M[0], M[1], (tr*3) % .5, n=16, seed=int(tr*6), cor="#FFFFFF", vel=1400, g=800, dur=.5)
    return o
def pedras(ta, tr):
    """pedras do chão flutuam durante o choque."""
    if not 11.3 <= ta < 14.4: return ""
    r = random.Random(12); o = ""
    for i in range(14):
        x = r.uniform(-1100, 1100); s = r.uniform(30, 80); sub = r.uniform(.3, 1.0)
        h = 520*sub*eout(seg(ta, 11.3 + i*.08, 12.8 + i*.05)) + 20*math.sin(tr*2 + i)
        if ta > 14.0: h += 2000*(ta - 14.0)*sub; x += (x - ponto_m(14))*(ta - 14)*3
        o += f'<rect x="{x - s/2:.0f}" y="{FLOOR - h - s/2:.0f}" width="{s:.0f}" height="{s*.7:.0f}" rx="6" fill="#4A525C" stroke="{TINTA}" stroke-width="6" transform="rotate({tr*40*(i % 3 - 1) + i*20:.0f} {x:.0f} {FLOOR - h:.0f})"/>'
    return o

# ================================================================== macros (tela)
def manopla_macro(x, y, s, ang, fecha, runa, pal="fogo", tr=0.0, fogo=0.0, arcos_k=0.0):
    """manopla grande vista de lado. fecha: 0 mão aberta → 1 punho."""
    cor = PAL[pal][1]
    o = f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.3f})">'
    o += f'<rect x="-900" y="-110" width="760" height="220" rx="40" fill="#3A3E4C" stroke="{TINTA}" stroke-width="22"/>'
    for i in range(4): o += f'<rect x="{-860 + i*170}" y="-110" width="120" height="220" rx="16" fill="#555A6C" stroke="{TINTA}" stroke-width="14"/>'
    o += f'<path d="M-820 0 L-700 -40 L-560 30 L-420 -30 L-280 10" fill="none" stroke="{cor}" stroke-width="{10 + 8*runa:.0f}" opacity="{.25 + .75*runa:.2f}" stroke-linecap="round"/>'
    o += f'<rect x="-160" y="-150" width="300" height="300" rx="70" fill="#4A4F60" stroke="{TINTA}" stroke-width="22"/>'
    for i in range(4):   # dedos: estendidos → dobrados
        yy = -110 + i*72; L = mix(260, 90, fecha); dob = mix(0, 90, fecha)
        o += (f'<g transform="translate(120,{yy}) rotate({dob:.0f})"><rect x="0" y="-30" width="{L:.0f}" height="60" rx="28" fill="#5E6478" stroke="{TINTA}" stroke-width="16"/>'
              f'<rect x="{L*.45:.0f}" y="-30" width="10" height="60" fill="{TINTA}"/></g>')
    o += f'<circle cx="0" cy="0" r="54" fill="{TINTA}"/><circle cx="0" cy="0" r="{22 + 16*runa:.0f}" fill="{cor}" opacity="{.3 + .7*runa:.2f}"/>'
    o += '</g>'
    if fogo > 0: o = halo(x, y, 700*fogo, "gFo" if pal == "fogo" else "gRo", .9) + o + chama(x + 40, y - 60, 260*fogo, tr, 1, pal, 1.3) + brasas_em(x, y - 100, tr, 18, 2, 260*fogo, pal)
    if arcos_k > 0: o += arcos(x, y, 330, tr, int(3 + 4*arcos_k), 5, 1.2)
    return o

def macro_A(tr):
    ta = TEMPO(tr); fe = eio(seg(ta, .3, .9)); ru = seg(ta, .7, 1.05); fg = eout(seg(ta, 1.0, 1.25))*(1 + .05*math.sin(tr*20))
    cam = Cam(lambda a, t: (560, 960, 1.0 + .08*seg(a, 0, 1.6), mix(-4, 3, seg(a, 0, 1.6))), tremores=[(rt(1.0), 14)], mao=4)
    fundo = DEFS + f'<rect x="-1500" y="-1500" width="4000" height="5000" fill="#120E16"/>' + halo(560, 960, 900*max(fg, .35 + .25*ru), "gFo", .5) + brasas_em(560, 1500, tr, 30, 8, 700)
    corpo = manopla_macro(560, 980, .95, -20, fe, ru, "fogo", tr, fg)
    tela = chuva(tr, .4) + (f'<rect width="1080" height="1920" fill="#FFB060" opacity="{.5*(1 - seg(ta, 1.0, 1.2)):.2f}"/>' if 1.0 <= ta < 1.2 else "")
    return dict(fundo=(12, 10, 16), chao=dict(y=7000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(DEFS, corpo)], fx="",
                fx_tela=tela, cam=cam, bloom=.45, vinheta=.45, grao=.03)

def macro_B(tr):
    ta = TEMPO(tr); ergue = eout(seg(ta, 1.9, 2.25)); bolt = ta - 2.3
    cam = Cam(lambda a, t: (540, mix(1150, 900, eio(seg(a, 1.6, 3.0))), 1.0 + .06*seg(a, 1.6, 3.0), mix(3, -3, seg(a, 1.6, 3.0))), tremores=[(rt(2.3), 30)], punch=[(rt(2.3), .14)], mao=4)
    fl = clarão(ta)
    fundo = DEFS + f'<rect x="-1500" y="-1500" width="4000" height="5000" fill="#0A121C"/>' + _nuvens(3, 300, "#16222E", "#1F3040", 8)
    if fl > 0: fundo += f'<rect x="-1500" y="-1500" width="4000" height="5000" fill="#BFE4FF" opacity="{.6*fl:.2f}"/>'
    cab = (540, mix(1420, 1220, ergue))
    corpo = f'<rect x="-1500" y="1500" width="4000" height="2000" fill="#28303A"/><rect x="-1500" y="1500" width="4000" height="14" fill="#56626E"/>'
    corpo += martelo_solto(cab[0], cab[1], 200, .4 + .6*(ta > 2.3) + .5*seg(ta, 1.6, 2.3), tr, s=11)
    fx = ""
    if 0 <= bolt < .45: fx += raio((520, -400), cab, int(tr*30), 3.0, 5) + halo(cab[0], cab[1], 900, "gRa", 1 - bolt/.45)
    fx += FX.faiscas(cab[0], cab[1] + 150, ta - 2.3, n=40, seed=4, cor="#BFF6FF", vel=1500, g=1600, dur=.7)
    tela = chuva(tr, .6) + (f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{.85*(1 - bolt/.12):.2f}"/>' if 0 <= bolt < .12 else "")
    return dict(fundo=(10, 18, 28), chao=dict(y=7000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(DEFS, corpo)], fx=DEFS + fx,
                fx_tela=tela, cam=cam, bloom=.45, vinheta=.45, grao=.03)

def macro_H(tr):
    ta = TEMPO(tr); u = seg(ta, 14.0, 15.2); roxo = seg(ta, 14.45, 14.75); bran = 1 - seg(ta, 14.0, 14.35)
    cam = Cam(lambda a, t: (540, 960, 1.0 + .12*eio(seg(a, 14.3, 15.2)), mix(4, -5, seg(a, 14.0, 15.2))), punch=[(rt(14.75), .15)], tremores=[(rt(14.75), 12)], mao=5)
    fundo = DEFS + f'<rect x="-1500" y="-1500" width="4000" height="5000" fill="#2A2C34"/>'
    for i in range(14):
        r = random.Random(i); x, y = r.uniform(-100, 1180), r.uniform(-100, 2000)
        fundo += f'<circle cx="{x + 40*math.sin(tr + i):.0f}" cy="{y - 30*tr:.0f}" r="{r.uniform(160, 360):.0f}" fill="url(#gFu)" opacity=".8"/>'
    pal = "roxo" if roxo > .5 else "fogo"
    corpo = manopla_macro(540, 1000, .95, -12, 1.0, 1.0, pal, tr, .55 + .3*roxo, arcos_k=1 - .4*roxo)
    if 14.3 < ta < 14.75: corpo += raio((1300, 700), (560, 990), int(tr*30), 2.0, 3)
    tela = f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{bran:.2f}"/>' if bran > 0 else ""
    return dict(fundo=(42, 44, 52), chao=dict(y=7000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(DEFS, corpo)], fx="",
                fx_tela=tela, cam=cam, bloom=.5, vinheta=.45, grao=.03)

# ================================================================== planos no mundo
def mundo_plano(tr, cam, fx="", impacto=None, tela="", mb=1, frente=""):
    ta = TEMPO(tr); branco = impacto is not None; td = ta_desenho(tr)
    ck = boneco("kenzo", td, tr, branco, ta); cb = boneco("bruno", td, tr, branco, ta)
    rast = "" if branco else (rastro_punho(ta, 0, pal_k(ta)) + rastro_punho(ta, 1, pal_k(ta)) + rastro_martelo(ta))
    corpos = cb + ck + martelo_mundo(ta, tr) + entulho(ta) + frente
    if branco:
        return dict(fundo=(6, 6, 10), chao=dict(y=9000, cor=(6, 6, 10)), fundo_svg=DEFS + '<rect x="-6000" y="-6000" width="12000" height="12000" fill="#06060A"/>',
                    corpos=[(DEFS, corpos)], fx=DEFS + fx, fx_tela=linhas_foco(impacto[0], impacto[1], tr, 1.0) + tela, cam=cam,
                    bloom=0, vinheta=.1, grao=.03, pes_y=[], luz=None)
    return dict(fundo=(10, 16, 24), chao=dict(y=9000, cor=(0, 0, 0)), fundo_svg=fundo_mundo(cam, tr, ta),
                corpos=[(DEFS, corpos)], fx=DEFS + rast + fx, fx_tela=chuva(tr) + tela, cam=cam, luz=None, grade="neutro",
                bloom=.4, vinheta=.35, grao=.025, pes_y=[], mb=mb)

def luz_tela(cam, tr, p, cor, r=700, op=.35):
    """luz colorida que o fogo/raio joga na cena (tela)."""
    s = cam.tela(tr, p); gid = "lz" + cor[1:]
    return (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{cor}" stop-opacity="1"/><stop offset=".45" stop-color="{cor}" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{s[0]:.0f}" cy="{s[1]:.0f}" r="{r*1.3:.0f}" fill="url(#{gid})" opacity="{min(1, op*1.8):.2f}"/>')

def cena_C(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        u = eio(seg(a, 3.0, 4.2)); z = mix(.4, .5, u)
        return mix(0, 0, u), mix(cy_chao(z) - 1500, cy_chao(z) - 40, u), z, mix(-4, 0, u)
    cam = Cam(fn, punch=[(rt(4.3), .12)], tremores=[(rt(4.3), 10)], mao=4)
    fx = ""
    if ta >= 4.3:
        for q in (0, 1): fx += explosao(punho_w(4.3, q), ta - 4.3, .45, "fogo", q)
    return mundo_plano(tr, cam, fx, tela=luz_tela(cam, tr, punho_w(ta), "#FF8A30", 500, .12*fogo_k(ta)))

D_CORTES = [(4.6, -200, .62, -3, 1080), (5.12, -120, .86, 5, 1100), (5.36, 60, .95, -6, 1060), (5.62, -40, 1.05, 4, 1180),
            (5.90, 0, .7, 0, 1080)]
def cena_D(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 4.95:
            xk = hip_w("kenzo", a)[0]; z = .7; return xk + 260, cy_chao(z) - 40, z, -3
        if a >= 6.15:   # segue o Kenzo deslizando
            u = eio(seg(a, 6.15, 6.75)); xk = hip_w("kenzo", a)[0]; z = mix(.8, .66, u)
            return mix(-40, xk + 200, u), cy_chao(z) - 40, z, mix(-5, 2, u)
        c = D_CORTES[0]
        for k_ in D_CORTES:
            if a >= k_[0]: c = k_
        t0, cx, z, rol, tl = c; dt = a - t0
        return cx + 60*dt, cy_chao(z, tl) - 40, z*(1 + .03*dt), rol + 3*dt
    hits = [5.12, 5.36, 5.62, 6.15]
    cam = Cam(fn, tremores=[(rt(h), 18 + 8*(h == 6.15)) for h in hits], punch=[(rt(h), .12 if h != 6.15 else .22) for h in hits], mao=5)
    fx = ""; tela = ""
    for i, h in enumerate(hits[:3]):
        age = tr - rt(h); p = punho_w(h, 1 if i == 1 else 0)
        fx += explosao(p, age, .5, "fogo", i) + estrela(p, age, .8, .2, "#FFE7B0")
        if 0 <= age < .12: tela += linhas_foco(540, 900, tr, 1 - age/.12)
    age = tr - rt(6.15); p = martelo_w(6.15)
    fx += estrela(p, age, 1.1) + arcos(p[0], p[1], 120, tr, 5, 1, .9) * (0 <= age < .4)
    fx += explosao(p, age, .6, "raio", 7)
    if 6.15 <= ta < 6.8:   # sulcos de faísca dos pés deslizando
        for q in (0, 1):
            pf = mundo("kenzo", pose("kenzo", ta)["feet"][q]); fx += FX.faiscas(pf[0], FLOOR, (tr*4) % .3, n=8, seed=int(tr*12) + q, cor="#FFD080", vel=600, g=900, dur=.3)
            fx += f'<rect x="{pf[0]:.0f}" y="{FLOOR - 3}" width="{max(0, hip_w("kenzo", 6.15)[0] - pf[0]):.0f}" height="8" fill="#FF9A40" opacity=".6"/>'
    if 4.7 < ta < 5.0: tela += linhas_horiz(tr, .7)
    tela += luz_tela(cam, tr, punho_w(ta), "#FF8A30", 520, .14)
    for i, h in enumerate(hits):
        if 0 <= tr - rt(h) < 1/30: tela += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity=".45"/>'
    return mundo_plano(tr, cam, fx, tela=tela, mb=2 if any(h - .1 < ta < h for h in hits) else 1)

def cena_E(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 7.35: u = eio(seg(a, 7.0, 7.35)); z = mix(.66, .72, u); return mix(-200, 80, u), cy_chao(z, 1150) - 40, z, mix(2, 6, u)
        if a < 7.9:  # segue o raio e o salto
            u = eio(seg(a, 7.35, 7.9)); hk = head_w("kenzo", a); z = mix(.72, .62, u)
            return mix(80, hk[0] + 150, u), mix(cy_chao(z, 1150) - 40, hk[1] + 300, u), z, mix(6, -4, u)
        u = eio(seg(a, 7.9, 8.6)); z = mix(.62, .56, u)
        return mix(head_w("kenzo", 7.9)[0] + 150, 0, u), mix(head_w("kenzo", 7.9)[1] + 300, cy_chao(z) - 40, u), z, mix(-4, 0, u)
    hits = [7.35, 8.15, 8.40]
    cam = Cam(fn, tremores=[(rt(h), 22) for h in hits], punch=[(rt(h), .15) for h in hits], mao=5)
    fx = raio_chao(ta, tr) + bolas_fogo(ta, tr)
    age = tr - rt(7.35); p = martelo_w(7.35)
    fx += explosao((p[0], FLOOR - 20), age, .8, "raio", 2) + FX.poeira(p[0], FLOOR, ta - 7.35, n=12, s=2.0)
    for i, h in enumerate(hits[1:]):
        age = tr - rt(h); fx += explosao(martelo_w(h), age, .9, "fogo", 5 + i)
    fx += FX.poeira(hip_w("kenzo", 8.55)[0], FLOOR, ta - 8.55, n=10, s=1.5)
    tela = luz_tela(cam, tr, punho_w(ta), "#FF8A30", 520, .14)
    if 7.35 <= ta < 7.8: tela += f'<rect width="1080" height="1920" fill="#5AD2FF" opacity="{.18*(1 - seg(ta, 7.35, 7.8)):.2f}"/>'
    imp = p if 0 <= tr - rt(7.35) < 2/30 else None
    return mundo_plano(tr, cam, fx, impacto=imp, tela=tela, mb=2 if 7.85 < ta < 8.45 else 1)

def cena_F(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 9.5: z = .56; return 0, cy_chao(z) - 40, z, 0
        if a < 9.9:   # close nos punhos crescendo
            p = punho_w(a, 0); u = seg(a, 9.5, 9.9); return p[0] + 60, p[1] - 80, 1.5 + .25*u, -6
        if a < 10.3:  # close no martelo levantado, raio do céu
            p = martelo_w(a); u = seg(a, 9.9, 10.3); return p[0] - 60, p[1] + 200, 1.1 + .15*u, 6
        if a < 10.55: p = head_w("kenzo", a); u = seg(a, 10.3, 10.55); return p[0] + 40, p[1] + 20, 2.3 + .3*u, -4
        if a < 10.8: p = head_w("bruno", a); u = seg(a, 10.55, 10.8); return p[0] - 40, p[1] + 20, 2.3 + .3*u, 4
        z = .55; return 0, cy_chao(z) - 40, z, 0
    cam = Cam(fn, tremores=[(rt(10.0), 30)], punch=[(rt(9.5), .2), (rt(9.9), .2), (rt(10.0), .25), (rt(10.3), .3), (rt(10.55), .3)], mao=6)
    fx = ""
    if 10.0 <= ta < 10.45:
        p = martelo_w(ta); fx += raio((p[0] + 200, p[1] - 2600), p, int(tr*30), 2.6, 5) + halo(p[0], p[1], 600, "gRa", 1 - seg(ta, 10.0, 10.45))
    tela = luz_tela(cam, tr, punho_w(ta), "#FF8A30", 700, .18)
    if 0 <= tr - rt(10.0) < 2/30: tela += '<rect width="1080" height="1920" fill="#FFFFFF" opacity=".85"/>'
    return mundo_plano(tr, cam, fx, tela=tela)

def cena_G(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        M = (ponto_m(a), FLOOR - 400)
        if a < 11.4: u = eio(seg(a, 11.0, 11.4)); z = mix(.52, .62, u); return M[0]*.5, cy_chao(z) - 60, z, mix(0, -4, u)
        if a < 12.6: u = eio(seg(a, 11.4, 12.6)); z = mix(.62, .82, u); return M[0]*.7, cy_chao(z, 1150) - 60, z, mix(-4, 6, u)
        if a < 13.4: u = eio(seg(a, 12.6, 13.4)); z = mix(1.1, 1.25, u); return M[0], M[1] + 60, z, mix(-7, -2, u)
        u = eio(seg(a, 13.4, 14.0)); z = mix(.62, .9, u); return M[0]*.6, cy_chao(z) - 60, z, mix(3, 0, u)
    cam = Cam(fn, tremores=[(rt(11.0), 20), (rt(12.6), 14), (rt(13.4), 14)], punch=[(rt(11.0), .14), (rt(12.6), .18), (rt(13.4), .12)], mao=9)
    fx = pedras(ta, tr) + choque(ta, tr)
    M = (ponto_m(ta), (punho_w(ta)[1] + martelo_w(ta)[1])/2)
    tela = luz_tela(cam, tr, M, "#FFFFFF", 600, .16) + luz_tela(cam, tr, punho_w(ta), "#FF7A20", 800, .16) + luz_tela(cam, tr, martelo_w(ta), "#3AA0FF", 800, .16)
    if ta >= 13.85: tela += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{seg(ta, 13.85, 14.0):.2f}"/>'
    return mundo_plano(tr, cam, fx, tela=tela)

def cena_I(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 15.6: u = eio(seg(a, 15.2, 15.6)); z = mix(.62, .8, u); return mix(-500, -150, u), cy_chao(z) - 40, z, mix(-3, 3, u)
        if a < 16.15:   # segue Bruno voando
            hb = hip_w("bruno", a); u = eio(seg(a, 15.62, 16.0)); z = mix(.8, .62, u); return mix(0, hb[0] - 150, u), cy_chao(z) - 60, z, mix(3, -5, u)
        u = eio(seg(a, 16.15, 17.0)); z = mix(.66, .5, u); return mix(COLUNA_X - 250, 300, u), cy_chao(z) - 50, z, mix(-5, 0, u)
    cam = Cam(fn, tremores=[(rt(15.6), 36), (rt(16.1), 40), (rt(16.55), 28)], punch=[(rt(15.6), .35), (rt(16.1), .25)], mao=5)
    p = punho_w(15.6, 0); age = tr - rt(15.6)
    fx = explosao(p, age, 1.2, "roxo", 3) + estrela(p, age, 1.6, .3, "#E8C8FF")
    fx += fumaca(COLUNA_X + 60, FLOOR - 300, ta - 16.1, 16, 2.2, 9, 2.2) + FX.poeira(COLUNA_X, FLOOR, ta - 16.1, n=14, s=2.6, dur=1.4)
    fx += fumaca(COLUNA_X + 600, FLOOR - 80, ta - 16.55, 14, 2.0, 19, 2.0, "#5E5A66") + FX.poeira(COLUNA_X + 600, FLOOR, ta - 16.55, n=16, s=2.8, dur=1.4)
    for i in range(10):   # fumaça da explosão anterior dissipando
        r = random.Random(i); x = r.uniform(-1400, 1400); fx += f'<circle cx="{x + 60*ta:.0f}" cy="{FLOOR - r.uniform(50, 700):.0f}" r="{r.uniform(150, 320):.0f}" fill="url(#gFu)" opacity="{.7*(1 - seg(ta, 15.2, 16.5)):.2f}"/>'
    if 15.6 <= ta < 16.1:
        hb = mundo("bruno", pose("bruno", ta)["head"]); fx += linhas_horiz(tr, .0)
    imp = p if 0 <= age < 3/30 else None
    tela = luz_tela(cam, tr, punho_w(ta), "#A050FF", 600, .18)
    if 15.62 < ta < 16.1: tela += linhas_horiz(tr, .8)
    if 3/30 <= age < 4/30: tela += '<rect width="1080" height="1920" fill="#E8C8FF" opacity=".8"/>'
    return mundo_plano(tr, cam, fx, impacto=imp, tela=tela, mb=2 if 15.5 < ta < 16.1 else 1)

def cena_J(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 18.3:
            hk = head_w("kenzo", a); u = eio(seg(a, 17.0, 18.3)); z = mix(.75, 1.0, u); return hk[0] + 60, hk[1] + 380, z, mix(-2, 2, u)
        u = eio(seg(a, 18.3, 18.6)); z = mix(1.0, .9, u)   # puxa foco para o martelo tremendo
        return mix(head_w("kenzo", a)[0] + 60, CRAVADO[0] + 150, u), mix(head_w("kenzo", a)[1] + 380, FLOOR - 250, u), z, mix(2, -4, u)
    cam = Cam(fn, punch=[(rt(18.6), .2)], mao=3)
    p = punho_w(ta, 0)
    fx = fumaca(p[0], p[1] - 40, (ta - 16.6) % 1.6, 5, .4, int((ta - 16.6)/1.6), 1.6, "#6A5A80")
    if ta > 18.3: fx += arcos(CRAVADO[0], CRAVADO[1] - 120, 160, tr, 3, 2, .8)
    return mundo_plano(tr, cam, fx)

def cena_K(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 19.5:   # segue o martelo voltando
            x, y, _ = martelo_voo_K(a); u = eio(seg(a, 19.0, 19.2)); z = .62
            return mix(CRAVADO[0] + 150, x, u), mix(FLOOR - 250, y + 150, u), z, mix(-4, 5, seg(a, 19.0, 19.5))
        if a < 20.2: hb = head_w("bruno", a); u = eio(seg(a, 19.5, 20.2)); z = mix(.8, 1.0, u); return hb[0] - 120, hb[1] + 320, z, mix(5, 0, u)
        if a < 20.95: hk = head_w("kenzo", a); u = eio(seg(a, 20.2, 20.95)); z = mix(1.15, 1.3, u); return hk[0] + 80, hk[1] + 300, z, mix(-3, 3, u)
        u = eio(seg(a, 20.95, 21.6)); z = mix(.44, .52, u); return mix(700, 620, u), cy_chao(z) - 40, z, 0
    cam = Cam(fn, tremores=[(rt(19.5), 20), (rt(19.8), 34), (rt(20.5), 16)], punch=[(rt(19.5), .2), (rt(19.8), .3), (rt(20.5), .25), (rt(21.5), .2)], mao=6)
    fx = ""
    if 19.0 <= ta < 19.5:
        x, y, _ = martelo_voo_K(ta); fx += linhas_horiz(tr, 0)
    if 19.8 <= ta < 20.3:
        p = mundo("bruno", pose("bruno", ta)["grip"]); fx += raio((p[0] - 300, p[1] - 2600), martelo_w(ta), int(tr*30), 2.6, 5) + halo(p[0], p[1], 700, "gRa", 1 - seg(ta, 19.8, 20.3))
    if ta >= 20.4:
        for q in (0, 1): fx += explosao(punho_w(20.45, q), ta - 20.45, .5, "fogo", q + 3)
    tela = ""
    if 19.0 <= ta < 19.5: tela += linhas_horiz(tr, .9)
    if 0 <= tr - rt(19.8) < 2/30: tela += '<rect width="1080" height="1920" fill="#FFFFFF" opacity=".85"/>'
    fim = seg(ta, 21.55, 21.62)
    if fim > 0: tela += f'<rect width="1080" height="1920" fill="#000" opacity="{fim:.2f}"/>'
    tela += luz_tela(cam, tr, punho_w(ta), "#FF8A30", 600, .12*fogo_k(ta))
    return mundo_plano(tr, cam, fx, tela=tela, mb=2 if 19.0 < ta < 19.5 or ta > 21.0 else 1)

# ================================================================== v3: sakuga, golpes, destruição, pós
from motor import nucleo as NU
# "em 3" (10 desenhos/s, cara de feito à mão) nas preparações; "em 1" (fluido) nos golpes
EM3 = [(4.30, 4.95), (7.40, 7.62), (9.40, 10.9), (15.20, 15.42), (17.0, 18.25), (20.50, 20.95)]
def ta_desenho(tr):
    ta = TEMPO(tr)
    for a, b in EM3:
        if a <= ta < b: return max(a, TEMPO(math.floor(tr*30/3)*3/30))
    return ta

# acertos: (tempo da animação, quem apanha, força 0..1)
GOLPES = [(5.12, "bruno", .5), (5.36, "bruno", .5), (5.62, "bruno", .6), (6.15, "kenzo", .9), (7.35, "", .8),
          (8.15, "bruno", .5), (8.40, "bruno", .5), (10.0, "", .6), (11.0, "", .6), (14.0, "", 1.0), (15.6, "bruno", 1.0),
          (16.1, "bruno", .8), (19.8, "", .8), (20.45, "", .5)]
NEGATIVO = (7.35, 15.6)            # os dois maiores: quadros invertidos alternados
def tremor_golpe(kind, tr):
    """quem apanha vibra durante o congelamento (hit-stop)."""
    for h, quem, k in GOLPES:
        age = tr - rt(h)
        if quem == kind and 0 <= age < .2: return 14*k*(1 - age/.2)*(1 if int(age*30) % 2 else -1)
    return 0.0
def estica(kind, ta):
    """achata no pouso e na carga, estica no salto (squash & stretch); volume preservado."""
    q = 0.0
    if kind == "kenzo":
        q += .10*math.sin(math.pi*seg(ta, 7.50, 7.62)) - .14*math.sin(math.pi*seg(ta, 7.62, 7.80))   # agacha → estica
        q += .14*math.sin(math.pi*seg(ta, 8.55, 8.80)) + .06*math.sin(math.pi*seg(ta, 15.42, 15.6))
    else:
        q += .12*math.sin(math.pi*seg(ta, 7.35, 7.55)) + .16*math.sin(math.pi*seg(ta, 16.18, 16.45))
    return 1 + q*.6, 1 - q

# ---- chão destrutível: crateras e rachaduras que ficam (com brasa/energia esfriando)
MARCAS = [(6.15, lambda: mundo("kenzo", pose("kenzo", 6.15)["feet"][1])[0], .5, "fogo", False),
          (7.35, lambda: martelo_w(7.35)[0], 1.0, "raio", True),
          (8.55, lambda: hip_w("kenzo", 8.55)[0], .6, "fogo", False),
          (11.0, lambda: ponto_m(11.2), .7, "fogo", False),
          (14.0, lambda: ponto_m(14.0), 1.6, "roxo", True),
          (16.1, lambda: COLUNA_X + 85, .9, "raio", False)]
_MX = {}
def marcas_chao(ta, tr):
    o = ""
    for n, (t0, fx_, s_, pal, cratera) in enumerate(MARCAS):
        if ta < t0: continue
        if n not in _MX: _MX[n] = fx_()
        x = _MX[n]; g = eout(clamp((ta - t0)/.15)); calor = clamp(1 - (ta - t0)/2.2); r = random.Random(100 + n)
        if cratera:
            rx, ry = 230*s_*g, 34*s_*g
            o += f'<ellipse cx="{x:.0f}" cy="{FLOOR + 22:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#12161C" stroke="{TINTA}" stroke-width="8"/>'
            o += f'<path d="M{x - rx:.0f} {FLOOR + 22:.0f} A{rx:.0f} {ry:.0f} 0 0 0 {x + rx:.0f} {FLOOR + 22:.0f}" fill="none" stroke="#6A7480" stroke-width="8"/>'
            if calor > 0: o += f'<ellipse cx="{x:.0f}" cy="{FLOOR + 24:.0f}" rx="{rx*.7:.0f}" ry="{ry*.55:.0f}" fill="{PAL[pal][1]}" opacity="{.8*calor:.2f}"/>'
            for k in range(8):    # pedras da borda
                a = k/8*math.pi; bx = x + math.cos(a)*rx*1.05; by = FLOOR + 22 - math.sin(a)*ry*.4 - 6
                o += _bloco(bx, by, (26 + 12*(k % 3))*s_*g, k*40, 200 + n*10 + k)
        for k in range(7):        # rachaduras radiando pelo chão
            lado = 1 if k % 2 else -1; L = r.uniform(160, 420)*s_*g; pts = [(x, FLOOR + 14)]
            for st in range(5):
                pts.append((pts[-1][0] + lado*L/5*r.uniform(.6, 1.3), pts[-1][1] + r.uniform(-6, 26)))
            pp = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
            o += f'<polyline points="{pp}" fill="none" stroke="{TINTA}" stroke-width="{9*s_:.1f}" stroke-linejoin="round"/>'
            if calor > 0: o += f'<polyline points="{pp}" fill="none" stroke="{PAL[pal][2]}" stroke-width="{3.5*s_:.1f}" opacity="{calor:.2f}" stroke-linejoin="round"/>'
    return o

def lajes(ta):
    """lajes do chão saltam quando o raio corre pelo solo (7.35–7.85)."""
    if not 7.35 <= ta < 9.2: return ""
    x0 = martelo_w(7.35)[0]; o = ""; r = random.Random(77)
    for i in range(9):
        x = x0 - 120 - i*150; t_pass = 7.35 + .5*clamp((x0 - x)/(x0 + 1500))
        e = ta - t_pass
        if e < 0: continue
        h = max(0.0, 900*e - 2600*e*e); ang = r.uniform(-1, 1)*min(e, .35)*260
        s_ = r.uniform(70, 120); y = FLOOR + 10 - h
        o += (f'<g transform="rotate({ang:.0f} {x:.0f} {y:.0f})"><rect x="{x - s_/2:.0f}" y="{y - s_*.18:.0f}" width="{s_:.0f}" height="{s_*.36:.0f}" '
              f'fill="#2E3640" stroke="{TINTA}" stroke-width="7"/><rect x="{x - s_/2 + 6:.0f}" y="{y - s_*.18 + 4:.0f}" width="{s_ - 12:.0f}" height="6" fill="#56626E"/></g>')
        if h <= 0 and e > .1: continue
    return o

# ---- pós-processo: separação de cores, negativo, calor tremendo
def _desloca(img, s):
    if s <= 0: return img
    out = img.copy(); out[:, :, 0] = np.roll(img[:, :, 0], s, 1); out[:, :, 2] = np.roll(img[:, :, 2], -s, 1); return out
def _calor(img, tr, amp):
    h, w = img.shape[:2]; y = np.arange(h)
    peso = np.clip(np.sin(np.pi*y/h)*1.4, 0, 1)
    sh = (amp*NU.ESC*peso*np.sin(y*.045/NU.ESC + tr*23)*np.sin(y*.011/NU.ESC - tr*7)).astype(int)
    idx = (np.arange(w)[None, :] - sh[:, None]) % w
    return img[y[:, None], idx]
def calor_k(ta):
    return max(.6*seg(ta, 1.0, 1.2)*(ta < 1.6), .8*seg(ta, 9.4, 10.0)*(ta < 11.0), 1.0*(11.0 <= ta < 14.0), .5*(20.45 <= ta < 21.5))
def pos_fx(tr):
    ta = TEMPO(tr)
    def f(img):
        k = calor_k(ta)
        if k > 0: img = _calor(img, tr, 3.0*k)
        for h, _, forca in GOLPES:
            age = tr - rt(h)
            if 0 <= age < 4/30:
                img = _desloca(img, int(round(16*forca*NU.ESC*(1 - age*30/4))) + 1)
                if h in NEGATIVO and int(age*30) == 1: img = 1 - img
        return img
    return f

def plano_v3(tr):
    p = plano(tr); p["pos"] = pos_fx(tr); return p

# ---- gancho de trailer: 3 cortes de 9 quadros + 6 quadros de preto, depois a história
GANCHO = [rt(6.15) + 1/30, rt(12.3), rt(15.6) + 4/30]
OFF = 1.1
def gancho(T):
    if T >= .9:
        p = plano(rt(3.0)); p["pos"] = lambda img: img*0; return p
    i = min(2, int(T/.3)); lt = T - i*.3; t0 = GANCHO[i]
    p = plano(t0 + lt*.5)               # um pouco lento, cada corte "respira"
    z = 1.0 + .05*lt/.3 + .06*(i == 2); base = pos_fx(t0 + lt*.5)
    def f(img, z=z):
        img = base(img); h, w = img.shape[:2]; ch, cw = int(h/z), int(w/z); y0, x0 = (h - ch)//2, (w - cw)//2
        yi = (y0 + np.arange(h)*ch/h).astype(int); xi = (x0 + np.arange(w)*cw/w).astype(int)
        return img[yi[:, None], xi]
    p["pos"] = f; return p

CENAS = [(0.0, macro_A), (1.6, macro_B), (3.0, cena_C), (4.6, cena_D), (7.0, cena_E), (9.2, cena_F), (11.0, cena_G),
         (14.0, macro_H), (15.2, cena_I), (17.0, cena_J), (19.0, cena_K)]
def plano(tr):
    ta = TEMPO(tr); f = CENAS[0][1]
    for t0, fn in CENAS:
        if ta >= t0: f = fn
    return f(tr)

class LegSobe(LG.Legendas):
    def __call__(self, t):
        out = super().__call__(t)
        if out is None: return None
        for t0, t1, _ in self.itens:
            if t0 <= t < t1:
                dy = int(round(16*(1 - eout((t - t0)/.28))))
                if dy: out = np.roll(out, dy, axis=0)
        return out
LEG = LegSobe([(OFF + rt(.3), OFF + rt(1.55), "Um roubou o fogo do *vulcão*."),
               (OFF + rt(1.7), OFF + rt(2.95), "O outro domou a *tempestade*."),
               (OFF + rt(11.3), OFF + rt(13.7), "Fogo contra *raio*."),
               (OFF + rt(17.3), OFF + rt(18.5), "Achou que tinha *vencido*."),
               (OFF + rt(20.0), OFF + DUR - .05, "Isso foi só o *primeiro* round.")])
FILME = R.Filme([(OFF, gancho), (DUR, plano_v3)], legendas=LEG)

# ================================================================== som 2 (estéreo, em camadas)
def som(saida):
    from motor.som2 import (Mix2, gravar, impacto, whoosh, fogo_sopro, fogo_lp, bola_fogo, explosao as expl, raio_estalo,
                            eletrico, trovao, chuva, riser, reverso, silencio_tinido, taiko, caixa, metal, ostinato, pad,
                            click, sub_drop)
    from motor.som2 import amostra
    M = Mix2(DUR + OFF, rev_dec=2.4); KZ, BR = -.4, .4      # Kenzo à esquerda, Bruno à direita
    _add = M.add; M.add = lambda t, *a, **kw: _add(t + OFF, *a, **kw)   # a história começa depois do gancho
    # camadas reais (Freesound CC0, mina/audio/sfx) somadas à síntese: gravação = textura, síntese = peso
    def junta(*xs):
        n = max(len(x) for x in xs); o = np.zeros(n, np.float32)
        for x in xs: o[:len(x)] += x
        return o
    _fs, _sp, _ex, _bf, _rs, _tv = fogo_sopro, bola_fogo, expl, raio_estalo, trovao, impacto
    FOGO = ("260555", "244926", "412558"); SOCO = ("348246", "535362", "770176"); EXPL = ("568877", "621003", "336011")
    fogo_sopro = lambda d=.8, k=1.0, seed=5: junta(_fs(d, k*.55, seed), amostra(FOGO[seed % 3], d + .5, 0, k*.9))
    bola_fogo = lambda d=.6, k=1.0: junta(_sp(d, k*.5), amostra("530355", None, 0, k*.8), amostra("412558", d + .3, 0, k*.5))
    expl = lambda d=2.4, k=1.0, seed=8: junta(_ex(d, k*.6, seed), amostra(EXPL[seed % 3], d, 0, k*.95))
    raio_estalo = lambda d=2.2, k=1.0, seed=9: junta(_bf(d, k*.55, seed), amostra("195439", d, seed % 3, k*.9), amostra(("512471", "136542")[seed % 2], None, 0, k*.6))
    trovao = lambda d=4.0, k=1.0, seed=12: junta(_rs(d, k*.6, seed), amostra("475094", d, 0, k*.7))
    impacto = lambda k=1.0, peso=1.0, seed=None: junta(_tv(k*.6, peso, seed), amostra(SOCO[(seed or 0) % 3], .9, (seed or 0) % 6 if (seed or 0) % 3 == 1 else 0, k*.95))
    desmorona = lambda k=1.0, q=0: junta(amostra("391919", None, 0, k), amostra("262118", None, 0, k*.7, tom=.8))
    def golpe(t, k=1.0, pan=0.0, peso=1.0, s=None): M.add(t, impacto(k, peso, s), 1.0, pan=pan, largura=.3, rev=.18, chave=True)
    # ambiente: chuva larga + trovões distantes
    M.add(0, chuva(DUR), .55, largura=1, rev=0, pista="amb")
    for t0, k, pn in ((0, .6, -.6), (rt(3.4), .5, .5), (rt(8.8), .45, -.3), (rt(12.5), .4, .6)):
        M.add(t0, trovao(4, k), .8, pan=pn, largura=.8, rev=.4, pista="amb")
    # A: manopla acende
    M.add(rt(.3), eletrico(.8, 70, .5), .35, pan=0, largura=.4)
    M.add(rt(.85), reverso(.15 + .0), .6)
    M.add(rt(1.0), fogo_sopro(1.3, 1.2), 1.0, largura=.9, rev=.25); M.add(rt(1.0), sub_drop(.9, 80, 30), .9, chave=True)
    # B: martelo + raio do céu
    M.add(rt(1.6), eletrico(rt(2.3) - rt(1.6) + .3, 110, .8), .5, largura=.5)
    M.add(rt(2.3) - .45, reverso(.45), .8, largura=.6)
    M.add(rt(2.3), raio_estalo(2.6, 1.2), 1.1, largura=.9, rev=.35, chave=True)
    # C/D: chamas de fundo (loop) + golpes
    M.add(rt(3.0), fogo_lp(rt(14.0) - rt(3.0), .7), .45, pan=KZ, largura=.6)
    M.add(rt(3.0), eletrico(rt(14.0) - rt(3.0), 90, .35), .3, pan=BR, largura=.6)
    M.add(rt(4.3), fogo_sopro(.9, 1.1), .9, pan=KZ, largura=.6); M.add(rt(4.3), click(1.0), .6, pan=KZ)
    for n, h in enumerate((5.12, 5.36, 5.62)):
        M.add(rt(h) - .14, whoosh(.18, 1.0, 700, 4000), .8, pan=KZ*.5, largura=.4)
        golpe(rt(h), 1.0, BR*.5, .8, n); M.add(rt(h), fogo_sopro(.35, .8, n), .6, pan=BR*.5)
    M.add(rt(5.92), whoosh(.4, 1.2, 300, 3000), .9, pan=BR*.6, largura=.6)
    golpe(rt(6.15), 1.2, KZ*.5, 1.3, 7); M.add(rt(6.15), raio_estalo(1.4, .9, 3), .8, pan=KZ*.5, largura=.6, rev=.3)
    # E: raio no chão, pulo, bolas de fogo rebatidas
    M.add(rt(7.05), whoosh(.3, 1.0, 400, 2500), .7, pan=BR)
    M.add(rt(7.35), raio_estalo(1.6, 1.0, 5), 1.0, pan=BR*.3, largura=.9, rev=.3, chave=True)
    M.add(rt(7.35), whoosh(.6, .9, 2000, 400), .7, pan=0, largura=1)          # raio correndo pelo chão
    M.add(rt(7.62), whoosh(.45, .8, 300, 1800), .6, pan=KZ)
    for q, t0 in enumerate((7.9, 8.1)): M.add(rt(t0), bola_fogo(.35, 1.0), .9, pan=KZ*.6, largura=.4)
    for q, h in enumerate((8.15, 8.40)):
        M.add(rt(h), expl(1.6, .8, 20 + q), .9, pan=(-.2, .25)[q], largura=.9, rev=.3, chave=True); golpe(rt(h), .7, BR*.4, .5, 30 + q)
    # F: carga — riser, fogo crescendo, raio
    M.add(rt(9.4), fogo_lp(rt(11.0) - rt(9.4), 1.2, 7), .8, pan=KZ, largura=.8)
    M.add(rt(9.6), eletrico(rt(11.0) - rt(9.6), 120, 1.0), .55, pan=BR, largura=.8)
    M.add(rt(9.4), riser(rt(11.0) - rt(9.4), .9), .7, largura=1, rev=.2)
    M.add(rt(10.0), raio_estalo(2.2, 1.0, 9), 1.0, pan=BR, largura=.8, rev=.3, chave=True)
    for t0 in (10.3, 10.55): M.add(rt(t0), whoosh(.22, .8), .6, pan=0, largura=.8)
    # G: choque de feixes (centro, bem largo)
    d = rt(14.0) - rt(11.0)
    M.add(rt(11.0), expl(1.2, .8, 40), .9, largura=1, rev=.3, chave=True)
    M.add(rt(11.0), fogo_lp(d, 1.5, 8), .9, pan=KZ*.7, largura=1)
    M.add(rt(11.0), eletrico(d, 140, 1.2), .6, pan=BR*.7, largura=1)
    for i in range(14): M.add(rt(11.0) + i*d/14 + .05*np.sin(i*7), click(.7, i), .5, pan=np.sin(i*2.1)*.6)
    M.add(rt(11.0), riser(d, 1.0, 41), .8, largura=1, rev=.2)
    M.add(rt(14.0) - .35, reverso(.35, 1.2), .9, largura=1)
    M.add(rt(14.0), expl(3.0, 1.6, 42), 1.2, largura=1, rev=.45, chave=True); M.add(rt(14.0), raio_estalo(2.0, .8, 43), .7, largura=1)
    M.add(rt(14.0) + .5, silencio_tinido(1.6), 1.0)
    M.add(rt(14.15), desmorona(.9), .8, largura=1, rev=.35)                     # pedras do choque despencando
    M.add(rt(6.15), amostra("262118", None, 0, .7), .6, pan=KZ*.5, rev=.25)        # chão racha sob o golpe
    M.add(rt(7.35), amostra("391919", 1.6, 2, .6), .5, pan=BR*.3, rev=.25)
    # H/I: manopla roxa, soco no Bruno, coluna desaba
    M.add(rt(14.4), eletrico(.8, 180, .8), .5, largura=.6); M.add(rt(14.75), fogo_sopro(.7, 1.0, 44), .8, largura=.8)
    M.add(rt(15.4), whoosh(.35, 1.3, 300, 5000), .9, pan=KZ*.5, largura=.6)
    golpe(rt(15.6), 1.4, BR*.4, 1.6, 45); M.add(rt(15.6), expl(2.0, 1.2, 46), 1.0, pan=BR*.4, largura=1, rev=.4)
    M.add(rt(16.1), expl(2.4, 1.0, 47), 1.0, pan=BR*.7, largura=1, rev=.45, chave=True)
    M.add(rt(16.1), desmorona(1.0), 1.0, pan=BR*.7, largura=1, rev=.45)          # coluna desaba
    M.add(rt(16.6), amostra("391919", None, 3, .8, tom=.7), .8, pan=BR*.8, largura=.8, rev=.5)
    for i in range(10): M.add(rt(16.15) + i*.085, click(.6, 60 + i), .7, pan=BR*.7 + .1*np.sin(i))
    # J/K: calmaria, martelo treme e volta, carga final
    M.add(rt(18.3), eletrico(1.2, 60, .8), .6, pan=BR, largura=.4)
    M.add(rt(19.0), whoosh(.6, 1.4, 250, 3000), 1.0, pan=BR*.8, largura=.8)
    M.add(rt(19.5), click(1.2), .8, pan=BR); M.add(rt(19.5), sub_drop(.6, 90, 40), .8, pan=BR)
    M.add(rt(19.8), raio_estalo(2.4, 1.1, 50), 1.1, pan=BR*.5, largura=1, rev=.4, chave=True)
    M.add(rt(20.45), fogo_sopro(1.2, 1.3, 51), 1.0, pan=KZ*.6, largura=1, rev=.3)
    M.add(rt(21.0), riser(rt(21.55) - rt(21.0), 1.2, 52), .9, largura=1)
    M.add(rt(21.58), sub_drop(1.5, 70, 25, 1.3), 1.0, chave=True); M.add(rt(21.58), trovao(3, 1.0), 1.0, largura=1, rev=.5)
    # música: 140 bpm, ré menor — taikos, caixa, ostinato grave, metais nos acentos
    b = 60/140; D = [73.4, 73.4, 87.3, 73.4, 110.0, 73.4, 98.0, 87.3]
    for a0, a1 in ((3.0, 9.2), (11.0, 14.0), (19.5, 21.55)):
        t0 = rt(a0); fim = rt(a1)
        while t0 < fim:
            M.add(t0, taiko(1.0, 58), .55, pan=-.2, rev=.25, pista="mus"); M.add(t0 + b*.75, taiko(.5, 72), .35, pan=.25, rev=.25, pista="mus")
            M.add(t0 + b*1.5, taiko(.7, 64), .45, pan=-.1, rev=.25, pista="mus"); M.add(t0 + b, caixa(.6), .3, pan=.15, rev=.3, pista="mus")
            t0 += b*2
        n = int((fim - rt(a0))/(b/4))
        M.add(rt(a0), ostinato(D, b/4, n), .55, largura=.6, rev=.15, pista="mus")
    for t0, f in ((rt(3.0), 146.8), (rt(6.15), 174.6), (rt(11.0), 146.8), (rt(19.5), 220.0), (rt(20.45), 293.7)):
        M.add(t0, metal(f, .9), .5, largura=.8, rev=.35, pista="mus")
    M.add(rt(17.0), pad([73.4, 110, 146.8, 174.6], rt(19.0) - rt(17.0)), .7, largura=1, rev=.5, pista="mus")
    # gancho: três golpes secos nos cortes, depois silêncio no preto
    _add(0.0, impacto(1.0, 1.2, 1), 1.0, pan=-.2, chave=True); _add(0.0, raio_estalo(.3, .8, 3), .7, largura=.8)
    _add(.3, fogo_sopro(.3, 1.0, 2), .9, largura=1); _add(.3, eletrico(.3, 140, 1.0), .6, largura=1)
    _add(.6, impacto(1.2, 1.5, 2), 1.1, pan=.2, chave=True); _add(.6, expl(.3, .9, 46), .9, largura=1)
    gravar(saida, M.final())

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[1] + ".wav"; som(wav); FILME.render(sys.argv[1], audio=wav)
