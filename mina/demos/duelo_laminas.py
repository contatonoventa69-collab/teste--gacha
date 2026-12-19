"""DUELO DE LÂMINAS — curta de ação ~23 s, 9:16, estilo traço grosso, sem narração.

Feito plano a plano, como cena de anime: cada plano tem uma câmera própria e com intenção.
  A  macro: a lâmina sai da bainha, a câmera corre junto, brilho varrendo o aço, "shing".
  B  tela dividida na diagonal: os olhos dos dois (painéis entram deslizando, faixa ao vento).
  C  investida: câmera acompanha um, chicoteia para o outro, abre e dá o 1º soco de zoom no choque.
  D  macro das lâminas cruzadas raspando: faíscas contínuas, rostos desfocados atrás, câmera girando.
  E  combo de 5 golpes: corte seco a cada choque, ângulo holandês alternado, rastros, faíscas.
  F  desvio em câmera lenta: a lâmina passa a um dedo do rosto, câmera girando em volta.
  G  contra-ataque: a espada de Bruno voa; a câmera sobe com ela até a lua; ele salta e pega no ar.
  H  golpe de cima: câmera desce junto, 2º soco de zoom, quadro de impacto invertido, chão racha.
  I  macro: a rachadura corre pela lâmina de Kenzo.
  J  silêncio, vento… e o corte de passagem (os dois se cruzam num clarão).
  K  a lâmina de Bruno escorrega em duas; ele ri.   L  macro: a espada volta à bainha. clique.
Uso: python demos/duelo_laminas.py saida.mp4 | still T saida.png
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
def eback(u):
    u = clamp(u); c = 1.9; return 1 + (c + 1)*(u - 1)**3 + c*(u - 1)**2
def eo4(u): u = clamp(u); return 1 - (1 - u)**4

# ================================================================== tempo (hit-stop e câmera lenta)
CHOQ = [4.15, 6.35, 6.80, 7.20, 7.55, 8.10, 10.90, 12.55]
TEMPO = CO.Tempo(congelas=[(4.15, 5), (6.35, 2), (6.80, 2), (7.20, 2), (7.55, 2), (8.10, 3), (10.90, 3), (12.55, 6), (16.58, 5)],
                 lentos=[(9.30, 9.82, .28)], fim=40)
rt = TEMPO.real
END_A = 20.7
DUR = round(rt(END_A), 3)

# ================================================================== coreografia (chaves que herdam a anterior)
CAMPOS = ("hx", "sink", "bend", "nod", "ga", "gr", "sa", "jy", "f0", "f1", "f0y", "f1y")
def chaves(lista):
    out, cur = [], dict(hx=-200, sink=8, bend=6, nod=0, ga=55, gr=52, sa=130, jy=0, f0=None, f1=None, f0y=0, f1y=0)
    for t, e, kw in lista:
        if "hx" in kw and "f0" not in kw: kw = dict(kw, f0=None, f1=None)
        cur = dict(cur, **kw); out.append((t, e, dict(cur)))
    return out
EAS = dict(s=eio, o=eo4, i=ein, b=eback, l=lambda u: clamp(u), r=lambda u: clamp(u), h=lambda u: float(u >= 1))
GUARDA = dict(ga=55, gr=52, sa=130)
ATRAS_ALTO = dict(ga=200, gr=46, sa=228)
CORRE = dict(ga=330, gr=60, sa=250, bend=24, sink=10)

KZ = chaves([
    (0.0, "h", dict(hx=-900, **CORRE)), (2.6, "h", {}), (3.95, "r", dict(hx=-165)),
    (4.05, "o", dict(hx=-135, sink=18, bend=12, ga=330, gr=66, sa=292)),
    (4.15, "o", dict(hx=-108, sink=24, bend=8, ga=96, gr=64, sa=116, f0=-175, f1=-60)),
    (4.45, "s", dict(sink=22, bend=14, ga=94, gr=60, sa=114, f0=-175, f1=-60)),
    (5.95, "s", dict(hx=-112, f0=-178, f1=-62)),
    (6.10, "o", dict(hx=-185, sink=10, bend=4, **GUARDA)),
    (6.25, "o", dict(hx=-160, ga=140, gr=55, sa=100, sink=12)),
    (6.35, "o", dict(hx=-150, sink=20, ga=150, gr=58, sa=98)),
    (6.58, "o", dict(hx=-170, sink=8, bend=-4, **ATRAS_ALTO)),
    (6.80, "o", dict(hx=-118, sink=24, bend=18, ga=82, gr=66, sa=78, f0=-200, f1=-70)),
    (7.04, "s", dict(hx=-155, sink=14, bend=6, ga=60, gr=55, sa=32)),
    (7.20, "o", dict(sink=22, ga=55, gr=58, sa=26)),
    (7.40, "o", dict(hx=-180, sink=12, bend=0, ga=300, gr=40, sa=95)),
    (7.55, "o", dict(hx=-110, sink=20, bend=20, ga=92, gr=70, sa=92, f0=-200, f1=-60)),
    (7.85, "o", dict(hx=-168, sink=6, bend=-6, **ATRAS_ALTO)),
    (8.10, "o", dict(hx=-118, sink=22, bend=10, ga=110, gr=66, sa=122, f0=-190, f1=-70)),
    (8.50, "s", dict(hx=-112, sink=24, bend=14, ga=106, gr=62, sa=120, f0=-185, f1=-65)),
    (8.75, "o", dict(hx=-200, sink=10, bend=4, **GUARDA)),
    (9.20, "s", dict(hx=-195, sink=12)),
    (9.42, "o", dict(hx=-215, sink=24, bend=-30, nod=-8, ga=330, gr=60, sa=300)),
    (9.85, "s", dict(hx=-218, sink=26, bend=-32)),
    (10.40, "s", dict(hx=-190, sink=20, bend=10, nod=0, ga=338, gr=64, sa=296)),
    (10.75, "h", {}),
    (10.90, "o", dict(hx=-130, sink=22, bend=12, ga=150, gr=68, sa=166, f0=-210, f1=-80)),
    (11.40, "s", dict(nod=-28, sink=16, bend=0)),
    (12.15, "s", dict(hx=-150, nod=-20, ga=165, gr=60, sa=95, sink=10)),
    (12.55, "o", dict(sink=36, bend=4, nod=-8, ga=168, gr=50, sa=92, f0=-215, f1=-85)),
    (13.30, "s", dict(sink=32, f0=-215, f1=-85)),
    (13.60, "o", dict(sink=12, nod=0, ga=150, gr=60, sa=100, f0=-215, f1=-85)),
    (13.90, "s", dict(hx=-200, **GUARDA)),
    (15.30, "h", dict(hx=-390, sink=24, bend=14, ga=338, gr=60, sa=288)),
    (16.20, "s", dict(sink=32, bend=22)),
    (16.45, "h", {}),
    (16.58, "l", dict(hx=240, sink=34, bend=24, ga=95, gr=70, sa=96, f0=120, f1=290)),
    (16.66, "o", dict(hx=252, f0=120, f1=295)),
    (18.30, "h", {}),
    (18.80, "s", dict(hx=250, sink=6, bend=2, ga=30, gr=55, sa=40, f0=220, f1=280)),
])
BR = chaves([
    (0.0, "h", dict(hx=-900, **CORRE)), (2.6, "h", {}), (3.95, "r", dict(hx=-165)),
    (4.05, "o", dict(hx=-135, sink=10, bend=0, **ATRAS_ALTO)),
    (4.15, "o", dict(hx=-108, sink=22, bend=10, ga=100, gr=64, sa=102, f0=-175, f1=-60)),
    (4.45, "s", dict(sink=22, bend=16, ga=98, gr=60, sa=104, f0=-175, f1=-60)),
    (5.95, "s", dict(hx=-112, f0=-178, f1=-62)),
    (6.10, "o", dict(hx=-185, sink=10, bend=4, **GUARDA)),
    (6.18, "o", dict(hx=-180, sink=6, bend=-6, ga=200, gr=46, sa=225)),
    (6.35, "o", dict(hx=-122, sink=20, bend=16, ga=108, gr=68, sa=72, f0=-200, f1=-70)),
    (6.62, "s", dict(hx=-150, sink=10, ga=110, gr=55, sa=125)),
    (6.80, "o", dict(sink=18, ga=114, gr=56, sa=130)),
    (7.00, "o", dict(hx=-165, sink=14, ga=320, gr=55, sa=262)),
    (7.20, "o", dict(hx=-118, sink=30, bend=26, ga=62, gr=66, sa=48, f0=-200, f1=-60)),
    (7.44, "s", dict(hx=-150, sink=12, bend=6, ga=80, gr=55, sa=140)),
    (7.55, "o", dict(ga=70, gr=55, sa=152)),
    (7.85, "o", dict(hx=-168, sink=6, bend=-6, **ATRAS_ALTO)),
    (8.10, "o", dict(hx=-118, sink=22, bend=10, ga=110, gr=66, sa=118, f0=-190, f1=-70)),
    (8.50, "s", dict(hx=-112, sink=24, bend=14, ga=106, gr=62, sa=116, f0=-185, f1=-65)),
    (8.75, "o", dict(hx=-200, sink=10, bend=4, **GUARDA)),
    (9.12, "s", dict(hx=-190, sink=8, bend=-4, ga=290, gr=50, sa=268)),
    (9.42, "l", dict(hx=-95, sink=20, bend=16, ga=128, gr=70, sa=92, f0=-170, f1=-40)),
    (9.80, "o", dict(hx=-80, sink=22, bend=20, ga=60, gr=66, sa=40, f0=-170, f1=-30)),
    (10.40, "s", dict(hx=-150, sink=12, bend=6, ga=70, gr=55, sa=120)),
    (10.75, "s", dict(hx=-140, ga=75, gr=56, sa=125)),
    (10.90, "o", dict(hx=-160, bend=-12, nod=-10, ga=160, gr=62, sa=170)),
    (11.30, "s", dict(nod=-30, bend=-4)),
    (11.45, "s", dict(sink=34, bend=16, ga=330, gr=55, sa=300)),
    (11.55, "o", dict(sink=0, jy=70, bend=4)),
    (12.00, "o", dict(jy=1100, nod=-22, ga=176, gr=70, sa=178, f0y=-34, f1y=-18)),
    (12.22, "s", dict(jy=1020, nod=0, bend=-8, **ATRAS_ALTO)),
    (12.55, "i", dict(hx=-118, jy=0, sink=24, bend=18, ga=112, gr=66, sa=64, f0y=0, f1y=0, f0=-200, f1=-75)),
    (13.30, "s", dict(sink=26, f0=-200, f1=-75)),
    (13.45, "o", dict(hx=-160, jy=150, sink=4, bend=-10, ga=80, gr=55, sa=150)),
    (13.85, "i", dict(hx=-430, jy=0, sink=14, bend=4, **GUARDA)),
    (15.30, "h", dict(hx=-390, sink=24, bend=14, ga=338, gr=60, sa=288)),
    (16.20, "s", dict(sink=30, bend=20)),
    (16.45, "h", {}),
    (16.58, "l", dict(hx=240, sink=34, bend=24, ga=95, gr=70, sa=96, f0=120, f1=290)),
    (16.66, "o", dict(hx=252, f0=120, f1=295)),
    (17.95, "s", dict(nod=24, bend=8, ga=60, gr=60, sa=100)),
    (18.60, "s", dict(nod=-6, bend=-6, sink=12)),
])
EXPR = {"kenzo": [(0, "determinado"), (4.0, "grito"), (4.3, "furioso"), (6.0, "determinado"), (6.7, "grito"), (6.95, "determinado"),
                  (9.3, "surpreso"), (10.4, "furioso"), (11.0, "determinado"), (12.5, "grito"), (13.7, "determinado"),
                  (13.95, "serio"), (16.4, "furioso"), (16.7, "serio"), (18.9, "sorrindo")],
        "bruno": [(0, "furioso"), (4.3, "grito"), (6.0, "determinado"), (6.25, "grito"), (6.5, "determinado"), (9.3, "grito"),
                  (10.9, "choque"), (11.4, "determinado"), (11.9, "furioso"), (12.4, "grito"), (13.7, "determinado"),
                  (13.95, "serio"), (16.4, "furioso"), (16.7, "serio"), (17.95, "surpreso"), (18.6, "feliz")]}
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
                if va is None or vb is None: out[c] = vb if u > .5 else va
                else: out[c] = mix(va, vb, w)
            return out, ((ta, tb, a["hx"], b["hx"]) if e == "r" else None)
    return dict(KS[-1][2]), None

def pose(kind, ta):
    KS = KZ if kind == "kenzo" else BR
    v, corre = chave_em(KS, ta)
    fase = 0.0 if kind == "kenzo" else 1.3
    v["sink"] += 1.6*math.sin(2.3*ta + fase); v["sa"] += 2.2*math.sin(6.1*ta + fase)*(v["jy"] < 5)
    vp, _ = chave_em(KS, ta - .05); vel = (v["hx"] - vp["hx"])/.05
    off = -44*RG.step(v["hx"], -620, -420)*(1 - RG.step(v["hx"], -80, 60))
    v["hx"] += off
    for c in ("f0", "f1"):
        if v[c] is not None: v[c] += off
    hx = v["hx"]; jy = v["jy"]
    if corre:   # corrida: pé de apoio parado no mundo (passada = 76 u por meia volta)
        t0, t1, x0, x1 = corre; ph = (hx - x0)/76*math.pi
        feet = [(hx - 38*math.cos(ph), -max(0, math.sin(ph))*32, -18*max(0, math.sin(ph))),
                (hx - 38*math.cos(ph + math.pi), -max(0, math.sin(ph + math.pi))*32, -18*max(0, math.sin(ph + math.pi)))]
        v["sink"] += 6*abs(math.sin(ph))
    else:
        f0 = v["f0"] if v["f0"] is not None else hx - 36
        f1 = v["f1"] if v["f1"] is not None else hx + 32
        feet = [(f0, v["f0y"], -20 if v["f0y"] < -3 else 0), (f1, v["f1y"], -20 if v["f1y"] < -3 else 0)]
    h = RG.altura(hx, feet, 121.45 - v["sink"])
    hip = (hx, -h)
    nod = v["nod"] - clamp(vel/900, -1, 1)*10
    sh = RG.to(hip, RG.TORSO - 6, 180 - v["bend"])
    grip = RG.to(sh, v["gr"], v["ga"])
    grip2 = RG.to(grip, 15, v["sa"] + 180)
    p = RG.montar(hip, v["bend"], nod, feet, None, None, mao_near=grip, mao_far=grip2)
    if jy:   # salto: tudo sobe junto
        def up(q): return (q[0], q[1] - jy)
        p = dict(p, hip=up(p["hip"]), neck=up(p["neck"]), head=up(p["head"]), feet=[(x, y - jy, a) for x, y, a in p["feet"]],
                 knees=[up(q) for q in p["knees"]], near=[up(q) for q in p["near"]], far=[up(q) for q in p["far"]])
    p["sa"] = v["sa"]; p["grip"] = p["near"][2]; p["mola"] = clamp(vel/40, -20, 20); p["jy"] = jy
    return p

FACE = {"kenzo": 1, "bruno": -1}
def mundo(kind, q): return (FACE[kind]*K*q[0], FLOOR + K*q[1])

# ================================================================== espada (unidades u)
LB = 132
def lamina_pts(G, sa, L=LB):
    tsuba = RG.to(G, 9, sa); tip = RG.to(tsuba, L, sa); pomo = RG.to(G, 24, sa + 180)
    return pomo, tsuba, tip

def katana_u(G, sa, kind, racha=0.0, corte=None):
    pomo, ts, tip = lamina_pts(G, sa)
    a = math.radians(sa); d = (math.sin(a), math.cos(a)); n = (-d[1], d[0]); w = 7.2
    Lb = LB if corte is None else LB*corte
    def P(s, o): return (ts[0] + d[0]*s + n[0]*o, ts[1] + d[1]*s + n[1]*o)
    if corte is None:
        pts = [P(0, -w), P(LB - 16, -w), P(LB, -1.5), P(LB - 8, w*.9), P(0, w)]
    else:
        pts = [P(0, -w), P(Lb + 5, -w), P(Lb - 5, w), P(0, w)]
    pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    gume = " ".join(f"{x:.1f},{y:.1f}" for x, y in [P(0, 0), P(min(Lb, LB - 14), 0)] + ([P(LB - 2, -1)] if corte is None else []) + [pts[-2], pts[-1]])
    cab = "#EDEDED" if kind == "kenzo" else "#C8303A"
    o = TR._linha([pomo, ts], 11.5) + TR._linha([RG.to(pomo, 3, sa), RG.to(ts, -3, sa)], 5, cab)
    for i in range(1, 4):
        c = RG.to(pomo, 6*i, sa); o += TR._linha([(c[0] + n[0]*4, c[1] + n[1]*4), (c[0] - n[0]*4, c[1] - n[1]*4)], 2.2, TINTA)
    o += f'<polygon points="{pp}" fill="#C9D2DC"/><polygon points="{gume}" fill="#F4F8FB"/>'
    if racha > 0:
        r = random.Random(5); pts2 = []; m = int(2 + 10*racha)
        for i in range(m):
            s = 22 + i*8.5; pts2.append(P(s, r.uniform(-w*.7, w*.7)))
        o += TR._linha(pts2, 1.8)
    o += f'<polygon points="{pp}" fill="none" stroke="{TINTA}" stroke-width="3.6" stroke-linejoin="round"/>'
    t1, t2 = P(0, -15), P(0, 15)
    o += TR._linha([t1, t2], 9) + TR._linha([P(0, -12), P(0, 12)], 3.2, "#C9A040")
    return o

# ================================================================== personagem completo
def boneco(kind, ta, lamina=True, racha=0.0, corte=None, branco=False):
    p = pose(kind, ta); f = FACE[kind]
    ex = expr(kind, ta); pisc = (ta % 3.1) < .08
    o = ""
    far, near = p["far"], p["near"]
    o += TR._linha(far, RG.LW) + f'<circle cx="{far[2][0]:.1f}" cy="{far[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    for j in (0, 1):
        fx_, fy_, fa = p["feet"][j]
        o += TR._linha([p["hip"], p["knees"][j], (fx_, fy_)], RG.LW) + RG._sapato(fx_, fy_, fa)
    o += TR._linha([p["hip"], p["neck"]], RG.LW)
    hx, hy = p["head"]; k = RG.CAB_R/TR.R_CAB
    o += (f'<g transform="translate({hx:.2f},{hy:.2f}) rotate({p["head_rot"]:.1f}) scale({k:.4f}) translate(-205,-222)">'
          + TR._cabeca(kind, 205, 222, "lado", ex, pisc, p["mola"]) + '</g>')
    if lamina: o += katana_u(p["grip"], p["sa"], kind, racha, corte)
    o += TR._linha(near, RG.LW) + f'<circle cx="{near[2][0]:.1f}" cy="{near[2][1]:.1f}" r="11.5" fill="{TINTA}"/>'
    sx = f*K*p["hip"][0]; ss = 1/(1 + p["jy"]/250)
    sombra = f'<ellipse cx="{sx:.0f}" cy="{FLOOR + 6}" rx="{110*ss:.0f}" ry="{16*ss:.0f}" fill="#000" opacity="{.35*ss:.2f}"/>'
    filt = ' filter="url(#branco)"' if branco else ""
    return sombra + f'<g transform="translate(0,{FLOOR}) scale({f*K},{K})"{filt}>{o}</g>', p

def lamina_mundo(kind, ta):
    p = pose(kind, ta); _, ts, tip = lamina_pts(p["grip"], p["sa"])
    return mundo(kind, ts), mundo(kind, tip)

def rastro(kind, ta, n=7, dt=.014, cor="#FFFFFF"):
    """smear: faixa entre as posições anteriores da lâmina (só quando ela anda rápido)."""
    a = [lamina_mundo(kind, ta - i*dt) for i in range(n)]
    v = math.hypot(a[0][1][0] - a[1][1][0], a[0][1][1] - a[1][1][1])/dt
    if v < 1400: return ""
    op = min(.75, (v - 1400)/3500)
    pts = [q[1] for q in a] + [q[0] for q in reversed(a)]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z"
    return f'<path d="{d}" fill="{cor}" opacity="{op:.2f}"/>' + \
           f'<path d="M{" L".join(f"{x:.0f} {y:.0f}" for x, y in [q[1] for q in a])}" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="{op:.2f}" stroke-linecap="round"/>'

def cruza(ta):
    """ponto mais próximo entre as duas lâminas (mundo) — onde saem as faíscas."""
    (a0, a1), (b0, b1) = lamina_mundo("kenzo", ta), lamina_mundo("bruno", ta)
    best = None
    for i in range(13):
        p = (mix(a0[0], a1[0], i/12), mix(a0[1], a1[1], i/12))
        for j in range(13):
            q = (mix(b0[0], b1[0], j/12), mix(b0[1], b1[1], j/12)); d = math.hypot(p[0] - q[0], p[1] - q[1])
            if best is None or d < best[0]: best = (d, ((p[0] + q[0])/2, (p[1] + q[1])/2))
    return best[1]

# ================================================================== câmera com giro, mão e paralaxe
class Cam:
    def __init__(self, fn, tremores=(), punch=(), mao=5.0):
        self.fn, self.tr, self.punch, self.mao = fn, list(tremores), list(punch), mao
    def estado(self, t):
        cx, cy, z, rol = self.fn(TEMPO(t), t)
        for t0, a in self.punch:
            if t >= t0: z *= 1 + a*math.exp(-(t - t0)*5.5)*min(1, (t - t0)*40)
        m = self.mao/z
        cx += m*(math.sin(1.3*t) + .5*math.sin(3.1*t + 1)); cy += m*(math.sin(1.7*t + 2) + .5*math.sin(2.6*t))
        rol += .25*self.mao/5*math.sin(.9*t)
        for t0, f in self.tr:
            if t0 <= t < t0 + .5:
                a = f*math.exp(-8*(t - t0)); cx += a*math.sin(97*t); cy += a*math.cos(71*t); rol += a*.03*math.sin(53*t)
        return cx, cy, z, rol
    def __call__(self, t): return self.estado(t)[:3]
    def g(self, t, corpo, prof=1.0):
        cx, cy, z, rol = self.estado(t)
        return f'<g transform="translate({W/2},{H/2}) rotate({rol:.2f}) scale({z:.4f}) translate({-cx:.2f},{-cy:.2f})">{corpo}</g>'
    def paral(self, t, corpo, d):
        """camada com profundidade d (0 = presa à tela, 1 = mundo) dentro de algo já transformado por g()."""
        cx, cy, z, rol = self.estado(t)
        zd = 1 + (z - 1)*d; cxd = W/2 + (cx - W/2)*d; cyd = H/2 + (cy - H/2)*d
        inv = f'translate({cx:.2f},{cy:.2f}) scale({1/z:.5f}) rotate({-rol:.2f}) translate({-W/2},{-H/2})'
        fw = f'translate({W/2},{H/2}) rotate({rol:.2f}) scale({zd:.4f}) translate({-cxd:.2f},{-cyd:.2f})'
        return f'<g transform="{inv}"><g transform="{fw}">{corpo}</g></g>'

def cy_chao(z, tela=1080): return FLOOR - (tela - H/2)/z

# ================================================================== cenário: crepúsculo com lua, montanhas, platô de pedra
def _serra(base, alt, passo, cor, seed, x0=-4000, x1=5000):
    r = random.Random(seed); pts = [(x0, base + 3000), (x0, base)]; x = x0
    while x < x1:
        x += passo*(.5 + r.random()*.8); pts.append((x, base - alt*(.4 + r.random()*.6)))
        x += passo*(.4 + r.random()*.5); pts.append((x, base - alt*(.05 + r.random()*.3)))
    pts.append((x1, base + 3000))
    return f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="{cor}"/>'
SERRA1 = _serra(1080, 520, 300, "#4A3858", 3)
SERRA2 = _serra(1160, 380, 220, "#33283F", 9)
def _pinheiros(base, seed, cor):
    r = random.Random(seed); o = ""; x = -4000
    while x < 5000:
        h = r.uniform(120, 260); w = h*.42
        o += f'<polygon points="{x:.0f},{base} {x + w/2:.0f},{base - h:.0f} {x + w:.0f},{base}" fill="{cor}"/>'
        x += r.uniform(40, 110)
    return o + f'<rect x="-4000" y="{base}" width="9000" height="3000" fill="{cor}"/>'
PINHOS = _pinheiros(1330, 4, "#231B2C")
def _chao():
    r = random.Random(2); o = f'<rect x="-6000" y="{FLOOR}" width="12000" height="4000" fill="#3B3349"/>'
    o += f'<rect x="-6000" y="{FLOOR}" width="12000" height="14" fill="#6E6280"/>'
    for i in range(70):
        x = r.uniform(-4000, 4000); y = FLOOR + r.uniform(40, 900); L = r.uniform(60, 260)
        o += f'<path d="M{x:.0f} {y:.0f} l{L:.0f} {r.uniform(-8, 8):.0f}" stroke="#2C2538" stroke-width="{r.uniform(5, 10):.0f}" stroke-linecap="round"/>'
    return o
CHAO = _chao()
CEU = ('<defs><linearGradient id="ceuD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140F24"/>'
       '<stop offset=".55" stop-color="#3A2650"/><stop offset=".8" stop-color="#9A4A5E"/><stop offset="1" stop-color="#E8865E"/></linearGradient>'
       '<filter id="branco"><feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter>'
       '<filter id="preto"><feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0"/></filter></defs>')
def _estrelas():
    r = random.Random(8); return "".join(f'<circle cx="{r.uniform(-800, 1900):.0f}" cy="{r.uniform(-2600, 900):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#FFF" opacity="{r.uniform(.3, .9):.2f}"/>' for _ in range(160))
ESTRELAS = _estrelas()
LUA = (f'<circle cx="351" cy="274" r="420" fill="#F6E7C8" opacity=".06"/><circle cx="351" cy="274" r="300" fill="#F6E7C8" opacity=".10"/>'
       f'<circle cx="351" cy="274" r="210" fill="#F8EED8"/><circle cx="300" cy="230" r="40" fill="#E8DCC0"/><circle cx="420" cy="330" r="28" fill="#E8DCC0"/>'
       f'<circle cx="351" cy="274" r="210" fill="none" stroke="{TINTA}" stroke-width="10"/>')

def fundo_mundo(cam, tr, extra_chao=""):
    o = cam.paral(tr, f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuD)"/>', 0.0)
    o += cam.paral(tr, ESTRELAS, .12)
    o += cam.paral(tr, LUA, .35)
    o += cam.paral(tr, SERRA1, .3) + cam.paral(tr, SERRA2, .5) + cam.paral(tr, PINHOS, .75)
    o += CHAO + extra_chao
    return CEU + o

def brasas(tr, n=26, seed=3, k=1.0):
    """cinzas/brasas em primeiro plano (tela), sempre em movimento."""
    r = random.Random(seed); o = ""
    for i in range(n):
        x0, y0, v = r.uniform(0, 1400), r.uniform(0, 2200), r.uniform(60, 220); s = r.uniform(3, 9)
        x = (x0 - v*tr*1.6) % 1400 - 160; y = (y0 - v*tr*.6 + 40*math.sin(tr*2 + i)) % 2200 - 140
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="#FFB070" opacity="{.55*k:.2f}"/>'
    return o

# ================================================================== efeitos de impacto
def faiscas_em(p, age, n=30, seed=3, vel=1300, k=1.0):
    return FX.faiscas(p[0], p[1], age, n=n, seed=seed, cor="#FFE08A", vel=vel*k, g=1700, dur=.55) + \
           FX.faiscas(p[0], p[1], age, n=n//2, seed=seed + 7, cor="#FFFFFF", vel=vel*.7*k, g=1500, dur=.4)
def anel(p, age, r1=520, dur=.4, w=26):
    if not 0 <= age < dur: return ""
    u = eout(age/dur); return f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{30 + r1*u:.0f}" fill="none" stroke="#FFF" stroke-width="{w*(1 - u):.1f}" opacity="{1 - u:.2f}"/>'
def estrela(p, age, s=1.0, dur=.22):
    if not 0 <= age < dur: return ""
    u = age/dur; r = (120 + 380*u)*s; o = ""
    for i in range(4):
        a = i*math.pi/2 + .3
        o += (f'<polygon points="{p[0]:.0f},{p[1]:.0f} {p[0] + math.cos(a + .08)*r*.12:.0f},{p[1] + math.sin(a + .08)*r*.12:.0f} '
              f'{p[0] + math.cos(a)*r:.0f},{p[1] + math.sin(a)*r:.0f} {p[0] + math.cos(a - .08)*r*.12:.0f},{p[1] + math.sin(a - .08)*r*.12:.0f}" fill="#FFF" opacity="{1 - u:.2f}"/>')
    return o + f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{60*s*(1 - u):.0f}" fill="#FFF"/>'

def linhas_foco(cx, cy, tr, k, cor="#FFFFFF"): return FX.linhas_velocidade(cx, cy, tr, k=k*.55, cor=cor, n=40, r0=520)
def linhas_horiz(tr, k, dirx=1, cor="#FFFFFF"):
    if k <= 0: return ""
    r = random.Random(int(tr*30)); o = ""
    for i in range(26):
        y = r.uniform(80, 1840); L = r.uniform(300, 900); x = r.uniform(-200, 1280)
        o += f'<rect x="{x:.0f}" y="{y:.0f}" width="{L:.0f}" height="{r.uniform(3, 10):.0f}" fill="{cor}" opacity="{.5*k:.2f}"/>'
    return o

# ================================================================== macros (tela) — lâmina grande
def lamina_macro(x, y, ang, L, w, kind, cid, brilho=None, racha=0.0, ponta=True, cabo=True):
    """lâmina vista de perto, desenhada em px de tela: (x,y) = guarda; ang em graus (0 = direita)."""
    a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0])
    def P(s, o): return (x + d[0]*s + n[0]*o, y + d[1]*s + n[1]*o)
    pts = [P(0, -w), P(L - w*2.4 if ponta else L, -w), P(L, -w*.1 if ponta else -w)] + ([P(L - w*1.2, w*.9)] if ponta else [P(L, w)]) + [P(0, w)]
    pp = " ".join(f"{a_:.0f},{b_:.0f}" for a_, b_ in pts)
    o = f'<defs><clipPath id="{cid}"><polygon points="{pp}"/></clipPath></defs>'
    o += f'<polygon points="{pp}" fill="#BCC6D2"/>'
    o += f'<g clip-path="url(#{cid})">'
    o += f'<polygon points="{" ".join(f"{a_:.0f},{b_:.0f}" for a_, b_ in [P(0, -w*.15), P(L, -w*.15), P(L, w), P(0, w)])}" fill="#EEF3F8"/>'
    hm = "M" + " L".join(f"{a_:.0f} {b_:.0f}" for a_, b_ in [P(s, w*.35 + w*.12*math.sin(s/40)) for s in range(0, int(L), 18)])
    o += f'<path d="{hm}" fill="none" stroke="#FFFFFF" stroke-width="{w*.12:.0f}" opacity=".9"/>'
    o += f'<path d="M{P(0, -w*.15)[0]:.0f} {P(0, -w*.15)[1]:.0f} L{P(L, -w*.15)[0]:.0f} {P(L, -w*.15)[1]:.0f}" stroke="#8C98A6" stroke-width="{w*.06:.1f}"/>'
    if brilho is not None:
        s = brilho*L; q0, q1 = P(s - w*1.2, -w*2), P(s + w*.3, w*2); q2, q3 = P(s + w*1.6, w*2), P(s + w*.1, -w*2)
        o += f'<polygon points="{q0[0]:.0f},{q0[1]:.0f} {q1[0]:.0f},{q1[1]:.0f} {q2[0]:.0f},{q2[1]:.0f} {q3[0]:.0f},{q3[1]:.0f}" fill="#FFFFFF" opacity=".85"/>'
    if racha > 0:
        r = random.Random(11); pts2 = []; s = w*2.0
        while s < racha*L:
            pts2.append(P(s, r.uniform(-w*.75, w*.75))); s += r.uniform(w*.5, w*1.1)
        if len(pts2) > 1:
            o += TR._linha(pts2, w*.09) + TR._linha([(q[0] + 3, q[1] + 3) for q in pts2], w*.03, "#FFFFFF")
            for i in range(1, len(pts2) - 1, 3):
                q = pts2[i]; o += TR._linha([q, (q[0] + n[0]*w*.4 + d[0]*w*.3, q[1] + n[1]*w*.4 + d[1]*w*.3)], w*.05)
    o += '</g>'
    o += f'<polygon points="{pp}" fill="none" stroke="{TINTA}" stroke-width="{w*.16:.1f}" stroke-linejoin="round"/>'
    if cabo:
        t0, t1 = P(0, -w*2.1), P(0, w*2.1)
        o += TR._linha([t0, t1], w*.75) + TR._linha([P(0, -w*1.8), P(0, w*1.8)], w*.22, "#C9A040")
        h0, h1 = P(-w*.5, 0), P(-w*6.5, 0)
        o += TR._linha([h0, h1], w*1.5)
        cab = "#EDEDED" if kind == "kenzo" else "#C8303A"
        for i in range(6):
            c = P(-w*(1.2 + i), 0)
            o += f'<polygon points="{c[0] + d[0]*w*.4:.0f},{c[1] + d[1]*w*.4:.0f} {c[0] + n[0]*w*.45:.0f},{c[1] + n[1]*w*.45:.0f} {c[0] - d[0]*w*.4:.0f},{c[1] - d[1]*w*.4:.0f} {c[0] - n[0]*w*.45:.0f},{c[1] - n[1]*w*.45:.0f}" fill="{cab}"/>'
    return o

def bainha(x0, x1, y, h):
    o = f'<rect x="{x0:.0f}" y="{y - h/2:.0f}" width="{x1 - x0:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="#1E1A22"/>'
    o += f'<rect x="{x0 + 20:.0f}" y="{y - h*.32:.0f}" width="{x1 - x0 - 40:.0f}" height="{h*.1:.0f}" rx="4" fill="#5A5062" opacity=".8"/>'
    for i in range(3):
        cx = x0 + 120 + i*60; o += f'<rect x="{cx:.0f}" y="{y - h/2 - 6:.0f}" width="26" height="{h + 12:.0f}" rx="8" fill="#C8303A" stroke="{TINTA}" stroke-width="7"/>'
    o += f'<rect x="{x0 - 8:.0f}" y="{y - h/2 - 10:.0f}" width="34" height="{h + 20:.0f}" rx="8" fill="#C9A040" stroke="{TINTA}" stroke-width="8"/>'
    return o + f'<rect x="{x0:.0f}" y="{y - h/2:.0f}" width="{x1 - x0:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="none" stroke="{TINTA}" stroke-width="12"/>'

def bokeh(tr, seed, cores, n=22, blur=True):
    r = random.Random(seed); o = ""
    for i in range(n):
        x = (r.uniform(-200, 1300) - tr*r.uniform(20, 90)) % 1500 - 200; y = r.uniform(-100, 2000) + 30*math.sin(tr + i)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(30, 140):.0f}" fill="{r.choice(cores)}" opacity="{r.uniform(.12, .35):.2f}"/>'
    return o

def cabeca_tela(kind, cx, cy, r, ex, flip=False, mola=0.0, piscar=False):
    k = r/TR.R_CAB; s = -k if flip else k
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.4f},{k:.4f}) translate(-205,-222)">'
            + TR._cabeca(kind, 205, 222, "lado", ex, piscar, mola) + '</g>')

# ================================================================== planos
def P_ident(fn):  # câmera de tela (macros): cx,cy = 540,960 é identidade
    return fn

def macro_A(tr):
    ta = TEMPO(tr); u = eio(seg(ta, .1, 1.05)); tsx = mix(300, -1300, u)     # guarda corre para a esquerda
    fl = seg(ta, 1.05, 1.5)
    cam = Cam(lambda a, t: (mix(820, tsx + 520, eio(seg(a, 0, 1.1))) - 120*fl, 960 - 60*eout(fl), 1.0 + .06*seg(a, 0, 1.5), mix(-5, 3, seg(a, 0, 1.5))), mao=4)
    fundo = (f'<rect x="-2600" y="-600" width="5200" height="3200" fill="#1A1424"/>' +
             cam.paral(tr, f'<g filter="url(#blurB)">{bokeh(tr, 4, ["#E8865E", "#9A4A5E", "#F6E7C8"])}</g>', .3))
    defs = '<defs><filter id="blurB" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter></defs>'
    corpo = bainha(300, 2100, 1000, 150)
    if fl <= 0:
        corpo = lamina_macro(tsx, 1000, 0, 1700, 58, "kenzo", "mA", brilho=mix(-.2, 1.2, seg(ta, .3, 1.0))) + bainha(300, 2100, 1000, 150)
        corpo += f'<circle cx="{tsx - 220:.0f}" cy="{1000:.0f}" r="95" fill="{TINTA}"/>'      # mão no cabo
        fxs = FX.faiscas(300, 990, (ta % .25), n=10, seed=int(ta*4), cor="#FFE08A", vel=500, g=900, dur=.25) if .15 < ta < 1.0 else ""
    else:     # lâmina livre gira para cima, clarão na ponta
        ang = -mix(0, 62, eback(fl)); gx, gy = -1300 + 200*eout(fl), 1000 - 80*eout(fl)
        corpo += lamina_macro(gx, gy, ang, 1700, 58, "kenzo", "mA", brilho=mix(.2, 1.1, fl))
        corpo += f'<circle cx="{gx - 220*math.cos(math.radians(ang)):.0f}" cy="{gy - 220*math.sin(math.radians(ang)):.0f}" r="95" fill="{TINTA}"/>'
        tip = (gx + 1700*math.cos(math.radians(ang)), gy + 1700*math.sin(math.radians(ang)))
        fxs = estrela(tip, ta - 1.18, 1.3, .3)
    return dict(fundo=(26, 20, 36), chao=dict(y=6000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(defs + CEU, corpo)], fx=fxs,
                fx_tela=linhas_horiz(tr, .6*seg(ta, .2, .5)*(1 - seg(ta, .9, 1.05)), cor="#FFE4C8") + brasas(tr, 14, 5, .6),
                cam=cam, mb=2 if .2 < ta < 1.0 or 1.05 < ta < 1.3 else 1)

def split_B(tr):
    ta = TEMPO(tr); u1 = eout(seg(ta, 1.5, 1.72)); u2 = eout(seg(ta, 1.62, 1.86)); zz = 1 + .05*seg(ta, 1.5, 2.6)
    up = "0,0 1080,0 1080,800 0,1040"; dn = "0,1080 1080,840 1080,1920 0,1920"
    o = (f'<defs><clipPath id="pA"><polygon points="{up}"/></clipPath><clipPath id="pB"><polygon points="{dn}"/></clipPath>'
         f'<linearGradient id="gA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8865E"/><stop offset="1" stop-color="#5A2E58"/></linearGradient>'
         f'<linearGradient id="gB" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8303A"/><stop offset="1" stop-color="#2A1630"/></linearGradient></defs>')
    o += f'<rect width="1080" height="1920" fill="#0E0A14"/>'
    ka = f'<rect x="-200" y="-200" width="1500" height="1400" fill="url(#gA)"/>' + linhas_horiz(tr*.7, .35)
    ka += f'<g transform="translate(540,520) scale({zz:.3f}) translate(-540,-520)">' + cabeca_tela("kenzo", 345, 500, 650, "determinado", piscar=1.95 < ta < 2.02) + '</g>'
    kb = f'<rect x="-200" y="700" width="1500" height="1400" fill="url(#gB)"/>' + linhas_horiz(tr*.7 + 3, .35)
    kb += f'<g transform="translate(540,1400) scale({zz:.3f}) translate(-540,-1400)">' + cabeca_tela("bruno", 735, 1450, 650, "furioso", flip=True, mola=10*math.sin(tr*9)) + '</g>'
    o += f'<g clip-path="url(#pA)"><g transform="translate({-1100*(1 - u1):.0f},0)">{ka}</g></g>'
    o += f'<g clip-path="url(#pB)"><g transform="translate({1100*(1 - u2):.0f},0)">{kb}</g></g>'
    o += f'<polygon points="0,1040 1080,800 1080,840 0,1080" fill="#FFFFFF" opacity="{u2:.2f}"/>'
    o += brasas(tr, 18, 7, .7)
    cam = Cam(lambda a, t: (540, 960, 1.0, 0), mao=0)
    return dict(fundo=(14, 10, 20), chao=dict(y=6000, cor=(0, 0, 0)), corpos=[("", "")], fx_tela=o, cam=cam, bloom=0)

def mundo_plano(tr, cam, extra_fx="", impacto=None, rastros=True, laminas=None, chao_extra="", mb=1, tela=""):
    ta = TEMPO(tr); laminas = laminas or {}
    branco = impacto is not None
    ck, pk = boneco("kenzo", ta, **laminas.get("kenzo", {}), branco=branco)
    cb, pb_ = boneco("bruno", ta, **laminas.get("bruno", {}), branco=branco)
    fx = (rastro("kenzo", ta) + rastro("bruno", ta)) if rastros and not branco else ""
    fx += extra_fx
    if branco:   # quadro de impacto: fundo preto, silhuetas brancas
        cx, cy, z, rol = cam.estado(tr)
        fundo = CEU + f'<rect x="-6000" y="-6000" width="12000" height="12000" fill="#08060C"/>'
        return dict(fundo=(8, 6, 12), chao=dict(y=9000, cor=(8, 6, 12)), fundo_svg=fundo, corpos=[("", cb + ck)], fx=fx,
                    fx_tela=linhas_foco(impacto[0], impacto[1], tr, 1.0) + tela, cam=cam, bloom=.0, vinheta=.1, grao=.03, pes_y=[], luz=None)
    return dict(fundo=(30, 24, 40), chao=dict(y=9000, cor=(0, 0, 0)), fundo_svg=fundo_mundo(cam, tr, chao_extra),
                corpos=[("", cb + ck)], fx=fx, fx_tela=brasas(tr) + tela, cam=cam, luz=None, grade="neutro", bloom=.12,
                vinheta=.32, grao=.025, pes_y=[], mb=mb)

def hip_w(kind, ta): return mundo(kind, pose(kind, ta)["hip"])
def head_w(kind, ta): return mundo(kind, pose(kind, ta)["head"])

def cena_C(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        xk, xb = hip_w("kenzo", a)[0], hip_w("bruno", a)[0]
        z0 = .74; cy0 = cy_chao(z0)
        if a < 3.28: cx, z = xk + 300, z0
        elif a < 3.46: u = eio(seg(a, 3.28, 3.46)); cx, z = mix(xk + 300, xb - 300, u), z0
        elif a < 3.78: cx, z = xb - 300, z0
        else: u = eio(seg(a, 3.78, 4.08)); cx, z = mix(xb - 300, 0, u), mix(z0, .56, u)
        if a >= 4.15: z = .56 + .1*eout(seg(a, 4.15, 4.7))
        return cx, cy_chao(z) - 40, z, mix(0, 4, seg(a, 4.1, 4.7))
    tc = rt(4.15)
    cam = Cam(fn, tremores=[(tc, 30)], punch=[(tc, .32)], mao=4)
    p = cruza(4.15); age = tr - tc
    fx = faiscas_em(p, age, 40, k=1.3) + anel(p, age) + estrela(p, age, 1.2) + FX.poeira(hip_w("kenzo", ta)[0], FLOOR, ta - 4.15, n=10, s=1.6)
    fx += FX.poeira(hip_w("bruno", ta)[0], FLOOR, ta - 4.15, n=10, seed=8, s=1.6)
    for i in range(16):   # poeira dos passos na corrida
        tt = 2.65 + i*.09
        if tt < 3.95: fx += FX.poeira(hip_w("kenzo", tt)[0] - 40, FLOOR, ta - tt, n=3, seed=i, s=.8, dur=.5) + FX.poeira(hip_w("bruno", tt)[0] + 40, FLOOR, ta - tt, n=3, seed=i + 40, s=.8, dur=.5)
    imp = p if 0 <= age < 2/30 else None
    whip = 3.28 < ta < 3.46
    tela = linhas_horiz(tr, .8 if whip else (.35 if ta < 3.95 else 0), cor="#FFFFFF")
    if 4.15 <= ta and age < .3: tela += linhas_foco(540, 900, tr, 1 - age/.3)
    if 0 <= age - 2/30 < 1/30: tela += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity=".85"/>'
    return mundo_plano(tr, cam, fx, impacto=imp, mb=3 if whip else (2 if 3.95 < ta < 4.15 else 1), tela=tela)

def macro_D(tr):
    ta = TEMPO(tr); u = seg(ta, 4.7, 5.75); sep = eo4(seg(ta, 5.72, 5.95))
    tremor = 6*math.sin(tr*60)*(1 - sep)
    aK = mix(-58, -48, eio(u)) - 40*sep; aB = mix(-122, -132, eio(u)) + 40*sep
    gK = (-120 + tremor, 2050); gB = (1200 - tremor, 2050)
    cam = Cam(lambda a, t: (540, 960, 1.0 + .07*seg(a, 4.7, 5.9), mix(0, -10, seg(a, 4.7, 5.9))), mao=6)
    rosto = (f'<g filter="url(#blurD)" opacity=".85">' + cabeca_tela("kenzo", 120, 560, 520, "furioso") +
             cabeca_tela("bruno", 980, 600, 520, "furioso", flip=True, mola=6*math.sin(tr*5)) + '</g>')
    fundo = (f'<rect x="-600" y="-600" width="2300" height="3200" fill="#20162C"/>' +
             f'<defs><filter id="blurD" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter></defs>' + rosto)
    corpo = lamina_macro(gB[0], gB[1], aB, 2100, 70, "bruno", "mDb", brilho=None, cabo=False)
    corpo += lamina_macro(gK[0], gK[1], aK, 2100, 70, "kenzo", "mDk", brilho=mix(.1, .9, u), cabo=False)
    # ponto de cruzamento das duas lâminas
    def inter(p, a1, q, a2):
        d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1))); d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
        den = d1[0]*d2[1] - d1[1]*d2[0]; s = ((q[0] - p[0])*d2[1] - (q[1] - p[1])*d2[0])/den
        return (p[0] + d1[0]*s, p[1] + d1[1]*s)
    X = inter(gK, aK, gB, aB)
    fx = ""
    if sep < .5:
        for k in range(4):
            age = (ta*1.0 + k*.11) % .44
            fx += faiscas_em(X, age, 14, seed=int((ta + k*.11)/.44)*7 + k, vel=900)
        fx += f'<circle cx="{X[0]:.0f}" cy="{X[1]:.0f}" r="{46 + 10*math.sin(tr*40):.0f}" fill="#FFF4D0" opacity=".9"/>'
        fx += f'<circle cx="{X[0]:.0f}" cy="{X[1]:.0f}" r="130" fill="#FFD27A" opacity=".25"/>'
    fx += estrela(X, ta - 5.72, 1.0, .25)
    return dict(fundo=(32, 22, 44), chao=dict(y=6000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[("", corpo)], fx=fx,
                fx_tela=brasas(tr, 20, 9, .8) + linhas_horiz(tr, .7*sep), cam=cam, bloom=.25, vinheta=.4, mb=2 if sep > 0 else 1)

E_CORTES = [(6.0, -140, .84, -3, 1050), (6.35, 160, .98, 6, 1100), (6.80, -60, .74, -7, 1060), (7.20, 90, .92, 5, 1230),
            (7.55, -170, 1.02, -4, 1080), (8.10, 0, .70, 0, 1080)]
def cena_E(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        c = E_CORTES[0]
        for k in E_CORTES:
            if a >= k[0]: c = k
        t0, cx, z, rol, tela = c; dt = a - t0
        if t0 == 8.10: z = mix(.70, .82, eio(seg(a, 8.1, 9.0)))
        return cx + 50*dt, cy_chao(z, tela) - 40, z*(1 + .02*dt), rol + 2*dt
    cam = Cam(fn, tremores=[(rt(c), 16) for c in CHOQ[1:6]], punch=[(rt(c), .07) for c in CHOQ[1:6]], mao=5)
    fx = ""; tela = ""
    for i, c in enumerate(CHOQ[1:6]):
        age = tr - rt(c); p = cruza(c)
        fx += faiscas_em(p, age, 28, seed=i*5) + estrela(p, age, .8) + anel(p, age, 360, .3, 18)
        if 0 <= age < .12: tela += linhas_foco(540, 860, tr, .8*(1 - age/.12))
        if 0 <= age < 1/30: tela += '<rect width="1080" height="1920" fill="#FFFFFF" opacity=".55"/>'
    return mundo_plano(tr, cam, fx, tela=tela, mb=2 if any(c - .12 < ta < c for c in CHOQ[1:6]) else 1)

def cena_F(tr):
    ta = TEMPO(tr); r0 = rt(9.0)
    def fn(a, t):
        hx, hy = head_w("kenzo", a)
        u = (t - r0)/2.0
        return hx + 230 - 60*u, hy + 120, 1.55 + .12*u, mix(-9, 9, eio(clamp(u)))
    cam = Cam(fn, mao=3)
    fx = FX.gota_suor(head_w("kenzo", ta)[0] - 110, head_w("kenzo", ta)[1] - 60, (ta - 9.35)*.5, 2.0, 1.4)
    lento = 9.30 <= ta < 9.82
    tela = f'<rect width="1080" height="1920" fill="#2A3A6A" opacity="{.18*lento:.2f}"/>' if lento else ""
    tela += linhas_horiz(tr, .5*lento, dirx=-1)
    return mundo_plano(tr, cam, fx, tela=tela, mb=2)

def espada_voo(ta):
    """espada de Bruno solta: de onde foi rebatida (10.9) até a mão dele no alto (12.0)."""
    p0 = pose("bruno", 10.9); g0 = mundo("bruno", p0["grip"]); p1 = pose("bruno", 12.0); g1 = mundo("bruno", p1["grip"])
    u = seg(ta, 10.9, 12.0); y_top = g1[1] - 160
    x = mix(g0[0], g1[0], u); h = 1 - (1 - eout(u))
    y = mix(g0[1], y_top, eout(min(1, u/.92))) + (g1[1] - y_top)*seg(u, .92, 1)
    ang = mix(-30, 3*360 + (180 - (-p1["sa"]) ), eout(u))
    return x, y, ang

def espada_voando_svg(ta):
    x, y, ang = espada_voo(ta); a = math.radians(ang)
    G = (0, 0)
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({-K},{K})">' + katana_u(G, ang, "bruno") + '</g>'

def cena_G(tr):
    ta = TEMPO(tr); tc = rt(10.9)
    def fn(a, t):
        if a < 10.9: return -60, cy_chao(.88) - 40, .88, -3
        x, y, _ = espada_voo(a); u = eio(seg(a, 10.9, 11.6))
        hb = head_w("bruno", a)
        cy = mix(cy_chao(.88) - 40, y + 260, u)
        if a > 11.55: cy = mix(cy, (y + hb[1])/2 + 80, eio(seg(a, 11.55, 11.9)))
        return mix(-60, x*.6, u), cy, mix(.88, .78, u), mix(-3, -10, u)
    cam = Cam(fn, tremores=[(tc, 22)], punch=[(tc, .1)], mao=4)
    p = cruza(10.9) if ta < 10.95 else mundo("bruno", pose("bruno", 10.9)["grip"]); age = tr - tc
    fx = faiscas_em(p, age, 36, k=1.2) + estrela(p, age, 1.1) + anel(p, age)
    lam = {"bruno": dict(lamina=ta < 10.9)}
    if 10.9 <= ta < 12.0: fx += espada_voando_svg(ta)
    tela = linhas_horiz(tr, .4*seg(ta, 11.5, 11.7)*(1 - seg(ta, 11.9, 12.0)))
    return mundo_plano(tr, cam, fx, laminas=lam, tela=tela, mb=2 if 10.85 < ta < 11.2 else 1)

def rachaduras_chao(p, ta):
    if ta < 12.55: return ""
    u = eout(seg(ta, 12.55, 12.75)); r = random.Random(3); o = ""
    for i in range(7):
        x, y = p[0] + r.uniform(-30, 30), FLOOR + 6; pts = [(x, y)]; ang = r.uniform(-.25, .25) + (0 if i % 2 else math.pi)
        for j in range(5):
            x += math.cos(ang)*r.uniform(40, 90)*u; y += abs(math.sin(ang))*10 + r.uniform(4, 20)*u; ang += r.uniform(-.4, .4); pts.append((x, y))
        o += TR._linha(pts, 9, "#16121C")
    return o

def cena_H(tr):
    ta = TEMPO(tr); tc = rt(12.55)
    def fn(a, t):
        hb = head_w("bruno", a); z1 = .8
        if a < 12.55:
            u = eio(seg(a, 12.35, 12.55)); return mix(-80, -60, u), mix(hb[1] + 300, cy_chao(z1) - 60, u), mix(.85, z1, u), mix(-8, 4, u)
        if a < 13.4: return -60 + 40*(a - 12.55), cy_chao(z1) - 60, z1 + .08*seg(a, 12.6, 13.4), 4 - 3*seg(a, 12.6, 13.4)
        u = eio(seg(a, 13.4, 13.8)); return mix(-26, -260, u), cy_chao(mix(.88, .66, u)) - 50, mix(.88, .66, u), 1 - u
    cam = Cam(fn, tremores=[(tc, 46)], punch=[(tc, .38)], mao=4)
    p = cruza(12.55) if ta < 12.6 else cruza(12.6); age = tr - tc
    fx = faiscas_em(p, age, 50, k=1.5) + estrela(p, age, 1.6, .3) + anel(p, age, 800, .5, 36)
    fx += FX.poeira(hip_w("kenzo", 12.55)[0], FLOOR, ta - 12.55, n=16, s=2.4, dur=1.2) + anel((hip_w("kenzo", 12.55)[0], FLOOR), age, 1100, .6, 20)
    imp = p if 0 <= age < 3/30 else None
    tela = linhas_horiz(tr, .7*(12.35 < ta < 12.55))
    if 0 <= age < .35: tela += linhas_foco(540, 800, tr, 1 - age/.35)
    if 3/30 <= age < 4/30: tela += '<rect width="1080" height="1920" fill="#FFFFFF" opacity=".9"/>'
    lam = {"kenzo": dict(racha=.25 if ta >= 12.55 else 0)}
    return mundo_plano(tr, cam, fx, impacto=imp, laminas=lam, chao_extra=rachaduras_chao(hip_w("kenzo", 12.55), ta),
                       mb=2 if 12.3 < ta < 12.6 else 1, tela=tela)

def macro_I(tr):
    ta = TEMPO(tr); u = seg(ta, 13.8, 15.3)
    cam = Cam(lambda a, t: (mix(250, 1500, eio(seg(a, 13.8, 15.3))), 900 - .052*mix(250, 1500, eio(seg(a, 13.8, 15.3))) + 10, 1.45, mix(-4, 2, seg(a, 13.8, 15.3))), mao=3)
    fundo = (f'<rect x="-1500" y="-1000" width="5000" height="4000" fill="#160F20"/>' +
             cam.paral(tr, f'<g filter="url(#blurI)">{bokeh(tr, 12, ["#E8865E", "#3A2650", "#F6E7C8"])}</g>', .3) +
             '<defs><filter id="blurI" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="12"/></filter></defs>')
    rach = eio(seg(ta, 13.95, 15.2))
    corpo = lamina_macro(-200, 900, -3, 2300, 120, "kenzo", "mI", brilho=mix(1.1, -.2, u), racha=rach*.95)
    r = random.Random(int(ta*12)); fx = ""
    cx = -200 + rach*.95*2300
    for i in range(5):   # lascas caindo da ponta da rachadura
        age = (ta*3 + i*.2) % 1.0
        fx += f'<rect x="{cx - 60 + i*30:.0f}" y="{900 + 40 + 600*age*age:.0f}" width="{10 + i % 3*4}" height="8" fill="#DDE4EC" stroke="{TINTA}" stroke-width="3" opacity="{1 - age:.2f}" transform="rotate({age*400:.0f} {cx - 60 + i*30:.0f} {900 + 40 + 600*age*age:.0f})"/>'
    return dict(fundo=(22, 15, 32), chao=dict(y=6000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(CEU, corpo)], fx=fx,
                fx_tela=brasas(tr, 10, 13, .5), cam=cam, bloom=.2, vinheta=.45)

def cena_J(tr):
    ta = TEMPO(tr); tc = rt(16.58)
    def fn(a, t):
        if a < 16.58:
            u = seg(a, 15.3, 16.45); z = .5 + .04*eio(u); return 0, cy_chao(z) - 30, z, 0
        u = eio(seg(a, 16.58, 17.3)); z = mix(.56, .6, u); return 0, cy_chao(z, 1120) - 30, z, mix(5, 3, u)
    cam = Cam(fn, tremores=[(tc, 14)], mao=3)
    passa = 16.45 <= ta < 16.58
    tela = ""
    age = tr - tc
    if 0 <= age < .35:   # corte de clarão na diagonal
        w = 1600*eout(age/.12); op = 1 - seg(age, .12, .35)
        tela += f'<g transform="rotate(-24 540 960)" opacity="{op:.2f}"><rect x="{540 - w/2:.0f}" y="925" width="{w:.0f}" height="{70*(1 - seg(age, .1, .35)):.0f}" fill="#FFFFFF"/></g>'
        if age < 2/30: tela += '<rect width="1080" height="1920" fill="#FFFFFF" opacity=".75"/>'
    if passa: tela += linhas_horiz(tr, 1.0)
    vento = .4 if ta < 16.45 else 0
    tela += linhas_horiz(tr*.5, vento*.4)
    lam = {"bruno": dict(corte=None)}
    return mundo_plano(tr, cam, "", laminas=lam, mb=3 if passa else 1, tela=tela)

def cena_K(tr):
    ta = TEMPO(tr)
    def fn(a, t):
        if a < 17.65: z = .62; return 0, cy_chao(z) - 40, z, 2
        if a < 18.35:
            p = pose("bruno", a); _, ts, tip = lamina_pts(p["grip"], p["sa"]); m = mundo("bruno", RG.to(ts, 70, p["sa"]))
            u = seg(a, 17.65, 18.35); return m[0] - 40, m[1] + 140 + 260*eio(seg(a, 17.95, 18.35)), 1.25 - .15*u, -4
        u = eio(seg(a, 18.35, 19.2)); z = mix(.62, .68, u); return -30*u, cy_chao(z) - 40, z, mix(2, 0, u)
    cam = Cam(fn, mao=3)
    p = pose("bruno", ta); _, ts, tip = lamina_pts(p["grip"], p["sa"])
    C = .56
    fx = ""; lam = {"bruno": dict(corte=C if ta >= 17.75 else None)}
    if ta >= 17.75:   # o pedaço de cima escorrega pelo corte e cai
        base = mundo("bruno", RG.to(ts, LB*C, p["sa"]))
        d = ta - 17.75; desl = 40*eout(seg(d, 0, .25)); queda = max(0, d - .2)
        yq = min(FLOOR - 12, base[1] + 1500*queda*queda); xq = base[0] - desl - 260*queda
        ang = -p["sa"] + 220*queda if yq < FLOOR - 12 else -p["sa"] + 90
        if yq >= FLOOR - 12: ang = 92
        pedaco = katana_u((0, 0), 90, "bruno")  # desenha uma lâmina e recorta a parte da ponta
        L2 = LB*(1 - C)
        a = math.radians(90); pts = [(0, -7.2), (L2 - 16, -7.2), (L2, -1.5), (L2 - 8, 6.5), (0, 7.2)]
        pp = " ".join(f"{x:.1f},{y:.1f}" for y, x in [(q[1], q[0]) for q in pts])
        fx += (f'<g transform="translate({xq:.0f},{yq:.0f}) rotate({ang:.0f}) scale({K})">'
               f'<polygon points="{pp}" fill="#DDE4EC" stroke="{TINTA}" stroke-width="3.6" stroke-linejoin="round"/></g>')
        if 17.70 < ta < 17.9: fx += estrela(base, ta - 17.72, .5, .18)
    elif ta >= 17.62:   # linha fina aparece no aço
        m = mundo("bruno", RG.to(ts, LB*C, p["sa"]))
        fx += f'<circle cx="{m[0]:.0f}" cy="{m[1]:.0f}" r="{18*seg(ta, 17.62, 17.7):.0f}" fill="#FFFFFF"/>'
    return mundo_plano(tr, cam, fx, laminas=dict(lam, kenzo=dict(racha=.25)), rastros=False)

def macro_L(tr):
    ta = TEMPO(tr); u = eio(seg(ta, 19.25, 20.05)); clic = ta - 20.05
    gx = mix(-500, 300, u)
    cam = Cam(lambda a, t: (mix(-100, 430, eio(seg(a, 19.2, 20.1))), 960, 1.0 + .05*seg(a, 19.2, 20.7), mix(4, 0, seg(a, 19.2, 20.1))), mao=2,
              tremores=[(rt(20.05), 6)])
    fundo = (f'<rect x="-1500" y="-1000" width="5000" height="4000" fill="#140E1E"/>' +
             cam.paral(tr, f'<g filter="url(#blurL)">{bokeh(tr, 21, ["#F6E7C8", "#9A4A5E"])}</g>', .3) +
             '<defs><filter id="blurL" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="12"/></filter></defs>')
    corpo = lamina_macro(gx, 1000, 0, 1700, 58, "kenzo", "mL", racha=.3, brilho=mix(1, .2, u)) + bainha(300, 2100, 1000, 150)
    corpo += f'<circle cx="{gx - 220:.0f}" cy="1000" r="95" fill="{TINTA}"/>'
    fx = estrela((300, 1000), clic, .6, .22) + anel((300, 1000), clic, 260, .3, 12)
    fim = seg(ta, 20.3, 20.7)
    return dict(fundo=(20, 14, 30), chao=dict(y=6000, cor=(0, 0, 0)), fundo_svg=fundo, corpos=[(CEU, corpo)], fx=fx,
                fx_tela=brasas(tr, 10, 17, .5) + f'<rect width="1080" height="1920" fill="#000" opacity="{fim:.2f}"/>', cam=cam, bloom=.15, vinheta=.45)

CENAS = [(0.0, macro_A), (1.5, split_B), (2.6, cena_C), (4.7, macro_D), (6.0, cena_E), (9.0, cena_F), (10.55, cena_G),
         (12.35, cena_H), (13.8, macro_I), (15.3, cena_J), (17.3, cena_K), (19.2, macro_L)]
def plano(tr):
    ta = TEMPO(tr); f = CENAS[0][1]
    for t0, fn in CENAS:
        if ta >= t0: f = fn
    return f(tr)

# ================================================================== legendas (padrão do projeto, entrada discreta)
class LegSobe(LG.Legendas):
    def __call__(self, t):
        out = super().__call__(t)
        if out is None: return None
        for t0, t1, _ in self.itens:
            if t0 <= t < t1:
                dy = int(round(16*(1 - eout((t - t0)/.28))))
                if dy: out = np.roll(out, dy, axis=0)
        return out
LEG = LegSobe([(rt(1.6), rt(2.58), "Amigos desde *crianças*."),
               (rt(2.7), rt(3.95), "Só um leva a espada do *mestre*."),
               (rt(13.95), rt(15.25), "A lâmina dele *rachou*."),
               (rt(18.4), DUR - .45, "Ele cortou a espada, não o *amigo*.")])
FILME = R.Filme([(DUR, plano)], legendas=LEG)

# ================================================================== som
def som(saida):
    from motor.som import Mix, whoosh_c as whoosh, pad, ruido, pb, gravar, SR, boom, vento, corda, tom, sino, claro
    rng = np.random.default_rng(4)
    def env(n, a, d): t = np.arange(n)/SR; return np.minimum(1, t/a)*np.exp(-t/d)
    def agudo(x, w=6): return x - pb(x, w)
    def clang(f0=620, d=1.3, k=1.0):
        n = int(d*SR); t = np.arange(n)/SR; x = np.zeros(n, np.float32)
        for m, g, dec in ((1, 1, .5), (2.76, .7, .35), (5.4, .5, .22), (8.93, .35, .14), (13.3, .25, .09)):
            x += g*np.sin(2*np.pi*f0*m*t + rng.uniform(0, 6))*np.exp(-t/(dec*d))
        x += 1.4*agudo(ruido(d))[:n]*np.exp(-t*40)
        return (x*.35*k).astype(np.float32)
    def shing(d=1.2):
        n = int(d*SR); t = np.arange(n)/SR; f = 2400 + 2600*t/d
        return ((.5*agudo(ruido(d), 3)[:n]*np.exp(-t*3) + .3*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.5) + .25*np.sin(2*np.pi*5200*t)*np.exp(-t*1.5))*.4).astype(np.float32)
    def raspa(d):
        n = int(d*SR); t = np.arange(n)/SR
        x = agudo(ruido(d), 4)[:n]*(.6 + .4*np.sin(2*np.pi*31*t)) + .3*np.sin(2*np.pi*(1800 + 300*np.sin(2*np.pi*5*t))*t)
        return (x*.25*np.minimum(1, t/.05)*np.minimum(1, (d - t)/.1)).astype(np.float32)
    def taiko(k=1.0):
        n = int(.6*SR); t = np.arange(n)/SR; f = 55 + 70*np.exp(-t*18)
        return ((np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5) + .4*pb(ruido(.6), 8)[:n]*np.exp(-t*30))*.7*k).astype(np.float32)
    def coracao():
        n = int(.5*SR); t = np.arange(n)/SR; b = np.sin(2*np.pi*48*t)*np.exp(-t*16)
        x = b.copy(); j = int(.17*SR); x[j:] += .7*b[:n - j]; return (x*.9).astype(np.float32)
    def clique():
        n = int(.25*SR); t = np.arange(n)/SR
        return ((np.sin(2*np.pi*3100*t)*np.exp(-t*70) + .6*np.sin(2*np.pi*5300*t)*np.exp(-t*90) + agudo(ruido(.25))[:n]*np.exp(-t*120))*.6).astype(np.float32)
    def subida(d):
        n = int(d*SR); t = np.arange(n)/SR; return (pb(ruido(d), 3)[:n]*(t/d)**2*.5).astype(np.float32)
    M = Mix(DUR)
    sil0, sil1 = rt(16.2), rt(16.58)       # corte de som antes da passagem
    v = vento(DUR, .3); tt = np.arange(len(v))/SR
    gate = 1 - .85*((tt > sil0) & (tt < sil1))
    M.add(0, v*gate, .22)
    # A: bainha
    M.add(rt(.1), raspa(.95), .9); M.add(rt(1.05), shing(1.4), 1.0)
    M.add(rt(1.5), whoosh(.3), .5); M.add(rt(1.62), whoosh(.3), .5)
    # C: corrida + choque
    for i in range(16):
        t_ = 2.65 + i*.09
        if t_ < 3.95: M.add(rt(t_), (pb(ruido(.08), 8)*env(int(.08*SR), .002, .03)*.5).astype(np.float32), .7)
    M.add(rt(3.3), whoosh(.3), .6); M.add(rt(4.0), whoosh(.25), .8)
    M.add(rt(4.15), clang(560, 1.6, 1.3), 1.0); M.add(rt(4.15), boom(1.2, 45), .6)
    M.add(rt(4.25), raspa(rt(5.75) - rt(4.25)), .8)
    M.add(rt(5.72), whoosh(.3), .7); M.add(rt(5.75), clang(700, .8, .7), .6)
    # E: combo
    for i, c in enumerate(CHOQ[1:6]):
        M.add(rt(c) - .1, whoosh(.18), .6); M.add(rt(c), clang(600 + 70*(i % 3), 1.0, 1.0), .9)
    # F: câmera lenta
    M.add(rt(9.3), coracao(), 1.0); M.add(rt(9.3) + .75, coracao(), .9); M.add(rt(9.35), (whoosh(1.2)*.8).astype(np.float32), .7)
    # G/H
    M.add(rt(10.9), clang(640, 1.4, 1.2), 1.0)
    for i in range(10): M.add(rt(10.9) + i*.11, (whoosh(.1)*.4).astype(np.float32), .4)
    M.add(rt(11.55), whoosh(.4), .5); M.add(rt(12.0), clang(1200, .5, .4), .5)
    M.add(rt(12.3), subida(rt(12.55) - rt(12.3)), .8)
    M.add(rt(12.55), clang(480, 2.2, 1.6), 1.1); M.add(rt(12.55), boom(1.8, 38), 1.0)
    M.add(rt(12.65), raspa(.6), .6); M.add(rt(13.45), whoosh(.35), .6); M.add(rt(13.85), taiko(.6), .5)
    # I: rachadura
    for i in range(18): M.add(rt(13.95) + i*.075 + rng.uniform(0, .03), (agudo(ruido(.03))*env(int(.03*SR), .001, .006)*.7).astype(np.float32), .8)
    M.add(rt(13.8), pad([55, 82.4], rt(15.3) - rt(13.8), .5), .7, "mus")
    # J: silêncio e passagem
    M.add(rt(16.2), subida(rt(16.45) - rt(16.2)), .5)
    M.add(rt(16.5), whoosh(.2), 1.0); M.add(rt(16.58), shing(1.6), 1.0); M.add(rt(16.58), boom(1.4, 60), .5)
    # K / L
    M.add(rt(17.75), (shing(.5)*.5).astype(np.float32), .5); M.add(rt(18.15), clang(1500, .5, .5), .6); M.add(rt(18.3), clang(1700, .3, .3), .4)
    M.add(rt(19.25), raspa(rt(20.05) - rt(19.25)), .5); M.add(rt(20.05), clique(), 1.0)
    # música: tambores e cordas pentatônicas
    bpm = 132; b = 60/bpm
    t_ = rt(2.6)
    while t_ < rt(9.2):
        M.add(t_, taiko(1.0), .55, "mus"); M.add(t_ + b*1.5, taiko(.6), .45, "mus"); t_ += b*2
    escala = [164.8, 196.0, 220.0, 246.9, 293.7, 329.6]
    r = random.Random(1); t_ = rt(4.7)
    while t_ < rt(9.1):
        M.add(t_, corda(r.choice(escala)*2, .5), .22, "mus"); t_ += b/2
    t_ = rt(10.9)
    while t_ < rt(13.6):
        M.add(t_, taiko(1.2), .6, "mus"); t_ += b
    M.add(rt(17.4), pad([110, 164.8, 220], DUR - rt(17.4), .5), .4, "mus")
    M.add(rt(18.6), sino(659.3, 2.5), .3, "mus"); M.add(rt(18.75), sino(987.8, 2.5), .2, "mus")
    gravar(saida, claro(M.final()))

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[1] + ".wav"; som(wav); FILME.render(sys.argv[1], audio=wav)
