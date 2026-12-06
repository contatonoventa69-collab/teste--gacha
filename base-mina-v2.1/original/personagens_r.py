"""O Relógio que Contava Mortes — personagens no traço Mina v2."""
import sys, math
sys.path.insert(0, "/home/claude/andar2"); sys.path.insert(0, "/home/claude/brasil")
from personagens_a import *
from personagens_b import short_front
import personagens as PG

EXPR.update(
  curioso=dict(brow_dyLR=(-4, 2), pup=0.95, mouth='<path d="M192 314 Q200 318 208 313" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  intrigado=dict(lid=6, brow_dyLR=(4, -7), brow_tilt=3, mouth='<path d="M190 315 Q198 311 210 315" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  desespero=dict(marks=["sweat2"], pup=0.4, iris_s=0.78, brow_tilt=-9, brow_dy=-6,
     mouth='<path d="M186 310 Q200 302 214 310 Q212 326 200 327 Q188 326 186 310Z" fill="#5A1A22" stroke="#3A0A12" stroke-width="2"/>'),
  profissional=dict(lid=4, mouth='<path d="M190 313 Q200 317 210 313" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  triste=dict(lid=10, brow_tilt=-8, brow_dy=2, gaze=(0, 3),
     mouth='<path d="M190 318 Q200 312 210 318" stroke="#9A4A50" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
     face_extra=['<path d="M118 290 Q114 306 120 312 Q126 306 120 290Z" fill="#9AD8F0" stroke="#4A8AB0" stroke-width="1.2" opacity="0.9"/>'
                 '<path d="M118 282 Q150 290 182 282" stroke="#9AD8F0" stroke-width="3" fill="none" opacity="0.7"/><path d="M218 282 Q250 290 282 282" stroke="#9AD8F0" stroke-width="3" fill="none" opacity="0.7"/>']),
  serio=dict(lid=6, mouth='<path d="M190 315 L210 315" stroke="#7A3A30" stroke-width="2.2" stroke-linecap="round"/>'),
)

def _sneakers(col="#F4F4F4", line="#7A7A86", sole="#D8D8E0"):
    L = "M160 760 C146 764 136 778 138 792 C140 802 156 804 180 803 C196 802 200 796 199 786 C198 774 196 764 192 760Z"
    o = pair(L, col, line)
    s = "M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z"
    o += P(s, sole, line, 1.6)+P(mirror(s), sole, line, 1.6)
    return o

# ------------------------------------------------------------------ RAFAEL
R_SK, R_SKL, R_SKS = "#F6D6BE", "#B4866A", "#E8BC9E"
def rafael(expr="curioso", **kw):
    JA, JB, JL = "#2E3442", "#1A1E28", "#0A0C12"
    gk = uid()
    def upper():
        T = MTORSO
        o = f'<defs><linearGradient id="{gk}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{JA}"/><stop offset="1" stop-color="{JB}"/></linearGradient></defs>'
        o += P(T, f"url(#{gk})", JL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", JB, 0.6))
        tee = "M178 364 Q200 360 222 364 L220 498 L180 498Z"
        o += P(tee, "#ECEEF2", "#9AA0B0")+clip(tee, sh("M176 360 L190 360 L190 500 L176 500Z", "#D4D8E2"))
        o += P("M184 362 Q200 376 216 362", "none", "#9AA0B0", 1.6)
        for sd in (1, -1):   # lapelas e zíper aberto
            lap = "M178 362 L164 368 L176 420 L184 398Z" if sd == 1 else mirror("M178 362 L164 368 L176 420 L184 398Z")
            o += P(lap, "#3A4252", JL, 1.8)
        o += '<path d="M180 400 L180 496 M220 400 L220 496" stroke="#8A90A0" stroke-width="1.6" stroke-dasharray="2 3"/>'
        o += P("M152 446 L174 444 L174 450 L152 452Z", "#3A4252", JL, 1.4)+P(mirror("M152 446 L174 444 L174 450 L152 452Z"), "#3A4252", JL, 1.4)  # bolsos
        o += P("M146 488 L254 488 L254 500 L146 500Z", JB, JL, 1.6)
        return o
    def lower():
        J, JD = "#4A6A9A", "#2A3E62"
        o = P(PANTS, J, JD)+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#3A5682"))
        o += '<path d="M176 512 L174 764 M224 512 L226 764" stroke="#7A9ACA" stroke-width="1.3" stroke-dasharray="3 3"/>'
        return o
    front = short_front([(100, 228), (114, 186), (134, 214), (150, 170), (172, 206), (192, 166), (212, 204), (236, 170), (254, 210), (276, 180), (300, 228)])
    C = dict(sk=R_SK, skL=R_SKL, skS=R_SKS, hairL="#120C08", hairS="#2A1E16", hairg=("#4A3A2E", "#241A14", "#382A20"),
             irisg=("#2A1A0E", "#7A4E26", "#C89A5E"), iris=("#1E1006",), blush="#E8A090", browc="#1A100A", brow_w=3.6,
             lash_t=0.6, flick=0.4, lashc="#1A100A", eye_s=0.86, ears=True, front=front, legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers(), sleeve=(f"url(#{gk})", JL, JB), cuff=(JB, JL), body_s=(1.04, 1.06),
             back_extra=[P("M96 210 Q86 160 110 118 L130 150 Q110 180 112 214Z", "HAIR", "#120C08"), P(mirror("M96 210 Q86 160 110 118 L130 150 Q110 180 112 214Z"), "HAIR", "#120C08")],
             hair_lines=['<path d="M150 70 Q140 110 140 160 M200 48 L198 110 M252 70 Q262 110 262 160" stroke="#120C08" stroke-width="1.4" fill="none" opacity="0.5"/>'],
             shine='<path d="M130 96 Q158 74 196 72 L190 84 Q162 88 138 104Z M210 72 Q246 74 272 96 L264 104 Q242 88 214 84Z" fill="#7A6A5E" opacity="0.55"/>')
    C = apply_expr(C, expr, kw)
    return char(C)

# ------------------------------------------------------------------ HOMEM DA RUA (45)
def homem(expr="serio", **kw):
    CA, CB, CL = "#8A5A34", "#6A4224", "#2E1A0A"
    def upper():
        T = MTORSO
        o = P(T, CA, CL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", CB))
        o += P("M182 362 L200 400 L218 362Z", "#E8E2D4", "#8A8270", 1.6)+P("M196 368 L204 368 L206 400 L200 408 L194 400Z", "#2A3A5A", "#10182A", 1.4)
        o += P("M176 362 L160 370 L180 430 L196 404Z", "#9A6A40", CL, 1.8)+P(mirror("M176 362 L160 370 L180 430 L196 404Z"), "#9A6A40", CL, 1.8)
        o += "".join(f'<circle cx="208" cy="{y}" r="3.4" fill="#3A2210" stroke="#1A0E04" stroke-width="1"/>' for y in (430, 460, 488))
        o += f'<path d="M200 404 L200 504" stroke="{CL}" stroke-width="1.6"/>'
        return o
    def lower():
        return P(PANTS, "#3A3A44", "#14141A")+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#2A2A32"))
    def shoes():
        L = "M160 762 C146 766 138 780 140 792 C142 802 158 804 180 803 C194 802 198 796 197 786 C196 774 194 766 190 762Z"
        return pair(L, "#2A1A10", "#0A0604")
    front = short_front()
    C = dict(sk="#E8C0A0", skL="#9A6E50", skS="#D4A688", hairL="#2A2420", hairS="#5A524C", hairg=("#7A726A", "#4A423C", "#6A625A"),
             irisg=("#1A1410", "#4A3A2A", "#8A7A6A"), iris=("#1A1410",), blush="#D89880", browc="#3A322C", brow_w=4.2,
             lash_t=0.4, flick=0.2, lashc="#1A1410", eye_s=0.76, ears=True, bags=True, wrinkle=True, front=front, legs="pants",
             upper=upper, lower=lower, shoes=shoes, sleeve=(CA, CL, CB), cuff=(CB, CL), body_s=(1.1, 1.08),
             face_extra=['<path d="M160 330 Q200 344 240 330" stroke="#6A5A50" stroke-width="10" opacity="0.18" fill="none"/>'])
    C = apply_expr(C, expr, kw)
    return char(C)
def briefcase():
    """bolsa de trabalho; alça na altura y=0 (presa à mão)."""
    return (P("M-8 0 Q0 -14 8 0", "none", "#2A1A0A", 3)+P("M-44 6 L44 6 L46 62 L-46 62Z", "#5A3418", "#2A1408")
            +P("M-44 6 L44 6 L44 22 L-44 22Z", "#6A4022", "#2A1408", 1.6)+'<rect x="-6" y="18" width="12" height="8" fill="#C8A848" stroke="#5A4A10"/>')

# ------------------------------------------------------------------ MULHER (30, casaco vermelho)
def mulher(expr="tranquila", **kw):
    RA, RB, RL = "#D8343E", "#A81E2A", "#4A0810"
    gk = uid()
    def upper():
        T = FTORSO
        o = f'<defs><linearGradient id="{gk}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RA}"/><stop offset="1" stop-color="{RB}"/></linearGradient></defs>'
        o += P(T, f"url(#{gk})", RL)+clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", RB, 0.6))
        o += P("M180 362 L200 392 L220 362Z", "#F4E8DC", "#A89A88", 1.6)
        o += P("M178 362 L162 370 L184 424 L198 396Z", "#E8444E", RL, 1.8)+P(mirror("M178 362 L162 370 L184 424 L198 396Z"), "#E8444E", RL, 1.8)
        o += P("M150 464 L250 464 L250 476 L150 476Z", RB, RL, 1.6)+P("M192 462 L208 462 L208 478 L192 478Z", "#E8C060", "#7A5A10", 1.4)
        o += "".join(f'<circle cx="210" cy="{y}" r="3.2" fill="#F4E8DC" stroke="#8A7A6A" stroke-width="1"/>' for y in (420, 444))
        return o
    def lower():
        sk = "M152 486 L248 486 C256 540 262 600 266 650 Q200 664 134 650 C138 600 144 540 152 486Z"
        return P(sk, RB, RL)+clip(sk, sh("M120 480 L170 480 L160 660 L120 660Z", "#8A1420"))
    def shoes():
        L = "M162 764 C150 768 142 780 144 790 C146 800 160 802 180 801 C194 800 198 794 197 786 C196 776 194 768 190 764Z"
        return pair(L, "#2A1418", "#0A0406")
    front = ("M300 236 C318 176 316 126 294 96 C268 58 232 44 200 44 C168 44 132 58 106 96 C84 126 82 176 100 236 "
             "C110 196 128 150 172 128 C210 150 262 166 300 236Z")
    back = "M84 160 C76 84 132 36 200 36 C268 36 324 84 316 160 C324 260 330 380 324 450 Q300 466 280 452 L120 452 Q100 466 76 450 C70 380 76 260 84 160Z"
    C = dict(sk="#FAE0CE", skL="#C4947E", skS="#EEC4AE", hairL="#2A140C", hairS="#5A2E1C", hairg=("#8A4A2E", "#5A2E1C", "#7A3E26"),
             irisg=("#2A140A", "#7A4A2A", "#C89A6A"), iris=("#1E0E06",), blush="#F09AA0", browc="#3A1A10", brow_w=2.6,
             lash_t=1.0, flick=0.9, lashc="#1A0E08", eye_s=0.84, ears=True, back=back, back_bot=470, front=front, legs="skin",
             socks=("#E8C4B0", "#B08A78", "#D8B0A0"), upper=upper, lower=lower, shoes=shoes, sleeve=(f"url(#{gk})", RL, RB), cuff=(RB, RL),
             face_extra=['<circle cx="304" cy="286" r="5" fill="#E8C060" stroke="#7A5A10" stroke-width="1.2"/>'])
    C = apply_expr(C, expr, kw)
    return char(C)
def purse():
    return (P("M0 0 Q-16 -34 -4 -60", "none", "#2A1418", 2.6)
            +P("M-26 0 L26 0 L30 36 Q0 44 -30 36Z", "#1E1A1E", "#000000")+P("M-26 0 L26 0 L26 10 L-26 10Z", "#2E2A30", "#000", 1.4)
            +'<circle cx="0" cy="12" r="3" fill="#E8C060"/>')

# ------------------------------------------------------------------ ENFERMEIRA (35)
def enfermeira(expr="profissional", **kw):
    NA, NB, NL = "#9ACCE8", "#6AA6CC", "#2A5A7A"
    def upper():
        T = FTORSO
        o = P(T, NA, NL)+clip(T, sh("M130 360 L166 360 L170 500 L130 500Z", NB))
        o += P("M180 362 L200 396 L220 362", "none", NL, 2.2)+P("M180 362 L200 396 L220 362Z", "#F8E0CE", NL, 1.6)
        o += P("M214 418 L240 418 L240 440 L214 440Z", NB, NL, 1.6)+'<path d="M224 414 L224 432 M230 414 L230 430" stroke="#1A2A4A" stroke-width="2.2"/><circle cx="230" cy="414" r="2" fill="#C83A3A"/>'
        o += P("M162 418 L186 418 L186 440 L162 440Z", "#FFFFFF", "#7A8A9A", 1.2)+'<path d="M166 426 L182 426 M166 432 L178 432" stroke="#7A8A9A" stroke-width="1.2"/>'
        o += '<path d="M120 430 Q118 404 132 388" stroke="#3A4A5A" stroke-width="3" fill="none"/>'   # estetoscópio
        return o
    def lower():
        return P(PANTS, NA, NL)+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", NB))
    front = ("M300 236 C318 176 316 126 294 96 C268 58 232 44 200 44 C168 44 132 58 106 96 C84 126 82 176 100 236 "
             "C106 196 120 156 150 130 C190 120 240 128 270 150 C290 176 298 206 300 236Z")
    back = "M88 150 C80 84 134 40 200 40 C266 40 320 84 312 150 C318 200 316 240 306 262 L94 262 C84 240 82 200 88 150Z"
    bun = P("M150 56 C140 20 170 0 200 2 C230 0 260 20 250 56 C244 76 156 76 150 56Z", "HAIR", "#1A0E08")
    C = dict(sk="#E8B894", skL="#9A6A4E", skS="#D49C78", hairL="#1A0E08", hairS="#3A2418", hairg=("#5A3A26", "#2A1A10", "#4A2E1E"),
             irisg=("#1A0E06", "#4A2E16", "#8A6A46"), iris=("#140A04",), blush="#D88A7A", browc="#1A0E08", brow_w=2.8,
             lash_t=0.9, flick=0.6, lashc="#140A04", eye_s=0.82, ears=True, back=back, back_bot=262, front=front, legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#FFFFFF", "#8A9AAA", "#E0E8F0"), sleeve=(NA, NL, NB), cuff=(NB, NL),
             back_extra=[bun])
    C = apply_expr(C, expr, kw)
    return char(C)

# ------------------------------------------------------------------ RELÓGIO
def relogio(count="00:03", face_svg="", open_=True, glow=0.6, s=1.0):
    """relógio de bolso visto de frente; centro em (0,0); raio 60*s. face_svg: rosto miniatura (caixa 400x400, recortado)."""
    k = uid(); r = 60*s
    o = (f'<defs><radialGradient id="{k}g" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#F4E2A8"/><stop offset="0.5" stop-color="#C8A050"/><stop offset="1" stop-color="#6A4A18"/></radialGradient>'
         f'<radialGradient id="{k}d" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#2A3A3A"/><stop offset="1" stop-color="#0A1414"/></radialGradient>'
         f'<radialGradient id="{k}l" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#7AF0D8" stop-opacity="{0.55*glow:.2f}"/><stop offset="1" stop-color="#7AF0D8" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="{k}c"><circle cx="0" cy="{-2*s:.1f}" r="{r*0.52:.1f}"/></clipPath></defs>')
    o += f'<circle cx="0" cy="0" r="{r*1.35:.1f}" fill="url(#{k}l)"/>'
    # coroa e argola
    o += f'<rect x="{-8*s:.1f}" y="{-r-14*s:.1f}" width="{16*s:.1f}" height="{16*s:.1f}" rx="{3*s:.1f}" fill="url(#{k}g)" stroke="#3A2808" stroke-width="{1.6*s:.1f}"/>'
    o += f'<circle cx="0" cy="{-r-22*s:.1f}" r="{10*s:.1f}" fill="none" stroke="#B89040" stroke-width="{4*s:.1f}"/>'
    o += f'<circle cx="0" cy="0" r="{r:.1f}" fill="url(#{k}g)" stroke="#3A2808" stroke-width="{2.2*s:.1f}"/>'
    o += f'<circle cx="0" cy="0" r="{r*0.84:.1f}" fill="url(#{k}d)" stroke="#8A6A28" stroke-width="{2*s:.1f}"/>'
    for i in range(12):
        a = i*math.pi/6
        o += f'<circle cx="{r*0.74*math.sin(a):.1f}" cy="{-r*0.74*math.cos(a):.1f}" r="{1.8*s:.1f}" fill="#9AF4E0" opacity="0.8"/>'
    if face_svg:
        o += f'<g clip-path="url(#{k}c)"><circle cx="0" cy="{-2*s:.1f}" r="{r*0.52:.1f}" fill="#1A2A2A"/><g transform="translate({-r*0.52:.1f},{-r*0.55:.1f}) scale({r*1.04/300:.4f}) translate(-50,-80)" opacity="0.92">{face_svg}</g>'
        o += f'<circle cx="0" cy="{-2*s:.1f}" r="{r*0.52:.1f}" fill="#7AF0D8" opacity="0.12"/></g>'
        o += f'<circle cx="0" cy="{-2*s:.1f}" r="{r*0.52:.1f}" fill="none" stroke="#5AD8C0" stroke-width="{1.4*s:.1f}" opacity="0.7"/>'
    o += (f'<text x="0" y="{r*0.72:.1f}" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="{17*s:.1f}" fill="#9AF4E0" '
          f'stroke="#0A2A24" stroke-width="{0.6*s:.1f}">{count}</text>')
    o += f'<path d="M{-r*0.62:.1f} {-r*0.5:.1f} Q{-r*0.3:.1f} {-r*0.82:.1f} {r*0.1:.1f} {-r*0.8:.1f}" stroke="#FFFFFF" stroke-width="{4*s:.1f}" fill="none" opacity="0.35" stroke-linecap="round"/>'
    if open_:   # tampa aberta para cima/atrás
        o = (f'<ellipse cx="0" cy="{-r*1.9:.1f}" rx="{r*0.98:.1f}" ry="{r*0.5:.1f}" fill="url(#{k}g)" stroke="#3A2808" stroke-width="{2*s:.1f}"/>'
             f'<ellipse cx="0" cy="{-r*1.9:.1f}" rx="{r*0.7:.1f}" ry="{r*0.32:.1f}" fill="none" stroke="#8A6A28" stroke-width="{1.4*s:.1f}"/>'
             f'<rect x="{-6*s:.1f}" y="{-r*1.48:.1f}" width="{12*s:.1f}" height="{r*0.5:.1f}" fill="#8A6A28"/>')+o
    return o
def chain(x0, y0, x1, y1, sag=30, s=1.0):
    """corrente pendurada entre dois pontos (catenária simples)."""
    pts = []
    for i in range(13):
        t = i/12; x = x0+(x1-x0)*t; y = y0+(y1-y0)*t+sag*4*t*(1-t)
        pts.append((x, y))
    o = ""
    for i, (x, y) in enumerate(pts):
        o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{4*s:.1f}" ry="{2.6*s:.1f}" fill="none" stroke="#C8A050" stroke-width="{1.8*s:.1f}" transform="rotate({(i%2)*90} {x:.1f} {y:.1f})"/>'
    return o
def mini_face(fn, **kw):
    """rosto do personagem (só a cabeça) para aparecer no mostrador."""
    d, b = fn(**kw)
    return f'<defs>{d}</defs>{b}'

# bocas de fala (enfermeira e Rafael) — derivadas das expressões base
import copy as _copy
def _talk(base, mouth):
    e = _copy.deepcopy(EXPR[base]); e["mouth"] = mouth; return e
_MO = '<path d="M188 314 Q200 309 212 314 Q210 330 200 331 Q190 330 188 314Z" fill="#7A2A34" stroke="#5A1A24" stroke-width="2"/><path d="M193 325 Q200 321 207 325" stroke="#E87A8A" stroke-width="3" fill="none"/>'
_MM = '<path d="M190 315 Q200 311 210 315 Q208 323 200 324 Q192 323 190 315Z" fill="#7A2A34" stroke="#5A1A24" stroke-width="2"/>'
EXPR["triste_fala"] = _talk("triste", _MO); EXPR["triste_fala2"] = _talk("triste", _MM)
EXPR["desespero_fala"] = _talk("desespero", _MO); EXPR["desespero_fala2"] = _talk("desespero", _MM)
