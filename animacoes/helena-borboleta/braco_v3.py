"""Braço V3 — redesenhado para ANIMAR (a base Mina V2.1 fica só como referência visual).

O braço da base é uma cápsula rígida com a mão fixa. Este braço tem:
  ombro (a1) → cotovelo (a2) → PUNHO (a3) → mão com palma, 4 dedos em 2 falanges cada e polegar,
  com curvatura dos dedos (curl), abertura (spread) e polegar independentes,
  dobra da manga no cotovelo e punho da manga que acompanha o antebraço.

Uso: import braco_v3 as B3; B3.install()      # substitui rigr.arm (mesma assinatura)
     B3.POSE["r"] = dict(a3=-40, curl=0.1, spread=1.0, thumb=0.5)   # estado extra por lado, por quadro
Coordenadas: as do braço ESQUERDO em repouso (pendurado), como na base; o lado "r" é espelhado (x → 400-x).
"""
import math, rigr

S = (137.0, 387.0)          # ombro (pivô)
E = (131.0, 450.0)          # cotovelo
WR = (129.5, 506.0)         # punho
R_S, R_E, R_W = 13.4, 11.6, 10.2

POSE = {"l": {}, "r": {}}   # a3 (graus), curl 0..1, spread 0..1, thumb 0..1
DEF = dict(a3=-2.0, curl=0.5, spread=0.2, thumb=0.3)

def _rot(q, c, a):
    a = math.radians(a); x, y = q[0]-c[0], q[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

def _cap(p, q, r0, r1):
    dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L, dx/L
    a = (p[0]+nx*r0, p[1]+ny*r0); b = (q[0]+nx*r1, q[1]+ny*r1); c = (q[0]-nx*r1, q[1]-ny*r1); d = (p[0]-nx*r0, p[1]-ny*r0)
    return (f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} A{r1} {r1} 0 0 0 {c[0]:.1f} {c[1]:.1f} "
            f"L{d[0]:.1f} {d[1]:.1f} A{r0} {r0} 0 0 0 {a[0]:.1f} {a[1]:.1f}Z")

def _finger(base, ang, l1, l2, w, curl):
    """dedo em 2 falanges visto DE FRENTE: fechar a mão encurta o dedo (ele dobra para dentro da palma),
    em vez de entortar para o lado. ang em graus (90 = para baixo)."""
    a1 = ang + 6*curl; a2 = a1 + 10*curl
    l1 *= 1 - 0.30*curl; l2 *= 1 - 0.80*curl
    k = (base[0]+l1*math.cos(math.radians(a1)), base[1]+l1*math.sin(math.radians(a1)))
    t = (k[0]+l2*math.cos(math.radians(a2)), k[1]+l2*math.sin(math.radians(a2)))
    w2 = w*(1+0.08*curl)      # dedo dobrado parece um pouco mais largo (a falange vista de frente)
    return [_cap(base, k, w2/2, w2/2*0.96), _cap(k, t, w2/2*0.96, w2/2*0.88), ("c", k, w2/2*0.96)], t

def hand(skin, pose):
    """mão no espaço local: punho em WR, apontando para baixo (+y). Contorno único (passe de contorno + passe de cor)."""
    ka, kl, ks = skin
    curl, spread, thumb = pose["curl"], pose["spread"], pose["thumb"]
    px, py = WR[0], WR[1]+3
    palm = (f'M{px-13} {py} C{px-14.5} {py+9} {px-14.5} {py+19} {px-12.5} {py+26} L{px+12.5} {py+26} '
            f'C{px+15} {py+19} {px+15} {py+8} {px+13} {py}Z')
    shapes = [palm]
    fingers = [(-9.4, 8.5, 6.5, 7.4), (-3.2, 10, 7.5, 8.0), (3.2, 9.5, 7.5, 8.0), (9.2, 8, 6, 7.0)]   # mínimo → indicador
    tips = []
    for i, (dx, l1, l2, w) in enumerate(fingers):
        ang = 90 + (1.5-i)*6.5*spread
        f, tip = _finger((px+dx*(1+0.14*spread), py+23), ang, l1, l2, w, curl*(1-0.1*i))
        shapes += f; tips.append(tip)
    tb = (px+12, py+8); ta = 72 - 40*thumb
    ft, _ = _finger(tb, ta, 8.5, 6.5, 8.0, 0.4*(1-thumb))
    shapes += ft
    def draw(fill, stroke, sw):
        o = ""
        for sh in shapes:
            if isinstance(sh, tuple): o += f'<circle cx="{sh[1][0]:.1f}" cy="{sh[1][1]:.1f}" r="{sh[2]:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            else: o += f'<path d="{sh}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
        return o
    o = draw(kl, kl, 4.2) + draw(ka, "none", 0)
    # separação sutil entre os dedos (some quando a mão fecha)
    for dx in (-6.3, 0, 6.2):
        o += f'<path d="M{px+dx*(1+0.14*spread):.1f} {py+24} l0 {6-4*curl:.1f}" stroke="{kl}" stroke-width="1.3" opacity="{0.55*(1-0.6*curl):.2f}" stroke-linecap="round"/>'
    o += f'<path d="M{px-10} {py+21} Q{px} {py+25} {px+10} {py+21}" stroke="{ks}" stroke-width="2.6" fill="none" opacity="0.5"/>'
    for t in tips: o += f'<circle cx="{t[0]:.1f}" cy="{t[1]:.1f}" r="1.3" fill="#FFFFFF" opacity="0.4"/>'
    cx = sum(t[0] for t in tips)/4*0.35 + px*0.65; cy = sum(t[1] for t in tips)/4*0.35 + (py+13)*0.65
    return o, (cx, cy)

def arm(side, a1, a2, sleeve, cuff, skin, held=None):
    sa, sl, ss = sleeve; ca, cl = cuff
    pose = dict(DEF); pose.update(POSE.get(side, {}))
    a3 = pose["a3"]
    k = rigr.uid()
    up, lo = _cap(S, E, R_S, R_E), _cap(E, WR, R_E, R_W)
    W = 6.0
    # dobra da manga: quanto mais o cotovelo dobra, mais vincos
    bend = min(1.0, abs(a2)/80)
    crease = ""
    if bend > 0.08:
        s = 1 if a2 > 0 else -1
        for j, off in enumerate((-6, 0, 6)):
            y = E[1]-4+off
            crease += f'<path d="M{E[0]-8*s:.1f} {y:.1f} q{6*s:.1f} {3*bend:.1f} {12*s:.1f} {1*bend:.1f}" stroke="{sl}" stroke-width="{1.6+bend:.1f}" fill="none" opacity="{0.25+0.5*bend:.2f}" stroke-linecap="round"/>'
    hand_svg, palm_c = hand(skin, pose)
    cuffp = (f'<rect x="{WR[0]-R_W-2.2:.1f}" y="{WR[1]-11:.1f}" width="{2*R_W+4.4:.1f}" height="12" rx="4" fill="{ca}" stroke="{cl}" stroke-width="2.2"/>')
    held_svg = held(palm_c, a1+a2+a3) if held else ""     # objeto na mão: desenhado ATRÁS dos dedos (a mão fecha em volta do cabo)
    wrist = f'<g transform="rotate({a3:.2f} {WR[0]} {WR[1]})">{held_svg}{hand_svg}</g>'
    def chain(u, l):
        return (f'<g transform="rotate({a1:.2f} {S[0]} {S[1]})">{u}'
                f'<g transform="rotate({a2:.2f} {E[0]} {E[1]})">{l}</g></g>')
    o = chain(f'<circle cx="{S[0]}" cy="{S[1]}" r="{R_S}" fill="{sl}" stroke="{sl}" stroke-width="{W}"/><path d="{up}" fill="{sl}" stroke="{sl}" stroke-width="{W}" stroke-linejoin="round"/>',
              f'<path d="{lo}" fill="{sl}" stroke="{sl}" stroke-width="{W}" stroke-linejoin="round"/>')
    o += chain(f'<circle cx="{S[0]}" cy="{S[1]}" r="{R_S}" fill="{sa}"/><path d="{up}" fill="{sa}"/>',
               f'<path d="{lo}" fill="{sa}"/><circle cx="{E[0]}" cy="{E[1]}" r="{R_E-0.2}" fill="{sa}"/>')
    o += chain(f'<clipPath id="{k}a"><path d="{up}"/></clipPath><path d="M110 370 L{S[0]-7} 370 L{E[0]-5} 456 L110 456Z" fill="{ss}" clip-path="url(#{k}a)"/>',
               f'<clipPath id="{k}b"><path d="{lo}"/></clipPath><path d="M110 440 L{E[0]-5} 440 L{WR[0]-5} 512 L110 512Z" fill="{ss}" clip-path="url(#{k}b)"/>' + crease)
    try:      # ombreira/cotoveleira da base (armfix.DECOR), presas ao braço e ao antebraço
        import armfix; du, dl = armfix.DECOR.get(sa, {}).get(side, ("", ""))
    except Exception:
        du, dl = "", ""
    o += chain(du, dl + wrist + cuffp)
    # ponto da palma no espaço do corpo
    p = _rot(_rot(_rot(palm_c, WR, a3), E, a2), S, a1)
    if side != "l":
        o = f'<g transform="matrix(-1 0 0 1 400 0)">{o}</g>'
        p = (400-p[0], p[1])
    return o, p

def install():
    rigr.arm = arm
    try:
        import armfix; armfix.arm = arm
    except Exception:
        pass
