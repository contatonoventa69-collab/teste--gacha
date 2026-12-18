"""Personagens 2D simples, contorno preto forte, cabeças grandes (O Homem das Batatas)."""
import math, random
OL = "#111111"; SW = 9
_uid = [0]
def uid(p="u"): _uid[0] += 1; return f"{p}{_uid[0]}"
def rad(a): return math.radians(a)

SKIN = {"man": ("#F2C29B", "#D99A72"), "att": ("#F7D2B6", "#E0A888"), "cop1": ("#7A4A2E", "#5E3620"), "cop2": ("#F0C4A4", "#D49C7C")}

# ------------------------------------------------------------------ rosto
EXPR = {
    #          brow ang, brow dy, eye(sy), pupil(dx,dy,r), mouth, extras
    "irritado": (24, 6, 0.75, (0, 2, 15), "frown", ()),
    "furioso":  (34, 10, 0.7, (0, 0, 12), "shout", ("vein",)),
    "berro":    (36, 12, 0.8, (0, -2, 11), "shout2", ("vein", "red")),
    "bravo_fala": (30, 8, 0.75, (0, 0, 13), "talk", ("vein",)),
    "sly":      (-12, -4, 0.55, (10, 0, 14), "sly", ()),
    "sorriso":  (-8, -6, 0.9, (0, 0, 15), "smile", ()),
    "surpreso": (-22, -22, 1.2, (0, 0, 10), "o", ()),
    "assustado": (-26, -18, 1.15, (0, 0, 9), "wavy", ("sweat",)),
    "preocupada": (-20, -10, 1.0, (0, 0, 14), "talk", ("sweat",)),
    "serio":    (12, 2, 0.85, (0, 0, 15), "flat", ()),
    "desconfiado": (18, 0, 0.55, (14, 0, 13), "side", ()),
    "cochicho": (14, 0, 0.6, (18, 0, 13), "sly", ()),
    "falso":    (-14, -8, 0.5, (0, 0, 14), "grin", ("sweat",)),
    "panico":   (-30, -24, 1.25, (0, 0, 8), "scream", ("sweat",)),
    "nocaute":  (0, -10, 1.0, (0, 0, 0), "wavy", ("x",)),
    "fala":     (0, -4, 0.9, (0, 0, 15), "talk", ()),
    "feliz":    (-10, -8, 0.6, (0, 0, 15), "grin", ()),
}

def mouth(kind, talk=0, y=0):
    m = {
        "frown": f'<path d="M-48 {y+8} Q0 {y-20} 48 {y+8}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>',
        "flat": f'<path d="M-36 {y} L36 {y}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>',
        "side": f'<path d="M-30 {y+4} Q10 {y} 40 {y-10}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>',
        "sly": f'<path d="M-50 {y-8} Q0 {y+30} 52 {y-22}" fill="#FFF" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/><path d="M-40 {y-4} Q0 {y+14} 44 {y-16}" fill="none" stroke="{OL}" stroke-width="4"/>',
        "smile": f'<path d="M-52 {y-10} Q0 {y+50} 52 {y-10} Z" fill="#6A1018" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/><path d="M-40 {y-6} L40 {y-6} L34 {y+6} L-34 {y+6}Z" fill="#FFF"/><ellipse cx="0" cy="{y+24}" rx="20" ry="9" fill="#E8546A"/>',
        "grin": f'<path d="M-60 {y-10} Q0 {y+40} 60 {y-10} Z" fill="#FFF" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>' + "".join(f'<path d="M{x} {y-8} L{x} {y+16}" stroke="{OL}" stroke-width="4"/>' for x in (-30, -10, 10, 30)),
        "o": f'<ellipse cx="0" cy="{y+6}" rx="22" ry="30" fill="#6A1018" stroke="{OL}" stroke-width="9"/>',
        "wavy": f'<path d="M-46 {y} q11 -14 23 0 t23 0 t23 0 t23 0" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>',
        "scream": f'<path d="M-44 {y-20} Q0 {y-34} 44 {y-20} Q52 {y+50} 0 {y+64} Q-52 {y+50} -44 {y-20}Z" fill="#6A1018" stroke="{OL}" stroke-width="9"/><ellipse cx="0" cy="{y+44}" rx="24" ry="12" fill="#E8546A"/>',
    }
    if kind == "shout" or kind == "shout2":
        o = 1.0 if kind == "shout2" else 0.8
        o = o*(0.75+0.25*talk)
        h = 70*o
        return (f'<path d="M-62 {y-18} L62 {y-18} Q56 {y+h} 0 {y+h+8} Q-56 {y+h} -62 {y-18}Z" fill="#6A1018" stroke="{OL}" stroke-width="10" stroke-linejoin="round"/>'
                f'<path d="M-56 {y-14} L56 {y-14} L52 {y+6} L-52 {y+6}Z" fill="#FFF" stroke="{OL}" stroke-width="4"/>'
                + "".join(f'<path d="M{x} {y-14} L{x} {y+6}" stroke="{OL}" stroke-width="3"/>' for x in (-28, 0, 28))
                + f'<ellipse cx="0" cy="{y+h-6}" rx="28" ry="12" fill="#E8546A"/>')
    if kind == "talk":
        h = [6, 26, 40][int(talk) % 3] if isinstance(talk, int) else 6+34*talk
        return f'<path d="M-40 {y-6} Q0 {y-14} 40 {y-6} Q34 {y+h} 0 {y+h+4} Q-34 {y+h} -40 {y-6}Z" fill="#6A1018" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
    return m[kind]

def eyes(expr, dx=62, y=0, look=(0, 0), blink=False):
    ba, bdy, sy, (px, py, pr), mo, ex = EXPR[expr]
    o = ""
    if "x" in ex:
        for s in (-1, 1):
            cx = s*dx; o += f'<path d="M{cx-24} {y-24} L{cx+24} {y+24} M{cx+24} {y-24} L{cx-24} {y+24}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
        return o
    for s in (-1, 1):
        cx = s*dx
        if blink:
            o += f'<path d="M{cx-30} {y+4} Q{cx} {y+14} {cx+30} {y+4}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
        else:
            k = uid("e")
            o += f'<clipPath id="{k}"><ellipse cx="{cx}" cy="{y}" rx="34" ry="{42*sy:.1f}"/></clipPath>'
            o += f'<ellipse cx="{cx}" cy="{y}" rx="34" ry="{42*sy:.1f}" fill="#FFF" stroke="{OL}" stroke-width="8"/>'
            o += f'<g clip-path="url(#{k})"><circle cx="{cx+px+look[0]}" cy="{y+py+look[1]}" r="{pr}" fill="{OL}"/><circle cx="{cx+px+look[0]+5}" cy="{y+py+look[1]-6}" r="{pr*0.3:.1f}" fill="#FFF"/></g>'
        # sobrancelha grossa
        a = ba*(-s)   # inclina para dentro
        by = y-48*max(sy, 0.6)-10+bdy
        o += f'<g transform="rotate({a} {cx} {by})"><path d="M{cx-38} {by} Q{cx} {by-12} {cx+38} {by}" stroke="{OL}" stroke-width="16" stroke-linecap="round" fill="none"/></g>'
    return o

def extras(expr, R=170, t=0.0):
    ex = EXPR[expr][5]; o = ""
    if "vein" in ex:
        s = 1+0.12*math.sin(t*14)
        o += (f'<g transform="translate({R*0.62:.0f},{-R*0.72:.0f}) scale({s:.2f})"><path d="M-26 -8 Q-8 -8 -8 -26 M8 -26 Q8 -8 26 -8 M26 8 Q8 8 8 26 M-8 26 Q-8 8 -26 8" '
              f'stroke="#E8202A" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    if "sweat" in ex:
        dy = 18*((t*1.5) % 1)
        o += f'<path d="M{-R*0.78:.0f} {-R*0.45+dy:.0f} q-16 26 0 34 q16 -8 0 -34Z" fill="#7AD0FF" stroke="{OL}" stroke-width="6"/>'
    if "red" in ex:
        o += f'<ellipse cx="0" cy="{-R*0.35:.0f}" rx="{R*0.9:.0f}" ry="{R*0.55:.0f}" fill="#FF2020" opacity="0.18"/>'
    return o

def blush(R, col="#FF8A8A", op=0.5):
    return "".join(f'<ellipse cx="{s*R*0.6:.0f}" cy="{R*0.18:.0f}" rx="26" ry="14" fill="{col}" opacity="{op}"/>' for s in (-1, 1))

def head(kind, expr="irritado", talk=0, look=(0, 0), blink=False, t=0.0, tilt=0.0):
    """cabeça centrada em (0,0); raio ~170."""
    sk, sks = SKIN[kind]
    R = 170
    o = f'<g transform="rotate({tilt:.1f} 0 120)">'
    if kind == "man":
        o += "".join(f'<ellipse cx="{s*168}" cy="10" rx="30" ry="42" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>' for s in (-1, 1))
        o += f'<path d="M0 -190 C110 -190 175 -110 172 -10 C170 90 110 165 0 165 C-110 165 -170 90 -172 -10 C-175 -110 -110 -190 0 -190Z" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-70 -150 Q-20 -175 40 -160" stroke="#FFF" stroke-width="14" stroke-linecap="round" opacity="0.55" fill="none"/>'
        o += f'<path d="M-130 80 Q0 175 130 80 Q120 150 0 162 Q-120 150 -130 80Z" fill="{sks}" opacity="0.35"/>'   # barba por fazer
    elif kind == "att":
        o += f'<circle cx="-120" cy="-150" r="62" fill="#7A4A26" stroke="{OL}" stroke-width="{SW}"/><circle cx="120" cy="-150" r="62" fill="#7A4A26" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-168 20 Q-180 -170 0 -178 Q180 -170 168 20 L150 60 L-150 60Z" fill="#7A4A26" stroke="{OL}" stroke-width="{SW}"/>'
        o += "".join(f'<ellipse cx="{s*160}" cy="20" rx="26" ry="36" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>' for s in (-1, 1))
        o += f'<path d="M0 -170 C105 -170 160 -95 158 0 C156 90 100 160 0 160 C-100 160 -156 90 -158 0 C-160 -95 -105 -170 0 -170Z" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-150 -60 Q-120 -150 0 -150 Q120 -150 150 -60 Q100 -100 40 -92 Q0 -120 -40 -92 Q-100 -100 -150 -60Z" fill="#7A4A26" stroke="{OL}" stroke-width="7"/>'
        # viseira vermelha
        o += f'<path d="M-160 -96 Q0 -150 160 -96 L160 -70 Q0 -120 -160 -70Z" fill="#E0242C" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-120 -78 Q0 -112 120 -78 Q140 -40 0 -46 Q-140 -40 -120 -78Z" fill="#C81820" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<circle cx="0" cy="-118" r="16" fill="#FFD21E" stroke="{OL}" stroke-width="5"/>'
        o += blush(R)
    else:
        cop1 = kind == "cop1"
        o += "".join(f'<ellipse cx="{s*164}" cy="10" rx="28" ry="40" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>' for s in (-1, 1))
        o += f'<path d="M0 -175 C108 -175 165 -100 163 -5 C160 90 105 162 0 162 C-105 162 -160 90 -163 -5 C-165 -100 -108 -175 0 -175Z" fill="{sk}" stroke="{OL}" stroke-width="{SW}"/>'
        if cop1:
            o += f'<path d="M-60 60 Q0 40 60 60 Q40 78 0 70 Q-40 78 -60 60Z" fill="#1A1008" stroke="{OL}" stroke-width="5"/>'   # bigode
        else:
            o += f'<path d="M-120 90 Q0 170 120 90 Q110 150 0 158 Q-110 150 -120 90Z" fill="#C89070" opacity="0.4"/>'
        # boina azul com distintivo
        o += f'<path d="M-170 -80 C-190 -190 120 -230 190 -120 C200 -90 170 -70 150 -72 L-160 -60Z" fill="#2B4DB0" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-168 -64 Q0 -96 162 -74" stroke="{OL}" stroke-width="{SW}" fill="none"/><path d="M-160 -70 Q0 -98 156 -80 L156 -66 Q0 -82 -160 -54Z" fill="#1E3680"/>'
        o += f'<path d="M-95 -130 l14 -28 l14 28 l30 4 l-22 20 l6 30 l-28 -14 l-28 14 l6 -30 l-22 -20Z" fill="#FFD21E" stroke="{OL}" stroke-width="5"/>'
    ex = EXPR[expr]
    ey = 0 if kind != "att" else 10
    o += eyes(expr, 62, ey, look, blink)
    if kind != "att":
        o += f'<path d="M-6 30 Q14 52 -4 64" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    else:
        o += f'<path d="M-4 40 Q8 52 -2 58" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    my = 100 if kind != "att" else 98
    if kind == "cop1" and ex[4] in ("flat", "side", "frown"): my = 96
    o += f'<g transform="translate(0,{my})">{mouth(ex[4], talk)}</g>'
    o += extras(expr, R, t)
    return o+"</g>"

# ------------------------------------------------------------------ corpo
OUTFIT = {
    "man": dict(top="#D8262E", top2="#A81820", pants="#D9D2C0", shoe="#2A2A2A", sleeve="#D8262E"),
    "att": dict(top="#E0242C", top2="#FFD21E", pants="#7A1A1E", shoe="#2A2A2A", sleeve="#E0242C"),
    "cop1": dict(top="#1E2A4A", top2="#14203A", pants="#1E2A4A", shoe="#111", sleeve="#1E2A4A"),
    "cop2": dict(top="#1E2A4A", top2="#14203A", pants="#1E2A4A", shoe="#111", sleeve="#1E2A4A"),
}
SH = 118; L1, L2 = 150, 140

def arm_pts(side, a1, a2):
    sx = -1 if side == "L" else 1
    S = (sx*SH, -505)
    E = (S[0]+sx*L1*math.sin(rad(a1)), S[1]+L1*math.cos(rad(a1)))
    Fd = a1+a2
    F = (E[0]+sx*L2*math.sin(rad(Fd)), E[1]+L2*math.cos(rad(Fd)))
    return S, E, F, Fd

def hand(F, Fd, side, kind, skin, sx):
    x, y = F; o = ""
    if kind == "point":
        dx, dy = sx*math.sin(rad(Fd)), math.cos(rad(Fd))
        tip = (x+dx*62, y+dy*62)
        o += f'<path d="M{x:.1f} {y:.1f} L{tip[0]:.1f} {tip[1]:.1f}" stroke="{OL}" stroke-width="34" stroke-linecap="round"/><path d="M{x:.1f} {y:.1f} L{tip[0]:.1f} {tip[1]:.1f}" stroke="{skin}" stroke-width="18" stroke-linecap="round"/>'
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
        return o
    if kind == "up":   # dedo indicador para cima (ideia)
        o += f'<path d="M{x:.1f} {y-10:.1f} L{x:.1f} {y-80:.1f}" stroke="{OL}" stroke-width="34" stroke-linecap="round"/><path d="M{x:.1f} {y-10:.1f} L{x:.1f} {y-80:.1f}" stroke="{skin}" stroke-width="18" stroke-linecap="round"/>'
        return o+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
    if kind == "open":
        for i, a in enumerate((-40, -14, 12, 38)):
            ang = rad(Fd*sx if False else 0)
            fx, fy = x+math.sin(rad(a+180))*0+ a*0.9, y-30-(10 if i in (1, 2) else 0)
            o += f'<path d="M{x+a*0.6:.1f} {y-6:.1f} L{x+a*1.0:.1f} {y-46-(10 if i in (1, 2) else 0):.1f}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/><path d="M{x+a*0.6:.1f} {y-6:.1f} L{x+a*1.0:.1f} {y-46-(10 if i in (1, 2) else 0):.1f}" stroke="{skin}" stroke-width="10" stroke-linecap="round"/>'
        o += f'<path d="M{x-sx*30:.1f} {y+6:.1f} L{x-sx*58:.1f} {y-12:.1f}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/><path d="M{x-sx*30:.1f} {y+6:.1f} L{x-sx*58:.1f} {y-12:.1f}" stroke="{skin}" stroke-width="10" stroke-linecap="round"/>'
        return o+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="36" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
    # punho / segurando
    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="36" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
    o += f'<path d="M{x-18:.1f} {y-14:.1f} Q{x-8:.1f} {y-4:.1f} {x-18:.1f} {y+8:.1f} M{x+2:.1f} {y-16:.1f} Q{x+12:.1f} {y-4:.1f} {x+2:.1f} {y+10:.1f}" stroke="{OL}" stroke-width="4" fill="none"/>'
    return o

def arm(kind, side, a1, a2, hk="fist", item=None):
    sk = SKIN[kind][0]; sl = OUTFIT[kind]["sleeve"]; sx = -1 if side == "L" else 1
    S, E, F, Fd = arm_pts(side, a1, a2)
    d = f"M{S[0]:.1f} {S[1]:.1f} L{E[0]:.1f} {E[1]:.1f} L{F[0]:.1f} {F[1]:.1f}"
    o = f'<path d="{d}" stroke="{OL}" stroke-width="{62+2*SW}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    o += f'<path d="{d}" stroke="{sl}" stroke-width="62" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    cuff = (F[0]-sx*math.sin(rad(Fd))*28, F[1]-math.cos(rad(Fd))*28)
    if kind == "man":
        o += f'<circle cx="{cuff[0]:.1f}" cy="{cuff[1]:.1f}" r="31" fill="#A81820" stroke="{OL}" stroke-width="6"/>'
    elif kind == "att":
        o += f'<circle cx="{cuff[0]:.1f}" cy="{cuff[1]:.1f}" r="31" fill="#FFD21E" stroke="{OL}" stroke-width="6"/>'
    behind = item and item[2] if item and len(item) > 2 else False
    it = ""
    if item:
        fn, sc = item[0], item[1]
        it = f'<g transform="translate({F[0]:.1f},{F[1]:.1f}) scale({sc})">{fn}</g>'
    if behind: o += it
    o += hand(F, Fd, side, hk, sk, sx)
    if item and not behind: o += it
    return o, F

def body(kind, t=0.0):
    c = OUTFIT[kind]; o = ""
    if kind == "man":
        o += f'<path d="M-90 -560 Q0 -620 90 -560 L100 -520 Q0 -560 -100 -520Z" fill="#A81820" stroke="{OL}" stroke-width="{SW}"/>'   # capuz atrás
        o += f'<path d="M-130 -530 Q0 -575 130 -530 Q160 -400 150 -270 Q0 -250 -150 -270 Q-160 -400 -130 -530Z" fill="{c["top"]}" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-80 -390 L80 -390 L96 -300 L-96 -300Z" fill="{c["top2"]}" stroke="{OL}" stroke-width="7"/>'
        o += f'<path d="M-30 -545 L-38 -450 M30 -545 L38 -450" stroke="#FFF" stroke-width="7" stroke-linecap="round"/><circle cx="-38" cy="-448" r="7" fill="#FFF"/><circle cx="38" cy="-448" r="7" fill="#FFF"/>'
        o += f'<path d="M-150 -290 Q0 -270 150 -290 L150 -265 Q0 -245 -150 -265Z" fill="{c["top2"]}" stroke="{OL}" stroke-width="7"/>'
    elif kind == "att":
        o += f'<path d="M-122 -530 Q0 -570 122 -530 Q142 -400 136 -280 Q0 -262 -136 -280 Q-142 -400 -122 -530Z" fill="{c["top"]}" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-60 -548 L0 -490 L60 -548 L40 -556 L0 -516 L-40 -556Z" fill="#FFD21E" stroke="{OL}" stroke-width="6"/>'
        o += f'<path d="M-136 -360 L136 -360 L136 -334 L-136 -334Z" fill="#FFD21E" stroke="{OL}" stroke-width="6"/>'
        o += f'<rect x="40" y="-470" width="60" height="30" rx="6" fill="#FFF" stroke="{OL}" stroke-width="5"/><path d="M50 -455 L90 -455" stroke="#999" stroke-width="5"/>'
    else:
        o += f'<path d="M-132 -530 Q0 -572 132 -530 Q150 -400 146 -280 Q0 -262 -146 -280 Q-150 -400 -132 -530Z" fill="{c["top"]}" stroke="{OL}" stroke-width="{SW}"/>'
        o += f'<path d="M-56 -556 L0 -500 L56 -556 L30 -560 L0 -530 L-30 -560Z" fill="#2E3E6A" stroke="{OL}" stroke-width="6"/>'
        o += f'<path d="M0 -500 L0 -290" stroke="#0E1630" stroke-width="5"/>' + "".join(f'<circle cx="0" cy="{y}" r="6" fill="#C8B060"/>' for y in (-470, -420, -370))
        o += f'<path d="M-100 -470 l40 0 l0 34 l-40 0Z M60 -470 l40 0 l0 34 l-40 0Z" fill="#2E3E6A" stroke="{OL}" stroke-width="5"/>'
        o += f'<path d="M66 -500 l14 -10 l14 10 l-4 22 l-10 6 l-10 -6Z" fill="#FFD21E" stroke="{OL}" stroke-width="5"/>'
        o += f'<rect x="-148" y="-300" width="296" height="34" fill="#111" stroke="{OL}" stroke-width="5"/><rect x="-18" y="-298" width="36" height="30" fill="#C8B060" stroke="{OL}" stroke-width="4"/>'
        o += f'<path d="M-132 -520 L-150 -500 M132 -520 L150 -500" stroke="#C8B060" stroke-width="8"/>'
    return o

def legs(kind, la=0.0, ra=0.0, kneel=None):
    c = OUTFIT[kind]; o = ""
    for s, a in ((-1, la), (1, ra)):
        hx = s*62
        o += f'<g transform="rotate({a:.1f} {hx} -275)">'
        o += f'<path d="M{hx-50} -280 L{hx+50} -280 L{hx+46} -40 L{hx-46} -40Z" fill="{c["pants"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
        o += f'<path d="M{hx-64+s*0} -58 Q{hx+s*28} -86 {hx+64+s*14} -40 L{hx+66+s*14} -6 L{hx-64} -6Z" fill="{c["shoe"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
        o += "</g>"
    return o

def char(kind, expr="irritado", L=(10, 0, "fist", None), R=(10, 0, "fist", None), talk=0, look=(0, 0), blink=False, t=0.0,
         legs_a=(0, 0), lean=0.0, head_tilt=0.0, head_dy=0.0, front_items=None):
    """origem nos pés (0,0); altura ~1000. L/R = (ombro, cotovelo, mão, item=(svg, escala[, atrás]))."""
    la, lo_ = arm(kind, "L", *L); ra, ro = arm(kind, "R", *R)
    o = f'<g transform="rotate({lean:.1f} 0 -280)">'
    o += legs(kind, *legs_a)
    o += body(kind, t)
    o += f'<g transform="translate(0,{-720+head_dy:.1f})">{head(kind, expr, talk, look, blink, t, head_tilt)}</g>'
    o += la+ra
    if front_items: o += front_items
    return o+"</g>"

def place(svg, x, y, s, flip=False, rot=0.0):
    f = " scale(-1,1)" if flip else ""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.4f}){f}">{svg}</g>'

# ------------------------------------------------------------------ objetos
def cash():
    o = ""
    for i, a in enumerate((-22, -4, 14)):
        o += (f'<g transform="rotate({a}) translate(0,-60)"><rect x="-46" y="-80" width="92" height="150" rx="8" fill="#7ED36A" stroke="{OL}" stroke-width="7"/>'
              f'<rect x="-34" y="-66" width="68" height="122" rx="6" fill="none" stroke="#3A8A2A" stroke-width="4"/>'
              f'<text x="0" y="16" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="#2A6A1E">$</text></g>')
    return o

def fries_box(few=False, wob=0.0):
    """embalagem vermelha genérica (sem marca), base em (0,0)."""
    o = ""
    fr = [(-60, -230, -8), (-30, -260, -3), (0, -250, 2), (30, -265, 6), (58, -225, 10), (-45, -205, -14), (15, -215, 0), (44, -240, 4)]
    if few: fr = [(-20, -175, -18), (25, -168, 22)]
    for (x, y, a) in fr:
        o += f'<g transform="rotate({a+wob*3:.1f} {x} -120)"><rect x="{x-15}" y="{y}" width="30" height="{-y-100}" rx="6" fill="#FFD23A" stroke="{OL}" stroke-width="7"/><path d="M{x-6} {y+12} L{x-6} {y+60}" stroke="#FFF2A0" stroke-width="6" stroke-linecap="round"/></g>'
    o += f'<path d="M-110 -150 L110 -150 L84 0 L-84 0Z" fill="#E0242C" stroke="{OL}" stroke-width="10" stroke-linejoin="round"/>'
    o += f'<path d="M-110 -150 Q-55 -120 0 -150 Q55 -120 110 -150 L106 -128 Q55 -98 0 -128 Q-55 -98 -106 -128Z" fill="#C81820" stroke="{OL}" stroke-width="6"/>'
    o += f'<path d="M-96 -92 L96 -92 L92 -66 L-92 -66Z" fill="#FFF" stroke="{OL}" stroke-width="5"/>'
    o += f'<path d="M0 -50 l9 18 l20 3 l-15 14 l4 20 l-18 -10 l-18 10 l4 -20 l-15 -14 l20 -3Z" fill="#FFF" stroke="{OL}" stroke-width="4"/>'
    return o

def phone():
    return (f'<rect x="-34" y="-70" width="68" height="128" rx="14" fill="#2A2A36" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-24" y="-56" width="48" height="94" rx="6" fill="#7AD0FF"/><circle cx="0" cy="48" r="6" fill="#555"/>')

def device(face_svg="", t=0.0):
    k = uid("d")
    return (f'<rect x="-80" y="-120" width="160" height="200" rx="22" fill="#2EB84A" stroke="{OL}" stroke-width="9"/>'
            f'<clipPath id="{k}"><rect x="-62" y="-102" width="124" height="130" rx="10"/></clipPath><rect x="-62" y="-102" width="124" height="130" rx="10" fill="#D8FFE0" stroke="{OL}" stroke-width="6"/>'
            f'<g clip-path="url(#{k})">{face_svg}<rect x="-62" y="{-102+130*((t*0.9) % 1):.0f}" width="124" height="8" fill="#2EB84A" opacity="0.5"/></g>'
            f'<circle cx="-30" cy="54" r="12" fill="#E0242C" stroke="{OL}" stroke-width="5"/><circle cx="30" cy="54" r="12" fill="#FFD21E" stroke="{OL}" stroke-width="5"/>')

def knife():
    return (f'<path d="M-14 -20 L-14 -230 Q30 -200 22 -20Z" fill="#DDE4EE" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-4 -40 L-4 -200" stroke="#FFF" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="-24" y="-24" width="54" height="20" rx="6" fill="#555" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-14" y="-6" width="34" height="110" rx="12" fill="#3A2A20" stroke="{OL}" stroke-width="9"/>'
            + "".join(f'<circle cx="3" cy="{y}" r="5" fill="#C8B060"/>' for y in (20, 50, 80)))

def bulb(glow=1.0):
    return (f'<circle cx="0" cy="0" r="{90*glow:.0f}" fill="#FFF4A0" opacity="0.5"/>'
            + "".join(f'<path d="M{math.cos(rad(a))*80:.0f} {math.sin(rad(a))*80:.0f} L{math.cos(rad(a))*112:.0f} {math.sin(rad(a))*112:.0f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>' for a in range(-180, 1, 36))
            + f'<path d="M-50 -10 A55 55 0 1 1 50 -10 Q30 20 28 44 L-28 44 Q-30 20 -50 -10Z" fill="#FFE84A" stroke="{OL}" stroke-width="9"/>'
            + f'<rect x="-28" y="44" width="56" height="40" rx="8" fill="#AAA" stroke="{OL}" stroke-width="8"/><path d="M-12 30 L-12 0 L12 0 L12 30" stroke="#C8A020" stroke-width="5" fill="none"/>')

def anger(s=1.0, col="#E8202A"):
    return (f'<g transform="scale({s:.2f})"><path d="M-40 -12 Q-12 -12 -12 -40 M12 -40 Q12 -12 40 -12 M40 12 Q12 12 12 40 M-12 40 Q-12 12 -40 12" stroke="{OL}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M-40 -12 Q-12 -12 -12 -40 M12 -40 Q12 -12 40 -12 M40 12 Q12 12 12 40 M-12 40 Q-12 12 -40 12" stroke="{col}" stroke-width="11" fill="none" stroke-linecap="round"/></g>')

def burst(r, n=14, col="#FFD21E", seed=1, inner=0.62, rot=0.0):
    random.seed(seed); pts = []
    for i in range(n*2):
        a = rad(rot+i*180/n); rr = r*(1 if i % 2 == 0 else inner)*(0.88+0.24*random.random())
        pts.append(f"{math.cos(a)*rr:.1f} {math.sin(a)*rr:.1f}")
    return f'<path d="M{" L".join(pts)}Z" fill="{col}" stroke="{OL}" stroke-width="12" stroke-linejoin="round"/>'

def explosion(r, t=0.0, seed=3):
    return (burst(r, 16, "#E0242C", seed, 0.66, t*20) + burst(r*0.78, 14, "#FF8A1E", seed+1, 0.62, -t*25) + burst(r*0.55, 12, "#FFE84A", seed+2, 0.6, t*30)
            + f'<circle cx="0" cy="0" r="{r*0.22:.0f}" fill="#FFF8D0"/>')

def stars_ring(r, t, n=5):
    o = ""
    for i in range(n):
        a = rad(t*240+i*360/n); x, y = math.cos(a)*r, math.sin(a)*r*0.35
        o += f'<g transform="translate({x:.0f},{y:.0f}) rotate({t*300+i*40:.0f})"><path d="M0 -34 L10 -10 L34 -8 L14 8 L22 32 L0 18 L-22 32 L-14 8 L-34 -8 L-10 -10Z" fill="#FFE84A" stroke="{OL}" stroke-width="6"/></g>'
    return o

def dust(x, y, age, s=1.0):
    if age < 0 or age > 0.6: return ""
    k = age/0.6; r = 40*s*(0.6+k); op = 1-k
    return "".join(f'<circle cx="{x+dx*(1+k)*s:.0f}" cy="{y+dy*(1+k)*s:.0f}" r="{r*(0.8+0.3*i/3):.0f}" fill="#FFF" stroke="{OL}" stroke-width="6" opacity="{op:.2f}"/>' for i, (dx, dy) in enumerate(((-40, -10), (0, -30), (40, -8))))

def speed_lines(cx, cy, t, col="#FFFFFF", n=22, r0=380, r1=1400, w=10, op=0.8, seed=2):
    random.seed(seed); o = ""
    for i in range(n):
        a = rad(i*360/n+random.uniform(-6, 6)); rr = r0+((t*900+random.uniform(0, 400)) % 300)
        o += f'<path d="M{cx+math.cos(a)*rr:.0f} {cy+math.sin(a)*rr:.0f} L{cx+math.cos(a)*r1:.0f} {cy+math.sin(a)*r1:.0f}" stroke="{col}" stroke-width="{w*random.uniform(0.6, 1.4):.0f}" stroke-linecap="round" opacity="{op}"/>'
    return o

def hlines(t, y0, y1, n=12, col="#FFFFFF", op=0.8, seed=4, dirx=-1):
    random.seed(seed); o = ""
    for i in range(n):
        y = random.uniform(y0, y1); L = random.uniform(160, 420); x = ((random.uniform(0, 1400)+t*2400*(-dirx)) % 1600)-260
        o += f'<path d="M{x:.0f} {y:.0f} L{x+L:.0f} {y:.0f}" stroke="{col}" stroke-width="{random.uniform(6, 14):.0f}" stroke-linecap="round" opacity="{op}"/>'
    return o
