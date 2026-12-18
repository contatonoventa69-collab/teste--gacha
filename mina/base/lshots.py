"""A Última Ligação — planos, legendas e efeitos (60 s)."""
import sys, math, random
sys.path.insert(0, "/home/claude/ligacao"); sys.path.insert(0, "/home/claude/relogio")
from pers_l import *
from cenas_l import *
import rigr as _rg, itertools as _it
_RQ = _it.count()
_rg.uid = lambda: f"rq{next(_RQ)}"
W, H = 1080, 1920
DUR = 60.0

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t*t*(3-2*t)
def eout(t): t = clamp(t); return 1-(1-t)**3
def ein(t): t = clamp(t); return t**3
def back(t, s=1.9): t = clamp(t)-1; return 1+t*t*((s+1)*t+s)
def lerp(a, b, t): return a+(b-a)*t
def seg(t, a, b): return clamp((t-a)/(b-a))
def wob(T, f=3.0, a=1.0): return a*math.sin(T*f*2*math.pi)
OLF = outline_filter("olf", 5)
BLR = '<filter id="blr"><feGaussianBlur stdDeviation="9"/></filter><filter id="blr2"><feGaussianBlur stdDeviation="3"/></filter><filter id="glow"><feGaussianBlur stdDeviation="14"/></filter>'
DEFS = []
_SIT = [0]
BLINKS = (1.4, 4.9, 7.2, 11.3, 15.1, 19.6, 24.1, 33.9, 37.4, 41.0)
def blink(T): return any(a <= T < a+0.1 for a in BLINKS)

# ------------------------------------------------------------------ personagens
SITC = {"filho": (("#2A3042", "#0A0C14"), ("#2A3042", "#0A0C14"), ("#F2F2F2", "#4A4A4A")),
        "mae": (("#7A6AA8", "#2A1E4A"), ("#F4D0B6", "#A87A60"), ("#8A5A3A", "#3A2010")),
        "crianca": (("#E8A040", "#6A4410"), ("#F2C6A2", "#9A6A4C"), ("#E8434A", "#5A0A10"))}
FEET_FIX = [False]
OUTLINE = [True]
BODY_S = {"filho": (1.05, 0.96), "mae": (1.02, 0.94), "crianca": (0.86, 0.66)}
RUN_YS = {"helena": 684}
RAMP = [1.0]
def run_front(b, ph, amp=1.0, ys=566):
    """corrida de frente: a perna que avança sobe e encurta (joelho vindo para a câmera), a outra estica; quique e giro leve do tronco."""
    k = _rg.uid()
    lL, lR = max(0, math.sin(ph))*amp, max(0, -math.sin(ph))*amp
    bob = -22*amp*abs(math.sin(ph))
    tw = 3*amp*math.sin(ph)
    o = (f'<defs><clipPath id="{k}u"><rect x="-500" y="-900" width="1400" height="{900+ys+16}"/></clipPath>'
         f'<clipPath id="{k}l"><rect x="-500" y="{ys}" width="700" height="1500"/></clipPath><clipPath id="{k}r"><rect x="200" y="{ys}" width="700" height="1500"/></clipPath></defs>')
    o += f'<g transform="translate(0,{bob:.1f})">'
    for side, l in (("l", lL), ("r", lR)):
        sx = 1-0.42*l
        dx = (8 if side == "l" else -8)*l
        o += f'<g transform="translate({dx:.1f},{-30*l:.1f}) translate(0,{ys}) scale(1,{sx:.3f}) translate(0,{-ys})"><g clip-path="url(#{k}{side})">{b}</g></g>'
        if l > 0.2:   # joelho dobrado vindo para a frente
            kx = 180 if side == "l" else 220
            o += f'<ellipse cx="{kx+dx:.0f}" cy="{ys+70-30*l:.0f}" rx="{22+8*l:.0f}" ry="{14+6*l:.0f}" fill="#000" opacity="{0.10*l:.2f}"/>'
    o += f'<g transform="rotate({tw:.1f} 200 470)"><g clip-path="url(#{k}u)">{b}</g></g></g>'
    return o
def FIG(kind, expr, x, y, s, ar=(5, 0), al=(5, 0), hr=None, hl=None, rot=0.0, T=0.0, walkph=None, run=None, sit=False,
        blink_ok=True, breath=True, shadow=True, sq=1.0, flip=False, op=1.0, front_items=True, runf=None, front_arm=None, **kw):
    if blink_ok and blink(T) and "closed" not in kw and expr not in ("chorando", "carinhosa", "rindo"): kw["closed"] = True
    items = []
    if isinstance(hr, tuple): items.append(("r", ar, hr)); hr = None
    if isinstance(hl, tuple): items.append(("l", al, hl)); hl = None
    d, b = figure(kind, expr, ar, al, hr, hl, run=run, walkph=walkph, **kw)
    DEFS.append(d)
    if front_arm:   # braço desenhado por cima da cabeça (acenar, espada no alto)
        sl, cf, sk = SLEEVES[kind]; kx, ky = BODY_S.get(kind, (1, 1))
        for sd in (("r", "l") if front_arm == "both" else (front_arm,)):
            a = ar if sd == "r" else al
            b += f'<g transform="translate(200,340) scale({kx},{ky}) translate(-200,-340)">{_rg.arm(sd, a[0], a[1], sl, cf, sk, None)[0]}</g>'
    if runf is not None: b = run_front(b, runf, RAMP[0], RUN_YS.get(kind, 566))
    if sit:
        _SIT[0] += 1; k = f"sitclip{_SIT[0]}"
        (tc, td), (lc, ld), (shc, shd) = SITC[kind]
        legs = ""
        for sx in (-1, 1):
            hx = 200+sx*38
            legs += f'<path d="M{hx-21} 580 L{hx+21} 580 L{hx+19} 682 L{hx-19} 682Z" fill="{lc}" stroke="{ld}" stroke-width="3"/>'
            legs += f'<path d="M{hx-28} 676 L{hx+30} 676 Q{hx+40} 698 {hx+30} 708 L{hx-28} 708Z" fill="{shc}" stroke="{shd}" stroke-width="3"/>'
        if kind in ("mae", "helena"):   # saia cobrindo coxas e joelhos
            for sx in (-1, 1): legs += f'<ellipse cx="{200+sx*40}" cy="560" rx="44" ry="26" fill="{tc}" stroke="{td}" stroke-width="3"/>'
            legs += f'<path d="M126 498 Q200 484 274 498 L282 552 Q240 574 200 562 Q160 574 118 552Z" fill="{tc}" stroke="{td}" stroke-width="3"/><path d="M160 512 L156 556 M240 512 L244 556" stroke="#5E4E8A" stroke-width="3"/><path d="M150 580 Q200 592 250 580" stroke="#5E4E8A" stroke-width="3" fill="none"/>'
        else:
            for sx in (-1, 1):
                hx = 200+sx*38
                legs += f'<path d="M{hx-38} 506 Q{hx} 494 {hx+38} 506 L{hx+36} 566 Q{hx} 590 {hx-36} 566Z" fill="{tc}" stroke="{td}" stroke-width="3"/>'
                legs += f'<ellipse cx="{hx}" cy="572" rx="35" ry="21" fill="{tc}" stroke="{td}" stroke-width="3"/>'
        b = f'<clipPath id="{k}"><rect x="-400" y="-400" width="1200" height="914"/></clipPath><g clip-path="url(#{k})">{b}</g>{legs}'
    sy = sq*(1+0.012*math.sin(T*3.2+x*0.01)) if breath else sq
    if not sit and FEET_FIX[0]:   # body_s encolhe/estica em torno do quadril: devolve os pés ao chão
        y += (806-340)*(1-BODY_S.get(kind, (1, 1))[1])*s
    o = ""
    if shadow and abs(rot) < 30:
        o += f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{120*s:.0f}" ry="{16*s:.0f}" fill="#000" opacity="0.18"/>'
    o += f'<g filter="url(#olf)">{at(b, x, y, s, rot, flip, sy)}</g>' if OUTLINE[0] else at(b, x, y, s, rot, flip, sy)
    for side, ang, (_, svg, sc, k) in items:
        # (V3) sem troca de lado: hand_pt já espelha o ponto quando flip=True
        hx, hy = hand_pt(side, ang, x, y, s, flip, kind)
        if rot:
            a = math.radians(rot); dx, dy = hx-x, hy-y; hx, hy = x+dx*math.cos(a)-dy*math.sin(a), y+dx*math.sin(a)+dy*math.cos(a)
        sk = SLEEVES[kind][2]
        it = f'<g transform="translate({hx+k.get("dx", 0)*s:.1f},{hy+k.get("dy", 0)*s:.1f}) rotate({k.get("rot", 0)}) scale({sc*s:.3f})">{svg}</g>'
        hand = f'<ellipse cx="{hx:.1f}" cy="{hy+4*s:.1f}" rx="{15*s:.1f}" ry="{13*s:.1f}" fill="{sk[0]}" stroke="{sk[1]}" stroke-width="{2.5*s:.1f}"/>'
        o += (hand+it) if k.get("behind") else (it+hand)
    return f'<g opacity="{op:.2f}">{o}</g>' if op < 1 else o
def CU(kind, expr, hx, hy, s, **kw):
    kw.setdefault("shadow", False)
    return FIG(kind, expr, hx, hy+(806-200)*s, s, **kw)
def hand_pt(side, ang, x, y, s, flip=False, kind=None):
    from rigr import arm as _arm, RAF_COL
    F = _arm(side, ang[0], ang[1], RAF_COL["sleeve"], RAF_COL["cuff"], RAF_COL["skin"])[1]
    if kind in BODY_S:
        kx, ky = BODY_S[kind]; F = (200+(F[0]-200)*kx, 340+(F[1]-340)*ky)
    fx = F[0] if not flip else 400-F[0]
    return (x+(fx-200)*s, y+(F[1]-806)*s)
def HI(item, s=0.3, **k): return ("ITEM", item, s, k)
def PHONE(screen="chamada", T=0.0, s=0.42, **k): return HI(celular(screen, T), s, **k)
EAR = (120, 62)       # mão na orelha
CHEST = (-4, -100)    # segurando à frente do peito
LOOK = (-20, -112)    # celular erguido diante do rosto

def bg(col): return f'<rect width="{W}" height="{H}" fill="{col}"/>'
def blurred(b, k="blr"): return f'<g filter="url(#{k})">{b}</g>'
def vib_lines(x, y, T, s=1.0, col="#FFFFFF"):
    if int(T*10) % 3 == 2: return ""
    o = ""
    for sx in (-1, 1):
        for i in range(3):
            r = (70+i*22)*s
            o += f'<path d="M{x+sx*r:.0f} {y-30*s:.0f} Q{x+sx*(r+12*s):.0f} {y:.0f} {x+sx*r:.0f} {y+30*s:.0f}" stroke="{col}" stroke-width="{6*s:.1f}" fill="none" stroke-linecap="round" opacity="{0.9-i*0.25:.2f}"/>'
    return o
def notes_ring(x, y, T, s=1.0):
    o = ""
    for i in range(3):
        a = T*2+i*2.1
        o += f'<text x="{x+math.cos(a)*120*s:.0f}" y="{y+math.sin(a)*60*s-abs(math.sin(T*4+i))*20:.0f}" font-family="DejaVu Sans" font-size="{54*s:.0f}" fill="#FFFFFF" stroke="#111" stroke-width="{4*s:.1f}" paint-order="stroke">♪</text>'
    return o
def sfxtext(txt, x, y, age, size=90, col="#FFE84A", rot=-8, dur=0.8):
    if age < 0 or age > dur: return ""
    k = back(age/0.15) if age < 0.15 else 1.0
    op = 1.0 if age < dur-0.2 else (dur-age)/0.2
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({k:.2f})" opacity="{op:.2f}"><text text-anchor="middle" font-family="Anton" font-size="{size}" fill="{col}" stroke="#111" stroke-width="{size*0.12:.0f}" paint-order="stroke">{txt}</text></g>'
def dust(T, n=40, col="#FFE0A0", op=0.6, seed=3, rise=40):
    random.seed(seed); o = ""
    for i in range(n):
        x0, y0, sp, r = random.uniform(0, W), random.uniform(0, H), random.uniform(0.3, 1), random.uniform(2, 6)
        y = (y0-T*rise*sp) % H; x = x0+20*math.sin(T*0.7+i)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" opacity="{op*(0.4+0.6*abs(math.sin(T*1.3+i))):.2f}"/>'
    return o

def thought(x, y, w, h, inner, age, tail=(0, 0), k="th", col="#FFFFFF", op=1.0):
    """balão de pensamento em nuvem com conteúdo recortado; tail = ponto da cabeça."""
    if age < 0: return ""
    sc = back(age/0.25, 1.6) if age < 0.25 else 1.0
    rx, ry = w/2, h/2
    bumps = ""
    n = 14
    for i in range(n):
        a = i*2*math.pi/n
        bumps += f'<circle cx="{math.cos(a)*rx*0.9:.0f}" cy="{math.sin(a)*ry*0.9:.0f}" r="{min(rx, ry)*0.32:.0f}"/>'
    o = f'<g opacity="{op:.2f}">'
    tx, ty = tail
    for i, f in enumerate((0.35, 0.62, 0.82)):   # bolinhas até a cabeça
        cx, cy = lerp(tx, x, 1-f), lerp(ty, y+ry*0.9, 1-f)
        o += f'<circle cx="{lerp(tx, x, f*0.6):.0f}" cy="{lerp(ty, y+ry, f*0.6):.0f}" r="{10+i*9}" fill="{col}" stroke="{OL}" stroke-width="5"/>'
    o += f'<g transform="translate({x:.0f},{y:.0f}) scale({sc:.3f})">'
    o += f'<g fill="{OL}" transform="scale(1.03)">{bumps}<ellipse rx="{rx*0.96:.0f}" ry="{ry*0.96:.0f}"/></g>'
    o += f'<g fill="{col}">{bumps}<ellipse rx="{rx*0.94:.0f}" ry="{ry*0.94:.0f}"/></g>'
    o += f'<clipPath id="{k}"><ellipse rx="{rx*0.9:.0f}" ry="{ry*0.88:.0f}"/></clipPath><g clip-path="url(#{k})"><g transform="translate({-rx:.0f},{-ry:.0f})">{inner}</g></g>'
    return o+"</g></g>"

def memoria(kind, T, r=230, k="mm", op=1.0, fade_px=0.0):
    """lembrança quente (circular), desenhada em (0,0) com raio r."""
    s = r/230
    o = f'<defs>{rg(k+"g", [(0, "#FFE6A8", 1), (0.7, "#F8B868", 1), (1, "#E88A48", 1)])}</defs>'
    o += f'<clipPath id="{k}"><circle r="{r}"/></clipPath><g opacity="{op:.2f}">'
    o += f'<circle r="{r+14}" fill="#FFD890" opacity="0.35" filter="url(#glow)"/>'
    o += f'<g clip-path="url(#{k})"><circle r="{r}" fill="url(#{k}g)"/>'
    o += f'<g transform="scale({s:.3f})">'
    if kind == "cozinha":
        o += f'<rect x="-240" y="40" width="480" height="200" fill="#C87A4A"/><rect x="-60" y="-20" width="200" height="70" rx="10" fill="#8A8A9A" stroke="{OL}" stroke-width="5"/><path d="M-10 -10 Q0 -60 10 -10 M40 -10 Q50 -70 60 -10" stroke="#FFF" stroke-width="5" fill="none" opacity="0.7"/>'
        o += FIG("mae", "carinhosa", 60, 260, 0.36, ar=(-30, -70), T=T, shadow=False)
        o += FIG("crianca", "rindo", -110, 260, 0.36, al=(120, 40), T=T, shadow=False)
    elif kind == "aniversario":
        o += f'<rect x="-240" y="60" width="480" height="200" fill="#E87A6A"/><rect x="-90" y="10" width="180" height="70" rx="12" fill="#FFF0F4" stroke="{OL}" stroke-width="5"/><path d="M-90 30 Q-45 50 0 30 Q45 50 90 30" stroke="#F27A9A" stroke-width="8" fill="none"/>'
        for i in range(4):
            fl = 1+0.2*math.sin(T*15+i)
            o += f'<rect x="{-54+i*34}" y="-24" width="8" height="34" fill="#8AC8FF" stroke="{OL}" stroke-width="2"/><ellipse cx="{-50+i*34}" cy="-34" rx="7" ry="{12*fl:.1f}" fill="#FFC83A"/>'
        o += FIG("mae", "rindo", 150, 280, 0.34, ar=(60, -70), al=(60, -70), T=T, shadow=False)
        o += FIG("crianca", "rindo", -150, 280, 0.36, ar=(140, 30), al=(140, 30), T=T, shadow=False)
    elif kind == "colo":
        o += f'<rect x="-240" y="80" width="480" height="200" fill="#C88A5A"/>'
        o += FIG("mae", "carinhosa", 40, 300, 0.42, ar=(40, -80), al=(40, -80), T=T, shadow=False)
        o += FIG("crianca", "rindo", 20, 300, 0.32, ar=(70, -60), al=(70, -60), T=T, shadow=False)
    elif kind == "parque":
        o += f'<rect x="-240" y="70" width="480" height="200" fill="#8AC86A"/><circle cx="-160" cy="-120" r="80" fill="#6AB04A" stroke="{OL}" stroke-width="5"/><rect x="-172" y="-60" width="24" height="140" fill="#7A4E2A" stroke="{OL}" stroke-width="4"/>'
        ph = T*5
        o += FIG("mae", "sorriso", 60, 270, 0.36, walkph=ph, al=(30, 0), T=T, shadow=False)
        o += FIG("crianca", "rindo", -40, 270, 0.3, walkph=ph+1, ar=(40, 10), T=T, shadow=False)
    o += "</g></g>"
    o += f'<circle r="{r}" fill="none" stroke="#FFF4D8" stroke-width="8"/></g>'
    return o

# ------------------------------------------------------------------ legendas (tempos já na linha do vídeo)
OFF = [(0.0, 8.2, 0.5), (8.2, 11.15, 1.0), (11.15, 15.5, 2.2), (15.5, 19.2, 2.5), (19.2, 26.45, 3.0), (27.0, 30.9, 3.6),
       (31.4, 37.2, 3.8), (37.8, 43.0, 4.3), (43.9, 47.8, 4.8), (47.9, 54.37, 5.14)]
def o_(t):
    for a, b, off in OFF:
        if a <= t <= b: return t+off
    raise ValueError(t)
_CAP = [(0.0, 1.2, "TODOS OS DIAS,"), (1.2, 2.4, "A *MÃE* DAQUELE HOMEM"), (2.4, 3.65, "LIGAVA PRA SABER COMO ELE ESTAVA,"),
        (4.2, 5.37, "MAS ELE SEMPRE DIZIA:"), (5.9, 7.05, "“AGORA NÃO, *MÃE*.”"), (7.05, 7.9, "“ESTOU OCUPADO!”"),
        (8.59, 10.25, "ELA APENAS RESPONDIA"), (10.25, 11.05, "QUE LIGARIA DEPOIS."),
        (11.4, 11.95, "UM DIA,"), (12.22, 13.75, "O TELEFONE TOCOU NOVAMENTE."), (14.55, 15.2, "ERA *ELA*."),
        (15.92, 17.3, "ELE OLHOU PRA TELA"), (18.1, 18.9, "E *RECUSOU*."),
        (19.62, 20.5, "HORAS DEPOIS,"), (20.68, 22.85, "RECEBEU UMA NOTÍCIA *DEVASTADORA*."),
        (23.44, 25.2, "SUA *MÃE* HAVIA SIDO LEVADA"), (25.25, 26.3, "ÀS PRESSAS PARA O *HOSPITAL*."),
        (27.3, 29.1, "ELE LARGOU TUDO E CORREU PRA LÁ."), (29.72, 30.85, "MAS ERA *TARDE DEMAIS*."),
        (31.6, 32.3, "SOZINHO,"), (32.55, 33.95, "ENCONTROU UMA MENSAGEM DE VOZ"), (33.95, 35.35, "DAQUELA *ÚLTIMA LIGAÇÃO*."),
        (36.08, 37.0, "ELE APERTOU O *PLAY*."),
        (38.2, 38.9, "“FILHO…”"), (39.5, 41.0, "“SÓ QUERIA OUVIR SUA VOZ.”"), (41.4, 42.5, "“*ESTOU COM SAUDADE*.”"),
        (44.05, 45.0, "ELE COMEÇOU A CHORAR,"), (45.2, 47.3, "LEMBRANDO DE TODAS AS LIGAÇÕES QUE IGNOROU."),
        (48.42, 49.3, "ÀS VEZES,"), (49.45, 50.75, "ESTAMOS TÃO OCUPADOS"), (50.85, 52.05, "QUE ESQUECEMOS DE DAR ATENÇÃO"),
        (52.08, 54.1, "A QUEM MAIS SENTE NOSSA *FALTA*.")]
CAP = [(o_(a), o_(b), t) for a, b, t in _CAP]
def wrap(words, maxc=17):
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(x for x, _ in cur+[(w[0], 0)])) > maxc: lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    return lines
def caption(T, y=1600, hl="#FFD23A"):
    for a, b, txt in CAP:
        if a <= T < b+0.15: break
    else: return ""
    t = T-a
    mother = txt.startswith("“") and a > 40
    words = []; hot = False
    for w in txt.split(" "):
        h = hot or w.startswith("*") or w.startswith("“*")
        words.append((w.replace("*", ""), h))
        hot = h and not w.replace("”", "").rstrip(".,!").endswith("*")
    lines = wrap(words)
    k = back(t/0.16, 2.0) if t < 0.16 else 1.0
    fs = 92 if max(len(" ".join(x for x, _ in L)) for L in lines) <= 15 else 80
    base = "#FFE6F0" if mother else "#FFF"
    o = f'<g class="cap" transform="translate(540,{y}) scale({k:.3f})">'
    for i, L in enumerate(lines):
        ly = (i-(len(lines)-1)/2)*fs*1.32
        o += f'<text xml:space="preserve" x="0" y="{ly+fs*0.36:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" stroke="#111" stroke-width="16" stroke-linejoin="round" paint-order="stroke" fill="{base}">'
        for j, (w, h) in enumerate(L):
            big = f' font-size="{fs*1.12:.0f}"' if h else ""
            col = ("#FF7AA8" if mother else hl) if h else base
            o += f'<tspan fill="{col}"{big}>{w}{" " if j < len(L)-1 else ""}</tspan>'
        o += "</text>"
    return o+"</g>"
def V(**fx):
    fx.setdefault("vignette", -0.05); fx.setdefault("grain", 0.02)
    return fx

# ================================================================ PLANOS
def office(T, cam=0.0, late=0.0, hour=(15, 20)):
    d, o = escritorio(T, "es", cam, late, hour); DEFS.append(d); return o

def S01(t, T):   # escritório: digitando; o celular vibra com "Mãe ❤"
    cam = lerp(-30, 30, ease(t/3.2))
    b = [office(T, cam)]
    typ = math.sin(T*22)
    b.append(FIG("filho", "concentrado", 600-cam*0.8, 1660, 1.12, sit=True, ar=(-28, -76+6*typ), al=(-28, -76-6*typ), T=T, shadow=False))
    b.append(mesa_escritorio(cam, T=T))
    vx = 860-cam*0.8+wob(T, 9, 4) if t > 0.6 else 860-cam*0.8
    b.append(f'<g transform="translate({vx:.0f},1248) rotate(-78) scale(0.55,0.42)">{celular("chamada", T)}</g>')
    if t > 0.6: b.append(vib_lines(vx, 1240, T, 0.7))
    b.append(caption(T))
    return b, V(zoom=1.04+0.05*ease(t/3.2), zc=(640, 1100), grade=("cool", 0.6))

def mother_room(T, cam=0.0, warm=0.0):
    d, o = sala_mae(T, "sm", cam, warm); DEFS.append(d); return o
def photo_frame(s=1.0, glow=0.0, T=0.0, kid=True):
    o = foto_porta_retrato(s)
    if kid:
        o += f'<g transform="scale({s})"><clipPath id="pfc"><rect x="-88" y="-118" width="176" height="200"/></clipPath><g clip-path="url(#pfc)"><rect x="-88" y="-30" width="176" height="120" fill="#8AC86A"/>'
        o += FIG("crianca", "rindo", 0, 150, 0.28, T=T, shadow=False, blink_ok=False)+"</g></g>"
    if glow: o += f'<rect x="{-110*s:.0f}" y="{-140*s:.0f}" width="{220*s:.0f}" height="{260*s:.0f}" fill="#FFE6A0" opacity="{0.5*glow:.2f}" filter="url(#glow)"/>'
    return o

def S02(t, T):   # mãe no sofá, ligando, esperançosa
    cam = lerp(40, -20, ease(t/3.1))
    s = 1.0; fy = 1620; seat = fy-280*s; floor = fy-98*s+8
    b = [mother_room(T, cam)]
    x = 600-cam*0.7
    b.append(sofa_back(x, seat, floor+40))
    b.append(mesinha(160-cam*0.7, floor+40, 0.95, photo_frame(0.5, T=T)))
    b.append(FIG("mae", "sorriso" if t < 1.6 else "tranquila", x, fy, s, sit=True, ar=EAR, hr=PHONE("chamada", T, 0.34, rot=-8, dx=8, dy=4), al=(-20, -60), T=T, shadow=False))
    b.append(notes_ring(x+140, fy-830, T, 0.8) if t < 1.6 else "")
    b.append(caption(T))
    return b, V(zoom=1.05+0.05*ease(t/3.1), zc=(560, 1000), grade=("warm", 0.25))

def S03(t, T):   # CLOSE: atende, revira os olhos: "Agora não, mãe. Estou ocupado!"
    b = [blurred(office(T, 20))]
    ex = "revira" if t < 1.0 else ("impaciente" if t < 2.0 else "irritado")
    talk = (int(T*9) % 2 == 0) and 0.2 < t < 2.2
    b.append(CU("filho", "falando_mae" if talk and t > 1.0 else ex, 540+wob(T, 0.6, 8), 760, 2.5, ar=EAR, hr=PHONE("chamada", T, 0.34, rot=-8, dx=8, dy=4), T=T))
    if 0.3 < t < 1.2: b.append(sfxtext("*suspiro*", 850, 420, t-0.3, 60, "#FFFFFF", 6, 0.9))
    b.append(caption(T))
    return b, V(zoom=1.0+0.06*ease(t/2.6), grade=("cool", 0.6))

def mission(T, age):
    """dentro do balão: ele como herói de missão; a mãe invade com um celular gigante."""
    o = f'<rect width="900" height="700" fill="#1A1A4A"/>'
    for i in range(30): o += f'<circle cx="{(i*97) % 900}" cy="{(i*53) % 500}" r="3" fill="#FFF" opacity="0.7"/>'
    o += f'<rect x="0" y="520" width="900" height="200" fill="#3A2A6A"/>'
    o += f'<rect x="120" y="70" width="660" height="70" rx="14" fill="#111" stroke="#FFE84A" stroke-width="5"/><text x="450" y="122" text-anchor="middle" font-family="Anton" font-size="46" fill="#FFE84A">MISSÃO FINAL</text>'
    o += f'<rect x="160" y="160" width="580" height="30" rx="15" fill="#333" stroke="#FFF" stroke-width="3"/><rect x="164" y="164" width="{572*min(0.99, 0.8+age*0.2):.0f}" height="22" rx="11" fill="#3AE86A"/>'
    hero = FIG("filho", "determinado", 360, 700, 0.6, ar=(140, 30), al=(30, -20), T=T, shadow=False)
    o += hero+f'<path d="M300 288 Q360 250 420 288" stroke="#111" stroke-width="10" fill="none"/>'   # fone de ouvido
    o += f'<g transform="translate(420,300) rotate(-30)"><rect x="-10" y="-120" width="20" height="120" rx="6" fill="#8AE0FF" stroke="#111" stroke-width="4" opacity="0.95"/></g>'
    p = eout(seg(age, 0.35, 0.65))
    mx = lerp(1150, 690, p)
    o += FIG("mae", "sorriso_largo", mx, 720, 0.55, ar=(150, 20), al=(150, 20), T=T, shadow=False)
    o += f'<g transform="translate({mx-10:.0f},{300+wob(T, 8, 6):.0f}) rotate({-10+wob(T, 6, 6):.1f}) scale(1.05)">{celular("chamada", T)}</g>'
    if age > 0.6: o += f'<g transform="translate({mx-10:.0f},300)">{vib_lines(0, 0, T, 1.8, "#FFE84A")}</g>'
    o += sfxtext("TRIIIM!", 470, 470, age-0.6, 100, "#FFE84A", -10, 1.0)
    return o

def S04(t, T):   # BALÃO DE PENSAMENTO: a mãe interrompendo a "missão"
    b = [blurred(office(T, 20))]
    b.append(CU("filho", "irritado", 540, 1250, 1.9, ar=EAR, hr=PHONE("chamada", T, 0.34, rot=-8, dx=8, dy=4), T=T))
    b.append(thought(540, 560, 900, 700, mission(T, t), t, (560, 980), "thm"))
    return b, V(zoom=1.0+0.04*t, grade=("cool", 0.4))

def S05(t, T):   # mãe abaixa o celular, sorriso triste, olha a foto
    cam = lerp(-10, 30, ease(t/1.6))
    s = 1.18; fy = 1720; seat = fy-280*s; floor = fy-98*s+8
    b = [mother_room(T, cam)]
    x = 640-cam*0.7
    b.append(sofa_back(x, seat, floor+40, 900))
    b.append(mesinha(190-cam*0.7, floor+40, 1.1, photo_frame(0.5, T=T, glow=seg(t, 1.0, 1.6))))
    down = ease(seg(t, 0.0, 0.7))
    ar = (lerp(150, 20, down), lerp(62, -60, down))
    look = t > 0.8
    b.append(FIG("mae", "sorriso_triste", x, fy, s, sit=True, ar=ar, hr=PHONE("perdida" if down > 0.5 else "chamada", T, 0.34, rot=lerp(-20, 0, down)), al=(-20, -60), T=T, shadow=False, gaze=(-14, 8) if look else (0, 6)))
    b.append(caption(T))
    return b, V(zoom=1.06+0.05*ease(t/1.75), zc=(500, 1000), grade=("warm", 0.25))

def S06(t, T):   # a foto ganha vida: o menino surge ao lado da foto, corre e ela o abraça (quente)
    b = [blurred(mother_room(T, 0, warm=ease(t/0.8)))]
    b.append(f'<rect width="{W}" height="{H}" fill="#FFB050" opacity="{0.25*ease(t/0.8):.2f}"/>')
    app = ease(seg(t, 0.25, 0.6))          # surge da foto (brilho)
    mv = ease(seg(t, 0.6, 1.05))           # corre até ela
    hug = mv >= 0.999
    hold = mv < 0.3
    HUG = (25, -50)
    mae_ = CU("mae", "carinhosa" if hug else "emocionado", 560, 700, 2.2, ar=HUG if hug else (-10, -100), al=HUG if hug else (-30, -80),
              hr=HI(photo_frame(1.0, glow=1, T=T, kid=app < 0.5), 0.55, dy=-10) if hold else None, T=T)
    b.append(mae_)
    if app > 0:
        hx, hy = lerp(230, 560, mv), 1310+wob(T, 3.5, 10)*(1-mv)*(mv > 0)
        b.append(f'<ellipse cx="{hx:.0f}" cy="{1310+606*1.32*0.66+40:.0f}" rx="150" ry="20" fill="#000" opacity="{0.2*app:.2f}"/>')
        kid = CU("crianca", "rindo", hx, hy, 1.32, ar=(-4, -100) if hug else (15+8*math.sin(T*14), -90+20*math.sin(T*14)),
                 al=(-4, -100) if hug else (15-8*math.sin(T*14), -90-20*math.sin(T*14)), T=T, run=None if (hug or mv == 0) else (T*14, 1.0), blink_ok=False)
        b.append(f'<g opacity="{app:.2f}">{kid}</g>')
        if app < 1:
            b.append(f'<g opacity="{0.8*(1-app):.2f}">'+"".join(f'<circle cx="{hx+math.cos(i)*160*app:.0f}" cy="{hy+math.sin(i*1.7)*200:.0f}" r="{6+i % 3*3}" fill="#FFF4C0"/>' for i in range(16))+"</g>")
        if hug:   # os braços dela o envolvem por trás (mãos escondidas atrás dele)
            b.append(FX_heart(820, 480, t-1.15))
    b.append(dust(T, 30, "#FFE8B0", 0.6, 5))
    b.append(caption(T))
    return b, V(zoom=1.0+0.07*ease(t/1.75), grade=("warm", 0.9))
def FX_heart(x, y, age):
    if age < 0: return ""
    k = back(age/0.25); op = clamp(1-(age-0.5)/0.4)
    return f'<g transform="translate({x},{y-age*60:.0f}) scale({k:.2f})" opacity="{op:.2f}"><path d="M0 0 C-12 -16 -40 -14 -40 10 C-40 30 -12 46 0 60 C12 46 40 30 40 10 C40 -14 12 -16 0 0Z" fill="#FF6A8A" stroke="#111" stroke-width="6"/></g>'

def S07(t, T):   # "Um dia, o telefone tocou novamente." close no celular sobre a mesa, a câmera sobe até ele
    up = ease(seg(t, 1.2, 2.6))
    b = [office(T, 0)]
    b.append(FIG("filho", "concentrado" if t < 2.3 else "neutro", 600, 1660, 1.12, sit=True, ar=(-28, -76+6*math.sin(T*22)), al=(-28, -76-6*math.sin(T*22)), T=T, shadow=False, gaze=(0, 10) if t > 2.0 else (0, 8)))
    b.append(mesa_escritorio(0, T=T))
    vx = 860+wob(T, 9, 4)
    b.append(f'<g transform="translate({vx:.0f},1248) rotate(-78) scale(0.55,0.42)">{celular("chamada", T)}</g>')
    b.append(vib_lines(vx, 1240, T, 0.7))
    z = lerp(3.1, 1.15, up)
    zc = (lerp(860, 660, up), lerp(1240, 1000, up))
    b.append(caption(T))
    return b, V(zoom=z, zc=zc, grade=("cool", 0.6), shake=1.5 if t < 1.2 else 0)

def S08(t, T):   # CLOSE: pega o celular e olha a tela — "Era ela."
    b = [blurred(office(T, 10))]
    b.append(CU("filho", "neutro" if t < 0.9 else "testa_franzida", 540, 700, 2.5, ar=LOOK, hr=PHONE("chamada", T, 0.34), T=T, gaze=(0, 12)))
    b.append(caption(T))
    return b, V(zoom=1.0+0.06*ease(t/2.8), zc=(540, 900), grade=("cool", 0.6))

def S09(t, T):   # hesita... balão: "É rapidinho, filho"
    b = [blurred(office(T, -10))]
    b.append(CU("filho", "hesitante", 540, 1060, 2.0, ar=LOOK, hr=PHONE("chamada", T, 0.34), T=T))
    inner = (f'<rect width="760" height="420" fill="#FFF4E4"/>'+CU("mae", "falando_mae" if int(T*8) % 2 else "sorriso", 190, 170, 0.62, T=T)
             + f'<text x="520" y="200" text-anchor="middle" font-family="Anton" font-size="62" fill="#C83A5A">“É RAPIDINHO,</text><text x="520" y="280" text-anchor="middle" font-family="Anton" font-size="62" fill="#C83A5A">FILHO...”</text>')
    b.append(thought(540, 420, 760, 420, inner, t-0.25, (640, 760), "thr"))
    b.append(caption(T))
    return b, V(zoom=1.0+0.05*ease(t/2.2), grade=("cool", 0.6))

def S10(t, T):   # XCU: o polegar aperta o vermelho → RECUSADA
    press = t > 0.45
    b = [bg("#1A2236"), blurred(office(T, 0))]
    scr = "recusada" if press else "chamada"
    b.append(f'<g transform="translate(540,900) scale(5.2)">{celular(scr, T)}</g>')
    tx, ty = lerp(820, 540-28*5.2, ease(t/0.45)), lerp(1500, 900+78*5.2+20, ease(t/0.45))
    if press: tx, ty = 540-28*5.2, 900+78*5.2+30
    b.append(f'<g transform="translate({tx:.0f},{ty:.0f}) rotate(-35)"><path d="M-70 0 Q-70 -110 0 -120 Q70 -110 70 0 L90 1100 L-90 1100Z" fill="#F2C6A2" stroke="{OL}" stroke-width="10"/><path d="M-40 -80 Q0 -100 40 -80 L36 -40 Q0 -30 -36 -40Z" fill="#FBE0CC" stroke="#9A6A4C" stroke-width="5"/></g>')
    if press: b.append(sfxtext("CLIQUE", 760, 560, t-0.45, 70, "#FFFFFF", 8, 0.7))
    if t > 0.5: b.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{0.35*ease(seg(t, 1.2, 2.0)):.2f}"/>')
    b.append(caption(T))
    return b, V(zoom=1.0+0.08*t, grade=("cool", 0.8), shake=4 if 0.45 < t < 0.6 else 0, desat=0.3*seg(t, 1.0, 2.0))

def S11(t, T):   # horas depois: noite, relógio adiantado; número desconhecido; ele atende
    cam = lerp(20, -20, ease(t/3.8))
    hh = (21, 40)
    b = [office(T, cam, late=1.0, hour=hh)]
    ans = t > 2.0
    if ans:
        b.append(FIG("filho", "neutro" if t < 2.6 else "surpreso", 600-cam*0.8, 1660, 1.12, sit=True, ar=EAR, hr=PHONE("desconhecido", T, 0.34, rot=-8, dx=8, dy=4), T=T, shadow=False))
    else:
        b.append(FIG("filho", "cansada" if "cansada" in EXPR else "neutro", 600-cam*0.8, 1660, 1.12, sit=True, ar=(-28, -76+6*math.sin(T*18)), al=(-28, -76-6*math.sin(T*18)), T=T, shadow=False))
    b.append(mesa_escritorio(cam, T=T, late=1))
    if not ans:
        vx = 860-cam*0.8+wob(T, 9, 4)
        b.append(f'<g transform="translate({vx:.0f},1248) rotate(-78) scale(0.55,0.42)">{celular("desconhecido", T)}</g>')
        if t > 0.5: b.append(vib_lines(vx, 1240, T, 0.7))
    b.append(caption(T))
    return b, V(zoom=1.05+0.06*ease(t/3.8), zc=(620, 1050), grade=("night", 0.8))

def S12(t, T):   # CLOSE: a notícia. Choque.
    b = [blurred(office(T, 0, late=1.0, hour=(21, 40)))]
    ex = "surpreso" if t < 0.6 else ("choque" if t < 2.2 else "chocado")
    b.append(CU("filho", ex, 540+wob(T, 7, 2*seg(t, 0.6, 1.0)), 760, 2.5, ar=EAR, hr=PHONE("desconhecido", T, 0.34, rot=-8, dx=8, dy=4), T=T, blink_ok=False))
    if 0.6 < t < 1.6: b.append(f'<g opacity="{1-seg(t, 0.6, 1.6):.2f}">'+"".join(f'<path d="M{540+math.cos(a)*300:.0f} {700+math.sin(a)*300:.0f} L{540+math.cos(a)*620:.0f} {700+math.sin(a)*620:.0f}" stroke="#FFF" stroke-width="10"/>' for a in [i*0.5 for i in range(13)])+"</g>")
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.18, ease(t/3.2)), zc=(540, 700), grade=("night", 0.8), shake=3 if 0.6 < t < 0.9 else 0, desat=0.35*seg(t, 1.0, 3.0))

def S13(t, T):   # TEMPO CONGELADO: celular caindo no ar, papéis suspensos, relógio parado
    b = [office(0, 0, late=1.0, hour=(21, 40))]
    b.append(FIG("filho", "choque", 600, 1660-40, 1.12, sit=True, ar=(110, -40), al=(30, -20), T=0, shadow=False, blink_ok=False, breath=False))
    b.append(mesa_escritorio(0, T=0, late=1))
    drift = t*0.12   # quase parado
    for i, (px, py, r0) in enumerate(((170, 560, -20), (330, 1010, 25), (880, 500, 14), (980, 860, -32), (220, 800, 38), (880, 1180, -10), (430, 430, 8))):
        rr = r0+drift*40
        b.append(f'<g transform="translate({px:.0f},{py-drift*30:.0f}) rotate({rr:.1f})"><rect x="-80" y="-104" width="160" height="208" fill="#F4F6FA" stroke="{OL}" stroke-width="5"/><path d="M-56 -70 L56 -70 M-56 -40 L56 -40 M-56 -10 L40 -10 M-56 20 L56 20" stroke="#9AA6BE" stroke-width="6"/></g>')
    b.append(f'<g transform="translate(760,{1080+drift*60:.0f}) rotate({35+drift*20:.1f}) scale(0.9)">{celular("off", 0)}</g>')
    b.append(f'<g transform="translate(760,{1080+drift*60:.0f})"><path d="M0 -170 L0 -260 M-30 -160 L-50 -240 M30 -160 L50 -240" stroke="#FFF" stroke-width="5" opacity="0.6"/></g>')
    b.append(f'<rect width="{W}" height="{H}" fill="#0A1A3A" opacity="0.25"/>')
    return b, V(zoom=1.05+0.06*ease(t/1.4), zc=(700, 1000), desat=0.75, grade=("cool", 1.0), vignette=0.15)

def rua_fuga(T, k="rf", speed=1.0):
    """rua noturna em perspectiva: ele corre em direção à câmera; postes passam."""
    vx, vy = 540, 860
    d = lg(k+"s", [(0, "#0A1028"), (1, "#2A3060")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}s)"/>'
    random.seed(2)
    for i in range(30): o += f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(0, 500):.0f}" r="2" fill="#FFF" opacity="0.5"/>'
    # prédios laterais (faixas)
    for side in (-1, 1):
        o += f'<path d="M{540+side*540} 0 L{vx+side*160} {vy-380} L{vx+side*160} {vy+40} L{540+side*540} 1600Z" fill="#1E2648" stroke="{OL}" stroke-width="5"/>'
        for j in range(10):
            z = ((j+T*speed*2.2) % 10)/10
            zz = 1-z
            xx = lerp(vx+side*160, 540+side*540, zz**2)
            yt, yb = lerp(vy-380, 0, zz**2), lerp(vy+40, 1600, zz**2)
            w = 40*zz**2+4
            o += f'<rect x="{xx-side*w*0.4-w/2:.0f}" y="{lerp(yt, yb, 0.2):.0f}" width="{w*0.6:.0f}" height="{(yb-yt)*0.15:.0f}" fill="#F2D07A" opacity="{0.5+0.4*zz:.2f}"/>'
            o += f'<rect x="{xx-side*w*0.4-w/2:.0f}" y="{lerp(yt, yb, 0.5):.0f}" width="{w*0.6:.0f}" height="{(yb-yt)*0.15:.0f}" fill="#F2D07A" opacity="{0.3+0.4*zz:.2f}"/>'
    o += f'<path d="M0 1920 L{vx-160} {vy+40} L{vx+160} {vy+40} L1080 1920Z" fill="#3A4262" stroke="{OL}" stroke-width="5"/>'
    o += f'<path d="M{vx-160} {vy+40} L{vx+160} {vy+40} L1080 1920 L0 1920Z" fill="#2E3452"/>'
    for j in range(8):   # juntas da calçada correndo
        z = 1-((j+T*speed*2.2) % 8)/8
        y = lerp(vy+40, 1920, z**2)
        o += f'<path d="M{lerp(vx-160, 0, z**2):.0f} {y:.0f} L{lerp(vx+160, 1080, z**2):.0f} {y:.0f}" stroke="#24283E" stroke-width="{2+10*z**2:.0f}"/>'
    for side in (-1, 1):   # postes
        for j in range(3):
            z = 1-((j+T*speed*0.9) % 3)/3
            zz = z**2
            px = lerp(vx+side*150, 540+side*800, zz); py = lerp(vy+40, 2300, zz); top = lerp(vy-200, -600, zz)
            o += f'<path d="M{px:.0f} {py:.0f} L{px:.0f} {top:.0f}" stroke="#2A2E44" stroke-width="{4+30*zz:.0f}"/>'
            o += f'<circle cx="{px-side*20*zz:.0f}" cy="{top:.0f}" r="{6+40*zz:.0f}" fill="#FFF4C0"/><circle cx="{px:.0f}" cy="{top:.0f}" r="{40+200*zz:.0f}" fill="#FFF0B0" opacity="0.12"/>'
    return d, o

def S14(t, T):   # correndo pela rua à noite, na chuva
    d, o = rua_fuga(T, "rf", 1.2); DEFS.append(d)
    b = [o]
    s = lerp(1.05, 1.45, ease(t/2.4))
    b.append(FIG("filho", "panico", 540+wob(T, 1.2, 30), 1700, s, run=(T*13, 1.0), ar=(14+14*math.sin(T*13), -95+38*math.sin(T*13)), al=(14-14*math.sin(T*13), -95-38*math.sin(T*13)), T=T, blink_ok=False))
    b.append(chuva(T, 90, 0.45))
    b.append(caption(T, 360))
    return b, V(zoom=1.04, zc=(540, 1000), grade=("night", 0.9), shake=2.5)

def S15(t, T):   # chega ao hospital... para. "Mas era tarde demais."
    if t < 1.15:
        d, o = corredor(T, "hc", push=ease(t/1.15)); DEFS.append(d)
        b = [o]
        s = lerp(0.75, 0.95, ease(t/1.15))
        stop = ease(seg(t, 0.5, 1.1))
        b.append(FIG("filho", "panico" if stop < 0.6 else "choque", 540, lerp(1500, 1560, t/1.15), s, run=(T*13, 1-stop) if stop < 0.95 else None, ar=(20, -20), al=(20, -20), T=T, blink_ok=False))
        return b+[caption(T)], V(zoom=1.0+0.05*t, grade=("cool", 0.8), desat=0.3)
    d, o = corredor(T, "hc", push=1.0); DEFS.append(d)
    b = [blurred(o), f'<rect width="{W}" height="{H}" fill="#0A1A2A" opacity="0.2"/>']
    b.append(CU("filho", "triste", 540, 760, 2.5, T=T, ar=(5, 0), al=(5, 0), blink_ok=False, gaze=(0, 10)))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.1, ease((t-1.15)/1.0)), zc=(540, 760), grade=("cool", 0.9), desat=0.4)

def hosp(T, cam=0.0):
    d, o = sala_espera(T, "he", cam); DEFS.append(d); return o
def S16(t, T):   # sozinho na sala de espera; encontra a mensagem de voz
    cam = lerp(-30, 20, ease(t/4.5))
    s = 1.05; fy = 1700; seat = fy-280*s; floor = fy-98*s+8
    b = [hosp(T, cam)]
    x = 470-cam*0.6
    b.append(cadeiras(x+120, seat, floor, 4, 240, sc=1.05))
    look = t > 1.6
    b.append(FIG("filho", "triste" if not look else "lacrimejando", x, fy, s, sit=True, ar=LOOK if look else CHEST, hr=PHONE("voz" if look else "perdida", T*0, 0.34), T=T, shadow=False, gaze=(0, 12)))
    if look:   # luz da tela no rosto
        b.append(f'<ellipse cx="{x:.0f}" cy="{fy-640*s:.0f}" rx="170" ry="190" fill="#BDE6FF" opacity="0.12"/>')
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.12, ease(t/4.5)), zc=(x+20, 1000), grade=("cool", 0.8), desat=0.25)

def S17(t, T):   # XCU: aperta o play
    b = [bg("#141C2A"), blurred(hosp(T, 0))]
    playing = t > 0.6
    b.append(f'<g transform="translate(540,880) scale(5.0)">{celular("voz", T if playing else 0)}</g>')
    tx, ty = lerp(840, 540-26*5, ease(t/0.6)), lerp(1600, 880-18*5+40, ease(t/0.6))
    b.append(f'<g transform="translate({tx:.0f},{ty:.0f}) rotate(-30)"><path d="M-70 0 Q-70 -110 0 -120 Q70 -110 70 0 L90 1100 L-90 1100Z" fill="#F2C6A2" stroke="{OL}" stroke-width="10"/><path d="M-40 -80 Q0 -100 40 -80 L36 -40 Q0 -30 -36 -40Z" fill="#FBE0CC" stroke="#9A6A4C" stroke-width="5"/></g>')
    if playing:
        for i in range(3):
            r = 200+((t-0.6)*260+i*120) % 360
            b.append(f'<circle cx="540" cy="880" r="{r:.0f}" fill="none" stroke="#FFD890" stroke-width="8" opacity="{max(0, 0.6-r/700):.2f}"/>')
    b.append(caption(T))
    return b, V(zoom=1.0+0.06*t, grade=("cool", 0.5*(1-seg(t, 0.6, 2.4))))

MEMS = [("cozinha", -1, 1), ("aniversario", 1, 0), ("colo", -1, 0), ("parque", 1, 1)]
def mem_layer(T, t0, cx, cy, appear=None, fade=None, rad=210, warm=1.0):
    """bolhas de memória ao redor; appear[i]=idade de surgimento, fade[i] = 0..1 sumindo."""
    o = ""
    pos = [(cx-300, cy-520), (cx+300, cy-480), (cx-320, cy+40), (cx+320, cy+80)]
    for i, (kind, _, _) in enumerate(MEMS):
        age = appear[i] if appear else 1
        if age <= 0: continue
        f = fade[i] if fade else 0
        if f >= 1: continue
        k = back(age/0.4, 1.4) if age < 0.4 else 1.0
        px, py = pos[i]; py += 14*math.sin(T*1.5+i)
        op = (1-f)
        o += f'<g transform="translate({px:.0f},{py-f*80:.0f}) scale({k*(1+0.08*f):.3f})">{memoria(kind, T, rad, f"mm{i}", op)}</g>'
        if f > 0:   # dissolvendo em partículas de luz
            random.seed(i)
            for j in range(14):
                a = random.uniform(0, 6.28); r = rad*(0.4+f*1.2)*random.uniform(0.5, 1)
                o += f'<circle cx="{px+math.cos(a)*r:.0f}" cy="{py+math.sin(a)*r-f*160:.0f}" r="{random.uniform(3, 8)*(1-f):.1f}" fill="#FFE6A8" opacity="{(1-f)*0.9:.2f}"/>'
    return o

def S18(t, T):   # ouvindo a mensagem: memórias quentes surgem ao redor
    w = ease(t/3.2)
    b = [hosp(T, 0), f'<rect width="{W}" height="{H}" fill="#FFB050" opacity="{0.18*w:.2f}"/>']
    s = 1.2; fy = 1800; seat = fy-280*s; floor = fy-98*s+8
    b.append(cadeiras(540+125, seat, floor, 4, 250, sc=1.2))
    b.append(FIG("filho", "lacrimejando", 540, fy, s, sit=True, ar=EAR, hr=PHONE("voz", T, 0.34, rot=-8, dx=8, dy=4), T=T, shadow=False, gaze=(0, 8)))
    b.append(mem_layer(T, 0, 540, 900, appear=[t-0.2, t-0.8, t-1.4, t-2.0], rad=190))
    b.append(dust(T, 26, "#FFE8B0", 0.5*w, 8))
    b.append(caption(T))
    return b, V(zoom=lerp(1.08, 1.0, ease(t/3.2)), zc=(540, 900), grade=("warm", 0.5*w))

def S19(t, T):   # CLOSE: "Estou com saudade." lágrimas, luz quente
    b = [blurred(hosp(T, 0)), f'<rect width="{W}" height="{H}" fill="#FFB050" opacity="0.22"/>']
    b.append(mem_layer(T, 0, 540, 760, rad=170))
    ex = "lacrimejando" if t < 1.5 else "arrependido"
    b.append(CU("filho", ex, 540, 780, 2.5, ar=EAR, hr=PHONE("voz", T, 0.34, rot=-8, dx=8, dy=4), T=T, gaze=(0, 10)))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.14, ease(t/3.0)), zc=(540, 760), grade=("warm", 0.7))

def S20(t, T):   # chora apertando o celular no peito; as memórias somem uma a uma
    b = [hosp(T, 0), f'<rect width="{W}" height="{H}" fill="#FFB050" opacity="{0.2*(1-seg(t, 0.5, 4.5)):.2f}"/>']
    s = 1.35; fy = 1900; seat = fy-280*s; floor = fy-98*s+8
    b.append(cadeiras(540+150, seat, floor, 4, 300, sc=1.35))
    sob = 1+0.03*abs(math.sin(T*5))
    b.append(FIG("filho", "chorando", 540, fy, s, sit=True, ar=(-10, -104), al=(-10, -104), hr=PHONE("voz", 0, 0.34, behind=True), T=T, shadow=False, sq=sob))
    fades = [seg(t, 0.6+i*0.9, 1.4+i*0.9) for i in range(4)]
    b.append(mem_layer(T, 0, 540, 820, fade=fades, rad=180))
    b.append(caption(T))
    return b, V(zoom=lerp(1.12, 1.02, ease(t/4.7)), zc=(540, 900), grade=("warm", 0.6*(1-seg(t, 0.5, 4.5))), desat=0.25*seg(t, 2, 4.7))

def S21(t, T):   # plano aberto: a câmera se afasta; ele, pequeno e sozinho
    b = [hosp(T, 0)]
    s = 0.95; fy = 1640; seat = fy-280*s; floor = fy-98*s+8
    b.append(cadeiras(540, seat, floor, 4, 230, sc=0.95))
    b.append(FIG("filho", "arrependido", 425, fy, s, sit=True, ar=(-10, -104), al=(-10, -104), hr=PHONE("perdida", 0, 0.34, behind=True), T=T, shadow=False, gaze=(0, 14)))
    b.append(dust(T, 24, "#FFE8B0", 0.35, 9, 25))
    b.append(caption(T))
    return b, V(zoom=lerp(1.35, 1.0, ease(t/3.7)), zc=(430, 1150), grade=("cool", 0.7), desat=0.3)

def S22(t, T):   # o celular nas mãos dele: "Chamada perdida — Mãe ❤" + texto final
    b = [blurred(hosp(T, 0)), f'<rect width="{W}" height="{H}" fill="#0A1020" opacity="0.45"/>']
    py = 1060+6*math.sin(T*1.6)
    for sx in (-1, 1):   # mangas e mãos segurando o celular
        b.append(f'<path d="M{540+sx*520} 1960 Q{540+sx*330} {py+380:.0f} {540+sx*175} {py+150:.0f}" stroke="#0E2A5A" stroke-width="150" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{540+sx*520} 1960 Q{540+sx*330} {py+380:.0f} {540+sx*175} {py+150:.0f}" stroke="#3A7AD8" stroke-width="132" fill="none" stroke-linecap="round"/>')
    b.append(f'<g transform="translate(540,{py:.0f}) rotate(-4) scale(2.6)">{celular("perdida", T)}</g>')
    for sx in (-1, 1):
        b.append(f'<ellipse cx="{540+sx*165}" cy="{py+150:.0f}" rx="62" ry="80" fill="#F2C6A2" stroke="#9A6A4C" stroke-width="6"/>'
                 f'<path d="M{540+sx*130} {py+110:.0f} Q{540+sx*112} {py+60:.0f} {540+sx*126} {py+30:.0f}" stroke="#9A6A4C" stroke-width="5" fill="none"/>')
    k = ease(seg(t, 0.3, 1.2))
    if k > 0:
        b.append(f'<g opacity="{k:.2f}" transform="translate(540,{lerp(300, 280, k):.0f})"><text x="0" y="0" text-anchor="middle" font-family="Anton" font-size="96" fill="#FFF" stroke="#111" stroke-width="12" paint-order="stroke">NÃO DEIXE</text>'
                 f'<text x="0" y="110" text-anchor="middle" font-family="Anton" font-size="96" fill="#FFF" stroke="#111" stroke-width="12" paint-order="stroke">PARA DEPOIS</text>'
                 f'<text x="0" y="220" text-anchor="middle" font-family="Anton" font-size="96" fill="#FF7AA8" stroke="#111" stroke-width="12" paint-order="stroke">QUEM SENTE</text>'
                 f'<text x="0" y="330" text-anchor="middle" font-family="Anton" font-size="96" fill="#FF7AA8" stroke="#111" stroke-width="12" paint-order="stroke">SUA FALTA.</text></g>')
    b.append(caption(T, 1700))
    fx = V(zoom=1.0+0.04*t, grade=("cool", 0.6))
    if T > 59.2: fx["flash"] = -clamp((T-59.2)/0.8); fx["cap_op"] = 1-clamp((T-59.2)/0.8)
    return b, fx

CUTS = [0.0, 3.2, 6.3, 8.9, 10.2, 11.8, 13.55, 16.4, 18.3, 20.5, 22.5, 26.3, 29.3, 30.9, 33.3, 35.3, 39.8, 42.4, 45.6, 48.6, 53.3, 57.0, DUR]
FNS = [S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22]
def _wrap(f):
    def g(t, T):
        DEFS.clear(); _SIT[0] = 0
        b, fx = f(t, T)
        cap = [x for x in b if isinstance(x, str) and x.startswith('<g class="cap"')]
        b = [x for x in b if x not in cap]
        fx["over"] = cap
        if t < 0.12 and "zc" not in fx: fx["zoom"] = fx.get("zoom", 1.0)*(1+0.03*(1-t/0.12))
        return [OLF, BLR]+list(DEFS), b, fx
    return g
SHOTS = [(CUTS[i], CUTS[i+1], _wrap(f)) for i, f in enumerate(FNS)]
