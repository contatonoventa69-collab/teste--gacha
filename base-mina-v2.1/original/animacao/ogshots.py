"""Ogro? Não, Ciclope! — planos (65,4 s), sincronizados com o áudio original."""
import sys, math, random, wave
sys.path.insert(0, "/home/claude/ciclope"); sys.path.insert(0, "/home/claude/ligacao")
import numpy as np
from pers_c import *                      # guerreiro, espadona, (liga traço Mina: sem contorno preto)
import lshots as L
from lshots import ease, eout, ein, back, lerp, seg, clamp, wob, HI, FIG, CU
import cenas_c as CC, ciclope_base as CB, objetos as OB
W, H = 1080, 1920
DUR = 65.42
FPS = 30

# ------------------------------------------------------------------ áudio: quem fala e energia da voz (boca)
SPK = [(0.0, 1.25, "G"), (1.3, 4.45, "C"), (4.5, 9.3, "G"), (9.3, 11.5, "C"), (11.5, 13.3, "G"), (13.3, 19.6, "C"), (19.6, 24.9, "G"),
       (24.9, 25.5, "C"), (25.5, 30.0, "G"), (30.0, 53.6, "C"), (53.6, 64.1, "G"), (64.1, 65.42, "C")]
_w = wave.open("/home/claude/ciclope/src16.wav"); _x = np.frombuffer(_w.readframes(_w.getnframes()), dtype=np.int16).astype(np.float32)/32768
_n = 16000//FPS
ENV = np.array([20*np.log10(np.sqrt(np.mean(_x[i*_n:(i+1)*_n]**2))+1e-9) for i in range(len(_x)//_n)])
def speaking(T, who):
    return any(a <= T < b and w == who for a, b, w in SPK)
def talk(T, who):
    if not speaking(T, who): return False
    i = min(len(ENV)-1, int(T*FPS))
    return ENV[i] > -23 and (int(T*FPS)//2) % 3 != 2

# ------------------------------------------------------------------ guerreiro
G_TALK_BIG = '<path d="M176 302 Q200 290 224 302 Q222 344 200 346 Q178 344 176 302Z" fill="#7A1A22" stroke="#3A0A0E" stroke-width="2.4"/><path d="M182 334 Q200 324 218 334 Q210 344 200 344 Q190 344 182 334Z" fill="#E8707A"/><path d="M180 304 L220 304 L218 312 L182 312Z" fill="#FFFFFF"/>'
G_TALK_MID = '<path d="M182 304 Q200 296 218 304 Q214 328 200 328 Q186 328 182 304Z" fill="#7A1A22" stroke="#3A0A0E" stroke-width="2.2"/><ellipse cx="200" cy="321" rx="9" ry="4" fill="#E8707A"/><path d="M186 305 L214 305 L212 311 L188 311Z" fill="#FFFFFF"/>'
G_TALK_SMALL = '<path d="M188 308 Q200 302 212 308 Q210 322 200 322 Q190 322 188 308Z" fill="#7A1A22" stroke="#3A0A0E" stroke-width="2"/><ellipse cx="200" cy="318" rx="6" ry="3" fill="#E8707A"/>'
G_SOB = '<path d="M184 312 Q192 302 200 310 Q208 302 216 312 Q212 326 200 326 Q188 326 184 312Z" fill="#7A1A22" stroke="#3A0A0E" stroke-width="2"/>'
L.BLINKS = (2.0, 5.6, 8.1, 12.6, 26.25, 26.55, 28.7, 55.0, 57.2, 60.3)
def GM(T, kind="mid"):
    """boca falando do guerreiro (só quando ele fala; senão a da expressão)."""
    if not talk(T, "G"): return {}
    f = int(T*FPS) % 4 < 2
    return {"mouth": {"big": (G_TALK_BIG, G_TALK_MID), "mid": (G_TALK_MID, G_TALK_SMALL), "sob": (G_SOB, G_TALK_SMALL)}[kind][0 if f else 1]}
def FINGER(): return '<path d="M0 -9 L44 -9 Q58 0 44 9 L0 9Z" fill="#F6CDA8" stroke="#A06A48" stroke-width="2.5"/>'
def GW(expr, x, y, s, T, ar=(5, 0), al=(5, 0), sword="r", srot=0.0, shine=None, cape=None, front_arm=None, finger=None, frot=0.0,
       rot=0.0, sq=1.0, kneel=0.0, op=1.0, loud=False, sob=False, **kw):
    if cape is None: cape = 0.45+0.3*math.sin(T*3.3)+0.1*math.sin(T*7.1)
    if talk(T, "G"):
        f = int(T*FPS) % 4
        if sob: kw["mouth"] = G_SOB if f < 2 else G_TALK_SMALL
        elif loud: kw["mouth"] = G_TALK_BIG if f < 2 else G_TALK_MID
        else: kw["mouth"] = G_TALK_MID if f < 2 else G_TALK_SMALL
    sw = HI(espadona(0.95, shine), 1.0, rot=srot)
    fg = HI(FINGER(), 1.0, rot=frot, behind=True) if finger else None
    hr = sw if sword == "r" else (fg if finger == "r" else None)
    hl = sw if sword == "l" else (fg if finger == "l" else None)
    fig = FIG("guerreiro", expr, x, y, s, ar=ar, al=al, hr=hr, hl=hl, T=T, front_arm=front_arm, rot=rot, sq=sq, cape=cape, shadow=kneel == 0, **kw)
    if kneel > 0:   # de joelhos: a figura desce e as canelas somem atrás do chão
        k = L._rg.uid(); drop = 121*s*kneel
        fig = (f'<clipPath id="{k}"><rect x="-500" y="-3000" width="3000" height="{y+3000-2:.0f}"/></clipPath>'
               f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{130*s:.0f}" ry="{16*s:.0f}" fill="#000" opacity="0.2"/>'
               f'<g clip-path="url(#{k})"><g transform="translate(0,{drop:.1f})">{fig}</g></g>')
        if kneel > 0.6:
            for sx in (-1, 1): fig += f'<ellipse cx="{x+sx*34*s:.0f}" cy="{y-6*s:.0f}" rx="{30*s:.0f}" ry="{16*s:.0f}" fill="#5A3A26" stroke="#1E1008" stroke-width="2"/>'
    return f'<g opacity="{op:.2f}">{fig}</g>' if op < 1 else fig

# ------------------------------------------------------------------ ciclope
C_BLINKS = (1.3, 6.0, 9.9, 14.6, 31.0, 37.0, 41.5, 46.0, 52.0)
def CY(expr, x, y, s, T, arms=None, lift=(0, 0), tilt=0.0, turn=0.0, rot=0.0, gaze=None, shadow=True, sq=1.0, blink=None, op=1.0):
    if blink is None: blink = any(a <= T < a+0.22 for a in C_BLINKS)
    tk = talk(T, "C")
    svg = CB.ciclope_fig(expr, False, arms=arms, lift=lift, tilt=tilt, turn=turn, gaze=gaze, blink=blink, talk=tk)
    sy = sq*(1+0.01*math.sin(T*2.2))
    o = f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{150*s:.0f}" ry="{16*s:.0f}" fill="#000" opacity="0.18"/>' if shadow else ""
    o += L.at(svg, x, y, s, rot, False, sy)
    return f'<g opacity="{op:.2f}">{o}</g>' if op < 1 else o
def AT(side, target, k, **extra):
    """alvo do punho interpolado entre o repouso e o gesto."""
    h = CB.HA[side]; k = clamp(k)
    d = dict(T=(lerp(h[0], target[0], k), lerp(h[1], target[1], k)), front=(extra.pop("front", True) if k > 0.12 else False))
    d.update(extra); return d

# ------------------------------------------------------------------ efeitos
def BG(T, mood="por_do_sol", cam=0.0, hz=1180, vila=False, wind=1.0, k="c2"):
    d, o = CC.clareira2(T, k, cam, mood, hz, vila, wind=wind); L.DEFS.append(d); return o
def mark(sym, x, y, age, size=130, col="#FFE84A", dur=1.6, rot=8):
    if age < 0 or age > dur: return ""
    k = back(age/0.2, 2.2) if age < 0.2 else 1.0+0.04*math.sin(age*14)
    op = 1.0 if age < dur-0.25 else (dur-age)/0.25
    return (f'<g transform="translate({x:.0f},{y-14*min(1, age/0.2):.0f}) rotate({rot+5*math.sin(age*9):.1f}) scale({k:.2f})" opacity="{op:.2f}">'
            f'<text text-anchor="middle" font-family="Anton" font-size="{size}" fill="{col}" stroke="#2A1A0A" stroke-width="{size*0.1:.0f}" paint-order="stroke">{sym}</text></g>')
def anger(x, y, s, T):
    k = 1+0.18*abs(math.sin(T*9))
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s*k:.2f})"><path d="M-22 -6 Q-8 -8 -6 -22 M6 -22 Q8 -8 22 -6 M22 6 Q8 8 6 22 M-6 22 Q-8 8 -22 6" '
            f'stroke="#E8303A" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
def speedlines(T, cols=("#FF3A1A", "#FFA02A"), inner=420, n=34, op=0.85, cx=540, cy=960):
    random.seed(int(T*15)); o = f'<g opacity="{op:.2f}">'
    for i in range(n):
        a = i*2*math.pi/n+random.uniform(-0.05, 0.05); r0 = inner*random.uniform(0.9, 1.3); w = random.uniform(8, 26)
        x0, y0 = cx+math.cos(a)*r0, cy+math.sin(a)*r0*1.5; x1, y1 = cx+math.cos(a)*1700, cy+math.sin(a)*2400
        nx, ny = -math.sin(a)*w, math.cos(a)*w
        o += f'<path d="M{x0:.0f} {y0:.0f} L{x1+nx:.0f} {y1+ny:.0f} L{x1-nx:.0f} {y1-ny:.0f}Z" fill="{cols[i % 2]}"/>'
    return o+"</g>"
def puff(x, y, age, s=1.0, col="#E8D8C0"):
    if age < 0 or age > 0.8: return ""
    o = ""
    for i in range(7):
        a = math.pi*(0.1+0.8*i/6); r = (40+180*eout(age/0.8))*s
        o += f'<circle cx="{x+math.cos(a)*r*1.6:.0f}" cy="{y-math.sin(a)*r*0.35:.0f}" r="{(30+30*age)*s:.0f}" fill="{col}" opacity="{0.7*(1-age/0.8):.2f}"/>'
    return o
def aura(x, y, s, T, a=1.0):
    k = L._rg.uid()
    o = (f'<defs><radialGradient id="{k}"><stop offset="0" stop-color="#FFF4B0" stop-opacity="{0.9*a:.2f}"/><stop offset="0.45" stop-color="#FFB020" stop-opacity="{0.6*a:.2f}"/>'
         f'<stop offset="1" stop-color="#E8301A" stop-opacity="0"/></radialGradient></defs>')
    o += f'<ellipse cx="{x:.0f}" cy="{y-420*s:.0f}" rx="{380*s:.0f}" ry="{560*s:.0f}" fill="url(#{k})"/>'
    for i in range(14):
        ang = -math.pi/2+(i-6.5)*0.2; h = (160+90*math.sin(T*11+i*1.7))*s*a
        bx = x+math.cos(ang+math.pi/2)*0+(i-6.5)*42*s; by = y-60*s-abs(i-6.5)*20*s
        col = ("#FFD040", "#FF8A20", "#E8301A")[i % 3]
        o += f'<path d="M{bx-26*s:.0f} {by:.0f} Q{bx-10*s:.0f} {by-h*0.6:.0f} {bx+12*math.sin(T*8+i)*s:.0f} {by-h-200*s:.0f} Q{bx+14*s:.0f} {by-h*0.5:.0f} {bx+26*s:.0f} {by:.0f}Z" fill="{col}" opacity="{0.55*a:.2f}"/>'
    return o
def tear_sparkles(cx, cy, T, s=1.0, n=10):
    random.seed(12); o = ""
    for i in range(n):
        ph = (T*1.3+i/n) % 1; a = random.uniform(0, 2*math.pi); r = (60+260*ph)*s
        x, y = cx+math.cos(a)*r, cy+math.sin(a)*r*0.6-40*ph*s; z = (1-ph)*10*s
        o += f'<path d="M{x:.0f} {y-z:.0f} L{x+z*0.3:.0f} {y:.0f} L{x:.0f} {y+z:.0f} L{x-z*0.3:.0f} {y:.0f}Z M{x-z:.0f} {y:.0f} L{x:.0f} {y-z*0.3:.0f} L{x+z:.0f} {y:.0f} L{x:.0f} {y+z*0.3:.0f}Z" fill="#E8F8FF" opacity="{0.9*(1-ph):.2f}"/>'
    return o
def anime_tears(cx, cy, s, T):
    """lágrimas de anime: dois riachos brilhantes descendo das bochechas."""
    o = ""
    for sx in (-1, 1):
        x0 = cx+sx*62*s; y0 = cy+30*s
        L_ = (160+30*math.sin(T*6))*s
        o += f'<path d="M{x0-8*s:.0f} {y0:.0f} Q{x0+sx*12*s:.0f} {y0+L_*0.5:.0f} {x0+sx*4*s:.0f} {y0+L_:.0f} L{x0+sx*22*s:.0f} {y0+L_:.0f} Q{x0+sx*26*s:.0f} {y0+L_*0.5:.0f} {x0+8*s:.0f} {y0:.0f}Z" fill="#9AD8F8" opacity="0.85" stroke="#4A9AD0" stroke-width="2"/>'
        for j in range(3):
            ph = (T*2+j/3) % 1
            o += f'<ellipse cx="{x0+sx*(14+30*ph)*s:.0f}" cy="{y0+L_+ph*60*s:.0f}" rx="{7*s:.0f}" ry="{10*s:.0f}" fill="#BDE8FF" opacity="{1-ph:.2f}"/>'
    return o
def vignette(op=0.5):
    k = L._rg.uid()
    return f'<defs><radialGradient id="{k}" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{op}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#{k})"/>'
def blurred(b): return f'<g filter="url(#blr)">{b}</g>'

# ------------------------------------------------------------------ legendas
CAP = [(0.0, 1.25, "G", "OGRO, *MALDITO!*"), (1.3, 2.6, "C", "OGRO? AONDE?"), (2.6, 4.45, "C", "O... CADÊ O *OGRO?*"),
       (4.5, 6.9, "G", "VOCÊ É O *OGRO*, SUA FERA MALDITA!"), (6.9, 9.3, "G", "EU VOU TIRAR SUA CABEÇA E LEVAR DIRETO PRA *VILA!*"),
       (9.3, 10.4, "C", "EU NÃO OGRO..."), (10.4, 11.5, "C", "EU *CICLOPE.*"), (11.5, 13.3, "G", "OGRO, CICLOPE, ISSO *NÃO IMPORTA!*"),
       (13.3, 15.0, "C", "NÃO, *IMPORTA SIM.*"), (15.0, 16.4, "C", "PA CARALHO."), (16.4, 18.5, "C", "OGRO TEM *DOIS* OLHOS,"), (18.5, 19.6, "C", "CICLOPE, *UM.*"),
       (19.6, 21.2, "G", "INDEPENDENTE!"), (21.2, 22.6, "G", "EU VOU TE *ANIQUILAR!*"), (22.6, 23.6, "G", "ANIQUILAR VOCÊ!"), (23.6, 24.9, "G", "SE PREPARA PRA *ANIQUILAÇÃO!*"),
       (24.9, 25.5, "C", "*POR QUÊ?*"), (25.5, 27.6, "G", "PORQUE VOCÊ É UMA *FERA INDOMÁVEL!*"), (27.6, 30.0, "G", "VOCÊ VAI PRA VILA E VAI TENTAR *COMER TODO MUNDO!*"),
       (30.6, 32.95, "C", "ÃH-ÃH... EU NÃO COMER NINGUÉM."), (33.8, 36.1, "C", "EU GOSTAR SÓ DE *ANDAR...*"),
       (37.6, 39.0, "C", "...OLHAR EM VOLTA..."), (40.5, 42.0, "C", "A *ÁRVORE...*"), (43.4, 44.8, "C", "A *PEDRA...*"), (45.7, 47.4, "C", "A *MONTANHA...*"),
       (48.1, 49.9, "C", "A *BELEZA DA VIDA.*"), (50.2, 53.4, "C", "TODA BELEZA PRO *OLHO* VER."),
       (53.7, 55.6, "G", "OLHA, OGRO... É, *CICLOPE*..."), (55.6, 58.0, "G", "SE EU TE MATAR, EU POSSO LEVAR SUA CABEÇA PRA VILA"),
       (58.0, 60.2, "G", "E AQUELA GAROTA QUE FALOU QUE EU ERA UM *LIXO*"), (60.2, 62.0, "G", "VAI QUERER FICAR COMIGO..."), (62.0, 64.1, "G", "E AÍ TUDO VAI SE *RESOLVER!*"),
       (64.1, 65.42, "C", "ELA DEVE SER UMA—")]
CAP_Y = int(1920*(1-0.23))   # centralizada (x=50%), a 23% da base — dentro da safe zone 9:16, fonte 50 px
def caption(T, y=None):
    y = CAP_Y
    for a, b, who, txt in CAP:
        if a <= T < b+0.12: break
    else: return ""
    t = T-a
    hot, words = False, []
    for w in txt.split(" "):
        h = hot or w.startswith("*")
        words.append((w.replace("*", ""), h)); hot = h and not w.rstrip(".,!?…").endswith("*")
    lines = L.wrap(words, 28)
    k = back(t/0.14, 2.0) if t < 0.14 else 1.0
    fs = 50
    hl = "#FFD23A" if who == "G" else "#7AF0C0"
    o = f'<g class="cap" transform="translate(540,{y}) scale({k:.3f})">'
    for i, Ln in enumerate(lines):
        ly = (i-(len(lines)-1)/2)*fs*1.25
        o += f'<text xml:space="preserve" x="0" y="{ly+fs*0.36:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" stroke="#111" stroke-width="9" stroke-linejoin="round" paint-order="stroke" fill="#FFF">'
        for j, (w, h) in enumerate(Ln):
            o += f'<tspan fill="{hl if h else "#FFF"}"{f" font-size=\"{fs*1.1:.0f}\"" if h else ""}>{w}{" " if j < len(Ln)-1 else ""}</tspan>'
        o += "</text>"
    return o+"</g>"
def V(**fx):
    fx.setdefault("vignette", -0.05); fx.setdefault("grain", 0.015); return fx

# ================================================================== PLANOS
def S_A(t, T):   # ENTRADA ÉPICA: salta da rocha, aterrissa e aponta a espada — "Ogro, maldito!"
    b = [BG(T, "por_do_sol", 0, 1420, wind=1.6)]
    b.append(CC._rock2(170, 1900, 1.9, "c2"))
    land = 0.32; u = clamp(t/land)
    if t < land:
        x, y = lerp(330, 540, u), 1880-760*(1-u)**2
        fig = GW("heroico", x, y, 1.55, T, ar=(140, -18), al=(120, -20), front_arm="r", srot=-25, cape=-1.0, rot=lerp(-12, 0, u), loud=True)
    else:
        a = t-land; sq = 1-0.16*math.exp(-a*14)*math.cos(a*30)
        fig = GW("berrando", 540, 1880, 1.55, T, ar=(100, -5), al=(40, -60), srot=90, shine=clamp((t-0.45)/0.45) if 0.45 < t < 0.9 else None, cape=0.9+0.2*math.sin(T*9), sq=sq, loud=True)
    b.append(speedlines(T, inner=430 if t > land else 600, op=0.55+0.35*(t > land)))
    b.append(fig)
    b.append(puff(540, 1880, t-land, 1.6))
    b.append(mark("!", 830, 650, t-0.42, 170, "#FFE84A", 1.0))
    b.append(caption(T))
    sh = 16*math.exp(-(t-land)*6) if t > land else 0
    return b, V(zoom=lerp(1.0, 1.16, eout(t/0.6)), zc=(560, 1150), shake=sh, grade=("warm", 0.35))

def S_B(t, T):   # CADÊ O OGRO? pisca devagar, olha p/ um lado, p/ o outro, espia por cima do ombro
    b = [BG(T, "por_do_sol", lerp(-20, 20, t/3.2), 1180, wind=1.0)]
    b.append(CC.folhas(T, 8))
    turn = 0.0; tilt = 0.0; rot = 0.0
    if 0.45 < t < 1.25: turn = -ease(seg(t, 0.45, 0.75))*(1-ease(seg(t, 1.05, 1.25)))
    if 1.25 <= t < 2.05: turn = ease(seg(t, 1.25, 1.55))*(1-ease(seg(t, 1.85, 2.05)))
    if t >= 2.05:
        k = ease(seg(t, 2.05, 2.45))*(1-ease(seg(t, 2.9, 3.2))); turn = -1.0*k; tilt = -9*k; rot = -5*k
    b.append(CY("confuso", 540, 1890, 1.32, T, turn=turn, tilt=tilt, rot=rot, blink=(t < 0.38) or None))
    for i, a in enumerate((0.85, 1.7, 2.55)):
        b.append(mark("?", (380, 720, 560)[i], (680, 700, 640)[i], t-a, 120, "#FFFFFF", 3.2-a, (-10, 10, 0)[i]))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.05, t/3.2), zc=(540, 1000), grade=("warm", 0.15))

def S_C(t, T):   # WHIP PAN → close holandês, veia de raiva — "Você é o ogro, sua fera maldita!"
    bgf = BG(T, "fogo", 40, 1250, k="cf")
    b = [blurred(bgf+CC.chamas(T, 1250, 0.7)), CC.embers(T, 30)]
    b.append(CU("guerreiro", "berrando", 540, 690, 2.3, T=T, ar=(100, -5), hr=HI(espadona(0.95), 1.0, rot=90), cape=0.8, **GM(T, "big")))
    b.append(mark("!", 230, 660, t-0.3, 160, "#FFD040", 1.6, -10))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.13, ease(t/2.4)), zc=(540, 720), roll=-9, whip=int(70*clamp(1-t/0.22)), grade=("warm", 0.4), shake=2.5)

def S_D(t, T):   # passo à frente, espada para o pescoço do gigante, mão livre aponta a vila
    cam = lerp(-60, 40, ease(t/2.45))
    b = [BG(T, "fogo", cam, 1180, vila=True, k="cf"), CC.chamas(T, 1180, 0.35)]
    step = ease(seg(t, 0.0, 0.6)); x = lerp(430, 560, step)-cam*0.2
    point = ease(seg(t, 0.55, 0.9))
    b.append(f'<path d="M{x:.0f} 1800 L{x+560:.0f} 1860 L{x+600:.0f} 1900 L{x:.0f} 1830Z" fill="#000" opacity="0.25"/>')   # sombra longa
    b.append(GW("berrando", x, 1820, 1.3, T, walkph=t*9 if step < 0.98 else None, ar=(lerp(30, 70, point), lerp(-60, -30, point)), srot=lerp(20, 128, point),
                al=(lerp(20, 95, point), lerp(-40, 0, point)), finger="l" if point > 0.5 else None, frot=180, loud=True))
    b.append(CC.embers(T, 20))
    b.append(mark("!", 870, 660, t-1.0, 150, "#FFD040", 1.2))
    b.append(caption(T))
    return b, V(zoom=lerp(1.08, 1.0, ease(t/2.45)), zc=(540, 1100), shake=1.5, grade=("warm", 0.4))

def S_E(t, T):   # plano americano, de baixo: "Eu não ogro... Eu ciclope." — polegar no peito, depois aponta o olho
    b = [BG(T, "por_do_sol", lerp(0, 30, t/2.2), 1320)]
    k1 = ease(seg(t, 0.1, 0.5))*(1-ease(seg(t, 1.0, 1.35)))
    k2 = ease(seg(t, 1.1, 1.5))
    arms = {"l": AT("l", (215, 470), k1, hand="thumb"), "r": AT("r", (250, 310), k2, hand="one", front="full")}
    b.append(CY("fala" if t < 1.1 else "sereno", 540, 2080, 1.78, T, arms=arms, shadow=False, gaze=(0, -4)))
    b.append(caption(T, 1720))
    return b, V(zoom=lerp(1.0, 1.06, t/2.2), zc=(540, 760), grade=("warm", 0.15))

def S_F(t, T):   # close rápido: abana a mão com desdém, revira os olhos — "Ogro, ciclope, isso não importa!"
    b = [blurred(BG(T, "por_do_sol", 20, 1180))]
    wv = math.sin(t*13)
    b.append(CU("guerreiro", "desdem", 540, 800, 2.1, T=T, ar=(140, -18), al=(140, -15+22*wv), front_arm="both", hr=HI(espadona(0.95), 1.0, rot=22),
                cape=0.5, **GM(T, "mid")))
    b.append(caption(T))
    return b, V(zoom=lerp(1.12, 1.0, eout(t/0.3))+0.03*t, zc=(540, 850), grade=("warm", 0.15))

def S_G(t, T):   # dolly-in: balança a cabeça, ofendido — "Não, importa sim. Pa caralho."
    b = [BG(T, "por_do_sol", 0, 1180)]
    shake_ = 0.55*math.sin(t*2*math.pi*1.4)*(1-ease(seg(t, 1.3, 1.7)))
    b.append(CY("ofendido", 540, 1890, 1.32, T, turn=shake_, tilt=-3*shake_))
    if t > 1.7: b.append(mark("!", 820, 660, t-1.75, 140, "#FFFFFF", 1.2))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.42, ease(t/3.1)), zc=(540, lerp(1100, 860, ease(t/3.1))), grade=("warm", 0.1))

def S_H(t, T):   # close sério: dois dedos... depois um só, apontando o próprio olho
    b = [blurred(BG(T, "por_do_sol", 0, 1180))]
    one = t > 2.05
    k = ease(seg(t, 0.1, 0.45))
    tgt = (252, 336) if not one else (246, 318)
    arms = {"r": AT("r", tgt, k, hand="one" if one else "two", front="full")}
    b.append(CY("ofendido", 540, 2190, 2.45, T, arms=arms, shadow=False))
    b.append(vignette(0.6))
    b.append(caption(T, 1720))
    return b, V(zoom=lerp(1.0, 1.06, t/3.2), zc=(540, 860))

def S_I(t, T):   # CLÍMAX SHONEN 1: plano geral girando em arco, aura de fogo
    cam = lerp(-320, 320, ease(t/2.7))
    b = [BG(T, "fogo", cam, 1180, k="cf"), CC.chamas(T, 1180, 0.4)]
    x = 540+cam*0.15
    b.append(aura(x, 1700, 1.1, T, ease(seg(t, 0, 0.8))))
    b.append(GW("berrando", x, 1700, 1.1, T, ar=(140, -18), al=(25, -50), front_arm="r", srot=12, cape=1.2+0.3*math.sin(T*12), loud=True))
    b.append(CC.embers(T, 50))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.12, t/2.7), zc=(540, 1150), shake=4+3*t, grade=("warm", 0.5))

def S_J(t, T):   # CLÍMAX 2: crava os pés, aura cresce, tremor forte
    b = [BG(T, "fogo", 0, 1180, k="cf"), CC.chamas(T, 1180, 0.6)]
    b.append(aura(540, 1880, 1.55, T, 1.0+0.2*t))
    b.append(GW("berrando", 540, 1880, 1.55, T, ar=(140, -18), al=(25, -50), front_arm="r", srot=8, cape=1.3+0.3*math.sin(T*13), loud=True, sq=1-0.02*abs(math.sin(T*20))))
    b.append(CC.embers(T, 70, 8))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.18, ease(t/1.75)), zc=(540, 1050), shake=10, grade=("warm", 0.6), flash=0.5 if 1.0 < t < 1.08 else 0)

def S_K(t, T):   # CLÍMAX 3: close extremo em olhos e boca, grito final e se lança
    b = [BG(T, "fogo", 0, 1180, k="cf"), CC.chamas(T, 1180, 0.8), speedlines(T, inner=520, op=0.7)]
    b.append(CU("guerreiro", "berrando", 540, 900, 4.3, T=T, mouth=G_TALK_BIG, cape=1.4, blink_ok=False))
    if t > 0.45: b.append(speedlines(T, ("#FFFFFF", "#FFE070"), 300, 40, 0.6))
    b.append(mark("!", 860, 640, t-0.4, 220, "#FFE84A", 0.6))
    b.append(caption(T, 300))
    return b, V(zoom=lerp(1.0, 1.08, t/0.45) if t < 0.45 else lerp(1.08, 1.7, ein((t-0.45)/0.4)), zc=(540, 1000), shake=14, grade=("warm", 0.6))

def S_L(t, T):   # BALDE DE ÁGUA FRIA: ciclope imóvel, inclina a cabeça — "Por quê?"
    b = [BG(T, "por_do_sol", 0, 1180, wind=0.4)]
    tl = 10*ease(seg(t, 0.05, 0.3))
    b.append(CY("curioso", 540, 1890, 1.32, T, tilt=tl))
    b.append(mark("?", 800, 660, t-0.15, 150, "#FFFFFF", 0.6))
    b.append(caption(T))
    return b, V(zoom=1.0+0.01*t, zc=(540, 1000), grade=("warm", 0.1))

def S_M(t, T):   # freia o ataque quase tropeçando, pisca duas vezes, aponta o dedo acusador
    cam = lerp(-120, 0, eout(seg(t, 0, 0.6)))
    b = [BG(T, "por_do_sol", cam, 1180)]
    brake = seg(t, 0, 0.6)
    x = lerp(230, 540, eout(brake)) if t < 0.6 else 540
    rot = lerp(14, -10, eout(brake)) if t < 0.6 else -10*math.exp(-(t-0.6)*5)*math.cos((t-0.6)*14)
    if t < 0.85:
        fl = math.sin(T*16)
        fig = GW("pisca", x, 1840, 1.35, T, ar=(150, -30+30*fl), al=(150, -30-30*fl), front_arm="both", srot=-30, rot=rot, loud=True)
    else:
        p = ease(seg(t, 1.25, 1.6))
        blink2 = (0.9 <= t < 1.0) or (1.08 <= t < 1.18)
        fig = GW("pisca" if t < 1.25 else "heroico", 540, 1840, 1.35, T, sword="l", al=(10, -25), srot=172, ar=(lerp(5, 100, p), lerp(0, -5, p)),
                 finger="r" if p > 0.5 else None, frot=0, rot=rot, loud=True, **({"closed": True} if blink2 else {}))
    b.append(fig)
    for i in range(3): b.append(puff(lerp(260, 520, i/2), 1840, t-0.12*i, 0.8))
    if t > 0.92: b.append(mark("?", 760, 660, t-0.92, 120, "#FFFFFF", 0.45))
    b.append(mark("!", 860, 680, t-1.55, 150, "#FFE84A", 1.2))
    b.append(caption(T))
    return b, V(zoom=1.0+0.03*t, zc=(540, 1050), shake=6*clamp(1-t/0.7), grade=("warm", 0.15))

def S_N(t, T):   # FILOSOFIA: balança a cabeça devagar, olho fechado em paz, mãos juntas, dois passos lentos (etéreo)
    b = [BG(T, "etereo", lerp(0, 40, t/6.5), 1180, wind=0.6), CC.god_rays(T, 760, 760, "#FFF8D8", 0.16)]
    turn = 0.45*math.sin((t-0.6)*2*math.pi/1.15)*(0.6 < t < 2.9)
    expr = "paz" if 2.6 < t < 3.6 else ("fala" if talk(T, "C") else "sereno")
    kh = ease(seg(t, 3.0, 3.6))
    arms = {"l": AT("l", (188, 560), kh), "r": AT("r", (212, 560), kh)}
    st = seg(t, 3.9, 6.4); ph = st*2*math.pi*1.0
    lift = (max(0, math.sin(ph)), max(0, -math.sin(ph))) if 0 < st < 1 else (0, 0)
    x = 540+lerp(0, 70, st)
    b.append(CY(expr, x, 1890-6*max(lift), 1.32, T, arms=arms, turn=turn, lift=lift))
    b.append(CC.polen(T, 45))
    b.append(caption(T))
    hx, hy = 540+8*math.sin(T*1.1)+4*math.sin(T*2.7), 1000+6*math.sin(T*1.6)
    return b, V(zoom=1.04, zc=(hx, hy), roll=0.6*math.sin(T*0.9), grade=("warm", 0.25))

def S_O(t, T):   # plano aberto: olha ao redor da clareira, a brisa balança o mato
    cam = lerp(-120, 120, ease(t/3.9))
    b = [BG(T, "etereo", cam, 1180, wind=2.0), CC.god_rays(T, 760-cam*0.04, 760, "#FFF8D8", 0.14), CC.folhas(T, 12, "#F0B860")]
    turn = math.sin(t*1.6)
    arms = {"l": AT("l", (188, 560), 1), "r": AT("r", (212, 560), 1)}
    b.append(CY("sereno" if not talk(T, "C") else "fala", 540-cam*0.6, 1640, 0.82, T, arms=arms, turn=turn, gaze=(int(18*turn), -6)))
    b.append(CC.fg_grass(T, "etereo", 2.0, cam))
    b.append(CC.polen(T, 30))
    b.append(caption(T))
    return b, V(zoom=1.0+0.03*t, zc=(540, 1100), grade=("warm", 0.2))

def S_P(t, T):   # a árvore: câmera sobe pelo tronco até a copa
    d, o = OB.arvore(T); L.DEFS.append(d)
    u = ease(t/2.9)
    return [o, caption(T, 1720)], V(zoom=lerp(1.7, 1.25, u), zc=(540, lerp(1500, 560, u)))
def S_Q(t, T):   # a pedra com musgo e a florzinha
    d, o = OB.pedra(T); L.DEFS.append(d)
    return [o, caption(T, 1760)], V(zoom=lerp(1.0, 1.16, ease(t/2.3)), zc=(640, 1450))
def S_R(t, T):   # a montanha majestosa
    d, o = OB.montanha(T); L.DEFS.append(d)
    return [o, caption(T, 1760)], V(zoom=1.12, zc=(lerp(470, 610, ease(t/2.4)), 950))
def S_S(t, T):   # a beleza da vida: campo florido
    d, o = OB.beleza(T); L.DEFS.append(d)
    return [o, caption(T, 1760)], V(zoom=lerp(1.0, 1.12, ease(t/2.1)), zc=(540, 1200))
def S_T(t, T):   # close extremo no olho: reflete a paisagem, sorriso pequeno
    d, o = OB.olho(T, smile=ease(seg(t, 0.8, 2.2))); L.DEFS.append(d)
    return [o, caption(T, 1800)], V(zoom=lerp(1.0, 1.14, ease(t/3.5)), zc=(540, 1000))

def SWORD_GROUND(x=690, y=1856, s=1.35):
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate(82) scale({s*0.95*1.0:.2f})">{espadona(1.0)}</g>'
def S_U(t, T):   # DESABAFO 1: a espada escorrega e cai; ombros despencam; coça a nuca sem jeito (crepúsculo)
    b = [BG(T, "crepusculo", 0, 1180, wind=0.5, k="cc"), CC.fireflies(T)]
    s = 1.35; x, y = 540, 1840
    fall = seg(t, 0.1, 0.55)
    slump = ease(seg(t, 0.3, 0.8))
    if fall < 1:
        hx, hy = L.hand_pt("r", (10, -20), x, y+(806-340)*(1-0.78)*s, s, kind="guerreiro")
        sx_, sy_ = lerp(hx, 690, fall), lerp(hy, 1856, ein(fall)); rr = lerp(175, 82, ein(fall))
        sword_svg = f'<g transform="translate({sx_:.0f},{sy_:.0f}) rotate({rr:.1f}) scale({s*0.95:.2f})">{espadona(1.0)}</g>'
    else:
        sword_svg = SWORD_GROUND()
    scratch = ease(seg(t, 0.9, 1.3))
    ar = (lerp(10, 120, scratch), lerp(-20, 62+6*math.sin(T*14)*(scratch > 0.9), scratch))
    b.append(GW("sem_jeito", x, y, s, T, sword=None, ar=ar, al=(3, 5), sq=1-0.03*slump, cape=0.15, gaze=(-16, 8)))
    b.append(sword_svg)
    b.append(puff(760, 1856, t-0.55, 0.6, "#8A9AB8"))
    b.append(mark("…", 820, 660, t-0.6, 130, "#FFFFFF", 1.5, 0))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.12, ease(t/4.4)), zc=(540, 1050), grade=("cool", 0.35))

def S_V(t, T):   # DESABAFO 2: close, os olhos enchem d'água... lágrimas de anime
    b = [blurred(BG(T, "crepusculo", 0, 1180, k="cc")), CC.fireflies(T, 16)]
    cry = t > 1.0
    b.append(CU("guerreiro", "chorando" if cry else "arrependido", 540, 820, 2.3, T=T,
                cape=0.2, **GM(T, "sob")))
    if cry: b.append(tear_sparkles(540, 840, T, 2.0, 14))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.16, ease(t/3.6)), zc=(540, 860), grade=("cool", 0.3))

def S_W(t, T):   # DESABAFO 3: punhos contra o peito, soluça e cai de joelhos
    b = [BG(T, "crepusculo", 0, 1180, k="cc"), CC.fireflies(T)]
    kn = ease(seg(t, 1.2, 1.55))
    sob = 1-0.03*abs(math.sin(T*6))
    b.append(GW("chorando", 540, 1840, 1.35, T, sword=None, ar=(-10, -104), al=(-10, -104), sq=sob, kneel=kn, cape=0.1, sob=True))
    b.append(SWORD_GROUND())
    if t > 1.45: b.append(puff(540, 1840, t-1.45, 1.0, "#7A8AA8"))
    b.append(tear_sparkles(540, 1840-610*1.35*0.85+121*1.35*kn, T, 1.3, 10))
    b.append(caption(T))
    return b, V(zoom=lerp(1.0, 1.15, ease(t/2.5)), zc=(540, 1150), shake=5*clamp(1-(t-1.5)/0.3) if t > 1.5 else 0, grade=("cool", 0.35))

def S_X(t, T):   # CORTE SECO: close no ciclope, pena + indignação — "Ela deve ser uma—" → PRETO
    b = [blurred(BG(T, "crepusculo", 0, 1180, k="cc"))]
    b.append(CY("pena", 540, 2160, 2.45, T, shadow=False, blink=False))
    b.append(mark("!", 830, 640, t-0.05, 150, "#FFE84A", 1.2))
    b.append(caption(T, 1720))
    fx = V(zoom=lerp(1.06, 1.0, eout(t/0.2)), zc=(540, 860), grade=("cool", 0.2))
    if T >= 65.28: fx["flash"] = -1.0; fx["cap_op"] = 0.0
    return b, fx

CUTS = [0.0, 1.25, 4.45, 6.85, 9.3, 11.5, 13.3, 16.4, 19.6, 22.3, 24.05, 24.9, 25.5, 30.0, 36.5, 40.4, 43.3, 45.6, 48.0, 50.1, 53.6, 58.0, 61.6, 64.1, DUR+0.1]
FNS = [S_A, S_B, S_C, S_D, S_E, S_F, S_G, S_H, S_I, S_J, S_K, S_L, S_M, S_N, S_O, S_P, S_Q, S_R, S_S, S_T, S_U, S_V, S_W, S_X]
def _wrap(f):
    def g(t, T):
        L.DEFS.clear(); L._SIT[0] = 0
        b, fx = f(t, T)
        cap = [x for x in b if isinstance(x, str) and x.startswith('<g class="cap"')]
        b = [x for x in b if x not in cap]
        fx["over"] = cap
        if t < 0.1 and f not in (S_P, S_Q, S_R, S_S, S_T): fx["zoom"] = fx.get("zoom", 1.0)*(1+0.025*(1-t/0.1))   # punch no corte
        return [L.BLR]+list(L.DEFS), b, fx
    return g
SHOTS = [(CUTS[i], CUTS[i+1], _wrap(f)) for i, f in enumerate(FNS)]
