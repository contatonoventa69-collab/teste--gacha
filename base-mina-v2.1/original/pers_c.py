"""Ogro? Não, Ciclope! — Guerreiro chibi e Ciclope, traço Mina v2 com contorno forte."""
import sys, math
sys.path.insert(0, "/home/claude/ligacao")
from pers_l import *          # FN, SLEEVES, EXPR, char, P, clip, sh, MTORSO, FTORSO, PANTS, pair, apply_expr, figure, at...
from pers_l import FN, SLEEVES
import lshots as L
L.FEET_FIX[0] = True
L.OUTLINE[0] = False   # visual Mina: traço fino na cor de cada peça, sem contorno preto
_chars = sys.modules[char.__module__]
_eye0 = _chars.eye

# ---------------------------------------------------------------- expressões novas
SHOUT_BIG = '<path d="M176 302 Q200 290 224 302 Q222 344 200 346 Q178 344 176 302Z" fill="#7A1A22" stroke="#3A0A0E" stroke-width="2.4"/><path d="M182 334 Q200 324 218 334 Q210 344 200 344 Q190 344 182 334Z" fill="#E8707A"/><path d="M180 304 L220 304 L218 312 L182 312Z" fill="#FFFFFF"/>'
ANGER = '<g transform="translate(290,120)"><path d="M-22 -6 Q-8 -8 -6 -22 M6 -22 Q8 -8 22 -6 M22 6 Q8 8 6 22 M-6 22 Q-8 8 -22 6" stroke="#E8303A" stroke-width="7" fill="none" stroke-linecap="round"/></g>'
EXPR.update({
    "heroico": {"lid": 2, "brow_tilt": -14, "brow_dy": 7, "pup": 0.7, "mouth": SHOUT_BIG, "top_extra": [ANGER]},
    "berrando": {"lid": 0, "brow_tilt": -16, "brow_dy": 8, "pup": 0.5, "iris_s": 0.85, "mouth": SHOUT_BIG, "top_extra": [ANGER]},
    "desdem": {"lid": 8, "brow_tilt": 4, "gaze": (8, -14), "mouth": '<path d="M186 314 Q200 308 216 316" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'},
    "sem_jeito": {"lid": 6, "brow_tilt": 10, "brow_dy": -2, "gaze": (-14, 6), "mouth": '<path d="M188 314 Q196 310 204 314 Q210 318 214 314" stroke="#7A3A30" stroke-width="2.4" fill="none" stroke-linecap="round"/>', "marks": ["sweat2"]},
    "pisca": {"lid": 0, "brow_tilt": 6, "brow_dy": -6, "pup": 0.6, "mouth": '<ellipse cx="200" cy="314" rx="6" ry="8" fill="#6A2A2A"/>'},
    # ciclope
    "c_sereno": {"lid": 9, "brow_tilt": 3, "mouth": '<path d="M180 318 Q200 326 220 318" stroke="#6A3A2A" stroke-width="3" fill="none" stroke-linecap="round"/>'},
    "c_confuso": {"lid": 4, "brow_tilt": 8, "brow_dy": -4, "gaze": (10, 0), "mouth": '<ellipse cx="204" cy="320" rx="9" ry="7" fill="#5A2A22"/>'},
    "c_ofendido": {"lid": 10, "brow_tilt": -10, "brow_dy": 4, "mouth": '<path d="M180 324 Q200 314 220 324" stroke="#6A3A2A" stroke-width="3.4" fill="none" stroke-linecap="round"/>'},
    "c_fala": {"lid": 8, "brow_tilt": 3, "mouth": '<path d="M184 314 Q200 308 216 314 Q212 330 200 330 Q188 330 184 314Z" fill="#5A2A22" stroke="#3A1810" stroke-width="2"/>'},
    "c_paz": {"closed": True, "brow_tilt": 4, "mouth": '<path d="M178 316 Q200 330 222 316" stroke="#6A3A2A" stroke-width="3" fill="none" stroke-linecap="round"/>'},
    "c_curioso": {"lid": 2, "brow_tilt": 10, "brow_dy": -6, "pup": 0.8, "mouth": '<path d="M188 320 Q200 318 212 320" stroke="#6A3A2A" stroke-width="3" fill="none" stroke-linecap="round"/>'},
    "c_pena": {"lid": 0, "brow_tilt": -6, "brow_dy": 2, "pup": 0.75, "mouth": '<path d="M182 312 Q200 304 218 312 Q214 332 200 332 Q186 332 182 312Z" fill="#5A2A22" stroke="#3A1810" stroke-width="2"/>'},
})

# ---------------------------------------------------------------- GUERREIRO (chibi)
GS = ("#F6CDA8", "#A06A48", "#E2AA86")
HAIR_G = ("#FFB648", "#D2601A", "#F08A2A")
def _spikes():
    pts = [(96, 200), (62, 168), (96, 140), (74, 92), (126, 100), (124, 46), (170, 74), (190, 26), (220, 70), (254, 32), (262, 84), (312, 64), (300, 118), (340, 140), (304, 170), (330, 208), (300, 204)]
    d = "M"+" L".join(f"{x} {y}" for x, y in pts)+" Q200 120 92 210Z"
    return [f'<path d="{d}" fill="HAIR" stroke="#A8480E" stroke-width="2" stroke-linejoin="round"/>',
            '<path d="M150 90 L140 60 M222 80 L224 50 M280 96 L298 74" stroke="#FFE0A0" stroke-width="6" opacity="0.55" stroke-linecap="round"/>']
GSPK_DEF = '<linearGradient id="gcape" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E83A3A"/><stop offset="1" stop-color="#A81420"/></linearGradient><linearGradient id="gspk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC860"/><stop offset="1" stop-color="#E06A1E"/></linearGradient>'
def guerreiro(expr="heroico", cape=0.6, **kw):
    """cape = vento na capa (-1..1)."""
    TA, TB, TL = "#3A6AC8", "#2A4A98", "#0E1E4A"
    def upper():
        T = MTORSO
        o = P(T, TA, TL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", TB, 0.75))
        o += P("M150 378 Q200 364 250 378 L246 460 Q200 476 154 460Z", "#C8D4E4", "#2A3446", 2.4)   # peitoral de aço
        o += '<path d="M200 380 L200 466" stroke="#8A9AB2" stroke-width="3"/><path d="M162 392 Q200 384 238 392" stroke="#FFFFFF" stroke-width="5" opacity="0.6" fill="none"/>'
        o += P("M146 470 L254 470 L254 494 L146 494Z", "#7A4A22", "#2A1406", 2)+'<rect x="188" y="468" width="24" height="28" rx="4" fill="#E8C040" stroke="#5A3A00" stroke-width="2"/>'
        for sx in (-1, 1):   # ombreiras
            o += f'<path d="M{200+sx*44} 362 Q{200+sx*92} 352 {200+sx*96} 398 Q{200+sx*70} 404 {200+sx*48} 392Z" fill="#B8C6DA" stroke="#2A3446" stroke-width="2.6"/>'
        o += '<path d="M176 360 Q200 376 224 360 L240 372 Q200 392 160 372Z" fill="#C8202A" stroke="#5A0A10" stroke-width="2"/>'   # gola da capa
        return o
    def lower():
        return P(PANTS, "#5A3A26", "#1E1008")+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#3E281A"))
    def shoes():
        Lb = "M158 730 L196 730 L198 786 C198 800 190 804 176 803 C156 802 144 798 146 786 L156 770Z"
        return pair(Lb, "#6A4228", "#2A1406")+'<path d="M158 742 L196 742 M202 742 L240 742" stroke="#C8A060" stroke-width="5"/>'
    w = 150*cape   # a capa voa para o lado (vento)
    capa = (f'<path d="M150 352 Q{120+w*0.3:.0f} 520 {130+w:.0f} {740-abs(w)*0.5:.0f} Q{200+w*1.1:.0f} {770-abs(w)*0.4:.0f} {270+w*1.2:.0f} {720-abs(w)*0.6:.0f} Q{262+w*0.5:.0f} 520 250 352Z" fill="url(#gcape)" stroke="#7A0A10" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M180 380 Q{170+w*0.5:.0f} 560 {175+w*0.95:.0f} {745-abs(w)*0.45:.0f} M226 380 Q{230+w*0.6:.0f} 560 {232+w*1.1:.0f} {735-abs(w)*0.5:.0f}" stroke="#8A1018" stroke-width="5" fill="none" opacity="0.7"/>')
    C = dict(sk=GS[0], skL=GS[1], skS=GS[2], hairL="#6A2A08", hairS=HAIR_G[1], hairg=HAIR_G,
             irisg=("#0A2A5A", "#2A6AC8", "#8AC8FF"), iris=("#0A1A3A",), blush="#F0907A", browc="#8A3A0A", brow_w=5.0,
             lash_t=0.4, flick=0.2, lashc="#2A1206", eye_s=0.95, ears=True,
             front=short_front([(96, 236), (108, 170), (132, 210), (150, 150), (176, 204), (198, 146), (222, 204), (246, 150), (266, 210), (290, 168), (304, 236)]),
             legs="pants", upper=upper, lower=lower, shoes=shoes, sleeve=("#3A6AC8", "#0E1E4A", "#2A4A98"), cuff=("#B8C6DA", "#2A3446"),
             behind=[f'<g transform="translate(200,340) scale(0.92,0.78) translate(-200,-340)">{capa}</g>'], body_s=(0.92, 0.78))
    C = apply_expr(C, expr, kw)
    d, b = char(C)
    return d+GSPK_DEF, b

# ---------------------------------------------------------------- CICLOPE
CS = ("#D9B48A", "#8A6040", "#C29A70")
HAIR_C = ("#6A4A30", "#2E1C10", "#4A3220")
def _cyc_eye(cx, side, C, k):
    """olho único, grande e simétrico, no centro do rosto."""
    if cx != 150: return ""
    ex, ey, rx, ry = 200, 238, 62, 48
    bt = C.get("brow_tilt", 0); bdy = C.get("brow_dy", 0)
    brow = f'<path d="M{ex-74} {ey-70+bdy+bt*0.6:.0f} Q{ex} {ey-96+bdy-abs(bt)*0.3:.0f} {ex+74} {ey-70+bdy+bt*0.6:.0f}" stroke="{C["browc"]}" stroke-width="{C["brow_w"]*2:.0f}" fill="none" stroke-linecap="round"/>'
    if bt < -3:   # testa franzida: pontas internas descem
        brow = f'<path d="M{ex-74} {ey-82+bdy} Q{ex-30} {ey-86+bdy} {ex} {ey-66+bdy} Q{ex+30} {ey-86+bdy} {ex+74} {ey-82+bdy}" stroke="{C["browc"]}" stroke-width="{C["brow_w"]*2:.0f}" fill="none" stroke-linecap="round"/>'
    if C.get("closed"):
        return brow+f'<path d="M{ex-60} {ey} Q{ex} {ey+30} {ex+60} {ey}" stroke="#2A1A0A" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{ex-50} {ey+14} l-10 10 M{ex+50} {ey+14} l10 10" stroke="#2A1A0A" stroke-width="4"/>'
    c = uid(); lid = C.get("lid", 0)*1.6
    gx, gy = C.get("gaze", (0, 0)); isz = C.get("iris_s", 1); pup = C.get("pup", 1)
    o = f'<clipPath id="{c}"><ellipse cx="{ex}" cy="{ey}" rx="{rx}" ry="{ry}"/></clipPath><ellipse cx="{ex}" cy="{ey}" rx="{rx}" ry="{ry}" fill="#FFFFFF"/><g clip-path="url(#{c})">'
    o += f'<ellipse cx="{ex}" cy="{ey-ry+6}" rx="{rx}" ry="16" fill="#C8B8D8" opacity="0.5"/>'
    ix, iy = ex+gx*1.4, ey+4+gy*1.2
    o += f'<circle cx="{ix}" cy="{iy}" r="{36*isz:.1f}" fill="url(#{k}i)"/><circle cx="{ix}" cy="{iy}" r="{36*isz:.1f}" fill="none" stroke="{C["iris"][0]}" stroke-width="2.4"/>'
    o += f'<circle cx="{ix}" cy="{iy+2}" r="{15*pup:.1f}" fill="#0B0E1A"/><path d="M{ix-24} {iy+14} Q{ix} {iy+34} {ix+24} {iy+14} Q{ix} {iy+24} {ix-24} {iy+14}Z" fill="#FFFFFF" opacity="0.45"/>'
    o += f'<ellipse cx="{ix-12}" cy="{iy-14}" rx="11" ry="13" fill="#FFFFFF"/><circle cx="{ix+14}" cy="{iy+16}" r="5" fill="#FFFFFF"/>'
    if lid: o += f'<rect x="{ex-rx-4}" y="{ey-ry-4}" width="{2*rx+8}" height="{lid+8:.0f}" fill="{C["sk"]}"/><path d="M{ex-rx} {ey-ry+lid+4:.0f} L{ex+rx} {ey-ry+lid+4:.0f}" stroke="#2A1A0A" stroke-width="5"/>'
    o += "</g>"
    o += f'<path d="M{ex-rx-6} {ey-6} Q{ex-rx+4} {ey-ry-8} {ex} {ey-ry-6} Q{ex+rx-4} {ey-ry-8} {ex+rx+6} {ey-6}" stroke="#2A1A0A" stroke-width="8" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M{ex-rx+8} {ey+ry-14} Q{ex} {ey+ry+6} {ex+rx-8} {ey+ry-14}" stroke="#8A6040" stroke-width="3" fill="none"/>'
    return brow+o
def ciclope(expr="c_sereno", **kw):
    TA, TB, TL = "#8A6A44", "#6A4E30", "#2A1A0A"
    def upper():
        T = MTORSO
        o = P(T, TA, TL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", TB, 0.8))
        o += '<path d="M150 410 L176 404 L172 430 L148 434Z" fill="#A8885A" stroke="#2A1A0A" stroke-width="2"/><path d="M152 412 L172 430 M172 408 L150 430" stroke="#5A3A1A" stroke-width="2"/>'   # remendo
        o += '<path d="M228 440 L252 436 L254 458 L230 462Z" fill="#6A8A5A" stroke="#2A1A0A" stroke-width="2"/>'
        o += P("M146 466 L254 466 L254 486 L146 486Z", "#C8A86A", "#5A4020", 2)+'<path d="M196 486 L190 520 M204 486 L212 516" stroke="#C8A86A" stroke-width="6" stroke-linecap="round"/>'   # corda
        o += '<path d="M172 358 Q200 384 228 358" stroke="#2A1A0A" stroke-width="3" fill="none"/>'
        o = P("M158 378 Q166 336 184 322 L216 322 Q234 336 242 378Z", CS[0], CS[1], 2.4)+o   # pescoço/trapézio largo
        return o
    def lower():
        sk_ = "M150 480 L250 480 L262 600 L214 610 L200 560 L186 610 L138 600Z"
        return P(sk_, "#7A5A38", "#2A1A0A")+'<path d="M150 590 L160 604 L170 590 L180 606 M220 606 L232 590 L242 604 L252 590" stroke="#2A1A0A" stroke-width="2" fill="none"/>'
    def shoes():
        Lb = "M156 744 L198 744 L200 790 C200 802 188 806 172 805 C152 804 142 798 146 786Z"
        return pair(Lb, "#7A5A3A", "#2A1A0A")+'<path d="M158 760 L198 772 M158 776 L198 760 M202 772 L242 760 M202 760 L242 776" stroke="#C8A86A" stroke-width="3"/>'
    C = dict(sk=CS[0], skL=CS[1], skS=CS[2], hairL="#2A1A0A", hairS=HAIR_C[1], hairg=HAIR_C,
             irisg=("#0A3A2A", "#2A8A6A", "#9AE0C0"), iris=("#06241A",), blush="#E8907A", browc="#3A2414", brow_w=7.0,
             lash_t=0.3, flick=0.1, lashc="#2A1A0A", eye_s=0.95, ears=True,
             front=short_front([(100, 196), (116, 150), (140, 172), (160, 136), (184, 166), (204, 132), (226, 166), (248, 138), (268, 172), (288, 150), (300, 196)]),
             legs="skin", upper=upper, lower=lower, shoes=shoes, sleeve=(CS[0], CS[1], CS[2]), cuff=("#7A5A3A", "#2A1A0A"),
             body_s=(1.42, 1.22))
    C = apply_expr(C, expr, kw)
    _chars.eye = _cyc_eye
    try: d, b = char(C)
    finally: _chars.eye = _eye0
    return d, b

FN["guerreiro"] = guerreiro; FN["ciclope"] = ciclope
SLEEVES["guerreiro"] = (("#3A6AC8", "#0E1E4A", "#2A4A98"), ("#B8C6DA", "#2A3446"), GS)
SLEEVES["ciclope"] = ((CS[0], CS[1], CS[2]), ("#7A5A3A", "#2A1A0A"), CS)
L.BODY_S["guerreiro"] = (0.92, 0.78); L.BODY_S["ciclope"] = (1.42, 1.22)
L.SITC["guerreiro"] = (("#5A3A26", "#1E1008"), ("#5A3A26", "#1E1008"), ("#6A4228", "#2A1406"))

def espadona(s=1.0, shine=None):
    """espada grande demais (punho em 0,0; lâmina para cima)."""
    o = (f'<g transform="scale({s})"><path d="M-26 -60 L-26 -760 L0 -830 L26 -760 L26 -60Z" fill="#E8EEF6" stroke="#5A6478" stroke-width="3" stroke-linejoin="round"/>'
         '<path d="M0 -80 L0 -780" stroke="#9AA8BE" stroke-width="7"/><path d="M-26 -60 L-26 -760 L0 -830 L0 -60Z" fill="#FFFFFF" opacity="0.35"/>'
         '<path d="M-110 -70 Q0 -40 110 -70 L104 -36 Q0 -10 -104 -36Z" fill="#E8B83A" stroke="#8A6010" stroke-width="3"/><circle cx="0" cy="-50" r="16" fill="#E8303A" stroke="#7A1010" stroke-width="2.5"/>'
         '<rect x="-18" y="-30" width="36" height="120" rx="8" fill="#5A2A12" stroke="#2A1006" stroke-width="2.5"/><path d="M-18 0 L18 10 M-18 30 L18 40 M-18 60 L18 70" stroke="#8A4A22" stroke-width="5"/>'
         '<circle cx="0" cy="104" r="22" fill="#E8B83A" stroke="#8A6010" stroke-width="3"/>')
    if shine is not None:   # clarão percorrendo a lâmina
        y = -100-680*shine
        o += f'<path d="M-24 {y+40:.0f} L24 {y-20:.0f} L24 {y-50:.0f} L-24 {y+10:.0f}Z" fill="#FFFFFF" opacity="0.95"/>'
    return o+"</g>"
