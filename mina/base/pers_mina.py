"""O Homem das Batatas no traço da Mina v2."""
import sys, math
sys.path.insert(0, "/home/claude/relogio"); sys.path.insert(0, "/home/claude/batatas")
from rigr import *          # traz personagens_r (EXPR, char, P, clip, sh, mirror, MTORSO, FTORSO, PANTS, short_front, _sneakers...) e o rig de braços
from personagens_r import _sneakers
from actors import articulate
import toon as TN

# ---------------------------------------------------------------- expressões novas
ANGER = ('<g transform="translate(292,118)"><path d="M-16 -5 Q-5 -5 -5 -16 M5 -16 Q5 -5 16 -5 M16 5 Q5 5 5 16 M-5 16 Q-5 5 -16 5" '
         'stroke="#E8202A" stroke-width="5.5" fill="none" stroke-linecap="round"/></g>')
SHOUT = ('<path d="M176 302 Q200 296 224 302 Q226 336 200 340 Q174 336 176 302Z" fill="#5A1A1A" stroke="#3A0A0A" stroke-width="2.2"/>'
         '<path d="M180 304 Q200 300 220 304 L218 312 Q200 309 182 312Z" fill="#FFFFFF"/><ellipse cx="200" cy="330" rx="12" ry="5" fill="#E07A7A"/>')
SHOUT2 = ('<path d="M180 304 Q200 300 220 304 Q222 326 200 330 Q178 326 180 304Z" fill="#5A1A1A" stroke="#3A0A0A" stroke-width="2.2"/>'
          '<path d="M184 306 Q200 303 216 306 L215 312 Q200 310 185 312Z" fill="#FFFFFF"/>')
FROWN = '<path d="M186 318 Q200 308 214 318" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
SMIRK = '<path d="M184 312 Q202 324 220 304" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M216 306 L222 302" stroke="#7A3A30" stroke-width="2"/>'
GRIN = ('<path d="M170 304 Q200 334 230 304 Q200 314 170 304Z" fill="#FFFFFF" stroke="#3A1218" stroke-width="2"/>'
        '<path d="M185 309 L186 318 M200 311 L200 322 M215 309 L214 318" stroke="#9A8A8A" stroke-width="1.2"/>')
XEYES = "".join(f'<ellipse cx="{cx}" cy="256" rx="40" ry="44" fill="SKIN"/><path d="M{cx-22} 236 L{cx+22} 278 M{cx+22} 236 L{cx-22} 278" stroke="#2A1620" stroke-width="7" stroke-linecap="round"/>' for cx in (150, 250))
EXPR.update({
    "irritado": {"lid": 4, "brow_tilt": -10, "brow_dy": 6, "mouth": FROWN},
    "furioso": {"lid": 1, "brow_tilt": -15, "brow_dy": 8, "pup": 0.26, "iris_s": 0.8, "mouth": SHOUT, "top_extra": [ANGER]},
    "furioso2": {"lid": 1, "brow_tilt": -15, "brow_dy": 8, "pup": 0.26, "iris_s": 0.8, "mouth": SHOUT2, "top_extra": [ANGER]},
    "bravo": {"lid": 3, "brow_tilt": -13, "brow_dy": 7, "mouth": FROWN, "top_extra": [ANGER]},
    "sly": {"lid": 10, "brow_tilt": 4, "brow_dy": -2, "mouth": SMIRK},
    "falso": {"closed": True, "brow_tilt": -4, "mouth": GRIN, "marks": ["sweat2"]},
    "contente": {"closed": True, "mouth": EXPR["feliz"]["mouth"]},
    "nocaute": {"mouth": EXPR["nervoso"]["mouth"]},
    "cochicho": {"lid": 10, "brow_tilt": -5, "pup": 0.6, "mouth": SMIRK},
    "desconfiado": {"lid": 10, "brow_tilt": -8, "mouth": '<path d="M190 316 Q204 312 214 308" stroke="#7A3A30" stroke-width="2.4" fill="none" stroke-linecap="round"/>'},
})
for b_ in ("preocupada", ):
    EXPR[b_] = dict(EXPR["nervoso"]); EXPR[b_]["mouth"] = EXPR["gritando"]["mouth"]; EXPR[b_]["brow_tilt"] = 8

# ---------------------------------------------------------------- HOMEM DE MOLETOM VERMELHO (careca)
MAN_SK = ("#F0C29E", "#A0704E", "#DCA27E")
def careca(expr="irritado", **kw):
    RA, RB, RL = "#D8262E", "#A81820", "#4A0608"
    def upper():
        T = MTORSO
        o = P(T, RA, RL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", RB, 0.7))
        o += P("M142 372 Q200 338 258 372 Q248 384 200 380 Q152 384 142 372Z", RB, RL, 2)   # capuz no pescoço
        o += '<path d="M188 380 L186 430 M212 380 L214 430" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round"/><circle cx="186" cy="432" r="3" fill="#FFF"/><circle cx="214" cy="432" r="3" fill="#FFF"/>'
        o += P("M160 444 L240 444 L248 484 L152 484Z", RB, RL, 1.8)   # bolso canguru
        o += P("M146 486 L254 486 L254 500 L146 500Z", RB, RL, 1.6)
        return o
    def lower():
        J, JD = "#DCD4C2", "#8A8270"
        return P(PANTS, J, JD)+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#C4BCA8"))
    C = dict(sk=MAN_SK[0], skL=MAN_SK[1], skS=MAN_SK[2], hairL=MAN_SK[1], hairS=MAN_SK[2], hairg=(MAN_SK[0], MAN_SK[2], MAN_SK[0]),
             irisg=("#1A100A", "#5A3A22", "#8A6A46"), iris=("#140A04",), blush="#E8A090", browc="#3A2414", brow_w=4.4,
             lash_t=0.4, flick=0.2, lashc="#1A100A", eye_s=0.84, ears=True, front="M200 60 L200 60Z", legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#2A2A30", "#0A0A10", "#4A4A52"), sleeve=(RA, RL, RB), cuff=(RB, RL), body_s=(1.08, 1.04),
             shine='<path d="M146 118 Q172 96 208 94 L204 106 Q176 110 154 126Z" fill="#FFFFFF" opacity="0.45"/>',
             hair_lines=['<path d="M128 214 Q200 250 272 214" stroke="#C89070" stroke-width="1.4" fill="none" opacity="0.0"/>'])
    C = apply_expr(C, expr, kw)
    if expr == "nocaute":
        C["face_extra"] = list(C.get("face_extra", []))+[XEYES.replace("SKIN", MAN_SK[0])]
    return char(C)

# ---------------------------------------------------------------- ATENDENTE
ATT_SK = ("#F8DCC6", "#B48068", "#ECC0A6")
def atendente(expr="preocupada", **kw):
    UA, UB, UL = "#E0242C", "#B0141C", "#4A0608"
    def upper():
        T = FTORSO
        o = P(T, UA, UL)+clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", UB))
        o += P("M176 362 L200 396 L224 362 L214 358 L200 380 L186 358Z", "#FFD21E", "#7A5A00", 1.6)
        o += P("M134 432 L266 432 L266 446 L134 446Z", "#FFD21E", "#7A5A00", 1.4)
        o += P("M214 404 L246 404 L246 422 L214 422Z", "#FFFFFF", "#7A7A7A", 1.2)+'<path d="M219 413 L240 413" stroke="#9A9A9A" stroke-width="1.6"/>'
        return o
    def lower():
        return P(PANTS, "#7A1A1E", "#3A0608")+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#5A1014"))
    front = ("M300 236 C318 176 316 126 294 96 C268 58 232 44 200 44 C168 44 132 58 106 96 C84 126 82 176 100 236 "
             "C104 200 116 166 138 150 C150 172 176 176 196 160 C214 176 248 176 264 150 C286 168 296 200 300 236Z")
    back = "M88 150 C80 84 134 40 200 40 C266 40 320 84 312 150 C318 200 316 240 306 262 L94 262 C84 240 82 200 88 150Z"
    buns = [P("M70 70 C56 30 96 6 126 20 C150 34 146 72 120 86 C100 96 78 90 70 70Z", "HAIR", "#3A2010"),
            P(mirror("M70 70 C56 30 96 6 126 20 C150 34 146 72 120 86 C100 96 78 90 70 70Z"), "HAIR", "#3A2010")]
    visor = ('<path d="M92 132 Q200 92 308 132 L304 150 Q200 112 96 150Z" fill="#E0242C" stroke="#4A0608" stroke-width="2.4"/>'
             '<path d="M120 146 Q200 118 280 146 Q300 172 200 168 Q100 172 120 146Z" fill="#C0141C" stroke="#4A0608" stroke-width="2.4"/>'
             '<circle cx="200" cy="116" r="9" fill="#FFD21E" stroke="#7A5A00" stroke-width="1.6"/>')
    C = dict(sk=ATT_SK[0], skL=ATT_SK[1], skS=ATT_SK[2], hairL="#3A2010", hairS="#5A3418", hairg=("#9A6234", "#5A3418", "#7A4A26"),
             irisg=("#2A1606", "#7A4A1E", "#C8925A"), iris=("#1A0E04",), blush="#F2989A", browc="#3A2010", brow_w=2.8,
             lash_t=1.0, flick=0.7, lashc="#1A0E04", eye_s=0.88, ears=True, back=back, back_bot=262, front=front, legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#2A2A30", "#0A0A10", "#4A4A52"), sleeve=(UA, UL, UB), cuff=("#FFD21E", "#7A5A00"),
             back_extra=buns, top_extra=[visor])
    C = apply_expr(C, expr, kw)
    C["top_extra"] = [visor]+[x for x in C["top_extra"] if x != visor]
    return char(C)

# ---------------------------------------------------------------- POLICIAIS
COP_SK = {"cop1": ("#8A5A3A", "#3A2010", "#704428"), "cop2": ("#F2C8A8", "#A87A5E", "#E0AC8C")}
def policial(kind="cop1", expr="serio", **kw):
    NA, NB, NL = "#1E2A4A", "#121C36", "#05080F"
    sk = COP_SK[kind]
    def upper():
        T = MTORSO
        o = P(T, NA, NL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", NB))
        o += P("M176 362 L200 392 L224 362 L212 358 L200 376 L188 358Z", "#2E3E6A", NL, 1.6)
        o += '<path d="M200 392 L200 488" stroke="#0A1022" stroke-width="1.6"/>'+"".join(f'<circle cx="206" cy="{y}" r="2.6" fill="#C8B060"/>' for y in (410, 440, 468))
        o += P("M152 404 L180 404 L180 426 L152 426Z", "#2E3E6A", NL, 1.4)+P("M222 404 L250 404 L250 426 L222 426Z", "#2E3E6A", NL, 1.4)
        o += '<path d="M232 388 l7 -6 l7 6 l-2 12 l-5 4 l-5 -4Z" fill="#FFD21E" stroke="#7A5A00" stroke-width="1.4"/>'
        o += P("M146 484 L254 484 L254 498 L146 498Z", "#0A0A10", NL, 1.4)+'<rect x="192" y="485" width="16" height="12" fill="#C8B060" stroke="#5A4A10" stroke-width="1"/>'
        return o
    def lower():
        return P(PANTS, NA, NL)+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", NB))
    beret = ('<path d="M84 150 C66 70 170 20 260 40 C326 54 336 110 318 140 L300 150 Q200 118 96 154Z" fill="#2B4DB0" stroke="#0E1E50" stroke-width="2.6"/>'
             '<path d="M92 150 Q200 112 306 142 L306 156 Q200 126 94 164Z" fill="#1E3680" stroke="#0E1E50" stroke-width="2.2"/>'
             '<path d="M128 104 l6 -14 l6 14 l15 2 l-11 10 l3 15 l-13 -7 l-13 7 l3 -15 l-11 -10Z" fill="#FFD21E" stroke="#7A5A00" stroke-width="1.6"/>')
    front = short_front([(104, 228), (118, 196), (140, 214), (160, 190), (180, 210), (200, 190), (222, 210), (244, 192), (262, 214), (284, 196), (296, 228)])
    hairc = ("#1A120C", "#2A1E16") if kind == "cop1" else ("#6A4A2A", "#4A321C")
    mustache = ['<path d="M178 300 Q190 292 200 298 Q210 292 222 300 Q212 306 200 302 Q188 306 178 300Z" fill="#1A0E08"/>'] if kind == "cop1" else []
    stub = [] if kind == "cop1" else ['<path d="M150 300 Q200 350 250 300 Q240 344 200 352 Q160 344 150 300Z" fill="#B88A6A" opacity="0.25"/>']
    C = dict(sk=sk[0], skL=sk[1], skS=sk[2], hairL=hairc[0], hairS=hairc[1], hairg=(hairc[1], hairc[0], hairc[1]),
             irisg=("#140A04", "#4A2E16", "#7A5A36"), iris=("#0E0602",), blush="#C88070" if kind == "cop1" else "#E8A090", browc="#140A04", brow_w=4.0,
             lash_t=0.4, flick=0.2, lashc="#140A04", eye_s=0.82, ears=True, front=front, legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#111116", "#000000", "#2A2A30"), sleeve=(NA, NL, NB), cuff=(NB, NL), body_s=(1.08, 1.06),
             face_extra=mustache+stub)
    C = apply_expr(C, expr, kw)
    C["top_extra"] = [beret]+list(C.get("top_extra", []))
    return char(C)

# ---------------------------------------------------------------- braços e objetos na mão
SLEEVES = {"man": (("#D8262E", "#4A0608", "#A81820"), ("#A81820", "#4A0608"), MAN_SK),
           "att": (("#E0242C", "#4A0608", "#B0141C"), ("#FFD21E", "#7A5A00"), ATT_SK),
           "cop1": (("#1E2A4A", "#05080F", "#121C36"), ("#121C36", "#05080F"), COP_SK["cop1"]),
           "cop2": (("#1E2A4A", "#05080F", "#121C36"), ("#121C36", "#05080F"), COP_SK["cop2"])}
def held(svg, s=0.2, dx=0, dy=0, rot=0, behind=False):
    def h(F, ang):
        return f'<g transform="rotate({-ang:.1f} {F[0]:.1f} {F[1]:.1f}) translate({F[0]+dx:.1f},{F[1]+dy:.1f}) rotate({rot}) scale({s})">{svg}</g>'
    return h
def pose(kind, ar=(5, 0), al=(5, 0), hr=None, hl=None):
    sl, cf, sk = SLEEVES[kind]
    return pose_for(sl, cf, sk, ar=ar, al=al, held_r=hr, held_l=hl)
FN = {"man": careca, "att": atendente, "cop1": lambda e, **k: policial("cop1", e, **k), "cop2": lambda e, **k: policial("cop2", e, **k)}
def figure(kind, expr, ar=(5, 0), al=(5, 0), hr=None, hl=None, run=None, walkph=None, **kw):
    """devolve (defs, body) na caixa 400×~810 (pés em y≈806)."""
    d, b = FN[kind](expr, pose=pose(kind, ar, al, hr, hl), **kw)
    if run is not None: b = run_art(b, 1.06, run[0], run[1])
    elif walkph is not None: b = articulate(b, 1.0, 1.06, walkph, False, None)
    return d, b
def at(body, x, y, s, rot=0.0, flip=False, sy=1.0):
    """coloca o corpo com os pés em (x,y); sy = respiração/squash."""
    f = " translate(400,0) scale(-1,1)" if flip else ""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.4f},{s*sy:.4f}) translate(-200,-806){f}">{body}</g>'
def face_only(kind, expr, **kw):
    d, b = FN[kind](expr, **kw)
    return d, b
