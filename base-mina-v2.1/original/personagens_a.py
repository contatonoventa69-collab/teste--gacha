"""Andar −1 — personagens no estilo aprovado (Mina v2 / Guardiã)."""
import sys, math
sys.path.insert(0, "/home/claude/andar/estilo/v2")
sys.path.insert(0, "/home/claude/guardia")
from chars import P, clip, sh, mirror, uid, char, lock_curve
from tribos import MTORSO, FTORSO, PANTS, pair, plaid
import personagens as PG          # EXPR, MARKS, yoke, caps, sneakers, TT

EXPR = dict(PG.EXPR)
# expressões próprias deste episódio
EXPR.update(
  cansada=dict(lid=14, brow_tilt=-2, mouth='<path d="M190 314 Q200 316 210 313" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  estranhamento=dict(brow_dyLR=(4, -8), brow_tilt=3, pup=0.9, mouth='<path d="M190 315 Q198 311 210 315" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  medo=dict(marks=["sweat"], pup=0.42, iris_s=0.8, brow_tilt=-6, brow_dy=-8,
            mouth='<path d="M190 312 Q200 306 210 312 Q206 324 200 324 Q194 324 190 312Z" fill="#6A2A30" stroke="#4A1A20" stroke-width="1.8"/>'),
  panico=dict(marks=["sweat2", "shock"], pup=0.36, iris_s=0.74, brow_tilt=-8, brow_dy=-10,
              mouth='<path d="M184 308 Q200 300 216 308 Q218 328 200 330 Q182 328 184 308Z" fill="#5A1A22" stroke="#3A0A12" stroke-width="2"/><path d="M188 310 Q200 314 212 310" stroke="#FFFFFF" stroke-width="2.6" fill="none"/>'),
  decidida=dict(lid=6, brow_tilt=6, brow_dy=2, mouth='<path d="M190 314 L210 313" stroke="#9A4A50" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  alivio=dict(lid=12, brow_tilt=-5, marks=["sigh"], mouth='<path d="M188 311 Q200 320 212 311" stroke="#9A4A50" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  choque=dict(pup=0.3, iris_s=0.7, brow_dy=-6, brow_tilt=-3,
              mouth='<ellipse cx="200" cy="316" rx="6" ry="7" fill="#5A1A22" stroke="#3A0A12" stroke-width="1.8"/>'),
  sorriso_largo=dict(pup=0.32, iris_s=0.78, lid=0, brow_dy=-2,
              mouth='<path d="M166 302 Q200 336 234 302 Q200 318 166 302Z" fill="#6A2A30" stroke="#3A1218" stroke-width="2"/><path d="M172 305 Q200 318 228 305" stroke="#FFFFFF" stroke-width="3" fill="none"/>'),
  tranquila=dict(lid=6, brow_dy=-1, mouth='<path d="M188 311 Q200 319 212 311" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  testa_franzida=dict(lid=8, brow_tilt=7, brow_dy=4, mouth='<path d="M190 316 Q200 312 210 316" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  pena=dict(lid=16, brow_tilt=-7, brow_dy=3, mouth='<path d="M190 316 Q200 313 210 316" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  indiferente=dict(lid=20, gaze=(0, 8), mouth=''),
)

def closed_eyes(C):
    s = C.get("eye_s", 1.0); o = ""
    for cx in (150, 250):
        o += f'<ellipse cx="{cx}" cy="256" rx="{38*s}" ry="{42*s}" fill="{C["sk"]}"/>'
        o += f'<path d="M{cx-26*s} 262 Q{cx} {262+12*s} {cx+26*s} 262" stroke="#2A1620" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return o

def apply_expr(C, expr, kw):
    C.update(EXPR[expr]); C.update(kw)
    extra = list(C.get("face_extra", []))
    if C.get("closed"): extra = [closed_eyes(C)] + extra
    es = C.get("eye_s", 1.0)
    tops = list(C.get("top_extra", []))
    for m in C.pop("marks", []):
        (extra if m in PG.FACE_MARKS else tops).append(PG.MARKS[m](es))
    C["face_extra"] = extra; C["top_extra"] = tops
    return C

# ------------------------------------------------------------------ CLARA
CL_SK, CL_SKL, CL_SKS = "#FCE3D2", "#C99A88", "#F0C6B4"
OUTER = "M300 236 C318 176 316 126 294 96 C268 58 232 44 200 44 C168 44 132 58 106 96 C84 126 82 176 100 236 "
def clara_front():
    pts = [(100, 232), (122, 214), (146, 222), (170, 212), (196, 222), (222, 212), (248, 222), (274, 212), (300, 232)]
    return OUTER + "Q100 220 " + f"{pts[0][0]} {pts[0][1]} " + lock_curve(pts) + "Q300 220 300 236Z"
CL_BACK = "M84 160 C76 84 132 36 200 36 C268 36 324 84 316 160 C322 230 324 300 318 346 Q300 360 282 350 L118 350 Q100 360 82 346 C76 300 78 230 84 160Z"
CL_LOCK = "M92 200 C86 250 90 300 104 342 Q114 352 126 344 C118 300 116 252 120 206Z"
HOODIE = "M160 362 Q200 352 240 362 C262 368 272 384 272 404 C272 440 268 470 264 504 Q200 516 136 504 C132 470 128 440 128 404 C128 384 138 368 160 362Z"
def keychain(x, y, s=1.0, ears=1):
    """coelhinho branco; ears=1 -> sem a orelha direita (dele)."""
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += '<path d="M0 -14 L0 -4" stroke="#C8B060" stroke-width="1.6"/><circle cx="0" cy="-16" r="3" fill="none" stroke="#C8B060" stroke-width="1.6"/>'
    o += P("M6 -2 C10 -16 6 -24 3 -20 C1 -14 2 -8 2 -2Z", "#FFFFFF", "#8E96B0", 1.4)   # orelha esquerda dele (direita da tela)
    if ears == 2: o += P("M-6 -2 C-10 -16 -6 -24 -3 -20 C-1 -14 -2 -8 -2 -2Z", "#FFFFFF", "#8E96B0", 1.4)
    else: o += '<path d="M-2 -3 L-5 -6 L-7 -3" stroke="#B0A0A8" stroke-width="1.2" fill="none"/>'  # toco rasgado
    o += P("M-9 6 C-10 -4 -4 -6 0 -6 C4 -6 10 -4 9 6 C8 14 -8 14 -9 6Z", "#FFFFFF", "#8E96B0", 1.4)
    o += '<circle cx="-3" cy="2" r="1.3" fill="#2A2030"/><circle cx="3" cy="2" r="1.3" fill="#2A2030"/><path d="M-1 5 L1 5" stroke="#E07A8A" stroke-width="1.4"/>'
    return o + '</g>'
def clara_outfit(back=False):
    pk = uid()
    def upper():
        o = P(HOODIE, "url(#CLH)", "#8A5E10") + clip(HOODIE, sh("M120 360 L164 360 L168 520 L120 520Z", "#C98E1F", 0.55) + sh("M120 486 L280 486 L280 520 L120 520Z", "#B07A14", 0.6))
        o += PG.yoke("url(#CLH)", "#8A5E10", "#D9A43A", 348)
        if back: return o
        o += P("M166 356 C170 346 176 342 179 346 Q200 362 221 346 C224 342 230 346 234 356 Q200 380 166 356Z", "#E2B046", "#8A5E10", 2)
        o += '<path d="M190 364 L187 420 M210 364 L213 420" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/><circle cx="187" cy="422" r="3" fill="#FFFFFF"/><circle cx="213" cy="422" r="3" fill="#FFFFFF"/>'
        o += P("M160 446 L240 446 L250 490 L150 490Z", "#E8B848", "#8A5E10", 2)    # bolso canguru
        o += '<path d="M160 446 Q152 468 150 490 M240 446 Q248 468 250 490" stroke="#8A5E10" stroke-width="1.6" fill="none"/>'
        # fone de ouvido no pescoço
        o += '<path d="M168 352 Q200 384 232 352" stroke="#F4F4F8" stroke-width="5" fill="none"/>'
        o += P("M156 340 C146 342 144 362 154 366 C162 368 168 360 168 350 C168 344 162 338 156 340Z", "#FFFFFF", "#8E96B0", 1.8)
        o += P(mirror("M156 340 C146 342 144 362 154 366 C162 368 168 360 168 350 C168 344 162 338 156 340Z"), "#FFFFFF", "#8E96B0", 1.8)
        o += keychain(236, 500, 1.1, 1)
        return o
    def lower():
        sk = "M140 500 L260 500 C268 530 276 556 282 580 Q200 594 118 580 C124 556 132 530 140 500Z"
        o = plaid(pk, "#6B6F7A", "#4A4E58", "#9AA0AA") + P(sk, f"url(#{pk})", "#2E3038") + clip(sk, sh("M110 494 L150 494 L132 600 L110 600Z", "#2E3038", 0.35))
        o += '<path d="M170 506 L160 584 M200 506 L200 588 M230 506 L240 584" stroke="#2E3038" stroke-width="1.5" opacity="0.7"/>'
        return o
    d = ('<defs><linearGradient id="CLH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4CB62"/><stop offset="1" stop-color="#C98E1F"/></linearGradient></defs>')
    hood = P("M150 372 C144 340 172 326 200 330 C228 326 256 340 250 372Z", "#D9A43A", "#8A5E10")
    return dict(upper=upper, lower=lower, shoes=PG.sneakers("#FFFFFF", "#8E96B0", "#E8E8EE"),
                sleeve=("url(#CLH)", "#8A5E10", "#C98E1F"), cuff=("#D9A43A", "#8A5E10"),
                legs=("#2A2630", "#0C0A10"), legS="#18141E", back_extra=[hood], _defs=d)

def clara(expr="neutro", back=False, **kw):
    R = clara_outfit(back)
    C = dict(sk=CL_SK, skL=CL_SKL, skS=CL_SKS, hairL="#0E1024", hairS="#1A1E3A", hairg=("#46549A", "#34407A", "#141830"),
             irisg=("#5A2E06", "#D99A2B", "#FFE2A0"), iris=("#3A1E04",), blush="#F4A0A0", browc="#141830",
             lash_t=1.0, flick=0.9, lashc="#141830", eye_s=0.95, back=CL_BACK, back_bot=350, front=clara_front(),
             body_s=(1.0, 1.0),
             hair_lines=['<path d="M246 52 Q256 120 252 214" stroke="#B79CE8" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.95"/>'
                         '<path d="M240 56 Q248 120 246 210" stroke="#D8C6F6" stroke-width="2" fill="none" opacity="0.8"/>'],
             shine='<path d="M118 96 Q150 70 192 66 L188 78 Q154 82 126 104Z" fill="#9AA8E8" opacity="0.55"/>')
    C.update({k: v for k, v in R.items() if not k.startswith("_")})
    C["back_extra"] = R["back_extra"] + [P(CL_LOCK, "HAIR", "#0E1024"), P(mirror(CL_LOCK), "HAIR", "#0E1024")]
    C["behind"] = [R["_defs"] + '<defs><linearGradient id="CLHAIR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46549A"/><stop offset="0.5" stop-color="#34407A"/><stop offset="1" stop-color="#141830"/></linearGradient></defs>']
    C = apply_expr(C, expr, kw)
    if back:
        hood = (P("M146 352 C132 380 146 430 200 440 C254 430 268 380 254 352 Q200 340 146 352Z", "#D9A43A", "#8A5E10")
                + P("M170 362 C166 390 180 414 200 416 C220 414 234 390 230 362 Q200 354 170 362Z", "#B07A14", "#8A5E10", 1.6))
        cover = (P(CL_BACK, "url(#CLHAIR)", "#0E1024")
                 + '<path d="M140 80 Q130 200 126 330 M200 50 L200 340 M260 80 Q270 200 274 330" stroke="#0E1024" stroke-width="1.6" fill="none" opacity="0.5"/>'
                 + '<path d="M128 100 Q160 72 196 68 L192 80 Q160 86 134 108Z" fill="#9AA8E8" opacity="0.5"/>'
                 + '<path d="M152 52 Q144 120 148 214" stroke="#B79CE8" stroke-width="9" fill="none" stroke-linecap="round"/>')
        C["top_extra"] = [hood, cover]
    return char(C)

# ------------------------------------------------------------------ HELENA
def helena(variant="sete", expr="tranquila", **kw):
    m1 = variant == "menos1"
    SK, SKL, SKS = ("#EEDCD2", "#B09A92", "#DCC4BA") if m1 else ("#F8DCCB", "#C0907C", "#ECC2AC")
    HG = ("#8A6A58", "#6E5446", "#3E2E26") if m1 else ("#A8744C", "#93623F", "#4F2F1C")
    CA, CB, CL = ("#7E806C", "#4E5046", "#2E3028") if m1 else ("#959A5E", "#5B6034", "#3A3E1C")
    front_pts = [(100, 226), (150, 160), (200, 128)]
    front = ("M300 226 C318 170 314 124 292 94 C266 58 232 46 200 46 C168 46 132 58 108 94 C86 124 82 170 100 226 "
             "C104 190 116 158 146 132 C176 146 236 150 270 176 C284 188 294 204 300 226Z")
    back = "M88 150 C80 84 134 40 200 40 C266 40 320 84 312 150 C318 200 316 240 306 262 L94 262 C84 240 82 200 88 150Z"
    bun = P("M150 300 C140 270 168 252 200 256 C232 252 260 270 250 300 C244 322 156 322 150 300Z", "HAIR", HG[2])
    gk = uid()
    def upper():
        T = FTORSO
        o = f'<defs><linearGradient id="{gk}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CA}"/><stop offset="1" stop-color="{CB}"/></linearGradient></defs>'
        o += P(T, f"url(#{gk})", CL) + clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", CB, 0.6))
        o += PG.yoke(f"url(#{gk})", CL, CB, 350)
        o += P("M182 354 L200 400 L218 354 Q200 360 182 354Z", "#F4ECD8" if not m1 else "#DCD6C8", "#A89A78", 1.8)
        o += f'<path d="M200 400 L200 490" stroke="{CL}" stroke-width="1.6"/>'
        bx = 188 if m1 else 212          # botões do lado esquerdo dela (direita da tela); no −1, espelhado
        o += "".join(f'<circle cx="{bx}" cy="{y}" r="3.2" fill="#F0E8D0" stroke="#8A7E60" stroke-width="1"/>' for y in (414, 440, 466))
        return o
    def lower():
        pc = ("#6A5A50", "#2E2620") if m1 else ("#7A4E30", "#3A2414")
        return P(PANTS, pc[0], pc[1]) + clip(PANTS, sh("M140 496 L176 496 L172 780 L140 780Z", pc[1], 0.4))
    def shoes():
        L = "M160 762 C146 766 138 780 140 792 C142 802 158 804 180 803 C194 802 198 796 197 786 C196 774 194 766 190 762Z"
        return pair(L, "#5A3A22", "#2A1A0E") + '<path d="M150 778 Q170 772 188 778 M250 778 Q230 772 212 778" stroke="#C8A070" stroke-width="1.6" fill="none"/>'
    ex = 96 if m1 else 304             # brinco: orelha esquerda dela = direita da tela
    pearl = f'<circle cx="{ex}" cy="282" r="6" fill="#F8F4EC" stroke="#A8A090" stroke-width="1.4"/><circle cx="{ex-2}" cy="280" r="2" fill="#FFFFFF"/>'
    glasses = ('<g fill="none" stroke="#6A3E22" stroke-width="2.6"><circle cx="150" cy="262" r="38"/><circle cx="250" cy="262" r="38"/>'
               '<path d="M188 258 Q200 250 212 258"/></g><path d="M128 238 Q140 230 152 232" stroke="#FFFFFF" stroke-width="3" opacity="0.5" fill="none"/>')
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL=HG[2], hairS=HG[1], hairg=HG,
             irisg=("#4A2808", "#C08A2A", "#F4D49A") if not m1 else ("#3A2A1A", "#8A7A5A", "#C8BCA0"),
             iris=("#3A1E04",), blush="#E8A090" if not m1 else "#C8B0A8", browc=HG[2], brow_w=2.8,
             lash_t=0.9, flick=0.6, lashc="#2A1A10", eye_s=0.82, ears=True, back=back, back_bot=262, front=front,
             back_extra=[bun], upper=upper, lower=lower, shoes=shoes, legs="pants",
             sleeve=(f"url(#{gk})", CL, CB), cuff=(CB, CL),
             hair_lines=[f'<path d="M146 132 Q150 90 176 56 M160 140 Q190 100 240 64 M190 146 Q230 120 280 96" stroke="{HG[2]}" stroke-width="1.4" fill="none" opacity="0.55"/>'],
             shine='<path d="M140 84 Q170 66 196 64 L192 76 Q168 80 146 92Z" fill="#F0D0B0" opacity="0.4"/>',
             face_extra=[pearl, glasses], wrinkle=False)
    if m1:
        C.update(pup=0.35, sclera="#F4F0EA")
    C = apply_expr(C, expr, kw)
    if m1 and expr in ("tranquila", "sorriso_largo"): C["pup"] = 0.32
    return char(C)

# ------------------------------------------------------------------ SEU BENTO
def bento(expr="indiferente", radio=True, **kw):
    SK, SKL, SKS = "#F0C8A8", "#A87858", "#DCAE8C"
    NA, NB, NL = "#2E4278", "#162045", "#0A1028"
    gk = uid()
    def upper():
        T = MTORSO
        o = f'<defs><linearGradient id="{gk}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NA}"/><stop offset="1" stop-color="{NB}"/></linearGradient></defs>'
        o += P(T, f"url(#{gk})", NL) + clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", NB, 0.6))
        o += PG.yoke(f"url(#{gk})", NL, NB, 350)
        o += P("M182 354 L200 396 L218 354 Q200 360 182 354Z", "#F4F4F8", "#9098B0", 1.8)
        o += P("M196 362 L204 362 L208 400 L200 410 L192 400Z", "#8A1E2E", "#4A0A14", 1.6)
        o += "".join(f'<circle cx="200" cy="{y}" r="3.2" fill="#D4A93A" stroke="#7A5A10" stroke-width="1"/>' for y in (424, 452, 480))
        o += P("M226 400 L250 400 L250 414 L226 414Z", "#D4A93A", "#7A5A10", 1.4)     # crachá
        o += f'<path d="M146 494 L254 494" stroke="{NL}" stroke-width="2"/>'
        return o
    def lower():
        return P(PANTS, "#1E2A50", "#0A1028") + clip(PANTS, sh("M140 496 L176 496 L172 780 L140 780Z", "#0A1028", 0.5))
    def shoes():
        L = "M160 762 C146 766 138 780 140 792 C142 802 158 804 180 803 C194 802 198 796 197 786 C196 774 194 766 190 762Z"
        return pair(L, "#1A1A20", "#000000") + '<path d="M150 774 Q160 770 170 772" stroke="#FFFFFF" stroke-width="2" opacity="0.35" fill="none"/>'
    cap = (P("M86 168 C86 92 140 52 200 52 C260 52 314 92 314 168 Q200 150 86 168Z", "#24345E", "#0A1028")
           + P("M80 166 Q200 140 320 166 Q326 186 310 192 Q200 170 90 192 Q74 186 80 166Z", "#162045", "#0A1028")
           + P("M184 92 L216 92 L212 120 L200 128 L188 120Z", "#D4A93A", "#7A5A10", 1.6)
           + '<path d="M110 120 Q150 92 196 86" stroke="#4A62A0" stroke-width="5" fill="none" opacity="0.5"/>')
    side = ("M92 196 C80 214 84 250 96 262 L110 250 C104 230 104 214 108 198Z")
    must = (P("M200 300 C186 290 160 292 150 306 C158 318 176 318 200 310 C224 318 242 318 250 306 C240 292 214 290 200 300Z", "#F4F4F4", "#A8A8B0", 2)
            + '<path d="M170 302 Q184 300 196 306 M230 302 Q216 300 204 306" stroke="#C8C8D0" stroke-width="1.4" fill="none"/>')
    brows = ('<path d="M112 206 Q150 186 186 204 L184 214 Q150 200 116 214Z M288 206 Q250 186 214 204 L216 214 Q250 200 284 214Z" fill="#F4F4F4" stroke="#A8A8B0" stroke-width="1.6"/>')
    wr = f'<path d="M110 236 Q118 232 126 236 M274 236 Q282 232 290 236 M170 168 Q200 160 230 168 M176 180 Q200 174 224 180" stroke="{SKL}" stroke-width="1.6" fill="none" opacity="0.7"/>'
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#A8A8B0", hairS="#D8D8DC", hairg=("#FFFFFF", "#E8E8EC", "#C8C8CE"),
             irisg=("#1A1A1A", "#4A3A2A", "#8A7A6A"), iris=("#1A1A1A",), blush="#E88A70", browc="#F4F4F4", brow_w=0.1,
             lash_t=0.4, flick=0.2, lashc="#3A2A20", eye_s=0.72, ears=True, front="M0 0Z", back=None,
             back_extra=[P(side, "#F0F0F2", "#A8A8B0"), P(mirror(side), "#F0F0F2", "#A8A8B0")],
             upper=upper, lower=lower, shoes=shoes, legs="pants", sleeve=(f"url(#{gk})", NL, NB), cuff=(NB, NL),
             body_s=(1.08, 1.0), wrinkle=True, bags=True,
             mouth='', shine='', face_extra=[must, wr], top_extra=[cap, brows])
    C = apply_expr(C, expr, kw)
    C["face_extra"] = [x for x in C["face_extra"]] ; C["mouth"] = ""
    if radio:
        import poses as PO
        def back(C_): return PO.default_arm(C_, 1)
        def front(C_):
            o = PO.limb((150, 388), (112, 452), 30, NA, NL) + PO.limb((112, 452), (80, 350), 25, NB, NL) + PO.cuff((112, 452), (80, 350), 25, NB, NL)
            o += PO.fist(78, 332, C_, 1.15, False, -8)
            o += (P("M56 262 L90 258 L94 330 L60 334Z", "#1A1A1E", "#000000", 2)
                  + '<path d="M64 262 L60 226" stroke="#1A1A1E" stroke-width="6" stroke-linecap="round"/>'
                  + '<circle cx="82" cy="272" r="4.4" fill="#FF3030"/><circle cx="82" cy="272" r="9" fill="#FF3030" opacity="0.3"/>'
                  + "".join(f'<path d="M64 {y} L86 {y-2}" stroke="#4A4A52" stroke-width="1.8"/>' for y in (290, 298, 306, 314)))
            o += PO.fist(78, 332, C_, 1.15, True, -8)
            return o
        C["pose"] = dict(back=back, front=front)
        d_, b_ = char(C)
        return d_, b_
    return char(C)
