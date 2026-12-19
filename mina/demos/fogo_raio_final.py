"""FOGO × RAIO — A FINAL (v2). ~60 s de ação, 9:16, traço grosso. Reaproveita motor, efeitos e desenho de fogo_raio.py.

Kenzo: manoplas de fogo e capa (rasgada pela 3ª Lança do Trovão). Bolas de fogo, sopro de fogo pelas manoplas, Furacão de Fogo.
Bruno: martelo de raios e elmo nórdico de duas asas. Rebate lajes, arremessa o martelo e o chama de volta, Lanças do Trovão.
Movimento em todas as direções: giro (spin), profundidade (dz: perto/longe da câmera), pulos por cima, levitação com pernas soltas.

Supremas (bem diferentes):
  FÚRIA DO TROVÃO (Bruno, céu, vertical, azul): olhos acesos, raios nas mãos, levita, vórtice no céu, pedras flutuando ligadas
    por correntes de raio, chuva de raios que derruba o cenário e um pilar de raio gigante que racha o chão de ponta a ponta.
  PUNHO DO VULCÃO (Kenzo, chão, horizontal, laranja): olhos em brasa, chão racha em lava, mini-furacão, soco no chão que abre
    uma fileira de gêiseres de lava até o Bruno, punho gigante em espiral que atravessa duas colunas.
Final: Bruno se rende. Kenzo vence.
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
DEFS = DEFS.replace("</defs>",
    '<radialGradient id="esf3" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#B4BECF"/><stop offset=".45" stop-color="#4A5262"/><stop offset="1" stop-color="#12161C"/></radialGradient>'
    '<radialGradient id="cab3" cx=".66" cy=".28" r=".9"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".6"/><stop offset=".3" stop-color="#FFFFFF" stop-opacity="0"/>'
    '<stop offset=".72" stop-color="#1A2030" stop-opacity=".1"/><stop offset="1" stop-color="#1A2030" stop-opacity=".45"/></radialGradient>'
    '<linearGradient id="pena" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#C9CFD8"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>')
def tubo(pts, w=None):
    """membro de stickman 3D: contorno, corpo cilíndrico e brilho especular do lado da luz."""
    w = w or RG.LW
    if len(pts) == 3:   # curva lisa que passa pela junta (sem quina, sem bolinha): membro contínuo e fluido
        (ax, ay), (bx, by), (cx, cy) = pts; qx, qy = 2*bx - (ax + cx)/2, 2*by - (ay + cy)/2
        d = f"M{ax:.1f} {ay:.1f} Q{qx:.1f} {qy:.1f} {cx:.1f} {cy:.1f}"
    else: d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    L = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{d}" {L} stroke="{TINTA}" stroke-width="{w + 4:.1f}"/>'
            f'<path d="{d}" {L} stroke="#3E4656" stroke-width="{w*.74:.1f}"/>'
            f'<path d="{d}" {L} stroke="#232833" stroke-width="{w*.34:.1f}" transform="translate({-w*.1:.1f},{w*.16:.1f})" opacity=".85"/>'
            f'<path d="{d}" {L} stroke="#8F9BB0" stroke-width="{w*.3:.1f}" transform="translate({w*.08:.1f},{-w*.12:.1f})" opacity=".8"/>'
            f'<path d="{d}" {L} stroke="#E6EEFA" stroke-width="{w*.1:.1f}" transform="translate({w*.13:.1f},{-w*.2:.1f})" opacity=".85"/>')
def tronco3(hip, neck, w):
    """tronco afunilado (peito largo → quadril estreito) com volume: uma cápsula lisa, sem emenda."""
    (hx, hy), (nx, ny) = hip, neck; dx, dy = nx - hx, ny - hy; n = math.hypot(dx, dy) or 1; px, py = -dy/n, dx/n
    a, b = w*.5, w*.66   # meia-largura no quadril e no peito
    mx, my = hx + dx*.62, hy + dy*.62
    d = (f"M{hx + px*a:.1f} {hy + py*a:.1f} Q{mx + px*b*1.08:.1f} {my + py*b*1.08:.1f} {nx + px*b*.8:.1f} {ny + py*b*.8:.1f} "
         f"A{b*.8:.1f} {b*.8:.1f} 0 0 0 {nx - px*b*.8:.1f} {ny - py*b*.8:.1f} "
         f"Q{mx - px*b*1.08:.1f} {my - py*b*1.08:.1f} {hx - px*a:.1f} {hy - py*a:.1f} A{a:.1f} {a:.1f} 0 0 0 {hx + px*a:.1f} {hy + py*a:.1f}Z")
    return (f'<path d="{d}" fill="#3E4656" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round"/>'
            + tubo([(hx + px*a*.35, hy + py*a*.35), (nx + px*b*.4, ny + py*b*.4)], w*.18).split("/>", 1)[0] + "/>"
            + f'<path d="M{hx - px*a*.45:.1f} {hy - py*a*.45:.1f} L{nx - px*b*.45:.1f} {ny - py*b*.45:.1f}" stroke="#232833" stroke-width="{w*.28:.1f}" stroke-linecap="round" opacity=".7"/>'
            + f'<path d="M{hx + px*a*.5:.1f} {hy + py*a*.5:.1f} L{nx + px*b*.5:.1f} {ny + py*b*.5:.1f}" stroke="#B4C0D4" stroke-width="{w*.12:.1f}" stroke-linecap="round" opacity=".8"/>')
def junta(q, r=None):
    return ""   # corpo liso: juntas escondidas dentro do tubo contínuo
    r = r or RG.LW*.62; return f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r:.1f}" fill="url(#esf3)" stroke="{TINTA}" stroke-width="2.5"/>'
def mao3(q): return f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="12" fill="url(#esf3)" stroke="{TINTA}" stroke-width="3.5"/>'

# ================================================================== tempo
GOLPES = [  # (tempo anim, quem apanha, força, congela quadros)
    (5.05, "", .7, 3), (5.5, "bruno", .5, 2), (5.75, "bruno", .5, 2), (6.55, "bruno", .7, 3), (7.6, "", .8, 3), (8.2, "bruno", .7, 3),
    (8.7, "", .6, 1), (9.2, "", .6, 2), (9.75, "", .7, 2), (10.15, "bruno", .6, 2), (10.55, "", .4, 1), (10.7, "", .5, 1), (10.85, "", .6, 1),
    (11.4, "", .5, 1), (11.95, "bruno", .5, 2), (12.2, "kenzo", .5, 2), (12.45, "bruno", .5, 1), (12.6, "bruno", .5, 2), (12.85, "kenzo", .6, 2),
    (13.15, "bruno", .7, 3), (13.8, "kenzo", .6, 2), (14.1, "kenzo", .9, 4), (14.45, "kenzo", .6, 2),
    (15.6, "", .5, 1), (15.95, "", .5, 1), (16.35, "kenzo", .7, 2), (17.05, "bruno", .3, 0), (17.12, "bruno", .3, 0), (17.19, "bruno", .3, 0), (17.26, "bruno", .3, 0),
    (17.33, "bruno", .35, 0), (17.45, "bruno", .9, 4), (17.7, "bruno", .6, 2), (18.9, "", .6, 2),
    (23.25, "bruno", .7, 3), (27.6, "", 1.0, 3),
    (28.45, "bruno", .5, 2), (28.8, "kenzo", .5, 2), (29.1, "bruno", .6, 2), (29.4, "", .6, 2), (29.7, "kenzo", .8, 3), (30.0, "kenzo", .9, 3),
    (36.2, "kenzo", 1.0, 5), (41.05, "", .8, 3), (44.5, "bruno", 1.0, 7), (45.23, "bruno", .6, 2), (45.38, "bruno", .5, 1)]
NEGATIVO = (36.2, 44.5)
def esc(ta):
    """escalada: a luta começa leve (empurrões, socos de teste) e vai pesando até as supremas."""
    return .3 + .7*seg(ta, 5.0, 30.0) + .15*(ta > 31.0)
TEMPO = CO.Tempo(congelas=[(t, int(round(n*min(1, esc(t) + .2)))) for t, _, _, n in GOLPES],
                 lentos=[(43.9, 44.5, .3)], fim=70)                     # uma única câmera lenta: o Punho do Vulcão chegando
@functools.lru_cache(maxsize=None)
def rt(ta): return TEMPO.real(ta)
FR.TEMPO, FR.rt = TEMPO, rt
OFF = 1.1                                # gancho de trailer antes da história
END_A = 54.8
DUR = round(rt(END_A), 3)

# ================================================================== pose 360°: giro, profundidade, levitação
CAMPOS = ("x", "sink", "bend", "nod", "ga", "gr", "sa", "fa", "fr", "jy", "f0", "f1", "f0y", "f1y", "face", "dz", "spin", "lev", "rot")
BASE = dict(x=0, sink=8, bend=6, nod=0, ga=60, gr=45, sa=150, fa=None, fr=None, jy=0, f0=None, f1=None, f0y=0, f1y=0,
            face=1, dz=0, spin=0, lev=0, rot=0)
def chaves(lista, base):
    out, cur = [], dict(base)
    for t, e, kw in lista:
        cur = dict(cur, **kw); out.append((t, e, dict(cur)))
    return out
def chave_em(KS, t):
    if t <= KS[0][0]: return dict(KS[0][2]), None
    for (ta, _, a), (tb, e, b) in zip(KS, KS[1:]):
        if t < tb:
            u = (t - ta)/(tb - ta); w = FR.EAS[e](u); out = {}
            for c in CAMPOS:
                va, vb = a[c], b[c]
                out[c] = (vb if u > .5 else va) if (va is None or vb is None) else mix(va, vb, w)
            return out, (a["x"] if e == "r" else None)
    return dict(KS[-1][2]), None

_CP = {}
def pose(kind, ta):
    key = (kind, round(ta, 5))
    if key in _CP: return _CP[key]
    KS = KZ if kind == "kenzo" else BR
    v, corre = chave_em(KS, ta)
    fase = 0.0 if kind == "kenzo" else 1.3
    v["sink"] += 1.8*math.sin(2.4*ta + fase)
    xs = v["face"]*math.cos(v["spin"]*math.pi); sgn = 1 if xs >= 0 else -1
    vp, _ = chave_em(KS, ta - .05); vel = (v["x"] - vp["x"])/.05*sgn/K           # u/s, + = para a frente
    jy, lev = v["jy"], v["lev"]
    vl, _ = chave_em(KS, ta - .06)   # acompanhamento: membros chegam depois do corpo (fluidez)
    for c in ("ga", "fa", "sa", "gr", "fr"):
        if v[c] is not None and vl[c] is not None: v[c] = .74*v[c] + .26*vl[c]
    v["bend"] += clamp(vel/900, -1, 1)*7
    if corre is not None:
        ph = abs(v["x"] - corre)/(2*76)*math.pi
        feet = [(-38*math.cos(ph), -max(0, math.sin(ph))*32, -18*max(0, math.sin(ph))),
                (38*math.cos(ph), -max(0, math.sin(ph + math.pi))*32, -18*max(0, math.sin(ph + math.pi)))]
        v["sink"] += 6*abs(math.sin(ph))
    else:
        f0 = v["f0"] if v["f0"] is not None else -38
        f1 = v["f1"] if v["f1"] is not None else 34
        f0y, f1y = v["f0y"], v["f1y"]; a0 = -20 if f0y < -3 else 0; a1 = -20 if f1y < -3 else 0
        if lev > 0:   # levitação: pernas soltas, joelhos dobrados, balanço defasado (pêndulo)
            s1, s2 = math.sin(2.3*ta), math.sin(2.3*ta + 1.1)
            f0, f1 = mix(f0, -10 + 6*s1, lev), mix(f1, 14 + 7*s2, lev)
            f0y, f1y = mix(f0y, -14 - 9*s1, lev), mix(f1y, -36 - 11*s2, lev)
            a0, a1 = mix(a0, 40 + 10*s1, lev), mix(a1, 28 + 12*s2, lev)
            jy += lev*(18*math.sin(1.9*ta) + 6*math.sin(4.1*ta))
            v["bend"] += lev*7*math.sin(1.7*ta); v["nod"] += lev*4*math.sin(1.3*ta + 1)
            v["ga"] += lev*9*math.sin(2.0*ta)
            if v["fa"] is not None: v["fa"] += lev*9*math.sin(2.0*ta + 1.2)
        feet = [(f0, f0y, a0), (f1, f1y, a1)]
    h = RG.altura(0, feet, 121.45 - v["sink"])
    hip = (0, -h)
    nod = v["nod"] - clamp(vel/900, -1, 1)*10
    sh = RG.to(hip, RG.TORSO - 6, 180 - v["bend"]); shf = (sh[0] - 3, sh[1] + 2)
    grip = RG.to(sh, v["gr"], v["ga"])
    far = RG.to(shf, v["fr"], v["fa"]) if v["fa"] is not None else RG.to(grip, 16, v["sa"] + 180)
    p = RG.montar(hip, v["bend"], nod, feet, None, None, mao_near=grip, mao_far=far)
    if jy:
        def up(q): return (q[0], q[1] - jy)
        p = dict(p, hip=up(p["hip"]), neck=up(p["neck"]), head=up(p["head"]), feet=[(x, y - jy, a) for x, y, a in p["feet"]],
                 knees=[up(q) for q in p["knees"]], near=[up(q) for q in p["near"]], far=[up(q) for q in p["far"]])
    rot = v["rot"]
    if abs(rot) > .5:   # deitado no chão: gira o corpo todo em torno do chão sob os pés
        c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot)); lift = 14*abs(s_)
        def rt_(q): return (q[0]*c - q[1]*s_, q[0]*s_ + q[1]*c - lift)
        p = dict(p, hip=rt_(p["hip"]), neck=rt_(p["neck"]), head=rt_(p["head"]), knees=[rt_(q) for q in p["knees"]],
                 feet=[(*rt_((x, y)), a + rot) for x, y, a in p["feet"]], near=[rt_(q) for q in p["near"]], far=[rt_(q) for q in p["far"]],
                 head_rot=p["head_rot"] + rot)
    dz = v["dz"]
    p.update(sa=v["sa"], grip=p["near"][2], fist2=p["far"][2], mola=clamp(vel/40, -20, 20), jy=jy, lev=lev,
             X=v["x"], xs=xs, sc=1 + .32*dz, dy=210*dz, dz=dz)
    _CP[key] = p
    return p
def mw(p, q): return (p["X"] + p["xs"]*K*p["sc"]*q[0], FLOOR + p["dy"] + K*p["sc"]*q[1])
def hip_w(kind, ta): p = pose(kind, ta); return mw(p, p["hip"])
def head_w(kind, ta): p = pose(kind, ta); return mw(p, p["head"])
def pe_w(kind, ta, j=1): p = pose(kind, ta); f = p["feet"][j]; return mw(p, (f[0], f[1]))
def punho_w(ta, qual=0, kind="kenzo"):
    p = pose(kind, ta); return mw(p, p["grip"] if qual == 0 else p["fist2"])
def martelo_w(ta): p = pose("bruno", ta); return mw(p, RG.to(p["grip"], 60, p["sa"]))
def grip_w(ta): p = pose("bruno", ta); return mw(p, p["grip"])

# ================================================================== coreografia (x = mundo; Kenzo face=1, Bruno face=-1; spin ímpar vira)
KZ = chaves([
    (0.0, "h", dict(x=-860, sink=14, bend=8, **GK)), (3.0, "h", {}),
    (4.2, "o", dict(sink=22, bend=14, ga=80, gr=55, fa=70, fr=45)),
    (5.0, "r", dict(x=-130, bend=24)),
    (5.05, "o", dict(x=-120, sink=20, bend=16, ga=93, gr=72, fa=40, fr=30, f0=-90, f1=40)),
    (5.3, "s", dict(x=-150, sink=14, bend=8, f0=None, f1=None, **GK)),
    (5.5, "o", dict(x=-120, ga=45, gr=35, fa=94, fr=72)),
    (5.75, "o", dict(x=-110, ga=93, gr=72, fa=40, fr=30)),
    (5.95, "s", dict(x=-130, sink=34, bend=22, **GK)),
    (6.25, "o", dict(x=120, jy=300, sink=0, bend=-10, f0=-20, f1=10, f0y=-30, f1y=-30, spin=.55, nod=-10)),      # salta por cima
    (6.55, "o", dict(x=300, jy=170, spin=1.0, f0=-30, f1=95, f0y=-20, f1y=-150, ga=120, gr=60, bend=-8)),       # chuta o elmo por trás
    (6.8, "i", dict(x=330, jy=0, sink=34, bend=18, f0=None, f1=None, f0y=0, f1y=0, nod=0, **GK)),
    (7.1, "s", dict(sink=14, bend=6)),
    (7.45, "o", dict(x=380, dz=.8, sink=26, bend=10)),                                                          # esquiva para a câmera
    (7.75, "s", dict(sink=16)),
    (8.05, "s", dict(x=250, dz=.3, sink=30, bend=20, ga=40, gr=40)),
    (8.2, "o", dict(x=130, dz=0, sink=8, bend=-6, nod=-10, ga=150, gr=72, fa=50, fr=35)),                        # gancho
    (8.5, "s", dict(x=180, sink=14, bend=6, nod=0, **GK)),
    (8.9, "s", dict(x=200)),
    (9.1, "o", dict(ga=95, gr=72, bend=14, sink=18)), (9.2, "o", dict(x=190, ga=100, gr=72)),                    # soca a laje
    (9.4, "o", dict(dz=-.6, x=260, sink=30, bend=10, **GK)),                                                    # esquiva para o fundo
    (9.7, "s", dict(dz=0, x=220, sink=14, bend=6)),
    (9.85, "o", dict(f1=60, f1y=-10, sink=10, bend=-6)), (9.95, "o", dict(f1=100, f1y=-60, bend=-14)),          # chuta pedra em brasa
    (10.15, "s", dict(f0=None, f1=None, f1y=0, bend=6, **GK)),
    (10.3, "o", dict(ga=92, gr=72, sink=20, bend=16)), (10.45, "o", dict(ga=60, gr=45, fa=94, fr=72)),           # bolas de fogo
    (10.7, "s", dict(sink=14, bend=6, **GK)),
    (11.05, "o", dict(sink=62, bend=46, nod=15)), (11.35, "s", dict(sink=14, bend=6, nod=0)),                     # abaixa: martelo passa
    (11.9, "r", dict(x=40, bend=20)),
    (11.95, "o", dict(x=30, ga=93, gr=72, fa=40, fr=30, bend=14)),
    (12.2, "o", dict(x=70, ga=60, gr=40, fa=50, fr=35, nod=20, bend=-14)),
    (12.45, "o", dict(x=40, ga=45, gr=35, fa=94, fr=72, nod=0, bend=10)),
    (12.6, "o", dict(ga=93, gr=72, fa=40, fr=30)),
    (12.85, "o", dict(x=90, nod=25, bend=-20, **GK)),
    (13.0, "s", dict(x=70, sink=30, bend=20, nod=0, ga=40, gr=40)),
    (13.15, "o", dict(x=40, sink=6, bend=-8, nod=-10, ga=150, gr=72, fa=50, fr=35)),
    (13.5, "s", dict(sink=14, bend=6, nod=0, **GK)),
    (13.8, "o", dict(x=-20, bend=-30, nod=-25, sink=20)),                                                       # martelo volta e acerta as costas
    (13.95, "s", dict(x=-60, bend=10, nod=0)),
    (14.1, "o", dict(x=-80, jy=60, bend=-30, nod=-20, ga=150, gr=50, fa=160, fr=50)),
    (14.45, "l", dict(x=640, jy=120, bend=-40, spin=2.0)),
    (14.75, "i", dict(x=760, jy=0, rot=-86, sink=10, bend=0, nod=10, spin=3.0, ga=170, gr=50, fa=160, fr=50)),   # deitado
    (15.0, "s", dict(nod=0)),
    (15.15, "o", dict(rot=-30, sink=55, bend=40, ga=40, gr=40, fa=30, fr=40)),
    (15.3, "o", dict(rot=0, sink=16, bend=6, nod=0, **GK)),
    (15.5, "o", dict(x=900, dz=.7, sink=30, bend=14)),
    (15.85, "o", dict(x=1150, dz=-.5, jy=60, sink=10)),
    (16.2, "o", dict(x=1050, dz=.35, jy=0, sink=26)),
    (16.35, "o", dict(x=1080, dz=0, bend=-20, nod=-18)),
    (16.5, "s", dict(x=1100, bend=-16, nod=-22, sink=20, ga=25, gr=85, fa=15, fr=85)),                           # FÚRIA: grita
    (16.75, "s", dict(sink=30, bend=24, nod=0, ga=330, gr=45, fa=55, fr=38)),
    (16.98, "i", dict(x=-90, sink=20, bend=30, f0=-80, f0y=-30, f1=-20, f1y=-20, ga=93, gr=72, fa=40, fr=30)),     # investida
    (17.05, "o", dict(sink=22, bend=16, f0=-90, f1=40, f0y=0, f1y=0, ga=50, gr=40, fa=94, fr=72)),                 # rajada de socos
    (17.12, "o", dict(ga=93, gr=72, fa=50, fr=40)), (17.19, "o", dict(ga=50, gr=40, fa=94, fr=72)),
    (17.26, "o", dict(ga=93, gr=72, fa=50, fr=40)), (17.33, "o", dict(ga=50, gr=40, fa=94, fr=72)),
    (17.38, "s", dict(ga=330, gr=45, fa=55, fr=38, bend=20, sink=26)),
    (17.45, "o", dict(x=-130, ga=93, gr=72, fa=40, fr=30, bend=14, f0=None, f1=None)),                            # soco final
    (17.75, "s", dict(x=-160, sink=14, bend=6, **GK)),
    (18.05, "o", dict(x=-300, sink=26, bend=10, ga=92, gr=70, fa=92, fr=66, f0=-90, f1=40)),                     # sopro de fogo
    (18.55, "s", dict(x=-330, sink=28, bend=14)),
    (18.65, "s", dict(sink=14, bend=6, f0=None, f1=None, **GK)),
    (18.85, "o", dict(ga=100, gr=72, bend=16)), (18.97, "s", dict(bend=6, **GK)),
    (19.0, "s", dict(sink=20, bend=4)),
    (20.2, "s", dict(spin=9.0, ga=95, gr=72, fa=95, fr=70, sink=24, bend=-4, nod=-6)),                           # gira: Furacão
    (21.4, "s", dict(ga=110, gr=70, fa=100, fr=66, bend=10, sink=28, nod=0)),
    (22.4, "s", dict(ga=150, gr=65, fa=150, fr=60, bend=-10)),
    (22.85, "o", dict(ga=60, gr=72, fa=50, fr=70, bend=24)),
    (23.4, "s", dict(sink=14, bend=6, **GK)),
    (24.6, "s", dict(x=-350)),
    (24.9, "o", dict(sink=26, bend=10, ga=92, gr=70, fa=92, fr=66, f0=-90, f1=40)),
    (26.0, "s", dict(x=-320, sink=28, bend=16)), (27.0, "s", dict(x=-380, sink=30, bend=4)),
    (27.6, "o", dict(x=-150, jy=60, sink=20, bend=-10, ga=150, gr=50, fa=160, fr=50, f0=None, f1=None)),
    (27.9, "i", dict(x=-100, jy=0, sink=30, bend=10)), (28.0, "s", dict(sink=14, bend=6, **GK)),
    (28.4, "r", dict(x=-650, bend=22)),
    (28.45, "o", dict(x=-660, ga=93, gr=72, fa=40, fr=30, bend=14)),
    (28.8, "o", dict(x=-620, nod=20, bend=-16, ga=60, gr=40)),
    (29.0, "s", dict(x=-640, nod=0, bend=4, sink=20, **GK)),
    (29.1, "o", dict(x=-660, f1=95, f1y=-140, bend=-14, sink=4)),
    (29.3, "s", dict(f1=None, f1y=0, bend=6, sink=14)),
    (29.4, "o", dict(ga=93, gr=72, fa=40, fr=30, bend=14)),
    (29.7, "o", dict(x=-600, nod=25, bend=-20, ga=60, gr=40, fa=50, fr=40)),
    (29.85, "s", dict(x=-620, nod=0, bend=10, sink=20)),
    (30.0, "o", dict(x=-560, jy=80, bend=-30, nod=-20, ga=150, gr=50, fa=160, fr=50)),
    (30.4, "i", dict(x=280, jy=0, rot=-86, sink=10, bend=0, nod=10, ga=170, gr=50, fa=160, fr=50)),
    (30.65, "s", dict(nod=0)),
    (30.95, "o", dict(x=300, rot=0, sink=55, bend=34, nod=14, ga=60, gr=40, fa=50, fr=40)),
    (35.8, "s", dict(nod=-10, bend=14)),
    (36.2, "h", {}), (36.4, "i", dict(rot=-88, sink=10, bend=0, nod=20, ga=170, gr=50, fa=175, fr=50)),
    (37.6, "s", dict(nod=0)),
    (38.0, "o", dict(rot=-30, sink=58, bend=40, ga=40, gr=40, fa=30, fr=40)),
    (38.4, "o", dict(rot=0, sink=58, bend=34, nod=16, ga=60, gr=40, fa=50, fr=40)),
    (38.6, "s", dict(nod=-6)),
    (39.6, "s", dict(sink=28, bend=8, nod=-4, ga=70, gr=48, fa=55, fr=38, f0=-90, f1=40)),
    (40.3, "o", dict(ga=170, gr=72, fa=170, fr=70, nod=-15, bend=-8)),
    (40.9, "s", dict(jy=40)),
    (41.05, "i", dict(jy=0, sink=46, bend=40, ga=20, gr=72, fa=25, fr=60, nod=15)),                              # soco no chão
    (41.9, "s", dict(sink=30, bend=20, nod=0)),
    (43.0, "o", dict(sink=24, bend=22, ga=330, gr=45, fa=55, fr=38)),
    (43.5, "h", {}),
    (44.4, "r", dict(x=-650, bend=28, f0=None, f1=None)),
    (44.5, "o", dict(x=-690, sink=24, bend=14, ga=93, gr=72, fa=40, fr=30, f0=-90, f1=40)),
    (45.3, "s", dict(sink=20, bend=8)),
    (46.2, "s", dict(sink=16, bend=4, ga=80, gr=60, fa=30, fr=45, f0=None, f1=None)),
    (46.8, "s", dict(sink=12, bend=6, ga=30, gr=55, fa=20, fr=50)),
    (50.0, "r", dict(x=-2820, bend=8)),
    (50.3, "o", dict(sink=18, bend=10, ga=150, gr=60)),
    (51.5, "s", dict(sink=10, bend=0, nod=8, ga=25, gr=55, fa=20, fr=50)),
    (52.6, "o", dict(nod=-12, bend=-6, ga=178, gr=72)),
    (60.0, "h", {}),
], dict(BASE, face=1))
BR = chaves([
    (0.0, "h", dict(x=860, sink=10, bend=2, ga=150, gr=40, sa=205)), (1.9, "h", {}),
    (2.25, "o", dict(ga=178, gr=70, sa=180, nod=-10)), (3.0, "s", dict(nod=0, **GB)),
    (4.2, "o", dict(sink=20, bend=12)),
    (5.0, "r", dict(x=130, bend=24)),
    (5.05, "o", dict(x=125, sink=20, bend=6, ga=92, gr=66, sa=95)),
    (5.3, "s", dict(x=145, sink=14, **GB)),
    (5.5, "o", dict(x=150, ga=70, gr=40, sa=175, bend=-4, nod=15)), (5.75, "o", dict(x=160, bend=-8, nod=20)),
    (6.0, "s", dict(nod=0, bend=4)), (6.3, "s", dict(nod=-15)),
    (6.55, "o", dict(x=110, bend=30, nod=25, sink=20)),
    (6.75, "o", dict(x=-20, bend=10, nod=5)),
    (6.95, "s", dict(spin=1.0, nod=0, bend=4, sink=14, **GB)),                                                   # vira para o Kenzo
    (7.3, "o", dict(ga=300, gr=45, sa=262, jy=40, sink=6)),
    (7.6, "i", dict(jy=0, sink=32, bend=34, ga=60, gr=66, sa=28)),
    (7.9, "s", dict(sink=14, bend=8, **GB)),
    (8.2, "o", dict(x=-60, jy=60, bend=-30, nod=-20)),
    (8.55, "o", dict(x=-350, jy=0, sink=20, bend=4, ga=300, gr=45, sa=262, nod=0)),
    (8.7, "i", dict(sink=32, bend=30, ga=60, gr=66, sa=28)),                                                     # martelo no chão: lajes sobem
    (8.85, "o", dict(ga=330, gr=45, sa=300, sink=14, bend=0)),
    (8.95, "o", dict(ga=110, gr=66, sa=100, bend=14)),                                                           # rebate laje 1
    (9.12, "o", dict(ga=320, gr=45, sa=280, bend=-4)),
    (9.25, "o", dict(ga=100, gr=66, sa=95, bend=14)),                                                            # rebate laje 2
    (9.5, "s", dict(bend=4, sink=14, **GB)),
    (10.15, "o", dict(x=-420, bend=-20, nod=-16)), (10.35, "s", dict(nod=0, bend=4)),
    (10.45, "o", dict(ga=300, gr=45, sa=262)), (10.55, "o", dict(ga=110, gr=66, sa=100, bend=12)),               # rebate a bola de fogo
    (10.75, "s", dict(bend=4, **GB)),
    (10.9, "o", dict(ga=300, gr=45, sa=262, bend=-6)), (11.0, "o", dict(ga=95, gr=70, sa=95, bend=16)),          # arremessa o martelo
    (11.3, "s", dict(ga=70, gr=48, fa=55, fr=38, bend=6)),
    (11.9, "r", dict(x=-170, bend=20)),
    (11.95, "o", dict(x=-140, nod=20, bend=-14, ga=60, gr=40)),
    (12.2, "o", dict(x=-170, ga=93, gr=72, fa=40, fr=30, nod=0, bend=14)),
    (12.45, "o", dict(x=-200, nod=18, bend=-12, ga=70, gr=48, fa=55, fr=38)),
    (12.6, "o", dict(x=-220, nod=22, bend=-16)),
    (12.75, "s", dict(x=-180, nod=-10, bend=-10)),
    (12.85, "o", dict(x=-130, nod=20, bend=30)),                                                                 # cabeçada
    (13.0, "s", dict(x=-140, nod=0, bend=6)),
    (13.15, "o", dict(x=-200, jy=60, bend=-30, nod=-25)),
    (13.45, "i", dict(x=-320, jy=0, sink=30, bend=10, nod=0)),
    (13.6, "o", dict(ga=95, gr=72, fa=55, fr=38, sink=16, bend=-4, sa=100)),                                     # estende a mão: chama o martelo
    (13.95, "s", dict(x=-250)),
    (14.05, "o", dict(ga=300, gr=45, sa=262, fa=None, x=-230)),
    (14.1, "o", dict(ga=100, gr=66, sa=95, bend=16, x=-200)),
    (14.6, "s", dict(sink=14, bend=6, **GB)),
    (15.0, "s", dict(x=-250)),
    (15.2, "o", dict(ga=178, gr=70, sa=180, nod=-10, fa=170, fr=60)),                                           # Lanças do Trovão
    (15.32, "o", dict(ga=300, gr=50, sa=262, fa=None)), (15.4, "o", dict(ga=110, gr=72, sa=100, bend=14)),
    (15.62, "o", dict(ga=300, gr=50, sa=262, bend=-4)), (15.75, "o", dict(ga=110, gr=72, sa=100, bend=14)),
    (15.97, "o", dict(ga=300, gr=50, sa=262, bend=-4)), (16.1, "o", dict(ga=110, gr=72, sa=100, bend=16)),
    (16.5, "s", dict(bend=4, nod=0, **GB)), (16.95, "s", dict(sink=20, nod=-6)),
    (17.05, "o", dict(nod=18, bend=-10)), (17.12, "o", dict(nod=-12, bend=-16)), (17.19, "o", dict(nod=20, bend=-12)),
    (17.26, "o", dict(nod=-14, bend=-18)), (17.33, "o", dict(nod=22, bend=-14, x=-270)),
    (17.45, "o", dict(x=-330, jy=60, bend=-30, nod=-20)),
    (17.7, "l", dict(x=-1300, jy=30, bend=-36)),                                                                # atravessa a casa
    (17.82, "i", dict(x=-1340, jy=0, rot=-86, sink=10, bend=0, nod=10, ga=170, gr=50)),                          # deitado
    (17.95, "o", dict(rot=-30, sink=50, bend=40, nod=0, ga=60, gr=45)),
    (18.1, "o", dict(rot=0, sink=22, bend=10, ga=92, gr=60, sa=95)),
    (18.5, "s", dict(sa=95 + 360*3)),                                                                           # martelo girando: escudo
    (18.56, "o", dict(ga=60, gr=45, sa=150 + 360*3)), (18.6, "h", dict(sa=150, fa=150, fr=60)),
    (18.65, "o", dict(fa=100, fr=72, bend=16)),                                                                  # arremessa a pedra
    (18.85, "s", dict(fa=None, bend=4)),
    (20.6, "s", dict(sink=24, bend=14, nod=-10)),
    (21.4, "s", dict(x=-1220)),
    (22.4, "s", dict(jy=420, spin=6.0, ga=170, gr=50, fa=10, fr=60, bend=-20, f0=-20, f0y=-40, f1=30, f1y=-10)),  # preso no furacão
    (22.85, "s", dict(jy=460, spin=7.0, x=-1250)),
    (23.25, "l", dict(x=-2350, jy=200, bend=-40, nod=-20)),
    (23.55, "i", dict(x=-2250, jy=0, rot=-86, sink=10, bend=0, nod=15, f0=None, f1=None, f0y=0, f1y=0, ga=170, gr=50, fa=None, spin=7.0)),
    (23.75, "s", dict(nod=0)),
    (23.9, "o", dict(rot=-30, sink=50, bend=40, ga=60, gr=45)),
    (24.05, "o", dict(rot=0, sink=20, bend=6, nod=0, **GB)),
    (24.2, "o", dict(sink=34, bend=20)),
    (24.4, "o", dict(x=-1700, jy=220, sink=0, bend=-6, f0y=-30, f1y=-30)),
    (24.65, "i", dict(x=-1150, jy=0, sink=30, bend=14, f0y=0, f1y=0)),
    (24.9, "o", dict(ga=92, gr=66, sa=92, sink=26, bend=12, f0=-90, f1=40)),
    (26.0, "s", dict(x=-1180, sink=28, bend=4)), (27.0, "s", dict(x=-1120, sink=30, bend=16)),
    (27.6, "o", dict(x=-1350, jy=60, sink=20, bend=-12, ga=150, gr=50, sa=200, f0=None, f1=None)),
    (27.9, "i", dict(x=-1400, jy=0, sink=30, bend=10)), (28.0, "s", dict(sink=16, bend=4, **GB)),
    (28.4, "r", dict(x=-850, bend=22)),
    (28.45, "o", dict(x=-830, nod=20, bend=-14)),
    (28.65, "o", dict(ga=300, gr=45, sa=262, nod=0, bend=-4)), (28.8, "o", dict(ga=100, gr=66, sa=95, bend=14)),
    (29.1, "o", dict(x=-800, nod=30, bend=-24)),
    (29.3, "s", dict(x=-830, nod=0, bend=6, **GB)),
    (29.4, "o", dict(ga=92, gr=66, sa=92, bend=10)),
    (29.6, "o", dict(ga=300, gr=45, sa=262)), (29.7, "o", dict(ga=100, gr=66, sa=95, bend=14)),
    (29.88, "o", dict(ga=330, gr=45, sa=290, bend=-6)), (30.0, "o", dict(ga=110, gr=66, sa=100, bend=18, x=-780)),
    (30.5, "s", dict(sink=14, bend=4, x=-900, **GB)),
    (31.3, "s", dict(nod=-8)),                                                                                   # olhos acendem
    (31.6, "o", dict(ga=150, gr=60, sa=180, fa=150, fr=60, nod=-10)),
    (32.2, "s", dict(lev=0)),
    (33.5, "s", dict(jy=260, lev=1, ga=165, fa=160, nod=-12)),
    (34.6, "s", dict(jy=300, ga=120, gr=60, fa=60, fr=55, nod=0)),
    (35.6, "s", dict(jy=330, ga=178, gr=70, sa=180, fa=178, fr=70, nod=-16)),
    (36.0, "o", dict(ga=95, gr=70, sa=95, fa=95, fr=70, nod=10, bend=20)),
    (36.2, "h", {}),
    (37.2, "s", dict(jy=280)),
    (37.6, "i", dict(jy=0, lev=0, sink=30, bend=10, nod=0, fa=None, **GB)),
    (38.0, "s", dict(sink=12, bend=2)),
    (40.0, "s", dict(nod=-6, sink=18)), (41.3, "s", dict(sink=22, bend=-6)),
    (41.6, "o", dict(x=-950, jy=40, bend=-20, nod=-10, ga=92, gr=60, sa=200)),
    (41.9, "i", dict(x=-1000, jy=0, sink=30, bend=10)),
    (43.8, "s", dict(sink=18, bend=-6, **GB)),
    (44.3, "o", dict(ga=95, gr=70, sa=95, fa=95, fr=70, bend=16)),
    (44.5, "h", {}),
    (44.6, "o", dict(x=-1250, jy=120, bend=-35, nod=-25, fa=None, ga=200, gr=60)),
    (45.4, "l", dict(x=-3350, jy=80, bend=-40, spin=3.0)),
    (45.6, "i", dict(x=-3420, jy=0, rot=-87, sink=10, bend=0, nod=22, ga=170, gr=50)),                          # nocauteado no chão
    (47.6, "s", dict(nod=10)),
    (48.3, "o", dict(rot=-30, sink=55, bend=40, ga=60, gr=45)),
    (48.7, "s", dict(rot=0, sink=50, bend=22, nod=8, ga=100, gr=62)),
    (49.8, "s", dict(sink=46, bend=14, nod=-6, ga=80, gr=55)),
    (50.6, "o", dict(sink=52, bend=14, nod=16, ga=160, gr=62, fa=150, fr=55)),                                   # rende-se
    (60.0, "h", {}),
], dict(BASE, face=-1))

EXPR = {"kenzo": [(0, "determinado"), (4.2, "grito"), (5.4, "furioso"), (6.2, "grito"), (7.4, "choque"), (7.9, "furioso"),
                  (8.9, "determinado"), (9.1, "grito"), (10.3, "furioso"), (11.0, "choque"), (11.4, "furioso"), (12.2, "dor"),
                  (12.4, "grito"), (12.85, "dor"), (13.1, "grito"), (13.8, "dor"), (14.8, "irritado"), (15.4, "choque"),
                  (16.35, "dor"), (16.45, "grito"), (17.0, "furioso"), (17.4, "grito"), (17.8, "furioso"), (19.0, "grito"), (23.4, "sorrindo"),
                  (24.8, "grito"), (27.6, "choque"), (28.0, "furioso"), (28.8, "dor"), (29.0, "grito"), (29.7, "dor"),
                  (30.7, "cansada"), (35.8, "choque"), (36.3, "dor"), (38.0, "cansada"), (38.6, "determinado"), (39.6, "grito"),
                  (41.9, "furioso"), (43.0, "grito"), (45.3, "determinado"), (46.8, "serio"), (51.5, "sorrindo"), (52.6, "feliz")],
        "bruno": [(0, "serio"), (2.1, "grito"), (3.0, "determinado"), (4.2, "grito"), (5.5, "irritado"), (6.55, "dor"),
                  (6.95, "furioso"), (7.3, "grito"), (8.2, "dor"), (8.6, "grito"), (10.15, "dor"), (10.4, "furioso"), (11.0, "grito"),
                  (11.95, "dor"), (12.2, "grito"), (12.45, "dor"), (12.8, "furioso"), (13.15, "dor"), (13.6, "sorrindo"),
                  (14.05, "grito"), (15.2, "grito"), (16.5, "sorrindo"), (17.05, "dor"), (18.1, "furioso"), (20.6, "choque"),
                  (22.4, "dor"), (24.0, "furioso"), (24.9, "grito"), (27.6, "choque"), (28.0, "furioso"), (28.45, "dor"),
                  (28.7, "grito"), (29.1, "dor"), (29.4, "grito"), (30.5, "sorrindo"), (31.3, "serio"), (31.6, "furioso"),
                  (33.5, "grito"), (36.6, "sorrindo"), (40.3, "choque"), (41.6, "dor"), (43.8, "furioso"), (44.3, "grito"),
                  (44.5, "dor"), (45.6, "nocaute"), (48.0, "dor"), (49.8, "choque"), (50.6, "cansada")]}
def expr(kind, ta):
    e = "neutro"
    for t, x in EXPR[kind]:
        if ta >= t: e = x
    return e

# ================================================================== estados
SUP_B = (31.3, 38.2)
SUP_K = (39.0, 46.2)
T_RASGO = 16.35
def fogo_k(ta):
    k = .5 + .5*any(h - .25 < ta < h + .2 for h in (5.05, 5.5, 5.75, 8.2, 9.2, 10.3, 10.45, 11.95, 12.45, 12.6, 13.15, 18.9, 28.45, 29.4))
    if 16.4 < ta < 17.6 or 18.0 < ta < 18.6: k = 1.8
    if 19.0 < ta < 23.0: k = 1.3
    if 24.8 < ta < 27.6: k = 1.4
    if 39.0 < ta < 44.6: k = 1.6 + .8*seg(ta, 42.0, 44.4)
    if ta > 44.6: k = mix(2.0, .35, seg(ta, 44.6, 47.0))
    if 52.6 < ta: k = 1.3
    return k
def carga_b(ta):
    c = .25
    if 1.9 < ta < 3.0 or 15.0 < ta < 16.3 or 24.8 < ta < 27.6: c = 1.0
    if SUP_B[0] < ta < 36.4: c = 1.4
    if 44.0 < ta < 44.5: c = 1.2
    return c
def furia_k(ta): return seg(ta, 16.38, 16.5)*(1 - seg(ta, 17.5, 18.0))   # ataque de fúria do Kenzo
def martelo_na_mao(ta): return not (11.0 <= ta < 13.95 or ta >= 44.5)
def elmo_na_cabeca(ta): return ta < 44.55

# ================================================================== elmo nórdico de duas asas, olhos, capa
def _pena(L, w, cor, cor2):
    """uma pena: lâmina com ponta, haste central e dois cortes na borda."""
    return (f'<path d="M0 0 Q{w*.62:.1f} {-L*.42:.1f} {w*.1:.1f} {-L:.1f} Q{-w*.12:.1f} {-L*.95:.1f} {-w*.46:.1f} {-L*.55:.1f} Q{-w*.52:.1f} {-L*.2:.1f} 0 0Z" '
            f'fill="{cor}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M0 {-L*.04:.1f} Q{w*.1:.1f} {-L*.5:.1f} {w*.06:.1f} {-L*.9:.1f}" fill="none" stroke="{cor2}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M{-w*.44:.1f} {-L*.5:.1f} L{-w*.2:.1f} {-L*.46:.1f} M{w*.42:.1f} {-L*.36:.1f} L{w*.18:.1f} {-L*.38:.1f}" stroke="{TINTA}" stroke-width="3"/>')
def _asa(bx, by, s, cor, cor2, ang=0.0, sombra="#9BA3B0"):
    """asa nórdica em leque: 6 penas longas (primárias) e 4 curtas por cima (cobertura), presa num botão."""
    o = f'<g transform="translate({bx:.1f},{by:.1f}) rotate({ang:.1f})">'
    for i in range(6):
        a = -76 + i*11; L = s*(1.3 - i*.09)
        o += f'<g transform="translate({-i*s*.025:.1f},{i*s*.02:.1f}) rotate({a:.1f})">{_pena(L, s*.3, sombra if i < 2 else cor, "#7E8796")}</g>'
    for i in range(4):
        a = -62 + i*15; L = s*(.62 - i*.05)
        o += f'<g transform="translate({s*.04:.1f},{s*.03:.1f}) rotate({a:.1f})">{_pena(L, s*.34, cor2, "#A9B2BF")}</g>'
    o += f'<ellipse cx="0" cy="0" rx="{s*.2:.1f}" ry="{s*.15:.1f}" fill="#C9A24A" stroke="{TINTA}" stroke-width="7"/></g>'
    return o
def elmo_svg(cx, cy, r, rachado=False):
    o = _asa(cx - .05*r, cy - .8*r, .85*r, "#B8BFCA", "#D7DCE3", -6, "#8E97A5")               # asa do lado de lá (aparece atrás da cúpula)
    dome = f"M{cx - 1.05*r:.0f} {cy - .16*r:.0f} A{1.05*r:.0f} {1.1*r:.0f} 0 0 1 {cx + 1.05*r:.0f} {cy - .16*r:.0f}Z"
    o += f'<path d="{dome}" fill="#8E98A6" stroke="{TINTA}" stroke-width="11"/>'
    o += f'<path d="M{cx - .55*r:.0f} {cy - .8*r:.0f} A{.9*r:.0f} {.9*r:.0f} 0 0 1 {cx + .4*r:.0f} {cy - 1.02*r:.0f}" fill="none" stroke="#C3CBD6" stroke-width="{.1*r:.0f}" stroke-linecap="round"/>'
    o += f'<path d="M{cx + .05*r:.0f} {cy - 1.12*r:.0f} L{cx + .05*r:.0f} {cy - .3*r:.0f}" stroke="#6E7886" stroke-width="{.09*r:.0f}"/>'
    o += f'<rect x="{cx - 1.08*r:.0f}" y="{cy - .34*r:.0f}" width="{2.16*r:.0f}" height="{.22*r:.0f}" rx="6" fill="#C9A24A" stroke="{TINTA}" stroke-width="9"/>'
    for i in range(6): o += f'<circle cx="{cx - .9*r + i*.36*r:.0f}" cy="{cy - .23*r:.0f}" r="{.035*r:.1f}" fill="#7A5A1E"/>'
    o += f'<rect x="{cx + .26*r:.0f}" y="{cy - .2*r:.0f}" width="{.13*r:.0f}" height="{.42*r:.0f}" rx="5" fill="#8E98A6" stroke="{TINTA}" stroke-width="8"/>'
    o += f'<circle cx="{cx - .32*r:.0f}" cy="{cy - .42*r:.0f}" r="{.17*r:.0f}" fill="#C9A24A" stroke="{TINTA}" stroke-width="8"/>'   # disco da têmpora
    o += _asa(cx - .32*r, cy - .46*r, 1.05*r, "#EEF1F5", "#FFFFFF", 6)                 # asa grande do lado de cá, presa na têmpora
    if rachado:
        o += f'<polyline points="{cx - .1*r:.0f},{cy - 1.08*r:.0f} {cx + .05*r:.0f},{cy - .8*r:.0f} {cx - .12*r:.0f},{cy - .6*r:.0f} {cx + .08*r:.0f},{cy - .34*r:.0f}" fill="none" stroke="{TINTA}" stroke-width="8"/>'
    return o

def olhos_acesos(cor, k, tr):
    if k <= 0: return ""
    o = ""; fl = .85 + .15*math.sin(tr*40)
    for ex, s in ((210.6, .86), (283.4, 1.0)):
        o += (f'<ellipse cx="{ex:.0f}" cy="225" rx="{60*s*k:.0f}" ry="{40*s*k:.0f}" fill="{cor}" opacity="{.35*k*fl:.2f}"/>'
              f'<path d="M{ex + 18*s:.0f} 225 L{ex - 150*k:.0f} {215 - 20*k:.0f} L{ex - 140*k:.0f} {232:.0f}Z" fill="{cor}" opacity="{.55*k:.2f}"/>'
              f'<ellipse cx="{ex:.0f}" cy="225" rx="{18*s:.0f}" ry="{20*s:.0f}" fill="{cor}"/><ellipse cx="{ex:.0f}" cy="223" rx="{8*s:.0f}" ry="{9*s:.0f}" fill="#FFFFFF"/>')
    return o

def capa_u(p, ta, tr):
    nx, ny = p["neck"]; L = 112.0
    if ta >= T_RASGO: L *= .52
    vel = p["mola"]; lift = .28 + .035*abs(vel) + .1*math.sin(tr*4.3) + .25*seg(ta, 39.0, 40.3) + .35*(16.85 < ta < 17.5) + .5*(19.0 < ta < 21.0)
    lift = min(lift, 1.25)
    n = 7; frente, tras = [], []
    for i in range(n + 1):
        u = i/n; a = lift*u**1.2 + .05*math.sin(tr*8 - u*5)
        x = nx - 6 - math.sin(a)*L*u - 10*u; y = ny - 2 + math.cos(a)*L*u
        w = 8 + 30*u
        frente.append((x + math.cos(a)*w*.35, y + math.sin(a)*w*.35)); tras.append((x - math.cos(a)*w*.65, y - math.sin(a)*w*.65))
    barra = []
    if ta >= T_RASGO:
        a, b = frente[-1], tras[-1]
        for j in range(1, 6): u = j/6; barra.append((mix(a[0], b[0], u) + (9 if j % 2 else -6), mix(a[1], b[1], u) + (14 if j % 2 else -4)))
    pts = frente + barra + tras[::-1]
    o = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#5C0F1A" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round"/>'
    pp2 = " ".join(f"{x:.1f},{y:.1f}" for x, y in frente + barra + [(mix(f[0], t[0], .45), mix(f[1], t[1], .45)) for f, t in zip(frente[::-1], tras[::-1])])
    o += f'<polygon points="{pp2}" fill="#A3202E"/>'
    o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in frente)}" fill="none" stroke="#E8A040" stroke-width="3.5"/>'
    if T_RASGO <= ta < T_RASGO + 2.5 and barra:
        q = clamp(1 - (ta - T_RASGO)/2.5)
        o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in [frente[-1]] + barra + [tras[-1]])}" fill="none" stroke="#FF9A30" stroke-width="{6*q:.1f}" opacity="{q:.2f}"/>'
        for x, y in barra[::2]: o += chama(x, y, 9*q, tr, int(x), "fogo", .9)
    return o

def pedaco_capa(ta, tr):
    e = ta - T_RASGO
    if not 0 <= e < 2.2: return ""
    p0 = mw(pose("kenzo", T_RASGO), pose("kenzo", T_RASGO)["neck"]); x = p0[0] + 160 + 420*e; y = p0[1] + 160 - 520*e + 260*e*e
    s = 1 - .45*e/2.2; ang = 40*e + 15*math.sin(tr*6); q = clamp(1 - e/2.2)
    d = "M-70 -40 Q0 -60 70 -40 L80 30 L50 10 L30 40 L0 15 L-25 45 L-45 12 L-75 35Z"
    o = (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s*1.6:.2f})"><path d="{d}" fill="#A3202E" stroke="{TINTA}" stroke-width="6"/>'
         f'<path d="M-70 -40 Q0 -60 70 -40" fill="none" stroke="#FF9A30" stroke-width="{7*q:.1f}"/></g>')
    return o + chama(x, y - 40*s, 50*q*s, tr, 4, "fogo", 1.0) + brasas_em(x, y, tr, 16, 21, 120)

# ================================================================== boneco
def boneco(kind, ta, tr, ta_exp=None):
    te = ta if ta_exp is None else ta_exp
    p = pose(kind, ta); ex = expr(kind, te); pisc = (ta % 3.3) < .08
    o = ""
    if kind == "kenzo":
        o += capa_u(p, te, tr)
        far = p["far"]; o += tubo(far) + junta(far[1]) + FR.manopla_u(far, fogo_k(te)*.85, "fogo", tr, 3)
    else:
        far = p["far"]; o += tubo(far) + junta(far[1]) + mao3(far[2])
    for j in (0, 1):
        fx_, fy_, fa = p["feet"][j]
        o += tubo([p["hip"], p["knees"][j], (fx_, fy_)]) + junta(p["knees"][j]) + RG._sapato(fx_, fy_, fa)
    o += tronco3(p["hip"], p["neck"], RG.LW*1.5)
    hx, hy = p["head"]; k = RG.CAB_R/TR.R_CAB
    cab = TR._cabeca(kind, 205, 222, "lado", ex, pisc, p["mola"]) + '<circle cx="205" cy="222" r="140" fill="url(#cab3)"/>'
    if kind == "bruno":
        if elmo_na_cabeca(te): cab += elmo_svg(205, 222, 140)
        cab += olhos_acesos("#7FE8FF", clamp(seg(te, SUP_B[0], SUP_B[0] + .25)*(1 - seg(te, SUP_B[1] - .4, SUP_B[1]))), tr)
    else:
        cab += olhos_acesos("#FFB040", clamp(seg(te, SUP_K[0], SUP_K[0] + .25)*(1 - seg(te, SUP_K[1] - .6, SUP_K[1]))), tr)
        cab += olhos_acesos("#FF2A1A", furia_k(te), tr)
    o += f'<g transform="translate({hx:.2f},{hy:.2f}) rotate({p["head_rot"]:.1f}) scale({k:.4f}) translate(-205,-222)">{cab}</g>'
    near = p["near"]
    if kind == "kenzo":
        o += tubo(near) + junta(near[1]) + FR.manopla_u(near, fogo_k(te), "fogo", tr, 9)
    else:
        if martelo_na_mao(te): o += FR.martelo_u(p["grip"], p["sa"], carga_b(te), tr)
        o += tubo(near) + junta(near[1]) + mao3(near[2])
    X, sc, dy = p["X"], p["sc"], p["dy"]; ss = 1/(1 + p["jy"]/250)
    sombra = f'<ellipse cx="{X:.0f}" cy="{FLOOR + dy + 6:.0f}" rx="{110*ss*sc:.0f}" ry="{16*ss*sc:.0f}" fill="#000" opacity="{.4*ss:.2f}"/>'
    dx = tremor_golpe(kind, tr); sx_, sy_ = estica(kind, te)
    return sombra + (f'<g transform="translate({X + dx:.1f},{FLOOR + dy:.1f}) scale({sx_:.3f},{sy_:.3f})">'
                     f'<g transform="scale({p["xs"]*K*sc:.4f},{K*sc:.4f})">{o}</g></g>')

def tremor_golpe(kind, tr):
    for h, quem, k, _ in GOLPES:
        age = tr - rt(h)
        if quem == kind and 0 <= age < .2: return 14*k*(1 - age/.2)*(1 if int(age*30) % 2 else -1)
    return 0.0
def estica(kind, ta):
    q = 0.0
    if kind == "kenzo":
        q += .10*math.sin(math.pi*seg(ta, 5.95, 6.1)) - .12*math.sin(math.pi*seg(ta, 6.1, 6.35)) + .14*math.sin(math.pi*seg(ta, 6.8, 7.05))
        q += -.14*math.sin(math.pi*seg(ta, 16.95, 17.2)) + .12*math.sin(math.pi*seg(ta, 30.4, 30.7)) + .12*math.sin(math.pi*seg(ta, 41.05, 41.4))
        q += -.12*math.sin(math.pi*seg(ta, 44.2, 44.5))
    else:
        q += .12*math.sin(math.pi*seg(ta, 7.6, 7.8)) + .12*math.sin(math.pi*seg(ta, 8.7, 8.85)) + .16*math.sin(math.pi*seg(ta, 17.6, 17.85))
        q += .14*math.sin(math.pi*seg(ta, 23.55, 23.8)) + .12*math.sin(math.pi*seg(ta, 24.65, 24.85)) + .14*math.sin(math.pi*seg(ta, 37.6, 37.9))
        q += .14*math.sin(math.pi*seg(ta, 45.6, 45.9))
    return 1 + q*.6, 1 - q

EM3 = [(4.0, 4.2), (18.95, 19.2), (24.0, 24.4), (31.0, 32.2), (38.6, 40.0), (45.6, 50.0)]
def ta_desenho(tr):
    ta = TEMPO(tr)
    for a, b in EM3:
        if a <= ta < b: return max(a, TEMPO(math.floor(tr*30/3)*3/30))
    return ta

# ================================================================== objetos destrutíveis
class Dest:
    """objeto montado de blocos; quebra em ta=t: blocos voam do ponto de impacto, quicam no chão e assentam."""
    def __init__(s, pecas, t, origem, forca=1.0, vies=(0, 0), cor="#4A525C", seed=0, alt=None, luz=None):
        s.pecas, s.t, s.o, s.f, s.vies, s.cor, s.seed, s.alt, s.luz = pecas, t, origem, forca, vies, cor, seed, alt, luz
        s.x = sum(p[0] + p[2]/2 for p in pecas)/len(pecas)
        s.sim = [s._simula(i, pc) for i, pc in enumerate(pecas)]
    def _simula(s, i, pc):
        r = random.Random(s.seed*100 + i); x, y, w, h = pc[:4]; cx, cy = x + w/2, y + h/2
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
    def svg(s, ta, x0=-1e9, x1=1e9):
        if not x0 - 900 < s.x < x1 + 900: return ""
        if ta < s.t:
            o = ""
            for i, pc in enumerate(s.pecas):
                x, y, w, h = pc[:4]; cor = pc[4] if len(pc) > 4 else s.cor
                o += (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="{cor}" stroke="{TINTA}" stroke-width="8"/>'
                      f'<rect x="{x + 6:.0f}" y="{y + 5:.0f}" width="{max(1, w - 12):.0f}" height="7" fill="#FFFFFF" opacity=".14"/>')
            if s.alt: o += s.alt
            return o
        e = ta - s.t; k = min(299, int(e*60)); o = ""
        for i, (tr_, tam) in enumerate(s.sim):
            cx, cy, ang = tr_[k]; pc = s.pecas[i]; o += _bloco(cx, cy, tam, ang, s.seed*31 + i, pc[4] if len(pc) > 4 else s.cor)
        return o
    def poeira(s, ta):
        e = ta - s.t
        if not 0 <= e < 1.6: return ""
        return (fumaca(s.x, FLOOR - 120, e, 7, .9*s.f, s.seed + 7, 1.3, "#5E5A66") + FX.poeira(s.x, FLOOR, e, n=24, s=2.2*s.f, dur=1.6)
                + FX.faiscas(s.x, FLOOR - 200, e, n=30, seed=s.seed, cor="#E8DCC8", vel=1300, g=1800, dur=.9))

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
    return [(x + i*90 + (45 if j % 2 else 0), FLOOR - 95*(j + 1), 90, 95) for j in range(4) for i in range(3)]
def _coluna(x):
    return [(x - 80, FLOOR - 115*(j + 1), 160, 115) for j in range(7)] + [(x - 105, FLOOR - 860, 210, 60)]
def _lanterna(x):
    return [(x - 60, FLOOR - 50, 120, 50), (x - 24, FLOOR - 230, 48, 180), (x - 55, FLOOR - 330, 110, 100), (x - 82, FLOOR - 372, 164, 42)]
def _rocha(x):
    return [(x - 170, FLOOR - 150, 190, 150), (x + 10, FLOOR - 190, 170, 190), (x - 90, FLOOR - 300, 170, 150), (x + 120, FLOOR - 110, 110, 110)]
def _torre(x):
    return [(x - 70 + (8 if j % 2 else -8), FLOOR - 100*(j + 1), 140, 100) for j in range(9)] + [(x - 95, FLOOR - 960, 190, 60)]
def _obelisco(x):
    return [(x - 70 + j*6, FLOOR - 130*(j + 1), 140 - j*12, 130) for j in range(8)]
def _casa(x):
    """casa velha, grande, de madeira e pedra gasta, sem luz: blocos faltando, tábuas tortas, telhado com buracos."""
    o = []; r = random.Random(41); W, H = 140, 110
    cores = ("#5E4E3E", "#54463A", "#4A3E32", "#665444", "#4E4438")
    for j in range(6):            # 7 colunas × 6 fiadas = paredes de 2 andares
        for i in range(7):
            if (i, j) in ((1, 3), (5, 2), (6, 5), (0, 5)): continue   # blocos que já caíram
            o.append((x - 490 + i*W, FLOOR - H*(j + 1), W, H, cores[r.randrange(5)]))
    for j in range(5):            # telhado em degraus de telhas
        w = 1100 - j*200; n = max(1, int(w//130))
        for i in range(n):
            if r.random() < .12: continue
            o.append((x - w/2 + i*(w/n), FLOOR - 660 - j*70, w/n, 70, "#4A2C26" if (i + j) % 2 else "#5A3630"))
    o.append((x + 230, FLOOR - 940, 70, 160, "#4A4644"))   # chaminé quebrada
    return o
def _casa_alt(x):
    T = TINTA; Y = FLOOR; o = []
    o.append(f'<polygon points="{x - 560},{Y - 650} {x},{Y - 1020} {x + 560},{Y - 650}" fill="#4E302A" stroke="{T}" stroke-width="10" stroke-linejoin="round"/>')
    o += [f'<line x1="{x - 560 + i*56}" y1="{Y - 650}" x2="{x}" y2="{Y - 1020}" stroke="#3A221E" stroke-width="4"/>' for i in range(1, 20)]
    o.append(f'<polygon points="{x - 210},{Y - 760} {x - 120},{Y - 800} {x - 90},{Y - 720} {x - 180},{Y - 700}" fill="#141418"/>')   # buraco no telhado
    o.append(f'<polygon points="{x + 150},{Y - 700} {x + 250},{Y - 730} {x + 230},{Y - 670}" fill="#141418"/>')
    o.append(f'<rect x="{x + 230}" y="{Y - 960}" width="70" height="160" fill="#4A4644" stroke="{T}" stroke-width="8"/>')
    o.append(f'<polygon points="{x + 230},{Y - 960} {x + 265},{Y - 990} {x + 300},{Y - 960}" fill="#4A4644" stroke="{T}" stroke-width="6"/>')
    o.append(f'<rect x="{x - 490}" y="{Y - 345}" width="980" height="16" fill="#3A2C22" stroke="{T}" stroke-width="5"/>')     # viga entre andares, torta
    # porta caída de lado e janelas escuras, tábuas pregadas em X
    o.append(f'<rect x="{x - 80}" y="{Y - 230}" width="140" height="230" fill="#141216" stroke="{T}" stroke-width="8"/>')
    o.append(f'<rect x="{x - 70}" y="{Y - 225}" width="60" height="225" fill="#3A2818" stroke="{T}" stroke-width="6" transform="rotate(-9 {x - 40} {Y})"/>')
    for wx, wy in ((x - 360, Y - 300), (x + 200, Y - 300), (x - 360, Y - 560), (x + 200, Y - 560), (x - 80, Y - 560)):
        o.append(f'<rect x="{wx}" y="{wy}" width="130" height="110" fill="#121218" stroke="{T}" stroke-width="8"/>')
        o.append(f'<line x1="{wx - 10}" y1="{wy + 10}" x2="{wx + 140}" y2="{wy + 100}" stroke="#5A4634" stroke-width="16" stroke-linecap="round"/>')
        o.append(f'<line x1="{wx - 10}" y1="{wy + 95}" x2="{wx + 140}" y2="{wy + 20}" stroke="#4E3E2E" stroke-width="14" stroke-linecap="round"/>')
    for a, b, c, d in ((x - 430, Y - 640, x - 380, Y - 470), (x - 380, Y - 470, x - 410, Y - 380), (x + 420, Y - 250, x + 360, Y - 90),
                       (x + 30, Y - 640, x + 70, Y - 590)):   # rachaduras
        o.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#1A1410" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M{x - 490},{Y - 30} q 120,-60 260,-10 t 300,-20 t 430,30 L {x + 490},{Y} L {x - 490},{Y} Z" fill="#2E3A2A" opacity=".8"/>')   # mato na base
    return "".join(o)
def _luz_lanterna(x): return f'<rect x="{x - 40:.0f}" y="{FLOOR - 318:.0f}" width="80" height="74" fill="#FFC060" opacity=".85"/>' + halo(x, FLOOR - 280, 220, "gFo", .7)
D = Dest
OBJ = {
    "COL_L3": D(_coluna(-3300), 45.38, (-3300, FLOOR - 250), 1.2, (-600, -100), seed=11),
    "COL_L2": D(_coluna(-2900), 45.23, (-2900, FLOOR - 250), 1.3, (-700, -150), seed=12),
    "COL_L1": D(_coluna(-2400), 23.25, (-2400, FLOOR - 450), 1.2, (-500, -200), seed=13),
    "ARCO": D(_arco(-1750), 10.85, (-1700, FLOOR - 520), 1.1, (-600, 0), seed=2),
    "CASA": D(_casa(-1500), 17.7, (-1150, FLOOR - 260), 1.6, (-700, -300), cor="#5E4E3E", seed=14, alt=_casa_alt(-1500)),
    "LANTERNA": D(_lanterna(-750), 27.6, (-750, FLOOR - 300), 1.0, (0, -200), seed=15, alt=_luz_lanterna(-750)),
    "ARVORE": D(_arvore(-150), 34.8, (-150, FLOOR - 300), .9, (0, 0), cor="#4A3A30", seed=3),
    "MURO2": D(_muro(560), 14.45, (560, FLOOR - 200), 1.0, (600, -100), seed=16),
    "TORRE": D(_torre(980), 36.3, (700, FLOOR - 300), 1.3, (700, -200), seed=17),
    "MURO": D(_muro(1120), 11.4, (1150, FLOOR - 250), 1.0, (700, -100), seed=4),
    "LANTERNA_R": D(_lanterna(1480), 15.95, (1450, FLOOR - 200), 1.0, (400, -100), seed=18, alt=_luz_lanterna(1480)),
    "ESTATUA": D(_estatua(1700), 9.75, (1700, FLOOR - 420), 1.0, (500, 0), seed=1),
    "PEDRA_R": D(_rocha(1950), 34.3, (1950, FLOOR - 100), 1.2, (0, -300), cor="#5A5450", seed=19),
    "OBELISCO": D(_obelisco(2450), 999, (0, 0), seed=20),
    "COL_R1": D(_coluna(3000), 999, (0, 0), seed=21), "COL_R2": D(_coluna(3500), 999, (0, 0), seed=22),
}
DESTRUT = list(OBJ.values())

# ================================================================== chão: crateras, rachaduras, lava (ficam)
GEISER = [(300 - (i + 1)*165, 41.05 + i*.085) for i in range(8)]
MARCAS = [(5.05, lambda: 0.0, .4, "raio", False, 1.5), (7.6, lambda: martelo_w(7.6)[0], .9, "raio", True, 2.0),
          (8.7, lambda: martelo_w(8.7)[0], .8, "raio", True, 2.0), (10.7, lambda: -480.0, .6, "fogo", True, 2.0),
          (15.6, lambda: 720.0, .7, "raio", True, 2.0), (15.95, lambda: 1400.0, .7, "raio", True, 2.0),
          (21.4, lambda: -1230.0, 1.0, "fogo", False, 6.0), (27.6, lambda: -750.0, 1.3, "fogo", True, 3.0),
          (34.55, lambda: -500.0, .8, "raio", True, 2.0), (34.8, lambda: -150.0, .8, "raio", True, 2.0),
          (35.05, lambda: 650.0, .8, "raio", True, 2.0), (35.3, lambda: -1650.0, .8, "raio", True, 2.0),
          (36.2, lambda: 300.0, 2.8, "raio", True, 5.0)] + \
         [(t, (lambda x=x: x), .9, "fogo", True, 14.0) for x, t in GEISER] + [(44.5, lambda: -850.0, 2.0, "fogo", True, 9.0)]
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
    if ta >= 36.2:   # fenda do pilar de raio: atravessa o campo
        g = eout(seg(ta, 36.2, 36.5)); r = random.Random(77); pts = [(300, FLOOR + 30)]; pts2 = [(300, FLOOR + 30)]
        for i in range(14):
            pts.append((pts[-1][0] - 150*g, FLOOR + 30 + r.uniform(-14, 24))); pts2.append((pts2[-1][0] + 150*g, FLOOR + 30 + r.uniform(-14, 24)))
        cal = clamp(1 - (ta - 36.2)/4)
        for q in (pts, pts2):
            pp = " ".join(f"{a:.0f},{b:.0f}" for a, b in q)
            o += f'<polyline points="{pp}" fill="none" stroke="{TINTA}" stroke-width="22" stroke-linejoin="round"/>'
            o += f'<polyline points="{pp}" fill="none" stroke="#9FF0FF" stroke-width="8" opacity="{.3 + .7*cal:.2f}" stroke-linejoin="round"/>'
    if ta >= 39.3:   # chão em lava sob o Kenzo (suprema) e ao longo dos gêiseres
        k = seg(ta, 39.3, 40.2)*(1 - .6*seg(ta, 47, 52)); r = random.Random(91)
        for i in range(12):
            a = i/12*math.pi; L = 260 + 200*(i % 3)
            o += f'<polyline points="300,{FLOOR + 14} {300 + math.cos(a)*L*.5:.0f},{FLOOR + 14 + r.uniform(4, 18):.0f} {300 + math.cos(a)*L:.0f},{FLOOR + 20 + r.uniform(0, 30):.0f}" fill="none" stroke="#FF7A20" stroke-width="{7*k:.1f}" opacity="{k:.2f}"/>'
    return o

# ================================================================== céu, cenário, primeiro plano
FLASH = [(2.3, 1.0), (3.6, .4), (15.4, .5), (15.6, .7), (15.95, .7), (16.35, .8), (24.9, .4), (32.2, .7), (33.0, .6),
         (34.3, .8), (34.55, .6), (34.8, .8), (35.05, .6), (35.3, .7), (36.2, 1.0), (44.3, .8)]
def clarao(ta):
    k = 0.0
    for t0, a in FLASH:
        d = ta - t0
        if 0 <= d < .5: k = max(k, a*(math.exp(-d*9) + .4*(d > .12)*math.exp(-(d - .12)*14)))
    if SUP_B[0] + 1.2 < ta < 36.2: k = max(k, .25 + .2*math.sin(ta*23)*math.sin(ta*7))
    return k
def fundo(cam, tr, ta):
    fl = clarao(ta); sol = seg(ta, 52.8, 55.0)
    o = cam.paral(tr, '<defs><linearGradient id="ceuT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070C14"/>'
                      '<stop offset=".6" stop-color="#16283A"/><stop offset="1" stop-color="#3A5468"/></linearGradient>'
                      '<linearGradient id="ceuS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3A5C"/><stop offset=".6" stop-color="#C07A5A"/>'
                      '<stop offset="1" stop-color="#F2C27A"/></linearGradient>'
                      '<linearGradient id="ceuF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A0A08"/><stop offset=".7" stop-color="#5A1E10"/>'
                      '<stop offset="1" stop-color="#A0401A"/></linearGradient></defs>'
                      '<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuT)"/>'
                      + (f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuF)" opacity="{ceu_fogo(ta):.2f}"/>' if ceu_fogo(ta) > 0 else "")
                      + (f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="url(#ceuS)" opacity="{sol:.2f}"/>' if sol > 0 else ""), 0.0)
    if sol > 0:
        for i in range(6):
            a = -.5 + i*.2; o += cam.paral(tr, f'<polygon points="540,-300 {540 + math.sin(a)*3000:.0f},2600 {540 + math.sin(a + .08)*3000:.0f},2600" fill="#FFE2A0" opacity="{.12*sol:.2f}"/>', 0.0)
    if SUP_B[0] + .6 < ta < 37.0:   # vórtice de nuvens da Fúria do Trovão
        k = seg(ta, SUP_B[0] + .6, 33.0)*(1 - seg(ta, 36.4, 37.0)); g = ""
        for i in range(22):
            a = i/22*6.28 + ta*1.6; rr = 280 + 80*(i % 5)
            g += f'<ellipse cx="{540 + math.cos(a)*rr*1.7:.0f}" cy="{60 + math.sin(a)*rr*.45:.0f}" rx="280" ry="76" fill="#0C1626" opacity="{.8*k:.2f}" transform="rotate({math.degrees(a)*.3:.0f} 540 60)"/>'
        g += f'<circle cx="540" cy="60" r="{220*k:.0f}" fill="url(#gRa)" opacity="{.85*k:.2f}"/>'
        for j in range(3): g += raio((540, 60), (540 + 700*math.cos(ta*5 + j*2.1), 60 + 220*math.sin(ta*4 + j)), int(tr*30)*3 + j, 1.0*k, 2)
        o += cam.paral(tr, DEFS + g, 0.0)
    if fl > 0:
        o += cam.paral(tr, f'<rect x="-1500" y="-1500" width="4100" height="5000" fill="#BFE4FF" opacity="{.55*fl:.2f}"/>', 0.0)
        o += cam.paral(tr, raio((300 + 400*math.sin(ta*7), -600), (200 + 300*math.cos(ta*5), 900), int(ta*10), 1.2, 3), .2)
    o += cam.paral(tr, f'<g transform="translate({-40*tr:.0f},0)">{FR.NUV1}</g>', .15)
    o += cam.paral(tr, lua_ceu(ta), 0.02)
    o += cam.paral(tr, FR.SERRA, .3) + cam.paral(tr, f'<g transform="translate({-80*tr:.0f},0)">{FR.NUV2}</g>', .4)
    o += cam.paral(tr, FR.RUINAS, .65)
    cx, cy, z, _ = cam.estado(tr); x0, x1 = cx - 560/z, cx + 560/z
    o += FR.CHAO + marcas_chao(ta) + "".join(d.svg(ta, x0, x1) for d in DESTRUT) + "".join(d.poeira(ta) for d in DESTRUT)
    if fl > 0: o += f'<rect x="-6000" y="{FLOOR}" width="12000" height="4000" fill="#BFE4FF" opacity="{.18*fl:.2f}"/>'
    return DEFS + o
def rastros(ta):
    """arcos de movimento (smear) atrás de punhos e martelo quando o golpe é rápido."""
    o = ""
    for kind, cor in (("kenzo", "#FFC070"), ("bruno", "#A8ECFF")):
        for q in (0, 1):
            pts = [punho_w(ta - i*.014, q, kind) for i in range(7)]
            v = math.dist(pts[0], pts[3])
            if v < 70: continue
            k = min(1, (v - 70)/160)
            for i in range(6):
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]
                o += (f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{cor}" stroke-width="{(30 - 4.5*i)*k:.1f}" '
                      f'stroke-linecap="round" opacity="{.55*(1 - i/6)*k:.2f}"/>')
    return o
def lua_ceu(ta):
    """lua minguante com halo, crateras e estrelas (fica no céu, quase sem paralaxe)."""
    k = (1 - seg(ta, 52.8, 54.5))*(1 - .7*ceu_fogo(ta))
    if k <= 0: return ""
    r = random.Random(3); est = "".join(f'<circle cx="{r.uniform(-300, 1400):.0f}" cy="{r.uniform(-500, 700):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#DDE8FF" opacity="{r.uniform(.3, .9)*k:.2f}"/>' for _ in range(70))
    X, Y, R = 760, 360, 100
    return (est + f'<defs><mask id="luaM"><rect x="0" y="-400" width="1400" height="1200" fill="#000"/><circle cx="{X}" cy="{Y}" r="{R}" fill="#fff"/>'
            f'<circle cx="{X + 52}" cy="{Y - 22}" r="{R*.98:.0f}" fill="#000"/></mask>'
            f'<radialGradient id="luaH"><stop offset="0" stop-color="#CFE0FF" stop-opacity=".35"/><stop offset="1" stop-color="#CFE0FF" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{X - 30}" cy="{Y}" r="{R*3.2:.0f}" fill="url(#luaH)" opacity="{k:.2f}"/>'
            f'<circle cx="{X}" cy="{Y}" r="{R}" fill="#1A2436" opacity="{.35*k:.2f}"/>'   # parte escura (luz cinérea)
            f'<g mask="url(#luaM)" opacity="{k:.2f}"><circle cx="{X}" cy="{Y}" r="{R}" fill="#F4F1E4"/>'
            f'<circle cx="{X - 60}" cy="{Y - 30}" r="16" fill="#D8D3C0"/><circle cx="{X - 72}" cy="{Y + 35}" r="11" fill="#D8D3C0"/>'
            f'<circle cx="{X - 40}" cy="{Y + 70}" r="9" fill="#DAD5C2"/></g>')
def ceu_fogo(ta): return .7*seg(ta, 39.5, 41.0)*(1 - seg(ta, 46.0, 50.0)) + .5*seg(ta, 19.3, 20.2)*(1 - seg(ta, 22.9, 24.0))

def primeiro_plano(cam, tr, ta):
    """camada de entulho escuro bem na frente: passa rápido quando a câmera viaja (paralaxe 1.5×). Some nos closes."""
    cx, cy, z, rol = cam.estado(tr); k = 1 - seg(z, .62, .85)
    if k <= 0 or ta >= 52.6: return ""
    o = ""; r = random.Random(41)
    for i in range(-8, 9):
        fx_ = i*780 + r.uniform(-200, 200); sx = W/2 + (fx_ - cx*1.5)*z*1.5
        if not -500 < sx < W + 500: continue
        s = z*1.5*r.uniform(.8, 1.3); y = 1920 + 40 - 120*s
        pts = [(sx - 330*s, y + 200*s)]
        for j in range(9): pts.append((sx - 300*s + j*75*s, y - r.uniform(30, 150)*s*(1 - abs(j - 4)/5)))
        pts.append((sx + 330*s, y + 200*s))
        o += f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="#05070A" opacity="{.92*k:.2f}"/>'
        if i % 3 == 0:   # toco de coluna quebrada
            o += f'<path d="M{sx - 70*s:.0f} {y + 40*s:.0f} L{sx - 70*s:.0f} {y - 420*s:.0f} L{sx - 20*s:.0f} {y - 380*s:.0f} L{sx + 20*s:.0f} {y - 450*s:.0f} L{sx + 70*s:.0f} {y - 400*s:.0f} L{sx + 70*s:.0f} {y + 40*s:.0f}Z" fill="#06080C" opacity="{.92*k:.2f}"/>'
    return o

# ================================================================== partículas (dobradas)
def particulas_tela(cam, tr, ta):
    """60 partículas no ar com paralaxe: brasas (fogo), faíscas azuis (suprema do Bruno), cinzas (depois)."""
    cx, cy, z, _ = cam.estado(tr); r = random.Random(9); o = ""
    if SUP_B[0] < ta < 37.0: cor, cor2 = "#9FF0FF", "#FFFFFF"
    elif 44.6 < ta < 52.5: cor, cor2 = "#B8B0A8", "#FFB040"
    else: cor, cor2 = "#FFB040", "#FFE27A"
    sobe = 1 if not (44.6 < ta < 52.5) else -.4
    for i in range(60):
        d = r.uniform(.4, 1.6); u0, v0, sp = r.uniform(0, 1300), r.uniform(0, 2100), r.uniform(60, 220)
        x = (u0 - cx*z*.5*d + 40*math.sin(tr*1.3 + i)) % 1300 - 110; y = (v0 - sobe*sp*tr*d - cy*z*.25*d) % 2100 - 90
        s = r.uniform(2.5, 7)*d; op = (.35 + .5*r.random())*(.6 + .4*math.sin(tr*6 + i))
        c = cor2 if i % 5 == 0 else cor
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.1f}" ry="{s*1.8:.1f}" fill="{c}" opacity="{op:.2f}" transform="rotate(20 {x:.0f} {y:.0f})"/>'
    return o
def respingos(cam, tr, ta):
    """respingos da chuva no chão (mundo)."""
    if ta > 52.0: return ""
    cx, cy, z, _ = cam.estado(tr); r = random.Random(int(tr*30)); o = ""
    for i in range(30):
        x = cx + r.uniform(-650, 650)/z; y = FLOOR + r.uniform(-4, 60); s = r.uniform(10, 22)
        o += f'<path d="M{x - s:.0f} {y:.0f} Q{x - s*.5:.0f} {y - s:.0f} {x:.0f} {y - 2:.0f} Q{x + s*.5:.0f} {y - s:.0f} {x + s:.0f} {y:.0f}" fill="none" stroke="#CFE4F8" stroke-width="3" opacity=".55"/>'
    return o

# ================================================================== golpes: onde e como
def _p_golpe(h):
    tab = {5.05: lambda: ((punho_w(5.05)[0] + martelo_w(5.05)[0])/2, punho_w(5.05)[1]), 5.5: lambda: punho_w(5.5, 1),
           5.75: lambda: punho_w(5.75), 6.55: lambda: head_w("bruno", 6.55), 7.6: lambda: (martelo_w(7.6)[0], FLOOR - 20),
           8.2: lambda: punho_w(8.2), 8.7: lambda: (martelo_w(8.7)[0], FLOOR - 20), 9.2: lambda: punho_w(9.2),
           10.15: lambda: hip_w("bruno", 10.15), 10.55: lambda: martelo_w(10.55), 10.7: lambda: (-480, FLOOR - 60),
           11.95: lambda: punho_w(11.95), 12.2: lambda: punho_w(12.2, 1, "bruno"), 12.45: lambda: punho_w(12.45, 1),
           12.6: lambda: punho_w(12.6), 12.85: lambda: head_w("bruno", 12.85), 13.15: lambda: punho_w(13.15),
           13.8: lambda: hip_w("kenzo", 13.8), 14.1: lambda: martelo_w(14.1), 14.45: lambda: hip_w("kenzo", 14.45),
           16.35: lambda: hip_w("kenzo", 16.35), 17.05: lambda: punho_w(17.05, 1), 17.12: lambda: punho_w(17.12), 17.19: lambda: punho_w(17.19, 1),
           17.26: lambda: punho_w(17.26), 17.33: lambda: punho_w(17.33, 1), 17.45: lambda: punho_w(17.45), 17.7: lambda: hip_w("bruno", 17.7),
           18.9: lambda: punho_w(18.9), 23.25: lambda: hip_w("bruno", 23.25),
           28.45: lambda: punho_w(28.45), 28.8: lambda: martelo_w(28.8), 29.1: lambda: pe_w("kenzo", 29.1),
           29.4: lambda: punho_w(29.4), 29.7: lambda: martelo_w(29.7), 30.0: lambda: martelo_w(30.0),
           41.05: lambda: (punho_w(41.05)[0], FLOOR - 20), 45.23: lambda: (-2900, FLOOR - 300), 45.38: lambda: (-3300, FLOOR - 300)}
    return tab[h]() if h in tab else None
PAL_G = {6.55: "raio", 7.6: "raio", 8.7: "raio", 10.55: "raio", 12.2: "raio", 12.85: "raio", 13.8: "raio", 14.1: "raio",
         28.8: "raio", 29.7: "raio", 30.0: "raio", 45.23: "fogo", 45.38: "fogo"}
def fx_golpes(ta, tr):
    o = ""
    for h, quem, k, _ in GOLPES:
        age = tr - rt(h)
        if not -0.01 <= age < 1.6: continue
        p = _p_golpe(h)
        if p is None: continue
        pal = PAL_G.get(h, "fogo"); cor = "#FFF4D0" if pal == "fogo" else "#E0FAFF"; e = esc(h); ke = k*e
        if quem in ("kenzo", "bruno"):   # soco/martelada no corpo: impacto limpo, SEM fumaça, para ver a trocação
            if age < .3:
                u = eout(age/.3); o += halo(p[0], p[1], 260*ke*(1 - u) + 40, "gFo" if pal == "fogo" else "gRa", .8*(1 - u))
                o += f'<ellipse cx="{p[0]:.0f}" cy="{p[1]:.0f}" rx="{30 + 260*ke*u:.0f}" ry="{30 + 200*ke*u:.0f}" fill="none" stroke="{cor}" stroke-width="{14*(1 - u):.1f}" opacity="{1 - u:.2f}"/>'
            o += estrela(p, age, .35 + .6*ke, .16, cor)
            o += FX.faiscas(p[0], p[1], age, n=int(10 + 30*ke), seed=int(h*7), cor=PAL[pal][2], vel=900 + 800*ke, g=1300, dur=.45)
            continue
        o += explosao(p, age, .3 + .55*ke, pal, int(h*10)) + estrela(p, age, .6 + .6*ke, .2, cor)
        o += FX.faiscas(p[0], p[1], age, n=int(20 + 30*ke), seed=int(h*7), cor=PAL[pal][2], vel=1300 + 600*ke, g=1300, dur=.55)
        if age < 1.0:   # lascas de pedra/metal
            r = random.Random(int(h*13))
            for i in range(8):
                vx, vy = r.uniform(-1400, 1400)*k, r.uniform(-1500, -400)*k
                o += _bloco(p[0] + vx*age, p[1] + vy*age + 1600*age*age, r.uniform(10, 22), age*900*(i % 3 - 1), int(h*10) + i, "#3A3F48")
        if h == 6.55 and age < .3: o += FX.faiscas(p[0], p[1], age, n=40, seed=7, cor="#FFFFFF", vel=1600, g=1200, dur=.4)
    return o

# ================================================================== arremessos
def _voo(p0, p1, u, arco=0.0): return mix(p0[0], p1[0], u), mix(p0[1], p1[1], u) - arco*math.sin(math.pi*u)
LAJES = [(8.95, 9.2, -150), (9.25, 9.75, -40)]                 # (rebatida, chegada, x de onde sobe)
def lajes(ta, tr):
    """o martelo no chão (8.7) levanta duas lajes; o Bruno rebate: 1ª o Kenzo soca e explode, 2ª passa e arrebenta a estátua."""
    o = ""
    for n, (t0, t1, x0) in enumerate(LAJES):
        if ta < 8.7 or ta >= t1: continue
        if ta < t0:
            u = eout(seg(ta, 8.7, 8.95)); x, y, ang = x0, FLOOR - 40 - 260*u + 20*n, 30*u*(1 if n else -1)
        else:
            u = seg(ta, t0, t1); p1 = punho_w(t1) if n == 0 else (1700, FLOOR - 400)
            x, y = _voo((x0, FLOOR - 300 + 20*n), p1, u, 120); ang = 900*u
            for i in range(1, 5): o += f'<circle cx="{x - i*40:.0f}" cy="{y + i*6:.0f}" r="{50 - i*9}" fill="#5AD2FF" opacity="{.4 - i*.08:.2f}"/>'
        o += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.0f})"><rect x="-110" y="-40" width="220" height="80" rx="8" fill="#4A525C" stroke="{TINTA}" stroke-width="9"/>'
              f'<rect x="-100" y="-32" width="200" height="12" fill="#FFFFFF" opacity=".15"/><polyline points="-60,-40 -40,0 -70,40" fill="none" stroke="{TINTA}" stroke-width="5"/></g>')
    for t1, x_, sd in ((9.2, None, 31), (9.75, 1700, 32)):
        age = ta - t1
        if 0 <= age < 1.2:
            p = punho_w(t1) if x_ is None else (x_, FLOOR - 400); r = random.Random(sd)
            for i in range(14):
                vx, vy = r.uniform(-1300, 1300), r.uniform(-1300, -200)
                o += _bloco(p[0] + vx*age, min(FLOOR - 10, p[1] + vy*age + 2200*age*age), r.uniform(18, 40), age*700*(i % 3 - 1), sd*10 + i)
    o += explosao((1700, FLOOR - 400), tr - rt(9.75), 1.6, "raio", 62)
    return o

def pedra_brasa(ta, tr):
    """o Kenzo chuta uma pedra em brasa (9.95) que acerta o peito do Bruno (10.15)."""
    if not 9.6 <= ta < 10.15: return ""
    if ta < 9.95: x, y = pe_w("kenzo", 9.95)[0] - 40, FLOOR - 40
    else: x, y = _voo((pe_w("kenzo", 9.95)[0] - 40, FLOOR - 60), hip_w("bruno", 10.15), seg(ta, 9.95, 10.15), 60)
    return _bloco(x, y, 70, ta*900, 51, "#5A3A2A") + chama(x, y - 20, 40, tr, 6, "fogo", 1.2) + halo(x, y, 160, "gFo", .7)

def bola(x, y, tr, s=1.0, seed=0, dirx=1):
    o = ""
    for i in range(1, 7):
        o += f'<circle cx="{x - dirx*i*34*s:.0f}" cy="{y + i*5*s:.0f}" r="{(80 - i*10)*s:.0f}" fill="#FF7A20" opacity="{.5 - i*.07:.2f}"/>'
    return o + halo(x, y, 260*s, "gFo") + chama(x, y, 90*s, tr, seed, "fogo", .6) + brasas_em(x, y, tr, 10, seed + 3, 140*s)
BOLAS = [(10.3, 10.55, 0, "arco"), (10.45, 10.7, 1, "chao")]
def bolas_fogo(ta, tr):
    o = ""
    for t0, t1, q, dest in BOLAS:
        p0 = punho_w(t0, q)
        if t0 <= ta < t1:
            p1 = martelo_w(t1) if dest == "arco" else (-480, FLOOR - 60); x, y = _voo(p0, p1, seg(ta, t0, t1), 40); o += bola(x, y, tr, 1.0, q*5, -1)
        elif dest == "arco" and t1 <= ta < 10.85:   # rebatida pelo martelo: vai no arco
            x, y = _voo(martelo_w(t1), (-1700, FLOOR - 520), seg(ta, t1, 10.85), 80); o += bola(x, y, tr, 1.1, 7, -1)
    o += explosao((-1700, FLOOR - 520), tr - rt(10.85), 2.2, "fogo", 61) + explosao((-480, FLOOR - 60), tr - rt(10.7), 1.4, "fogo", 63)
    return o

# ---- martelo: arremesso, volta, perda
FINCADO = (1950, FLOOR + 10)
def martelo_voo(ta):
    g0 = grip_w(11.0)
    if ta < 11.6: u = seg(ta, 11.0, 11.6); x, y = mix(g0[0], FINCADO[0], u), mix(g0[1], FINCADO[1] - 60, u) - 200*math.sin(math.pi*u); return x, y, ta*1500 % 360
    if ta < 13.5: return FINCADO[0], FINCADO[1], 0.0
    if ta < 13.8:   # chamado: arranca do chão e vem
        u = ein(seg(ta, 13.5, 13.8)); kc = hip_w("kenzo", 13.8); x, y = mix(FINCADO[0], kc[0], u), mix(FINCADO[1] - 40, kc[1], u) - 120*math.sin(math.pi*u)
        return x, y, ta*1800 % 360
    u = seg(ta, 13.8, 13.95); kc = hip_w("kenzo", 13.8); g1 = grip_w(13.95); return mix(kc[0], g1[0], u), mix(kc[1], g1[1], u), ta*1800 % 360
def martelo_mundo(ta, tr):
    o = ""
    if 11.0 <= ta < 13.95:
        x, y, a = martelo_voo(ta)
        if 11.6 <= ta < 13.5:
            a = 0.0; vib = 4*math.sin(tr*60)*(ta > 13.2)
            o += FR.martelo_solto(x + vib, y, a, .4 + .8*(ta > 13.2), tr)
        else:
            o += FR.martelo_solto(x, y, a, 1.0, tr) + halo(x, y, 220, "gRa", .7)
            for i in range(1, 6):
                xx, yy, _ = martelo_voo(ta - i*.02); o += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{(60 - 9*i)}" fill="#5AD2FF" opacity="{.35 - .05*i:.2f}"/>'
        if 13.45 <= ta < 13.95:   # rastro de raio entre a mão e o martelo chamado
            o += raio(grip_w(ta), (x, y), int(tr*30), .8, 2)
    if ta >= 44.5:   # voa da mão e crava perto de onde o Bruno cai
        g0 = grip_w(44.5); u = seg(ta, 44.5, 45.5); alvo = (-3200, FLOOR + 20)
        x, y = mix(g0[0], alvo[0], u), mix(g0[1], alvo[1], u) - 600*math.sin(math.pi*u); a = mix(0, 1080 + 160, eout(u))
        o += FR.martelo_solto(x, y, a, .2*(u < 1), tr)
    return o
def elmo_mundo(ta, tr):
    if ta < 44.55: return ""
    h0 = head_w("bruno", 44.55); u = seg(ta, 44.55, 46.0); x = mix(h0[0], -2700, eout(u)); y = min(FLOOR - 60, h0[1] - 800*u + 1500*u*u)
    a = -900*eout(u); s = K*RG.CAB_R/TR.R_CAB
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s:.3f},{s:.3f}) translate(-205,-222)">{elmo_svg(205, 222, 140, True)}</g>'

# ---- Lanças do Trovão
LANCAS = [(15.4, 15.6, (720, FLOOR - 20), (-90, -760)), (15.75, 15.95, (1400, FLOOR - 20), (0, -880)), (16.1, 16.35, None, (90, -760))]
def lanca(x, y, ang, tr, s=1.0, seed=0):
    g = (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})">'
         f'<polygon points="-260,0 -200,-16 140,-22 260,0 140,22 -200,16" fill="#5AD2FF" opacity=".55"/>'
         f'<polygon points="-240,0 -180,-9 130,-12 230,0 130,12 -180,9" fill="#BFF6FF"/>'
         f'<polygon points="-200,0 120,-5 200,0 120,5" fill="#FFFFFF"/></g>')
    return halo(x, y, 260*s, "gRa", .8) + g + arcos(x, y, 160*s, tr, 3, seed, .6)
def lancas(ta, tr):
    o = ""
    hb = hip_w("bruno", min(ta, 16.3))
    for i, (t0, t1, alvo, off) in enumerate(LANCAS):
        if alvo is None: alvo = hip_w("kenzo", T_RASGO)
        base = (hb[0] + off[0], hb[1] + off[1])
        if 15.05 <= ta < t0:   # surgem e pairam apontando
            k = eout(seg(ta, 15.05 + .1*i, 15.3 + .1*i)); ang = math.degrees(math.atan2(alvo[1] - base[1], alvo[0] - base[0]))
            o += lanca(base[0], base[1] + 10*math.sin(tr*8 + i), ang, tr, .4 + .6*k, i)
        elif t0 <= ta < t1:
            u = ein(seg(ta, t0, t1)); x, y = mix(base[0], alvo[0], u), mix(base[1], alvo[1], u); ang = math.degrees(math.atan2(alvo[1] - base[1], alvo[0] - base[0]))
            o += lanca(x, y, ang, tr, 1.1, i) + raio(base, (x, y), int(tr*30) + i, .9, 2)
        o += explosao(alvo if i < 2 else hip_w("kenzo", T_RASGO), tr - rt(t1), 1.6, "raio", 70 + i) if i < 2 else ""
    return o

# ---- investida, sopro de fogo, pedra arremessada
def investida(ta, tr):
    o = ""
    k = furia_k(ta)
    if k > 0:   # aura vermelha da fúria
        hk = hip_w("kenzo", ta); kk = k*(.45 if 16.95 < ta < 17.5 else 1.0)   # na rajada de socos a aura recua
        o += halo(hk[0], hk[1] - 200, 420*kk, "gFo", .35*kk)
        for j in range(5): o += chama(hk[0] + (j - 2)*60, FLOOR - 10, (45 + 15*(j % 3))*kk, tr + j, 80 + j, "fogo", 1.2)
        o += brasas_em(hk[0], hk[1] - 100, tr, 18, 85, 320*kk)
    if 16.75 <= ta < 17.0:
        for i in range(12):
            q = punho_w(ta - i*.025); o += chama(q[0] + 40*i, q[1], 90 - 7*i, tr, i, "fogo", .5)
        o += halo(punho_w(ta)[0], punho_w(ta)[1], 300, "gFo", .9)
    return o
def sopro_fogo(ta, tr, frente=True):
    """lança-chamas pelas duas manoplas (17.75–18.35), abrindo em leque ao bater no martelo-escudo."""
    if not 18.0 <= ta < 18.65: return ""
    k = seg(ta, 18.0, 18.1)*(1 - seg(ta, 18.5, 18.65)); o = ""
    p0 = punho_w(ta, 0); p1 = punho_w(ta, 1); esc = martelo_w(ta); alc = mix(p0[0], esc[0] + 60, eout(seg(ta, 18.0, 18.2)))
    for q, base in ((1, p1), (0, p0)):
        for i in range(16):
            s = (i/16 + tr*3.1) % 1; x = mix(base[0], alc, s); y = mix(base[1], esc[1], s) + 30*math.sin(tr*20 + i*1.7)*s
            o += chama(x, y, (30 + 80*s)*k, tr, i + 9*q, "fogo", .45)
            if i % 3 == 0: o += halo(x, y, (140 + 160*s)*k, "gFo", .55)
    if seg(ta, 18.0, 18.2) >= 1:   # leque no escudo
        for j in range(10):
            a = -1.3 + j*.29; L = 220 + 120*math.sin(tr*14 + j)
            o += chama(esc[0] + 50 + math.cos(a)*L*.4, esc[1] + math.sin(a)*L, 60*k, tr, 30 + j, "fogo", .5)
        o += halo(esc[0], esc[1], 420*k, "gFo", .9) + arcos(esc[0], esc[1], 150, tr, 4, 8, .8) + brasas_em(esc[0], esc[1], tr, 24, 33, 400)
    return o
def pedra_lancada(ta, tr):
    if not 18.6 <= ta < 18.9: return ""
    p0 = punho_w(18.65, 1, "bruno")
    if ta < 18.65: x, y = punho_w(ta, 1, "bruno"); x, y = x, y - 50
    else: x, y = _voo(p0, punho_w(18.9), seg(ta, 18.65, 18.9), 140)
    return _bloco(x, y, 110, ta*500, 77, "#5A5450") + arcos(x, y, 90, tr, 2, 4, .5)
def pedra_quebra(ta, tr):
    age = ta - 18.9
    if not 0 <= age < 1.2: return ""
    p = punho_w(18.9); r = random.Random(81); o = ""
    for i in range(16):
        vx, vy = r.uniform(-1500, 300), r.uniform(-1300, -200)
        o += _bloco(p[0] + vx*age, min(FLOOR - 10, p[1] + vy*age + 2200*age*age), r.uniform(18, 46), age*700*(i % 3 - 1), 810 + i, "#5A5450")
    return o

# ---- FURACÃO DE FOGO (Kenzo)
def furacao_x(ta):
    if ta < 20.2: return hip_w("kenzo", 19.0)[0]
    if ta < 21.4: return mix(hip_w("kenzo", 19.0)[0], -1230, eio(seg(ta, 20.2, 21.4)))
    if ta < 22.85: return -1230
    return mix(-1230, -1900, seg(ta, 22.85, 23.6))
def furacao_k(ta): return eout(seg(ta, 19.2, 20.2))*(1 - seg(ta, 22.9, 23.6))
def funil(cx, k, tr, lado, esc=1.0, alt=15, seed=0):
    """furacão de fogo cheio: corpo em 5 camadas de cor (atrás) + faixas em espiral, chamas e borda (na frente)."""
    if k <= 0: return ""
    pts = []
    for i in range(alt + 1):
        y = FLOOR - 10 - i*100*esc*k; rr = (60 + i*36)*esc*(.5 + .5*k)
        pts.append((cx + 46*esc*math.sin(tr*2.2 + i*.45), y, rr))
    o = ""
    if lado < 0:
        o += halo(cx, FLOOR - 700*esc*k, 1000*esc*k, "gFo", .75*k)
        for fr, cor, op in ((1.0, "#6A1806", .95), (.82, "#B8360C", .92), (.62, "#F0641A", .9), (.42, "#FFA032", .88), (.2, "#FFE6A0", .85)):
            L = [(x - r*fr + 9*esc*math.sin(tr*9 + i*1.3), y) for i, (x, y, r) in enumerate(pts)]
            Rr = [(x + r*fr + 9*esc*math.sin(tr*8 + i*1.1 + 2), y) for i, (x, y, r) in enumerate(pts)]
            o += f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in L + Rr[::-1])}" fill="{cor}" opacity="{op*k:.2f}" stroke-linejoin="round"/>'
        for j in range(7):   # faixas escuras do lado de trás
            seg_ = []
            for i, (x, y, r) in enumerate(pts):
                a = tr*(7 - i*.2) + j/7*2*math.pi + i*.5
                if math.sin(a) <= 0: seg_.append((x + math.cos(a)*r*.9, y + math.sin(a)*r*.18))
            if len(seg_) > 1: o += f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in seg_)}" fill="none" stroke="#5A1406" stroke-width="{14*esc*k:.1f}" opacity=".5"/>'
        o += f'<path d="M{pts[0][0] - pts[0][2]*1.4:.0f} {FLOOR:.0f} A{pts[0][2]*1.4:.0f} {pts[0][2]*.3:.0f} 0 0 1 {pts[0][0] + pts[0][2]*1.4:.0f} {FLOOR:.0f}" fill="none" stroke="#FFB040" stroke-width="{16*esc*k:.1f}" opacity=".6"/>'
        return o
    for j in range(9):   # faixas claras em espiral passando pela frente
        seg_, segs = [], []
        for i, (x, y, r) in enumerate(pts):
            a = tr*(8 - i*.2) + j/9*2*math.pi + i*.55
            if math.sin(a) > 0: seg_.append((x + math.cos(a)*r, y + math.sin(a)*r*.2))
            elif seg_: segs.append(seg_); seg_ = []
        segs.append(seg_)
        for q in segs:
            if len(q) > 1:
                pp = " ".join(f"{a:.0f},{b:.0f}" for a, b in q)
                o += f'<polyline points="{pp}" fill="none" stroke="#FF8A20" stroke-width="{26*esc*k:.1f}" opacity=".45" stroke-linecap="round"/>'
                o += f'<polyline points="{pp}" fill="none" stroke="#FFE6A0" stroke-width="{9*esc*k:.1f}" opacity=".75" stroke-linecap="round"/>'
    for i, (x, y, r) in enumerate(pts[::2]):
        a = tr*7 + i*1.3
        if math.sin(a) > 0: o += chama(x + math.cos(a)*r, y, (40 + 4*i)*esc*k, tr, seed + i, "fogo", .7)
    x, y, r = pts[-1]
    o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*.2:.0f}" fill="none" stroke="#FFD27A" stroke-width="{12*esc*k:.1f}" opacity=".7"/>'
    return o
def furacao(ta, tr, lado):
    k = furacao_k(ta)
    if k <= 0: return ""
    cx = furacao_x(ta); o = funil(cx, k, tr, lado)
    if lado > 0:   # entulho orbitando e brasas
        r = random.Random(55)
        for i in range(14):
            a = tr*(4 + i*.2) + i; h = r.uniform(100, 1300)*k; rr = 120 + h*.3
            if math.sin(a) > 0: o += _bloco(cx + math.cos(a)*rr, FLOOR - h, r.uniform(20, 50), tr*400*(i % 3 - 1), 550 + i)
        o += brasas_em(cx, FLOOR - 600*k, tr, 40, 57, 700*k)
    else:
        o += FX.poeira(cx, FLOOR, (tr*2) % .9, n=14, s=2.4, dur=.9)
    return o

# ---- choque de feixes
def choque(ta, tr):
    if not 24.9 <= ta < 27.65: return ""
    u = seg(ta, 24.9, 25.08); pf = punho_w(ta, 0); pm = martelo_w(ta)
    K_ = [(24.9, -750), (25.3, -750), (25.9, -600), (26.6, -930), (27.2, -700), (27.6, -750)]
    mx_ = -750
    for (a, xa), (b, xb) in zip(K_, K_[1:]):
        if a <= ta < b: mx_ = mix(xa, xb, eio(seg(ta, a, b)))
    M = (mx_, (pf[1] + pm[1])/2 - 10); o = ""
    fx_ = mix(pf[0], M[0], u); n = 14; topo, base = [], []
    for i in range(n + 1):
        s = i/n; x = mix(pf[0], fx_, s); y = mix(pf[1], M[1], s); w = (50 + 50*s)*(1 + .18*math.sin(20*s - 30*tr))
        topo.append((x, y - w)); base.append((x, y + w))
    for cor, k in (("#FF4A10", 1.0), ("#FFA030", .7), ("#FFE27A", .42), ("#FFFFFF", .18)):
        pts = [(x, M[1] + (y - M[1])*k) for x, y in topo] + [(x, M[1] + (y - M[1])*k) for x, y in reversed(base)]
        o += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{cor}" opacity=".92"/>'
    for i in range(10):
        s = (tr*2.4 + i/10) % 1; o += chama(mix(pf[0], fx_, s), mix(pf[1], M[1], s) + 18*math.sin(i*3 + tr*10), 40 + 10*math.sin(i + tr*9), tr, i, "fogo", .4)
    rx = mix(pm[0], M[0], u)
    for k in range(4): o += raio(pm, (rx, M[1] + 30*math.sin(tr*20 + k)), int(tr*30)*7 + k, 1.3 - k*.25, 2, "raio", .14)
    if u >= 1:
        g = seg(ta, 25.1, 27.5); R0 = 80 + 260*g + 14*math.sin(tr*40)
        o += halo(M[0], M[1], R0*2.8, "gRa", .7) + halo(M[0], M[1], R0*2.3, "gFo", .6) + f'<circle cx="{M[0]:.0f}" cy="{M[1]:.0f}" r="{R0:.0f}" fill="#FFFFFF"/>'
        o += arcos(M[0], M[1], R0*1.1, tr, 6, 3, .8) + brasas_em(M[0], M[1], tr, 28, 4, R0*1.4)
        o += FX.faiscas(M[0], M[1], (tr*3) % .5, n=32, seed=int(tr*6), cor="#FFFFFF", vel=1500, g=800, dur=.5)
    r = random.Random(12)
    for i in range(18):
        x = -750 + r.uniform(-1200, 1200); s_ = r.uniform(30, 80); sub = r.uniform(.3, 1.0)
        h = 560*sub*eout(seg(ta, 25.2 + i*.07, 26.6 + i*.05)) + 20*math.sin(tr*2 + i)
        o += _bloco(x, FLOOR - h, s_*1.3, tr*40*(i % 3 - 1) + i*20, 300 + i)
    return o
def choque_fim(ta, tr):
    op = 1 - seg(ta, 27.95, 28.35)   # a nuvem some antes da trocação de socos
    o = (f'<g opacity="{op:.2f}">' + explosao((-750, FLOOR - 380), tr - rt(27.6), 2.3, "fogo", 9)
         + explosao((-750, FLOOR - 380), tr - rt(27.6) - .08, 1.8, "raio", 10) + '</g>') if op > 0 else ""
    r = random.Random(12)
    if 27.6 <= ta < 28.7:
        for i in range(18):
            x = -750 + r.uniform(-1200, 1200); s_ = r.uniform(30, 80); sub = r.uniform(.3, 1.0); e = ta - 27.6
            o += _bloco(x + (x + 750)*e*2.5, FLOOR - 560*sub - 900*e*sub + 2600*e*e, s_*1.3, e*500, 300 + i)
    return o
def fumaca_luta(ta, tr, frente=False):
    k = .35*seg(ta, 27.7, 28.0)*(1 - seg(ta, 28.2, 28.6))   # só a poeira da explosão; a trocação fica limpa
    if k <= 0: return ""
    o = ""; r = random.Random(5 if frente else 6)
    for i in range(9 if frente else 14):
        x = -750 + r.uniform(-1600, 1600) + (90 if frente else 40)*(ta - 27.6)*(1 if i % 2 else -1); y = FLOOR - r.uniform(0 if frente else 100, 300 if frente else 900)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(180, 380):.0f}" fill="url(#gFu)" opacity="{(.5 if frente else .85)*k:.2f}"/>'
    return o

# ---- FÚRIA DO TROVÃO (Bruno): céu, vertical, azul
CHUVA_RAIOS = [(34.3, 1950), (34.55, -500), (34.8, -150), (35.05, 650), (35.3, -1650)]
def pedras_flutuantes(ta):
    r = random.Random(33); out = []
    for i in range(9):
        x = -900 + r.uniform(-900, 1300); h0 = r.uniform(300, 900); s = r.uniform(50, 110)
        k = eout(seg(ta, 32.4 + i*.08, 33.6 + i*.06))
        if ta >= 36.2: e = ta - 36.2; y = min(FLOOR - 20, FLOOR - h0*k + 900*e*e*3)
        else: y = FLOOR - h0*k + 22*math.sin(ta*2 + i)
        out.append((x, y, s, i))
    return out
def furia(ta, tr):
    if not SUP_B[0] <= ta < 38.0: return ""
    o = ""; g = grip_w(ta); f2 = punho_w(ta, 1, "bruno"); hb = hip_w("bruno", ta)
    k = seg(ta, 31.5, 32.0)*(1 - seg(ta, 36.2, 37.6))
    if k > 0:   # raios nas mãos
        for p in (g, f2): o += arcos(p[0], p[1], 90 + 60*k, tr, int(4 + 4*k), int(p[0]), 1.0) + halo(p[0], p[1], 240*k, "gRa", .9)
    if 32.4 <= ta < 36.9:   # pedras flutuantes ligadas por correntes de raio
        ps = pedras_flutuantes(ta)
        for x, y, s, i in ps: o += _bloco(x, y, s, tr*30*(i % 3 - 1) + i*20, 700 + i, "#4A525C")
        if ta < 36.2:
            for (x0, y0, _, i), (x1, y1, _, _) in zip(ps, ps[1:]):
                if (int(tr*15) + i) % 3: o += raio((x0, y0), (x1, y1), int(tr*30)*5 + i, .9, 1)
            for x, y, _, i in ps[::3]: o += raio(g, (x, y), int(tr*30) + i, .7, 1)
    for t0, x in CHUVA_RAIOS:   # chuva de raios: derruba o cenário
        age = ta - t0
        if -.25 <= age < 0: o += halo(x, FLOOR, 240*(1 + age*4), "gRa", .7)
        if 0 <= age < .35: o += raio((x + 300, -2400), (x, FLOOR - 10), int(tr*30) + int(x), 3.4, 5) + halo(x, FLOOR - 200, 800, "gRa", 1 - age/.35)
        o += explosao((x, FLOOR - 30), tr - rt(t0), 1.8, "raio", int(-x) % 97)
    if 35.6 <= ta < 36.2:   # carga: esfera gigante acima das mãos
        c = seg(ta, 35.6, 36.15); M = ((g[0] + f2[0])/2, min(g[1], f2[1]) - 160)
        o += halo(M[0], M[1], 500 + 700*c, "gRa", .9) + f'<circle cx="{M[0]:.0f}" cy="{M[1]:.0f}" r="{80 + 200*c + 12*math.sin(tr*50):.0f}" fill="#FFFFFF"/>'
        o += arcos(M[0], M[1], 200 + 260*c, tr, 8, 5, 1.2)
    kx = 300
    if 36.2 <= ta < 37.2:   # pilar de raio gigante + onda de choque
        e = seg(ta, 36.2, 37.2); w = 520*(1 - e)
        o += f'<rect x="{kx - w:.0f}" y="-3000" width="{2*w:.0f}" height="{3000 + FLOOR:.0f}" fill="#9FF0FF" opacity="{.6*(1 - e):.2f}"/>'
        o += f'<rect x="{kx - w*.4:.0f}" y="-3000" width="{.8*w:.0f}" height="{3000 + FLOOR:.0f}" fill="#FFFFFF" opacity="{1 - e:.2f}"/>'
        for j in range(6): o += raio((kx + 260*(j - 2.5), -2600), (kx + 90*(j - 2.5), FLOOR), int(tr*30)*3 + j, 3.2, 4)
        R_ = 200 + 3000*eout(e)
        o += f'<ellipse cx="{kx}" cy="{FLOOR}" rx="{R_:.0f}" ry="{R_*.12:.0f}" fill="none" stroke="#BFF6FF" stroke-width="{40*(1 - e):.0f}" opacity="{1 - e:.2f}"/>'
    o += explosao((kx, FLOOR - 100), tr - rt(36.2), 2.4, "raio", 77) + explosao((kx, FLOOR - 60), tr - rt(36.2) - .1, 1.8, "fogo", 78)
    return o

# ---- PUNHO DO VULCÃO (Kenzo): chão, horizontal, lava
def vulcao(ta, tr):
    if not 39.0 <= ta < 47.5: return ""
    o = ""; hk = hip_w("kenzo", ta); pf = punho_w(ta)
    k = seg(ta, 39.2, 39.8)*(1 - seg(ta, 45.0, 46.5))
    if k > 0: o += brasas_em(hk[0], hk[1] + 80, tr, 40, 13, 600*k)
    for i, (x, t0) in enumerate(GEISER):   # fileira de gêiseres de lava
        e = ta - t0
        if 0 <= e < 1.6:
            hgt = 1000*eout(seg(e, 0, .2))*(1 - seg(e, .9, 1.6)); w = 120 + 60*math.sin(tr*20 + i)
            o += f'<path d="M{x - w*.6:.0f} {FLOOR} Q{x - w:.0f} {FLOOR - hgt*.5:.0f} {x - w*.3:.0f} {FLOOR - hgt:.0f} L{x + w*.3:.0f} {FLOOR - hgt:.0f} Q{x + w:.0f} {FLOOR - hgt*.5:.0f} {x + w*.6:.0f} {FLOOR}Z" fill="#FF6A10" opacity=".9"/>'
            o += f'<path d="M{x - w*.25:.0f} {FLOOR} L{x - w*.12:.0f} {FLOOR - hgt*.9:.0f} L{x + w*.12:.0f} {FLOOR - hgt*.9:.0f} L{x + w*.25:.0f} {FLOOR}Z" fill="#FFE27A"/>'
            o += chama(x, FLOOR - hgt, 110*(1 - seg(e, .9, 1.6)), tr, 40 + i, "fogo", 1.2) + halo(x, FLOOR - hgt*.6, 500, "gFo", .7*(1 - seg(e, .9, 1.6)))
            r = random.Random(600 + i)
            for j in range(6):   # placas do chão arremessadas
                vx, vy = r.uniform(-500, 500), r.uniform(-1700, -900)
                o += _bloco(x + vx*e, min(FLOOR - 10, FLOOR - 30 + vy*e + 2400*e*e), r.uniform(30, 60), e*600*(j % 3 - 1), 600 + i*10 + j, "#3A2A24")
            o += FX.faiscas(x, FLOOR - 80, e, n=30, seed=60 + i, cor="#FFB040", vel=1500, g=1600, dur=.8)
    if 40.3 <= ta < 41.0: o += funil(hk[0], seg(ta, 40.3, 40.7)*(1 - seg(ta, 40.85, 41.0)), tr, 1, .5, 10, 90)
    if 42.0 <= ta < 44.6:   # punho gigante em espiral
        c = eout(seg(ta, 42.0, 43.2)); s = (1.0 + 2.4*c)*K; a = math.atan2(pf[1] - hk[1], pf[0] - hk[0])
        o += halo(pf[0], pf[1], 480*c + 60, "gFo", .9)
        for j in range(8):   # espiral de fogo em volta do punho
            b = tr*12 + j/8*2*math.pi; rr = 140*c + 40
            o += chama(pf[0] + math.cos(b)*rr, pf[1] + math.sin(b)*rr*.6, 50*c + 10, tr, 70 + j, "fogo", .6)
        o += chama(pf[0] + 20, pf[1], 170*c + 20, tr, 3, "fogo", 1.6)
        o += (f'<g transform="translate({pf[0]:.0f},{pf[1]:.0f}) rotate({math.degrees(a):.0f}) scale({s:.2f})">'
              f'<rect x="-34" y="-30" width="62" height="60" rx="20" fill="#FFB040" stroke="#FF5A10" stroke-width="6"/>'
              + "".join(f'<circle cx="26" cy="{-22 + j*15}" r="9" fill="#FFE27A" stroke="#FF5A10" stroke-width="4"/>' for j in range(4))
              + '<rect x="-22" y="-14" width="34" height="28" rx="10" fill="#FFFFFF" opacity=".85"/></g>')
    if 43.5 <= ta < 44.55:
        for i in range(14):
            q = punho_w(ta - i*.03); o += chama(q[0] + 50*i, q[1], 170 - 11*i, tr, i, "fogo", .4)
    if 44.3 <= ta < 44.52:
        g = martelo_w(ta); o += raio(g, pf, int(tr*30), 2.6, 4) + halo(pf[0], pf[1], 600, "gRa", .6)
    p = punho_w(44.5)
    o += explosao(p, tr - rt(44.5), 3.6, "fogo", 88) + explosao(p, tr - rt(44.5) - .12, 2.4, "roxo", 89)
    return o

def aura_atras(ta, tr):
    o = ""
    k = seg(ta, 39.2, 39.8)*(1 - seg(ta, 45.0, 46.5))
    if k > 0:
        hk = hip_w("kenzo", ta); o += halo(hk[0], hk[1] - 160, 900*k, "gFo", .7*k)
        for j in range(4): o += chama(hk[0] + (j - 1.5)*90, hk[1] + 80, (170 + 40*j)*k, tr + j, j + 2, "fogo", 2.4)
        if 40.3 <= ta < 41.0: o += funil(hk[0], seg(ta, 40.3, 40.7)*(1 - seg(ta, 40.85, 41.0)), tr, -1, .5, 10, 90)
    k = seg(ta, 31.5, 32.0)*(1 - seg(ta, 36.2, 37.6))
    if k > 0:
        hb = hip_w("bruno", ta); o += halo(hb[0], hb[1] - 150, 800*k, "gRa", .6*k) + arcos(hb[0], hb[1] - 150, 340*k, tr, 6, 9, .9)
    return o

def brasas_ceu(ta, tr):
    k = seg(ta, 44.8, 45.6)*(1 - seg(ta, 49.0, 52.0))
    if k <= 0: return ""
    r = random.Random(3); o = ""
    for i in range(100):
        x0, y0, v = r.uniform(-4600, 1000), r.uniform(-1200, 1400), r.uniform(120, 260)
        y = (y0 + v*ta) % 2600 - 1200; x = x0 + 60*math.sin(ta + i)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 10):.1f}" fill="#FFB040" opacity="{.8*k:.2f}"/>'
    return o
def fim_fogo(ta, tr):
    if ta < 52.6: return ""
    p = punho_w(ta); return halo(p[0], p[1], 340, "gFo", .8) + chama(p[0], p[1] - 10, 70, tr, 5, "fogo", 1.6) + brasas_em(p[0], p[1], tr, 20, 3, 200)

# ================================================================== câmera (viaja pelo cenário)
def hb_(a): return hip_w("bruno", a)
def hk_(a): return hip_w("kenzo", a)
def hkx(a): return hk_(a)[0]
def hbx(a): return hb_(a)[0]
def meio(a): return (hk_(a)[0] + hb_(a)[0])/2
cy_ = FR.cy_chao
def _olho(kind):
    """ponto entre os olhos (para o close extremo da suprema)."""
    def fx(a): p = pose(kind, a); h = mw(p, p["head"]); return h[0] + (1 if p["xs"] >= 0 else -1)*40*p["sc"]
    def fy(a): return head_w(kind, a)[1] + 6
    return fx, fy
olho_b_x, olho_b_y = _olho("bruno"); olho_k_x, olho_k_y = _olho("kenzo")
def cab(kind, dx=0, dy=0): return (lambda a: head_w(kind, a)[0] + dx), (lambda a: head_w(kind, a)[1] + dy)
CAMK = [  # (t, cx, cy, z, rol, easing) — nunca parada, nunca repete o mesmo ângulo; closes (z ≥ 2) só os 4 marcados
    (1.6, *cab("bruno", 30, 140), 1.3, 4, "s"), (2.1, *cab("bruno", -80, 280), .95, -3, "s"),
    (3.0, -3300, cy_(.42) - 260, .42, -4, "s"),                                     # viagem: colunata → centro
    (4.4, -200, cy_(.5) - 40, .5, 0, "s"), (4.6, meio, cy_(.62) - 40, .62, -2, "s"),
    (5.0, lambda a: meio(a) + 60, FLOOR - 440, .85, 3, "s"), (5.35, lambda a: meio(a) - 80, cy_(.76) - 60, .76, -3, "s"),
    (5.95, meio, FLOOR - 620, .6, 2, "s"), (6.3, *cab("bruno", 140, -40), .95, -6, "s"),
    (6.7, lambda a: meio(a) + 100, cy_(.66) - 80, .66, 3, "s"), (7.4, lambda a: meio(a) - 120, cy_(.56) - 20, .56, -2, "s"),
    (8.1, *cab("bruno", 120, 200), .95, 5, "s"), (8.35, meio, cy_(.55) - 60, .55, -2, "s"),
    (9.1, 400, cy_(.42) - 40, .42, 0, "s"), (9.75, 1000, cy_(.44) - 120, .44, 2, "s"), (10.2, -100, cy_(.46) - 20, .46, -1, "s"),
    (10.6, -900, cy_(.42) - 80, .42, 0, "s"), (10.95, -300, cy_(.45) - 40, .45, 2, "s"),
    (11.0, lambda a: martelo_voo(a)[0]*.7, cy_(.42) - 60, .42, -3, "s"),
    (11.65, 1300, cy_(.45) - 40, .45, 3, "s"), (11.85, meio, cy_(.7) - 40, .7, 0, "s"),
    (12.6, lambda a: meio(a) + 40, FLOOR - 450, .9, -4, "s"), (13.2, lambda a: meio(a) - 60, cy_(.6) - 80, .6, 2, "s"),
    (13.45, lambda a: martelo_voo(a)[0]*.5 + meio(a)*.5, cy_(.42) - 40, .42, -2, "s"),
    (13.9, meio, cy_(.62) - 40, .62, 3, "s"), (14.1, lambda a: meio(a) + 80, FLOOR - 440, .82, -5, "s"),
    (14.6, 450, cy_(.5) - 40, .5, 0, "s"), (15.0, 250, cy_(.44) - 160, .44, 0, "s"),
    (15.45, 700, cy_(.42) - 120, .42, 2, "s"), (16.1, hkx, cy_(.55) - 40, .55, -2, "s"),
    (16.35, lambda a: hkx(a) - 60, FLOOR - 430, .88, 5, "s"),
    (16.45, *cab("kenzo", 30, 20), 2.6, -4, "s"),                                   # CLOSE 1: o grito da fúria
    (16.8, *cab("kenzo", 10, 40), 3.0, 3, "s"),
    (16.9, meio, FLOOR - 420, .7, -3, "s"), (17.4, lambda a: meio(a) + 40, FLOOR - 430, .8, 4, "s"),
    (17.7, -1000, cy_(.45) - 40, .45, 0, "s"), (18.6, -650, cy_(.5) - 80, .5, 2, "s"),
    (19.0, -500, cy_(.48) - 140, .48, -3, "s"), (20.2, -800, cy_(.36) - 200, .36, 3, "s"),
    (21.5, hbx, lambda a: hb_(a)[1] - 100, .55, -4, "s"), (22.4, -1300, cy_(.36) - 300, .36, 3, "s"),
    (22.9, -1800, cy_(.4) - 60, .4, -2, "s"), (23.6, -2050, cy_(.5) - 40, .5, 0, "s"),
    (24.3, -1250, cy_(.45) - 60, .45, 0, "s"), (24.9, -750, cy_(.5) - 60, .5, -3, "s"),
    (25.8, -650, cy_(.75, 1150) - 60, .75, 5, "s"), (26.6, -900, FLOOR - 420, .92, -6, "s"),
    (27.3, -750, cy_(.55) - 60, .55, 2, "s"), (27.9, -800, cy_(.45) - 60, .45, 0, "s"),
    (28.3, meio, cy_(.65) - 40, .65, 2, "s"),
    (28.45, lambda a: punho_w(a)[0], FLOOR - 460, .86, -5, "s"), (28.8, lambda a: martelo_w(a)[0], FLOOR - 440, .8, 6, "s"),
    (29.1, meio, FLOOR - 430, .9, -4, "s"), (29.4, lambda a: meio(a) + 60, FLOOR - 420, .95, 3, "s"),
    (29.7, meio, cy_(.78) - 40, .78, -2, "s"), (30.0, -150, cy_(.5) - 40, .5, 4, "s"), (30.9, -450, cy_(.48) - 40, .48, 0, "s"),
    (31.2, olho_b_x, olho_b_y, 4.4, -3, "s"),                                         # CLOSE 2: olhos do Bruno acendendo
    (31.9, *cab("bruno", 0, 60), 2.2, 2, "s"),
    (32.3, hbx, lambda a: hb_(a)[1] - 200, .9, 4, "s"),
    (32.9, lambda a: hbx(a) + 200, lambda a: hb_(a)[1] + 50, .42, 0, "s"),
    (34.1, 400, cy_(.33) - 200, .33, -3, "s"), (35.5, lambda a: hbx(a) + 300, lambda a: hb_(a)[1] + 150, .45, 2, "s"),
    (35.95, *cab("kenzo", 0, 120), 1.25, 6, "s"),                                    # expressão do Kenzo olhando o céu
    (36.2, 0, cy_(.36) - 60, .36, 0, "s"), (37.4, -300, cy_(.42) - 40, .42, 0, "s"),
    (38.3, *cab("kenzo", -60, 220), 1.2, -4, "s"),
    (38.8, olho_k_x, olho_k_y, 4.4, 3, "s"),                                         # CLOSE 3: olhos do Kenzo em brasa
    (39.5, *cab("kenzo", 0, 60), 2.2, -2, "s"),
    (39.9, hkx, FLOOR - 520, .6, -3, "s"), (40.9, -200, cy_(.42) - 40, .42, 0, "s"),
    (41.8, -500, cy_(.4) - 60, .4, 2, "s"),
    (42.3, *cab("bruno", 40, 140), 1.25, -3, "s"),                                   # expressão do Bruno vendo a lava
    (42.7, lambda a: punho_w(a)[0] - 150, lambda a: punho_w(a)[1], .8, 4, "s"),
    (43.4, lambda a: punho_w(a)[0] - 200, FLOOR - 450, .62, -2, "s"),
    (44.5, lambda a: punho_w(a)[0] - 60, lambda a: punho_w(a)[1], .95, 5, "s"),
    (44.9, lambda a: hbx(a) + 300, cy_(.45) - 40, .45, -3, "s"),
    (45.6, -3100, cy_(.5) - 40, .5, 2, "s"), (46.5, -2000, cy_(.42) - 60, .42, 0, "s"),
    (47.2, lambda a: hkx(a) - 300, cy_(.5) - 40, .5, 0, "s"),
    (48.6, *cab("bruno", 60, 280), .95, 3, "s"), (49.6, lambda a: hkx(a) - 250, cy_(.55) - 40, .55, -2, "s"),
    (50.45, *cab("bruno", -40, 40), 2.3, -3, "s"),                                    # CLOSE 4: "Eu me rendo."
    (51.2, *cab("bruno", -60, 30), 2.6, 2, "s"),
    (51.7, *cab("kenzo", -60, 300), 1.0, 2, "s"),
    (52.6, lambda a: hkx(a) - 150, lambda a: cy_(.7) - 160, .7, 0, "s"),
    (56.6, lambda a: hkx(a) - 250, lambda a: cy_(.42) - 500, .42, 0, "s"),
]
def _v(v, a): return v(a) if callable(v) else v
EZ = dict(s=eio, h=lambda u: 0.0, o=eout, l=lambda u: u)
def cam_fn(a, t):
    for (t0, x0, y0, z0, r0, e), (t1, x1, y1, z1, r1, _) in zip(CAMK, CAMK[1:]):
        if t0 <= a < t1:
            u = EZ[e](seg(a, t0, t1)); ax, ay = _v(x0, a), _v(y0, a)
            x, y, z, r = mix(ax, _v(x1, a), u), mix(ay, _v(y1, a), u), mix(z0, z1, u), mix(r0, r1, u)
            return _deriva(x, y, z, r, a)
    t0, x0, y0, z0, r0, _ = CAMK[-1]; return _deriva(_v(x0, a), _v(y0, a), z0, r0, a)
def _deriva(x, y, z, r, a):
    """câmera nunca parada: travelling lateral lento + respiro de zoom + balanço (menor nos closes)."""
    q = 1/(1 + max(0, z - 1.5))
    return (x + (70*math.sin(a*.55) + 60*math.sin(a*.21 + .5))/z*q, y + 30/z*math.sin(a*.41 + 1)*q,
            z*(1 + .035*math.sin(a*.37 + 2)), r + 1.6*math.sin(a*.29)*q)
CAM = FR.Cam(cam_fn, tremores=[(rt(h), (14 + 26*k)*esc(h)) for h, _, k, _ in GOLPES] + [(rt(t0), 22) for t0, _ in CHUVA_RAIOS]
             + [(rt(t0), 16) for t0, _, _, _ in LANCAS] + [(rt(t), 12) for _, t in GEISER] + [(rt(21.4), 12), (rt(33.0), 14)],
             punch=[(rt(h), (.08 + .2*k)*esc(h)) for h, _, k, _ in GOLPES if k*esc(h) >= .4], mao=6)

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
        k = max(.9*(18.05 <= ta < 18.6), .5*furia_k(ta), .8*furacao_k(ta), .8*(24.9 <= ta < 27.6), 1.2*seg(ta, 39.2, 39.8)*(ta < 46.0), .6*(52.6 <= ta))
        if k > 0: img = _calor(img, tr, 3.0*k)
        for h, _, forca, _ in GOLPES:
            age = tr - rt(h)
            if 0 <= age < 4/30:
                img = _desloca(img, int(round(16*forca*esc(h)*NU.ESC*(1 - age*30/4))))
                if h in NEGATIVO and int(age*30) in (1, 3): img = 1 - img
        img = img*(1 - eio(seg(tr, DUR - 1.8, DUR - .1)))
        return img
    return f

# ================================================================== plano
def plano(tr):
    ta = TEMPO(tr)
    if ta < 1.6: return FR.macro_A(tr)
    td = ta_desenho(tr)
    corpos_ = sorted(((pose(k, td)["dz"], boneco(k, td, tr, ta)) for k in ("bruno", "kenzo")), key=lambda c: c[0])
    corpos = (aura_atras(ta, tr) + furacao(ta, tr, -1) + sopro_fogo(ta, tr) + "".join(c[1] for c in corpos_)
              + martelo_mundo(ta, tr) + elmo_mundo(ta, tr) + furacao(ta, tr, 1))
    fx = (fx_golpes(ta, tr) + lajes(ta, tr) + pedra_brasa(ta, tr) + bolas_fogo(ta, tr) + lancas(ta, tr) + investida(ta, tr)
          + pedra_lancada(ta, tr) + pedra_quebra(ta, tr) + choque(ta, tr) + choque_fim(ta, tr) + furia(ta, tr) + vulcao(ta, tr)
          + brasas_ceu(ta, tr) + fim_fogo(ta, tr) + pedaco_capa(ta, tr)
          + fumaca_luta(ta, tr, True) + respingos(CAM, tr, ta) + rastros(ta))
    for t0, kind in ((6.8, "kenzo"), (8.5, "bruno"), (13.45, "bruno"), (14.75, "kenzo"), (17.6, "bruno"), (23.55, "bruno"),
                     (24.65, "bruno"), (30.4, "kenzo"), (37.6, "bruno"), (45.6, "bruno")):
        fx += FX.poeira(hip_w(kind, t0)[0], FLOOR, ta - t0, n=18, s=2.2, dur=1.1)
    if 1.9 <= ta < 2.75:
        p = martelo_w(ta); b = ta - 2.3
        if 0 <= b < .45: fx += raio((p[0] - 200, p[1] - 2600), p, int(tr*30), 2.8, 5) + halo(p[0], p[1], 700, "gRa", 1 - b/.45)
    if 15.0 <= ta < 16.2:
        p = martelo_w(ta); fx += arcos(p[0], p[1], 140, tr, 5, 6, 1.0) + halo(p[0], p[1], 360, "gRa", .7)
    tela = (chuva(tr, 1 - seg(ta, 52.0, 54.0)) + particulas_tela(CAM, tr, ta)
            + linhas_horiz(tr, .8*(16.75 < ta < 17.0 or 17.45 < ta < 17.7 or 43.6 < ta < 44.5 or 22.85 < ta < 23.25 or 30.0 < ta < 30.4 or 44.6 < ta < 45.4)))
    tela += primeiro_plano(CAM, tr, ta)
    for h, _, k, _ in GOLPES:
        age = tr - rt(h)
        ke = k*esc(h)
        if ke >= .6 and 0 <= age < .12: tela += linhas_foco(540, 900, tr, 1 - age/.12)
        if ke >= .45 and 0 <= age < 1/30: tela += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{.3 + .5*(ke >= .9):.2f}"/>'
    if 36.2 <= ta < 36.8: tela += f'<rect width="1080" height="1920" fill="#E8FAFF" opacity="{.55*(1 - seg(ta, 36.2, 36.5)):.2f}"/>'
    if 44.5 <= ta < 45.1: tela += f'<rect width="1080" height="1920" fill="#FFF0D0" opacity="{.9*(1 - seg(ta, 44.5, 45.1)):.2f}"/>'
    lz = FR.luz_tela(CAM, tr, punho_w(ta), "#FF8A30", 600, .1*fogo_k(ta))
    if SUP_B[0] < ta < 37.5: lz += FR.luz_tela(CAM, tr, hb_(ta), "#3AA0FF", 900, .25)
    if furacao_k(ta) > 0: lz += FR.luz_tela(CAM, tr, (furacao_x(ta), FLOOR - 600), "#FF7A20", 1100, .3*furacao_k(ta))
    mb = 2 if (any(h - .12 < ta < h for h, _, _, _ in GOLPES) or 11.0 < ta < 11.6 or 13.5 < ta < 13.95 or 16.75 < ta < 17.0 or 17.45 < ta < 17.7
               or 43.6 < ta < 44.5 or 44.6 < ta < 45.4) else 1
    return dict(fundo=(10, 16, 24), chao=dict(y=9000, cor=(0, 0, 0)), fundo_svg=fundo(CAM, tr, ta), corpos=[(DEFS, corpos)],
                fx=DEFS + fx, fx_tela=tela + lz, cam=CAM, luz=None, grade="neutro", bloom=.42, vinheta=.38, grao=.025, pes_y=[],
                mb=mb, pos=pos_fx(tr))

GANCHO = [rt(36.2) + 1/30, rt(21.9), rt(44.5) + 3/30]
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
                  (OFF + rt(15.0), OFF + rt(16.2), "Lanças do *Trovão*!"),
                  (OFF + rt(19.2), OFF + rt(20.6), "Furacão de *Fogo*!"),
                  (OFF + rt(31.6), OFF + rt(33.2), "Fúria do *Trovão*!"),
                  (OFF + rt(39.4), OFF + rt(41.0), "Punho do *Vulcão*!"),
                  (OFF + rt(50.75), OFF + rt(52.2), "Eu me *rendo*."),
                  (OFF + rt(52.7), OFF + DUR - .7, "Vencedor: *Kenzo*")])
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
    r_ = rt
    pan_x = lambda x: clamp(x/1800, -1, 1)*.8
    # ambiente
    M.add(0, chuva_s(r_(53.5)), .55, largura=1, rev=0, pista="amb")
    for t0, k in ((0, .6), (3.6, .5), (15.4, .5), (24.9, .4), (32.2, .7), (33.0, .6)): M.add(r_(t0), trov(4, k), .8, pan=(-.5 if int(t0) % 2 else .5), largura=.8, rev=.4, pista="amb")
    # abertura
    M.add(r_(.3), eletrico(.8, 70, .5), .35); M.add(r_(1.0), sopro(1.3, 1.2), 1.0, largura=.9, rev=.25); M.add(r_(1.0), sub_drop(.9, 80, 30), .9, chave=True)
    M.add(r_(1.6), eletrico(.9, 110, .7), .5, largura=.5); M.add(r_(2.3) - .45, reverso(.45), .8); M.add(r_(2.3), estalo(2.6, 1.2), 1.1, largura=.9, rev=.35, chave=True)
    M.add(r_(3.0), whoosh(1.4, .8, 150, 900), .7, largura=1)
    M.add(r_(4.2), whoosh(.5, 1.0, 300, 2000), .6, largura=1)
    # golpes
    for n, (h, quem, k, _) in enumerate(GOLPES):
        t = r_(h); pan = KZ_*.5 if quem == "kenzo" else (BR_*.5 if quem == "bruno" else 0)
        M.add(t - .14, whoosh(.18, .9, 600, 4000), .7, pan=-pan, largura=.4)
        if h in (6.55, 10.55): M.add(t, clang(1.0 if h == 6.55 else .7), 1.0, pan=pan, rev=.3, chave=True); continue
        if h in (36.2, 44.5): continue
        M.add(t, soco(.8 + .4*k, .6 + .8*k, n), 1.0, pan=pan, largura=.3, rev=.18, chave=True)
        if PAL_G.get(h, "fogo") == "raio": M.add(t, estalo(1.2, .6 + .4*k, n), .7, pan=pan, largura=.6, rev=.3)
        else: M.add(t, sopro(.5, .5 + .5*k, n), .6, pan=pan, largura=.5)
    for nome, d in OBJ.items():   # tudo que desaba
        if d.t < 60: M.add(r_(d.t), desmorona(1.1), 1.0, pan=pan_x(d.x - (-700)), largura=1, rev=.45); M.add(r_(d.t), bum(1.6, .7, int(d.x) % 7), .6, rev=.3)
    # troca 1
    M.add(r_(5.05), bum(1.6, .7, 20), .8, largura=1, rev=.3); M.add(r_(5.95), whoosh(.5, 1.1, 300, 3000), .8, largura=.8)
    M.add(r_(7.6), bum(1.8, .8, 21), .8, largura=1, rev=.3); M.add(r_(7.45), whoosh(.3, 1.0, 400, 3000), .7, pan=-.3)
    # arremessos
    M.add(r_(8.7), bum(1.4, .7, 24), .9, largura=1, rev=.3); M.add(r_(8.7), amostra("262118", None, 0, .8), .8, rev=.25)
    for t0 in (8.95, 9.25): M.add(r_(t0), clang(.7), .8, pan=BR_*.5, rev=.3); M.add(r_(t0), whoosh(.4, 1.0, 200, 1500), .8, largura=.8)
    M.add(r_(9.95), soco(.8, .8, 5), .8, pan=KZ_*.3); M.add(r_(9.95), sopro(.4, .6, 6), .6)
    for t0, _, q, _ in BOLAS: M.add(r_(t0), bola_fogo(.35, 1.2), 1.0, pan=KZ_*.6, largura=.4)
    M.add(r_(11.0), whoosh(.6, 1.0, 200, 1200), .8, largura=1)
    for i in range(5): M.add(r_(11.0) + i*.12, whoosh(.12, .7, 500, 2500), .5, pan=-.4 + .2*i)
    M.add(r_(11.6), clang(.8), .8, pan=.7, rev=.4)
    M.add(r_(13.5), eletrico(.5, 130, .8), .7, pan=.5); M.add(r_(13.5), riser(.45, .8, 3), .7, largura=.8)
    for i in range(4): M.add(r_(13.5) + i*.1, whoosh(.1, .8, 600, 3000), .5, pan=.6 - .3*i)
    M.add(r_(13.95), click(1.2), .8, pan=BR_)
    # Lanças do Trovão
    M.add(r_(15.0), eletrico(1.3, 110, 1.0), .7, pan=BR_*.5, largura=.8); M.add(r_(15.0), riser(.4, .8, 5), .7)
    for t0, t1, _, _ in LANCAS:
        M.add(r_(t0), whoosh(.25, 1.2, 800, 5000), .9, largura=.6); M.add(r_(t1) - .15, reverso(.15, .8), .6)
        M.add(r_(t1), estalo(1.6, 1.0, int(t1*10)), 1.1, largura=.9, rev=.35, chave=True)
    M.add(r_(16.35), sopro(1.6, .8, 7), .7, pan=KZ_, largura=.6)
    M.add(r_(16.85), sopro(.6, 1.2, 8), 1.0, pan=KZ_, largura=.8); M.add(r_(16.85), whoosh(.5, 1.2, 300, 5000), .9, largura=.6)
    # sopro de fogo + escudo
    d = r_(18.35) - r_(17.7)
    M.add(r_(17.7), fogo_lp(d, 1.6, 4), 1.1, pan=-.2, largura=1); M.add(r_(17.7), sopro(d, 1.3, 9), 1.0, largura=1, rev=.3, chave=True)
    for i in range(8): M.add(r_(17.85) + i*.06, whoosh(.08, .6, 900, 3000), .4, pan=-.6)
    M.add(r_(18.5), whoosh(.3, 1.0, 200, 1200), .8, pan=-.4)
    # Furacão de Fogo
    d = r_(23.6) - r_(19.0)
    M.add(r_(19.0), fogo_lp(d, 1.8, 11), 1.1, largura=1, rev=.3); M.add(r_(19.0), riser(r_(21.4) - r_(19.0), 1.2, 6), .8, largura=1)
    M.add(r_(19.0), whoosh(d, .9, 120, 700), .9, largura=1, rev=.3)
    for i in range(int(d/.28)): M.add(r_(19.0) + i*.28, whoosh(.28, .6, 300, 1500), .45, pan=math.sin(i*1.3)*.8)
    M.add(r_(21.4), sub_drop(1.2, 55, 25, 1.0), .9, chave=True); M.add(r_(22.85), whoosh(.5, 1.3, 200, 3000), 1.0, largura=1)
    # choque de feixes
    d = r_(27.6) - r_(24.9)
    M.add(r_(24.9), bum(1.2, .8, 40), .9, largura=1, rev=.3, chave=True); M.add(r_(24.9), fogo_lp(d, 1.5, 8), .9, pan=KZ_*.7, largura=1)
    M.add(r_(24.9), eletrico(d, 140, 1.2), .6, pan=BR_*.7, largura=1); M.add(r_(24.9), riser(d, 1.0, 41), .8, largura=1, rev=.2)
    for i in range(16): M.add(r_(24.9) + i*d/16, click(.7, i), .5, pan=math.sin(i*2.1)*.6)
    M.add(r_(27.6) - .35, reverso(.35, 1.2), .9, largura=1); M.add(r_(27.6), bum(3.0, 1.5, 42), 1.2, largura=1, rev=.45, chave=True)
    M.add(r_(27.6) + .5, silencio_tinido(1.4), 1.0)
    # Fúria do Trovão
    M.add(r_(31.0), sub_drop(1.5, 60, 25, 1.0), .8, chave=True); M.add(r_(31.3), amostra("136542", None, 0, .8, tom=.7), .8)
    M.add(r_(31.6), eletrico(r_(36.2) - r_(31.6), 90, 1.3), .8, largura=1); M.add(r_(31.6), eletrico(r_(36.2) - r_(31.6), 135, 1.0), .5, largura=1)
    M.add(r_(32.2), riser(r_(36.2) - r_(32.2), 1.3, 31), .9, largura=1, rev=.3)
    for i in range(10): M.add(r_(32.5) + i*.18, estalo(.8, .5, 31 + i), .5, pan=math.sin(i*1.7)*.8, largura=.8, rev=.4)
    for t0, x in CHUVA_RAIOS: M.add(r_(t0) - .2, reverso(.2, .8), .6); M.add(r_(t0), estalo(2.0, 1.0, int(-x) % 7), 1.1, pan=pan_x(x), largura=.9, rev=.35, chave=True)
    M.add(r_(36.2) - .5, reverso(.5, 1.4), 1.0, largura=1)
    M.add(r_(36.2), estalo(3.0, 1.7, 50), 1.3, largura=1, rev=.5, chave=True); M.add(r_(36.2), bum(3.0, 1.7, 51), 1.2, largura=1, rev=.5, chave=True)
    M.add(r_(36.2) + .7, silencio_tinido(2.0, 1.2), 1.0); M.add(r_(37.6), soco(.8, 1.2, 3), .8, pan=BR_)
    # Punho do Vulcão
    M.add(r_(38.3), sub_drop(1.2, 50, 22, 1.0), .9, chave=True); M.add(r_(39.0), amostra("412558", None, 0, 1.0, tom=.7), 1.0, pan=KZ_)
    M.add(r_(39.4), sopro(2.0, 1.4, 9), 1.1, pan=KZ_*.5, largura=1, rev=.35, chave=True)
    M.add(r_(39.4), fogo_lp(r_(44.5) - r_(39.4), 1.6, 10), .9, pan=KZ_*.5, largura=1)
    for x, t in GEISER: M.add(r_(t), bum(1.2, .9, int(-x) % 9), .9, pan=pan_x(x + 400), largura=.8, rev=.3); M.add(r_(t), sopro(.8, 1.0, int(-x) % 5), .8, pan=pan_x(x + 400))
    M.add(r_(42.0), riser(r_(44.5) - r_(42.0), 1.4, 32), 1.0, largura=1, rev=.3)
    M.add(r_(43.5), whoosh(1.0, 1.4, 200, 5000), 1.0, largura=1); M.add(r_(44.3), estalo(.8, .9, 33), .8, pan=BR_)
    M.add(r_(44.5) - .3, reverso(.3, 1.4), 1.0, largura=1)
    M.add(r_(44.5), soco(1.4, 2.0, 4), 1.2, largura=.6, chave=True); M.add(r_(44.5), bum(3.0, 1.8, 52), 1.3, largura=1, rev=.5, chave=True)
    M.add(r_(44.5), sopro(2.0, 1.4, 11), 1.0, largura=1, rev=.4); M.add(r_(45.5), clang(.6), .6, pan=-.6, rev=.4)
    M.add(r_(44.5) + .9, silencio_tinido(2.4, 1.3), 1.0)
    # fim: "Eu... me rendo." (voz sintética local espeak-ng + MBROLA br3, mais grave e cansada)
    import subprocess
    vz = os.path.join(os.path.dirname(A_), "audio", "voz", "eu_me_rendo.wav")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vz, "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).copy(); v = np.interp(np.arange(0, len(v) - 1, .9), np.arange(len(v)), v).astype(np.float32)
    v = v/(np.abs(v).max() + 1e-6)*.8
    M.add(r_(50.75), v, 1.25, pan=-.25, largura=.1, rev=.22)
    M.add(r_(50.3), sopro(.8, .6, 12), .6, pan=.2); M.add(r_(51.5), click(.6), .4, pan=-.3)
    M.add(r_(52.6), sopro(1.4, 1.0, 13), .9, largura=1, rev=.4)
    # música
    b = 60/140; D_ = [73.4, 73.4, 87.3, 73.4, 110.0, 73.4, 98.0, 87.3]
    for a0, a1, k in ((3.0, 8.6, 1.0), (8.6, 14.6, 1.0), (15.0, 18.9, 1.1), (19.0, 23.6, 1.1), (24.0, 30.5, 1.0), (31.6, 36.2, 1.2), (39.4, 44.5, 1.3)):
        t0 = r_(a0); fim = r_(a1)
        while t0 < fim:
            M.add(t0, taiko(k, 58), .55, pan=-.2, rev=.25, pista="mus"); M.add(t0 + b*.75, taiko(.5*k, 72), .35, pan=.25, rev=.25, pista="mus")
            M.add(t0 + b*1.5, taiko(.7*k, 64), .45, pan=-.1, rev=.25, pista="mus"); M.add(t0 + b, caixa(.6*k), .3, pan=.15, rev=.3, pista="mus")
            t0 += b*2
        M.add(r_(a0), ostinato(D_, b/4, int((fim - r_(a0))/(b/4))), .55*k, largura=.6, rev=.15, pista="mus")
    for t0, f in ((3.0, 146.8), (9.75, 174.6), (14.1, 220.0), (15.0, 146.8), (19.0, 110.0), (24.9, 146.8), (31.3, 110.0), (36.2, 98.0), (39.0, 146.8), (44.5, 220.0)):
        M.add(r_(t0), metal(f, 1.2), .6, largura=.8, rev=.4, pista="mus")
    M.add(r_(30.5), pad([73.4, 110, 146.8], r_(31.6) - r_(30.5)), .6, largura=1, rev=.5, pista="mus")
    M.add(r_(45.6), pad([65.4, 98.0, 130.8, 155.6], r_(50.6) - r_(45.6)), .6, largura=1, rev=.5, pista="mus")
    M.add(r_(52.6), pad([146.8, 220.0, 293.7, 370.0], DUR - r_(52.6)), 1.0, largura=1, rev=.6, pista="mus")
    for i, f in enumerate((293.7, 370.0, 440.0, 587.3)): M.add(r_(52.6) + i*.12, metal(f, 1.6), .55, largura=.8, rev=.5, pista="mus")
    # gancho
    _add(0.0, estalo(.3, 1.0, 3), 1.0, largura=1, chave=True); _add(0.0, soco(1.0, 1.2, 1), .9)
    _add(.3, sopro(.3, 1.2, 4), 1.0, largura=1); _add(.6, soco(1.2, 1.6, 2), 1.1, chave=True); _add(.6, sopro(.3, 1.0, 2), .9, largura=1)
    gravar(saida, M.final())

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[1] + ".wav"; som(wav); FILME.render(sys.argv[1], audio=wav)
