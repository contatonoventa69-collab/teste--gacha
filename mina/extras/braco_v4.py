"""Braço V4 — redesenho do braço para a Mina V3.

O que mudou em relação ao V3:
  * ombro de verdade: uma "cabeça" de ombro (deltoide) que fica presa ao tronco e o braço sai dela,
    em vez de um tubo colado na lateral;
  * braço mais encorpado e afunilado (ombro > cotovelo > punho), com UM contorno contínuo;
    o cotovelo é arredondado e não tem emenda nem vincos falsos;
  * mão no estilo chibi da base (luva arredondada com polegar), com 5 formas:
    relaxada, punho, aberta, aponta, segura;
  * o punho SEGUE o antebraço (a3 é só um ajuste fino), então a mão nunca dobra para trás sozinha.

Uso:  import braco_v4 as B4; B4.install()
      B4.POSE["r"] = dict(mao="punho", a3=0)      # por lado, por quadro
Coordenadas: braço ESQUERDO em repouso (pendurado), como na base; o lado "r" é espelhado (x → 400-x).
"""
import math, rigr

S = (138.0, 384.0)          # ombro (pivô)
E = (133.0, 449.0)          # cotovelo
WR = (130.5, 507.0)         # punho
R_S, R_E, R_W = 15.5, 12.6, 10.8
POSE = {"l": {}, "r": {}}
DEF = dict(a3=0.0, mao="relaxada")

def _rot(q, c, a):
    a = math.radians(a); x, y = q[0]-c[0], q[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

def _cap(p, q, r0, r1):
    """cápsula afunilada de p (raio r0) a q (raio r1), com tangentes corretas."""
    dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx/L, dy/L
    s = max(-.99, min(.99, (r0-r1)/L)); c = math.sqrt(1-s*s)
    nx, ny = -uy*c + ux*s, ux*c + uy*s          # normal deslocada (tangente externa)
    mx, my = uy*c + ux*s, -ux*c + uy*s
    a, b = (p[0]+nx*r0, p[1]+ny*r0), (q[0]+nx*r1, q[1]+ny*r1)
    cc, d = (q[0]+mx*r1, q[1]+my*r1), (p[0]+mx*r0, p[1]+my*r0)
    return (f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} A{r1} {r1} 0 0 0 {cc[0]:.1f} {cc[1]:.1f} "
            f"L{d[0]:.1f} {d[1]:.1f} A{r0} {r0} 0 1 0 {a[0]:.1f} {a[1]:.1f}Z")

# ------------------------------------------------------------------ mão (espaço local: punho em WR, apontando para +y)
def _mao(forma, skin):
    ka, kl, ks = skin; x, y = WR[0], WR[1] + 2
    shapes, linhas = [], ""
    th = lambda ang, L, r: _cap((x + 9, y + 9), (x + 9 + L*math.cos(math.radians(ang)), y + 9 + L*math.sin(math.radians(ang))), r, r*.92)
    if forma == "punho":
        shapes += [f"M{x-12} {y} L{x+12} {y} Q{x+15} {y+13} {x+13} {y+24} Q{x} {y+30} {x-13} {y+24} Q{x-15} {y+13} {x-12} {y}Z"]
        shapes += [th(160, 13, 5.6)]                                   # polegar dobrado por cima dos dedos
        for dx in (-6, 0, 6): linhas += f'<path d="M{x+dx} {y+17} l0 7" stroke="{kl}" stroke-width="1.6" opacity=".55" stroke-linecap="round"/>'
        palma = (x, y + 14)
    elif forma == "aberta":
        shapes += [f"M{x-12} {y} L{x+12} {y} Q{x+14} {y+12} {x+12} {y+21} L{x-12} {y+21} Q{x-14} {y+12} {x-12} {y}Z"]
        for i, (dx, ang, L) in enumerate(((-9, 104, 13), (-3, 95, 16), (3, 86, 16), (9, 77, 14))):
            b = (x + dx, y + 19); shapes += [_cap(b, (b[0] + L*math.cos(math.radians(ang)), b[1] + L*math.sin(math.radians(ang))), 3.6, 3.2)]
        shapes += [th(30, 15, 4.4)]
        palma = (x, y + 14)
    elif forma == "aponta":
        shapes += [f"M{x-12} {y} L{x+12} {y} Q{x+15} {y+13} {x+13} {y+24} Q{x} {y+30} {x-13} {y+24} Q{x-15} {y+13} {x-12} {y}Z"]
        shapes += [_cap((x + 7, y + 22), (x + 8, y + 42), 3.8, 3.4), th(150, 11, 5.2)]
        palma = (x + 8, y + 42)
    else:   # relaxada / segura: luva com dedos levemente curvados
        fe = 1.0 if forma == "relaxada" else .7
        shapes += [f"M{x-12} {y} L{x+12} {y} Q{x+14.5} {y+14} {x+12} {y+22+6*fe} Q{x} {y+30+7*fe} {x-12} {y+22+6*fe} Q{x-14.5} {y+14} {x-12} {y}Z"]
        shapes += [th(62 if forma == "relaxada" else 120, 13, 5.2)]
        for dx in (-5, 1, 7): linhas += f'<path d="M{x+dx} {y+22} l0 {5+5*fe:.0f}" stroke="{kl}" stroke-width="1.4" opacity=".45" stroke-linecap="round"/>'
        palma = (x, y + 18)
    o = "".join(f'<path d="{p}" fill="{kl}" stroke="{kl}" stroke-width="4.4" stroke-linejoin="round"/>' for p in shapes)
    o += "".join(f'<path d="{p}" fill="{ka}"/>' for p in shapes)
    o += linhas + f'<path d="M{x-10} {y+4} Q{x} {y+8} {x+10} {y+4}" stroke="{ks}" stroke-width="3" fill="none" opacity=".45"/>'
    return o, palma

def arm(side, a1, a2, sleeve, cuff, skin, held=None):
    sa, sl, ss = sleeve; ca, cl = cuff
    pose = dict(DEF); pose.update(POSE.get(side, {}))
    a3 = pose["a3"]; forma = pose["mao"] if held is None or pose["mao"] != "relaxada" else "segura"
    up, lo = _cap(S, E, R_S, R_E), _cap(E, WR, R_E, R_W)
    # cadeia: ombro → cotovelo → punho
    Ew = _rot(E, S, a1); Ww = _rot(_rot(WR, E, a2), S, a1)
    def chain(u, l, w=""):
        return (f'<g transform="rotate({a1:.2f} {S[0]} {S[1]})">{u}<g transform="rotate({a2:.2f} {E[0]} {E[1]})">{l}'
                f'<g transform="rotate({a3:.2f} {WR[0]} {WR[1]})">{w}</g></g></g>')
    k = rigr.uid()
    cabeca_ombro = f'<circle cx="{S[0]}" cy="{S[1]}" r="{R_S+2.5}"/>'
    # 1) contorno único (traço por baixo), 2) preenchimento, 3) sombreamento interno, 4) punho da manga e mão
    contorno = chain(f'<g fill="{sl}" stroke="{sl}" stroke-width="5" stroke-linejoin="round">{cabeca_ombro}<path d="{up}"/></g>',
                     f'<g fill="{sl}" stroke="{sl}" stroke-width="5" stroke-linejoin="round"><circle cx="{E[0]}" cy="{E[1]}" r="{R_E}"/><path d="{lo}"/></g>')
    cheio = chain(f'<g fill="{sa}">{cabeca_ombro}<path d="{up}"/></g>',
                  f'<g fill="{sa}"><circle cx="{E[0]}" cy="{E[1]}" r="{R_E-.3}"/><path d="{lo}"/></g>')
    # sombra do lado de fora do braço (volume) e brilho do lado de dentro
    sombra = chain(f'<clipPath id="{k}u"><path d="{up}"/></clipPath><path d="M{S[0]-30} {S[1]-20} L{S[0]-6} {S[1]-20} L{E[0]-5} {E[1]+4} L{E[0]-30} {E[1]+4}Z" fill="{ss}" opacity=".85" clip-path="url(#{k}u)"/>',
                   f'<clipPath id="{k}l"><path d="{lo}"/></clipPath><path d="M{E[0]-30} {E[1]-6} L{E[0]-5} {E[1]-6} L{WR[0]-4} {WR[1]+4} L{WR[0]-30} {WR[1]+4}Z" fill="{ss}" opacity=".85" clip-path="url(#{k}l)"/>'
                   f'<path d="M{E[0]+6} {E[1]+6} L{WR[0]+5} {WR[1]-12}" stroke="#FFFFFF" stroke-width="3" opacity=".18" stroke-linecap="round"/>')
    mao, palma = _mao(forma, skin)
    seg = held(palma, a1 + a2 + a3) if held else ""
    punho_manga = f'<rect x="{WR[0]-R_W-2.5:.1f}" y="{WR[1]-12:.1f}" width="{2*R_W+5:.1f}" height="13" rx="5" fill="{ca}" stroke="{cl}" stroke-width="2.4"/>'
    try:
        import armfix; du, dl = armfix.DECOR.get(sa, {}).get(side, ("", ""))
    except Exception:
        du, dl = "", ""
    o = contorno + cheio + sombra + chain(du, dl + punho_manga, seg + mao)
    p = _rot(_rot(_rot(palma, WR, a3), E, a2), S, a1)
    if side != "l":
        o = f'<g transform="matrix(-1 0 0 1 400 0)">{o}</g>'; p = (400 - p[0], p[1])
    return o, p

def ik(side, alvo, cotovelo_fora=True):
    """(a1, a2) para a palma chegar em 'alvo' (espaço do corpo). O cotovelo dobra para FORA do corpo."""
    T = alvo if side == "l" else (400 - alvo[0], alvo[1])
    P = (WR[0], WR[1] + 16)
    a = math.hypot(E[0]-S[0], E[1]-S[1]); b = math.hypot(P[0]-E[0], P[1]-E[1])
    dx, dy = T[0]-S[0], T[1]-S[1]; d = max(1e-3, min(a + b - .01, math.hypot(dx, dy)))
    base = math.atan2(dy, dx); ca = max(-1, min(1, (a*a + d*d - b*b)/(2*a*d)))
    bend = 1 if cotovelo_fora else -1
    th1 = base + bend*math.acos(ca); E2 = (S[0] + a*math.cos(th1), S[1] + a*math.sin(th1))
    th2 = math.atan2(T[1]-E2[1], T[0]-E2[0])
    r1 = math.atan2(E[1]-S[1], E[0]-S[0]); r2 = math.atan2(P[1]-E[1], P[0]-E[0])
    n = lambda x: (x + 180) % 360 - 180
    a1 = n(math.degrees(th1 - r1)); a2 = n(math.degrees(th2 - r2) - a1)
    return a1, a2

def install():
    rigr.arm = arm
    try:
        import armfix; armfix.arm = arm
    except Exception:
        pass
