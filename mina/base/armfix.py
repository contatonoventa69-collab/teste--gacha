"""Braço redesenhado: mangas em cápsula (ombro→cotovelo→punho) com articulação redonda,
contorno contínuo (passe de contorno + passe de cor) — nada de quebras tortas no cotovelo."""
import math, rigr
from rigr import M_CUFF, M_HAND, M_S, M_E, M_F, P, clip, sh, mirror, _rot

def _cap(p, q, r0, r1):
    dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L, dx/L
    a = (p[0]+nx*r0, p[1]+ny*r0); b = (q[0]+nx*r1, q[1]+ny*r1); c = (q[0]-nx*r1, q[1]-ny*r1); d = (p[0]-nx*r0, p[1]-ny*r0)
    return (f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} A{r1} {r1} 0 0 0 {c[0]:.1f} {c[1]:.1f} "
            f"L{d[0]:.1f} {d[1]:.1f} A{r0} {r0} 0 0 0 {a[0]:.1f} {a[1]:.1f}Z")

SP = (137, 387)                             # pivô no canto do ombro
UP = (SP, M_E, 13.4, 11.6)          # ombro → cotovelo
LO = (M_E, (130, 500), 11.6, 11.0)          # cotovelo → punho

DECOR = {}
V22_ALL = False
V22 = set()   # cores de manga com mãos detalhadas (V2.2)   # cor da manga -> {lado: (svg no braço, svg no antebraço)} em coordenadas do braço esquerdo em repouso

def arm(side, a1, a2, sleeve, cuff, skin, held=None):
    sa, sl, ss = sleeve; ca, cl = cuff; ka, kl, ks = skin
    k = rigr.uid(); S, E = SP, M_E
    up = _cap(*UP); lo = _cap(*LO)
    W = 6.0
    def chain(u, l, extra=""):
        return (f'<g transform="rotate({a1:.2f} {S[0]} {S[1]})">{u}'
                f'<g transform="rotate({a2:.2f} {E[0]} {E[1]})">{l}{extra}</g></g>')
    hand = P(M_HAND, ka, kl)+clip(M_HAND, sh("M110 506 L150 506 L150 520 L110 518Z", ks))
    if sa in V22 or V22_ALL:   # dedos, polegar e unhas sutis
        hand += (f'<path d="M137 517 C131 523 130 533 134 541" stroke="{kl}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
                 f'<path d="M123 543 Q125 551 129 555 M129 541 Q131 549 134 553" stroke="{kl}" stroke-width="1.2" fill="none" stroke-linecap="round" opacity="0.8"/>'
                 f'<path d="M120 524 Q126 520 132 524" stroke="#FFFFFF" stroke-width="1.6" fill="none" opacity="0.35"/>')
    cuffp = P(M_CUFF, ca, cl)
    # 1) contorno unido  2) cor  3) sombra lateral recortada  4) punho e mão
    o = chain(f'<circle cx="{S[0]}" cy="{S[1]}" r="13.4" fill="{sl}" stroke="{sl}" stroke-width="{W}"/><path d="{up}" fill="{sl}" stroke="{sl}" stroke-width="{W}" stroke-linejoin="round"/>',
              f'<path d="{lo}" fill="{sl}" stroke="{sl}" stroke-width="{W}" stroke-linejoin="round"/>')
    o += chain(f'<circle cx="{S[0]}" cy="{S[1]}" r="13.4" fill="{sa}"/><path d="{up}" fill="{sa}"/>', f'<path d="{lo}" fill="{sa}"/><circle cx="{E[0]}" cy="{E[1]}" r="11.4" fill="{sa}"/>')
    o += chain(f'<clipPath id="{k}a"><path d="{up}"/></clipPath><path d="M110 370 L{UP[0][0]-6} 370 L{E[0]-5} 456 L110 456Z" fill="{ss}" clip-path="url(#{k}a)"/>',
               f'<clipPath id="{k}b"><path d="{lo}"/></clipPath><path d="M110 440 L{E[0]-5} 440 L124 512 L110 512Z" fill="{ss}" clip-path="url(#{k}b)"/>'
               + (f'<path d="M{E[0]+4} {E[1]-6} Q{E[0]+10} {E[1]} {E[0]+4} {E[1]+7}" stroke="{sl}" stroke-width="2.5" fill="none" opacity="0.7"/>' if abs(a2) > 35 else ""),)
    du, dl = DECOR.get(sa, {}).get(side, ("", ""))
    o += chain(du, dl+cuffp+hand)
    if side != "l": o = f'<g transform="matrix(-1 0 0 1 400 0)">{o}</g>'
    # ponto da mão e objeto segurado (mesma conta do rig antigo)
    m = (lambda p: p) if side == "l" else (lambda p: (400-p[0], p[1]))
    s1, s2 = (a1, a2) if side == "l" else (-a1, -a2)
    Sm, Em, Fm = m(SP), m(E), m(M_F)
    if held:
        o += f'<g transform="rotate({s1:.2f} {Sm[0]:.1f} {Sm[1]:.1f})"><g transform="rotate({s2:.2f} {Em[0]:.1f} {Em[1]:.1f})">{held(Fm, s1+s2)}</g></g>'
    return o, _rot(_rot(Fm, Em, s2), Sm, s1)

def install():
    rigr.arm = arm

def ik(side, target, bend=1):
    """ângulos (a1, a2) para a mão (ponto F) chegar em target (coordenadas do corpo)."""
    S, E, F = SP, M_E, M_F
    T = target if side == "l" else (400-target[0], target[1])
    a = math.hypot(E[0]-S[0], E[1]-S[1]); b = math.hypot(F[0]-E[0], F[1]-E[1])
    dx, dy = T[0]-S[0], T[1]-S[1]; d = max(1e-3, min(a+b-0.01, math.hypot(dx, dy)))
    base = math.atan2(dy, dx); ca = max(-1, min(1, (a*a+d*d-b*b)/(2*a*d)))
    th1 = base+bend*math.acos(ca); E2 = (S[0]+a*math.cos(th1), S[1]+a*math.sin(th1))
    th2 = math.atan2(T[1]-E2[1], T[0]-E2[0])
    r1 = math.atan2(E[1]-S[1], E[0]-S[0]); r2 = math.atan2(F[1]-E[1], F[0]-E[0])
    n = lambda x: (x+180) % 360-180
    a1 = n(math.degrees(th1-r1)); a2 = n(math.degrees(th2-r2)-a1)
    return (a1, a2)
