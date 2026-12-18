"""A Última Ligação — Filho (adulto e criança) e Mãe, traço Mina v2 com contorno forte."""
import sys, math
sys.path.insert(0, "/home/claude/batatas"); sys.path.insert(0, "/home/claude/relogio"); sys.path.insert(0, "/home/claude/pombos")
from pers_mina import *
from pers_mina import FN, SLEEVES
from personagens_r import _sneakers
from pers_p import outline_filter

# ---------------------------------------------------------------- expressões
TEAR_L = '<path d="M122 290 Q116 312 124 322 Q132 312 126 290Z" fill="#9AD8F0" stroke="#4A8AB0" stroke-width="1.3"/>'
TEAR_R = '<path d="M278 290 Q272 312 280 322 Q288 312 282 290Z" fill="#9AD8F0" stroke="#4A8AB0" stroke-width="1.3"/>'
STREAM = '<path d="M126 290 Q123 306 127 318" stroke="#9AD8F0" stroke-width="5" fill="none" opacity="0.85" stroke-linecap="round"/><path d="M274 290 Q277 306 273 318" stroke="#9AD8F0" stroke-width="5" fill="none" opacity="0.85" stroke-linecap="round"/><path d="M130 334 Q125 346 131 352 Q137 346 132 334Z" fill="#9AD8F0" stroke="#4A8AB0" stroke-width="1.3"/><path d="M270 338 Q265 350 271 356 Q277 350 272 338Z" fill="#9AD8F0" stroke="#4A8AB0" stroke-width="1.3"/>'
WET = '<path d="M118 282 Q150 290 182 282" stroke="#9AD8F0" stroke-width="3" fill="none" opacity="0.7"/><path d="M218 282 Q250 290 282 282" stroke="#9AD8F0" stroke-width="3" fill="none" opacity="0.7"/>'
FLAT = '<path d="M188 316 L212 316" stroke="#7A3A30" stroke-width="2.6" stroke-linecap="round"/>'
TIGHT = '<path d="M186 318 Q200 312 214 318" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
SOB = '<path d="M184 320 Q200 304 216 320 Q210 330 200 330 Q190 330 184 320Z" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="2"/>'
SOFT = '<path d="M186 310 Q200 322 214 310" stroke="#9A4A50" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
EXPR.update({
    "concentrado": {"lid": 7, "brow_tilt": -6, "brow_dy": 3, "gaze": (0, 8), "mouth": FLAT},
    "revira": {"lid": 4, "brow_tilt": 4, "brow_dy": -2, "gaze": (6, -16), "mouth": '<path d="M186 316 Q200 312 214 318" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'},
    "impaciente": {"lid": 6, "brow_tilt": -10, "brow_dy": 5, "mouth": TIGHT, "marks": ["sigh"]},
    "hesitante": {"lid": 3, "brow_tilt": 8, "brow_dy": -2, "gaze": (0, 10), "mouth": FLAT, "marks": ["sweat2"]},
    "chorando": {"closed": True, "brow_tilt": 12, "brow_dy": -4, "mouth": SOB, "face_extra": [STREAM, TEAR_L, TEAR_R]},
    "arrependido": {"lid": 10, "brow_tilt": 12, "brow_dy": -3, "gaze": (0, 8), "mouth": TIGHT, "face_extra": [WET, TEAR_L]},
    "lacrimejando": {"lid": 4, "brow_tilt": 11, "brow_dy": -3, "gaze": (0, 6), "mouth": TIGHT, "face_extra": [WET, TEAR_L, TEAR_R]},
    "carinhosa": {"closed": True, "brow_tilt": 4, "mouth": SOFT},
    "sorriso_triste": {"lid": 8, "brow_tilt": 9, "brow_dy": -2, "gaze": (0, 6), "mouth": SOFT},
    "falando_mae": {"lid": 3, "brow_tilt": 5, "mouth": '<path d="M188 310 Q200 302 212 310 Q208 324 200 324 Q192 324 188 310Z" fill="#8A3A3A" stroke="#4A1A1A" stroke-width="2"/>'},
    "rindo": {"closed": True, "mouth": '<path d="M180 304 Q200 336 220 304 Q200 312 180 304Z" fill="#8A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M190 318 Q200 326 210 318" fill="#E07A7A"/>', "marks": ["joy"]},
})

# ---------------------------------------------------------------- FILHO (28)
FS = ("#F2C6A2", "#9A6A4C", "#DEA684")
HAIR_F = ("#5A3A22", "#2E1C10", "#4A2E1A")
def _filho_front():
    return short_front([(96, 230), (106, 184), (124, 206), (138, 158), (160, 196), (182, 148), (204, 190), (226, 150), (248, 192), (268, 158), (284, 200), (304, 230)])
def filho(expr="neutro", **kw):
    BA, BB, BL = "#3A7AD8", "#2A5AAA", "#0E2A5A"
    def upper():
        T = MTORSO
        o = P(T, BA, BL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", BB, 0.75))
        o += P("M172 360 Q200 384 228 360 L222 354 Q200 372 178 354Z", BB, BL, 1.6)   # gola careca
        o += P("M150 476 L250 476 L250 500 L150 500Z", "#22283A", "#0A0C14", 1.4)   # cós da calça aparecendo
        return o
    def lower():
        return P(PANTS, "#2A3042", "#0A0C14")+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#1E2232"))
    C = dict(sk=FS[0], skL=FS[1], skS=FS[2], hairL="#1E120A", hairS=HAIR_F[1], hairg=HAIR_F,
             irisg=("#1A100A", "#4A3220", "#8A6A46"), iris=("#140A04",), blush="#E89A86", browc="#2A1A0E", brow_w=4.0,
             lash_t=0.5, flick=0.3, lashc="#1A100A", eye_s=0.9, ears=True, front=_filho_front(), legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#F2F2F2", "#5A5A5A", "#C8C8C8"), sleeve=(BA, BL, BB), cuff=(BB, BL), body_s=(1.05, 0.96))
    C = apply_expr(C, expr, kw)
    return char(C)

def filho_crianca(expr="sorriso", **kw):
    BA, BB, BL = "#3A7AD8", "#2A5AAA", "#0E2A5A"
    def upper():
        T = FTORSO
        o = P(T, BA, BL)+clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", BB, 0.7))
        o += P("M176 360 Q200 380 224 360 L218 354 Q200 370 182 354Z", BB, BL, 1.6)
        o += '<path d="M150 410 L250 410 M150 440 L250 440" stroke="#FFFFFF" stroke-width="6" opacity="0.9"/>'   # listras
        return o
    def lower():
        sh_ = "M150 486 L250 486 L256 600 L208 600 L200 540 L192 600 L144 600Z"
        return P(sh_, "#E8A040", "#6A4410")
    C = dict(sk=FS[0], skL=FS[1], skS=FS[2], hairL="#1E120A", hairS=HAIR_F[1], hairg=HAIR_F,
             irisg=("#1A100A", "#4A3220", "#8A6A46"), iris=("#140A04",), blush="#F0A08E", browc="#2A1A0E", brow_w=3.4,
             lash_t=0.7, flick=0.4, lashc="#1A100A", eye_s=1.0, ears=True, front=_filho_front(), legs="skin",
             socks=("#FFFFFF", "#9A9A9A", "#E0E0E0"), upper=upper, lower=lower, shoes=lambda: _sneakers("#E8434A", "#5A0A10", "#FF8A8A"),
             sleeve=(BA, BL, BB), cuff=(BB, BL), body_s=(0.86, 0.66))
    C = apply_expr(C, expr, kw)
    return char(C)

# ---------------------------------------------------------------- MÃE (60)
MS = ("#F4D0B6", "#A87A60", "#E2B49A")
HAIR_M = ("#D8D8DE", "#9A9AA6", "#BCBCC6")
def mae(expr="carinhosa", **kw):
    PA, PB, PL = "#F2A0B8", "#D87A98", "#6A2A40"
    def upper():
        T = FTORSO
        o = P(T, PA, PL)+clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", PB, 0.7))
        o += P("M172 360 Q186 384 200 386 Q214 384 228 360 L236 366 Q220 400 200 402 Q180 400 164 366Z", "#FFFFFF", "#9A8A90", 1.6)   # gola branca
        o += "".join(f'<circle cx="200" cy="{y}" r="3.4" fill="#FFFFFF" stroke="#9A8A90" stroke-width="1"/>' for y in (414, 438, 462))
        o += "".join(f'<circle cx="{200+40*math.cos(a):.1f}" cy="{356+26*math.sin(a):.1f}" r="3.2" fill="#FFF8F0" stroke="#B8A8A0" stroke-width="0.8"/>' for a in [math.radians(20+i*14) for i in range(11)])   # colar de pérolas
        return o
    def lower():
        sk = "M150 486 L250 486 C258 560 266 640 270 700 Q200 714 130 700 C134 640 142 560 150 486Z"
        return P(sk, "#7A6AA8", "#2A1E4A")+clip(sk, sh("M120 480 L170 480 L160 720 L120 720Z", "#5E4E8A"))+'<path d="M140 690 Q200 702 260 690" stroke="#5E4E8A" stroke-width="3" fill="none"/>'
    def shoes():
        L = "M162 764 C150 768 142 780 144 790 C146 800 160 802 180 801 C194 800 198 794 197 786 C196 776 194 768 190 764Z"
        return pair(L, "#8A5A3A", "#3A2010")
    front = ("M302 230 C316 170 306 120 280 92 C252 62 226 52 200 52 C174 52 148 62 120 92 C94 120 84 170 98 230 "
             "C108 186 130 150 170 136 C186 150 214 150 230 136 C270 150 292 186 302 230Z")
    back = "M88 170 C80 96 132 48 200 48 C268 48 320 96 312 170 C318 210 316 240 306 262 L94 262 C84 240 82 210 88 170Z"
    bun = [P("M150 20 C150 -26 250 -26 250 20 C250 54 150 54 150 20Z", "HAIR", "#6A6A76"), '<path d="M168 6 Q200 -14 232 6" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.6"/>']
    wrinkles = ('<path d="M104 262 L92 256 M104 270 L92 272 M296 262 L308 256 M296 270 L308 272" stroke="#B88A70" stroke-width="1.8" stroke-linecap="round"/>'
                '<path d="M168 300 Q162 312 170 322 M232 300 Q238 312 230 322" stroke="#C89A80" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    earrings = '<circle cx="98" cy="292" r="5" fill="#FFF8F0" stroke="#B8A8A0" stroke-width="1"/><circle cx="302" cy="292" r="5" fill="#FFF8F0" stroke="#B8A8A0" stroke-width="1"/>'
    C = dict(sk=MS[0], skL=MS[1], skS=MS[2], hairL="#6A6A76", hairS=HAIR_M[1], hairg=HAIR_M,
             irisg=("#2A1A10", "#6A4A30", "#A88A66"), iris=("#1A0E06",), blush="#F0A0A8", browc="#8A8A96", brow_w=2.8,
             lash_t=0.8, flick=0.5, lashc="#3A2A20", eye_s=0.84, ears=True, back=back, back_bot=262, front=front, legs="skin",
             socks=("#E8C8B0", "#A88A78", "#D8B4A0"), upper=upper, lower=lower, shoes=shoes, sleeve=(PA, PL, PB), cuff=(PB, PL),
             back_extra=bun, face_extra=[wrinkles, earrings], body_s=(1.02, 0.94))
    C = apply_expr(C, expr, kw)
    return char(C)

FN["filho"] = filho; FN["crianca"] = filho_crianca; FN["mae"] = mae
SLEEVES["filho"] = (("#3A7AD8", "#0E2A5A", "#2A5AAA"), ("#2A5AAA", "#0E2A5A"), FS)
SLEEVES["crianca"] = SLEEVES["filho"]
SLEEVES["mae"] = (("#F2A0B8", "#6A2A40", "#D87A98"), ("#D87A98", "#6A2A40"), MS)

# ---------------------------------------------------------------- objetos
def celular(screen="chamada", t=0.0, s=1.0, nome="Mãe", heart=True):
    """smartphone 120×240 centrado em (0,0)."""
    o = f'<g transform="scale({s})"><rect x="-62" y="-122" width="124" height="244" rx="20" fill="#1E1E28" stroke="#111" stroke-width="6"/>'
    bgc = {"chamada": "#2A3A5A", "recusada": "#5A2A2A", "perdida": "#2A2A34", "desconhecido": "#2A3A5A", "voz": "#F4F4F8", "off": "#0A0A10"}[screen]
    o += f'<rect x="-54" y="-110" width="108" height="220" rx="12" fill="{bgc}"/><rect x="-16" y="-116" width="32" height="6" rx="3" fill="#111"/>'
    if screen in ("chamada", "desconhecido", "recusada"):
        o += f'<circle cx="0" cy="-50" r="26" fill="{"#F2A0B8" if screen != "desconhecido" else "#8A8AA0"}" stroke="#FFF" stroke-width="3"/>'
        if screen != "desconhecido":
            o += '<circle cx="0" cy="-56" r="10" fill="#F4D0B6"/><path d="M-16 -36 Q0 -52 16 -36Z" fill="#F4D0B6"/><path d="M-11 -64 Q0 -74 11 -64" stroke="#C8C8D0" stroke-width="5" fill="none"/>'
        else:
            o += '<text x="0" y="-40" text-anchor="middle" font-family="Anton" font-size="34" fill="#FFF">?</text>'
        lab = nome if screen != "desconhecido" else "(11) 9 ****-****"
        o += f'<text x="0" y="0" text-anchor="middle" font-family="Archivo Black" font-size="{20 if screen != "desconhecido" else 11}" fill="#FFF">{lab}</text>'
        if heart and screen != "desconhecido": o += '<path d="M0 20 C-6 12 -16 14 -16 22 C-16 30 -6 34 0 40 C6 34 16 30 16 22 C16 14 6 12 0 20Z" fill="#FF3A5A"/>'
        if screen == "recusada":
            o += '<text x="0" y="38" text-anchor="middle" font-family="Archivo Black" font-size="15" fill="#FFB0B0">RECUSADA</text>'
        else:
            pulse = 1+0.1*math.sin(t*12)
            o += f'<g transform="translate(-28,78) scale({pulse:.2f})"><circle r="16" fill="#E8303A"/><path d="M-8 2 L8 2" stroke="#FFF" stroke-width="4" stroke-linecap="round"/></g>'
            o += f'<g transform="translate(28,78) scale({pulse:.2f})"><circle r="16" fill="#3AC85A"/><path d="M-6 -4 Q0 8 6 -4" stroke="#FFF" stroke-width="3.5" fill="none"/></g>'
    elif screen == "perdida":
        o += '<rect x="-50" y="-92" width="100" height="62" rx="10" fill="#3A3A48"/><circle cx="-40" cy="-72" r="6" fill="#E8303A"/><path d="M-43 -72 L-37 -72" stroke="#FFF" stroke-width="2"/>'
        o += f'<text x="6" y="-68" text-anchor="middle" font-family="Archivo Black" font-size="8.5" fill="#FFF">Chamada perdida</text><text x="0" y="-44" text-anchor="middle" font-family="Archivo Black" font-size="13" fill="#FF8AA0">{nome} ❤</text>'
    elif screen == "voz":
        o += f'<text x="0" y="-80" text-anchor="middle" font-family="Archivo Black" font-size="9" fill="#333">Mensagem de voz</text><text x="0" y="-62" text-anchor="middle" font-family="Archivo Black" font-size="14" fill="#C83A5A">{nome} ❤</text>'
        o += '<rect x="-46" y="-40" width="92" height="44" rx="22" fill="#DDE4F0"/><circle cx="-26" cy="-18" r="14" fill="#3A7AD8"/><path d="M-31 -26 L-19 -18 L-31 -10Z" fill="#FFF"/>'
        for i in range(10):
            h = 6+10*abs(math.sin(i*1.7+t*8))
            o += f'<rect x="{-6+i*5}" y="{-18-h/2:.0f}" width="3" height="{h:.0f}" rx="1.5" fill="#3A7AD8"/>'
        o += '<text x="0" y="30" text-anchor="middle" font-family="Archivo Black" font-size="11" fill="#666">0:04</text>'
    return o+"</g>"

def foto_porta_retrato(s=1.0):
    """porta-retrato com o filho criança (desenhado à parte e encaixado)."""
    return (f'<g transform="scale({s})"><rect x="-110" y="-140" width="220" height="260" rx="10" fill="#C8965A" stroke="#3A2008" stroke-width="7"/>'
            f'<rect x="-88" y="-118" width="176" height="200" fill="#BDE6FF" stroke="#7A5A30" stroke-width="4"/>'
            f'<path d="M-40 120 L-70 170 M40 120 L70 170" stroke="#7A5A30" stroke-width="8"/></g>')
