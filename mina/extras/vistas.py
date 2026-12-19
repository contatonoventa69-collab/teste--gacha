"""Mina V3 — vistas desenhadas: FRENTE (arte original da base), LADO (perfil) e COSTAS.

Cada vista é desenhada de verdade (não é distorção da frente), no mesmo traço da Mina:
contorno 2.2 escuro, sombra chapada do lado de fora, brilho suave.
Espaço local igual ao da base: caixa 400×806, pés em (200, 806). LADO olha para a DIREITA (flip=True vira).

    d, b = vista("kenzo", "lado", "determinado", x, y, s, ar=(40,-60), al=(-30,-20), pernas=((10,0),(-12,8)))
Ângulos no LADO: ombro positivo = braço para a FRENTE; cotovelo negativo dobra para cima/frente.
Pernas: (coxa, joelho) em graus; coxa positiva = perna para a frente, joelho positivo dobra para trás.
"""
import math
import chars as CH
import braco_v4 as B4
from chars import P, clip, sh, uid

# ------------------------------------------------------------------ paletas (uma por personagem)
PAL = {
    "kenzo": dict(sk=("#F0D2B6", "#A88068", "#DEBA9C"), cab=("#1C2028", "#0A0C12", "#3A4050"), brilho="#8AA0C8",
                  roupa=("#24262C", "#08090C", "#1A1C22"), gola=("#2C2E36", "#08090C"), calca=("#D8C8AE", "#7A6A50", "#C4B294"),
                  tenis=("#FFFFFF", "#8A8E9A", "#D8DCE2"), meia="#24262C", iris=("#10141A", "#6A7486"), sobr="#14161C",
                  boca="#8A4A3A", blush="#E8B0A0"),
    "bruno": dict(sk=("#C98A5E", "#7A4A2A", "#B27448"), cab=("#4A2410", "#1A0804", "#6A3A22"), brilho="#8A5A3A",
                  roupa=("#3E8A9A", "#0E3038", "#28626E"), gola=("#1E5260", "#0E3038"), calca=("#26282E", "#08090C", "#1A1C22"),
                  tenis=("#FFFFFF", "#5A5E6A", "#F2C040"), meia="#F4F4F6", iris=("#08180C", "#3A8A4A"), sobr="#2A1206",
                  boca="#7A3A28", blush="#C98A5E",
                  cabelo_lado=("M94 214 C80 128 126 60 204 58 C272 56 312 100 312 150 C304 152 298 150 292 146 "
                               "C282 156 268 160 254 156 C240 166 222 170 212 184 C204 196 200 210 200 228 "
                               "C190 226 180 232 176 250 C170 268 158 280 140 286 C114 276 98 250 94 214Z")),
}

def _rot(p, c, a):
    a = math.radians(a); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

def _cap(p, q, r0, r1): return B4._cap(p, q, r0, r1)

# ------------------------------------------------------------------ rosto de perfil (olhando para a direita)
CABECA_L = ("M200 92 C262 92 300 128 304 196 C305 228 307 252 312 272 C316 282 314 290 305 291 "
            "C303 300 302 304 297 312 C289 326 272 336 248 336 C226 336 206 330 188 322 L150 300 "
            "C114 282 96 248 96 200 C96 136 140 92 200 92Z")
CABELO_L = ("M88 214 C74 128 120 44 204 42 C278 40 318 92 316 150 C316 160 312 166 306 166 "      # topo -> franja curta (igual à frente)
            "C300 158 296 152 292 148 C286 158 274 162 262 158 C258 164 254 168 248 170 "
            "C232 168 220 172 212 184 C204 196 200 210 200 228 "                                       # costeleta na frente da orelha
            "C190 226 180 232 176 250 C170 272 152 290 126 300 C104 292 92 258 88 214Z")
ORELHA_L = "M180 230 C198 224 210 242 206 260 C204 274 192 280 180 274 C186 260 186 244 180 230Z"

def _olho_lado(p, e):
    """olho anime de perfil: esclera em ‘gota’, íris oval alta, cílio superior grosso."""
    ia, ib = p["iris"]
    if e.get("fechado"):
        return f'<path d="M248 252 Q266 262 288 250" stroke="{p["sobr"]}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    k = uid(); ps = e.get("pupila", 1.0)
    o = (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ia}"/>'
         f'<stop offset="1" stop-color="{ib}"/></linearGradient></defs>')
    escl = "M250 232 C262 222 280 224 288 234 C290 248 288 262 283 272 C271 277 258 275 252 268 C247 256 247 244 250 232Z"
    o += P(escl, "#FFFFFF", p["sk"][1], 1.6)
    o += clip(escl, f'<ellipse cx="275" cy="254" rx="{10*ps:.1f}" ry="{17*ps:.1f}" fill="url(#{k})"/>'
                    f'<ellipse cx="277" cy="256" rx="{4.5*ps:.1f}" ry="{8*ps:.1f}" fill="#06080C"/>'
                    f'<circle cx="279" cy="244" r="4.2" fill="#FFFFFF"/><circle cx="271" cy="264" r="2" fill="#FFFFFF" opacity=".8"/>'
                    f'<path d="M246 226 L292 226 L292 236 Q270 240 246 236Z" fill="{p["sk"][1]}" opacity=".35"/>')
    o += f'<path d="M245 234 C256 220 278 218 292 230" stroke="{p["sobr"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o

EXPR_LADO = {   # sobrancelha, boca, olho
    "neutro":      dict(sob="M244 206 Q266 196 292 202", boca="M286 314 Q294 316 300 312"),
    "sorrindo":    dict(sob="M244 204 Q266 194 292 200", boca="M280 310 Q292 320 302 310"),
    "determinado": dict(sob="M244 200 Q268 200 294 210", boca="M284 316 L300 314"),
    "furioso":     dict(sob="M242 194 Q266 202 292 216", boca="M276 310 L304 306 L301 322 Q288 328 279 320Z", boca_cheia=True),
    "grito":       dict(sob="M242 194 Q266 202 292 216", boca="M272 306 L306 302 L303 328 Q286 336 274 324Z", boca_cheia=True),
    "nocaute":     dict(sob="M244 210 Q266 204 292 206", boca="M282 318 Q288 312 294 318 Q298 322 302 316", fechado=True),
    "surpreso":    dict(sob="M244 196 Q266 186 292 194", boca="M290 316 m-6 0 a6 8 0 1 0 12 0 a6 8 0 1 0 -12 0", boca_cheia=True, pupila=.7),
    "serio":       dict(sob="M244 204 Q268 200 292 206", boca="M284 316 L300 315"),
    "irritado":    dict(sob="M244 198 Q268 202 292 212", boca="M282 318 Q292 312 300 318"),
}

def cabeca_lado(p, expr="neutro", piscar=False, olho=None, boca=None):
    e = dict(EXPR_LADO.get(expr, EXPR_LADO["neutro"]))
    if piscar: e["fechado"] = True
    ska, skl, sks = p["sk"]; ca, cl, cs = p["cab"]
    o = P(CABECA_L, ska, skl)
    o += clip(CABECA_L, sh("M96 92 L150 92 L176 340 L96 340Z", sks, .7) +                       # sombra da nuca/bochecha de trás
              f'<ellipse cx="264" cy="292" rx="17" ry="8" fill="{p["blush"]}" opacity=".45"/>'
              f'<path d="M226 322 Q262 334 300 312 L300 340 L226 340Z" fill="{sks}" opacity=".5"/>')   # sombra sob o queixo
    o += f'<path d="M306 280 Q311 285 305 289" stroke="{skl}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'   # narina
    if olho is not None:   # olho da FRENTE do personagem, estreitado como num perfil de anime (mesma íris, brilho e sobrancelha)
        o += f'<g transform="translate(270,0) scale(.62,1) translate(-150,0)">{olho}</g>'
    else:
        o += f'<g transform="translate(268,252) scale(1.28) translate(-268,-252)">{_olho_lado(p, e)}</g>'
    if olho is None: o += f'<path transform="translate(0,-8)" d="{e["sob"]}" stroke="{p["sobr"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if boca is not None:   # boca da frente (expressão/visema), meia-largura encostada na frente do rosto
        o += f'<g transform="translate(290,0) scale(.5,1) translate(-200,0)">{boca}</g>'
    elif e.get("boca_cheia"): o += P(e["boca"], "#6A2A2A", "#4A1A1A", 1.8)
    else: o += f'<path d="{e["boca"]}" stroke="{p["boca"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    # cabelo e orelha
    k = uid()
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{cs}"/>'
          f'<stop offset=".6" stop-color="{ca}"/><stop offset="1" stop-color="{cl}"/></linearGradient></defs>')
    cab_l = p.get("cabelo_lado", CABELO_L)
    o += P(cab_l, f"url(#{k})", cl)
    o += clip(cab_l, f'<path d="M150 80 Q230 70 290 110" stroke="{p["brilho"]}" stroke-width="10" fill="none" opacity=".45" stroke-linecap="round"/>'
                        f'<path d="M110 150 Q150 110 220 104 M120 200 Q150 160 210 150 M118 250 Q140 214 176 196" stroke="#3A4250" stroke-width="1.4" fill="none" opacity=".7"/>')
    o += P(ORELHA_L, ska, skl) + f'<path d="M186 240 Q198 248 194 264" stroke="{skl}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    return o

# ------------------------------------------------------------------ cabeça de costas
CABECA_C = CH.FACE if hasattr(CH, "FACE") else "M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 C280 306 308 262 308 200 C308 128 262 92 200 92 C138 92 92 128 92 200Z"
CABELO_C = ("M86 206 C80 120 130 52 200 52 C270 52 320 120 314 206 C312 252 300 292 272 312 "
            "C252 322 228 326 200 326 C172 326 148 322 128 312 C100 292 88 252 86 206Z")
ORELHA_C = "M90 230 C76 228 74 252 80 266 C84 276 92 278 98 272Z"

def cabeca_costas(p):
    ska, skl, sks = p["sk"]; ca, cl, cs = p["cab"]; k = uid()
    o = P(CABECA_C, ska, skl) + clip(CABECA_C, sh("M150 300 L250 300 L250 340 L150 340Z", sks, .9))   # nuca
    for e in (ORELHA_C, CH.mirror(ORELHA_C)): o += P(e, ska, skl)
    o += (f'<defs><radialGradient id="{k}" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="{cs}"/>'
          f'<stop offset=".7" stop-color="{ca}"/><stop offset="1" stop-color="{cl}"/></radialGradient></defs>')
    o += P(CABELO_C, f"url(#{k})", cl)
    o += clip(CABELO_C, f'<path d="M140 100 Q200 84 262 104" stroke="{p["brilho"]}" stroke-width="10" fill="none" opacity=".4" stroke-linecap="round"/>'
                        '<path d="M200 140 q-14 4 -10 16 q8 10 18 0 M200 156 Q170 200 150 300 M204 158 Q214 220 236 310 M196 160 Q140 190 110 250 '
                        'M206 158 Q262 180 292 246" stroke="#3A4250" stroke-width="1.5" fill="none" opacity=".75"/>')
    o += f'<path d="M130 312 Q150 300 164 316 Q182 302 200 318 Q218 302 236 316 Q250 300 270 312" stroke="{cl}" stroke-width="2" fill="none"/>'
    return o

# ------------------------------------------------------------------ corpo
def _braco(p, lado, ang, dx=0.0, sombra=0.0, espelho=False):
    """braço V4 reaproveitado como peça: ombro reposicionado para a vista."""
    if ang is None: return ""
    a1, a2 = ang[0], ang[1]
    svg = B4.arm(lado, a1, a2, p["roupa"], p["gola"], p["sk"])[0]
    if espelho: svg = f'<g transform="matrix(-1 0 0 1 400 0)">{svg}</g>'
    o = f'<g transform="translate({dx:.1f},0)">{svg}</g>'
    if sombra: o = f'<g>{o}<g transform="translate({dx:.1f},0)" opacity="{sombra}">{svg.replace(p["roupa"][0], "#000").replace(p["sk"][0], "#000")}</g></g>'
    return o

def _perna_lado(p, quadril, coxa, joelho, pe=0.0, atras=False):
    """perna de calça reta + tênis de perfil. Devolve svg."""
    ca, cl, cs = p["calca"]
    if atras: ca, cs = cs, cl
    J = _rot((quadril[0], quadril[1] + 124), quadril, -coxa)
    T = _rot((J[0], J[1] + 122), J, -coxa + joelho)
    c1, c2 = _cap(quadril, J, 27, 24), _cap(J, T, 24, 22)
    o = "".join(f'<path d="{c}" fill="{cl}" stroke="{cl}" stroke-width="4.4" stroke-linejoin="round"/>' for c in (c1, c2))
    o += "".join(f'<path d="{c}" fill="{ca}"/>' for c in (c1, c2))
    o += f'<path d="M{J[0]-10:.1f} {J[1]-4:.1f} Q{J[0]+2:.1f} {J[1]+4:.1f} {J[0]+14:.1f} {J[1]-2:.1f}" stroke="{cs}" stroke-width="2" fill="none"/>'
    ta, tl, ts = p["tenis"]
    if atras: ta = ts
    ax, ay = T
    tenis = (f"M{ax-24} {ay-6} L{ax+12} {ay-6} C{ax+30} {ay+2} {ax+50} {ay+14} {ax+54} {ay+28} "
             f"C{ax+56} {ay+38} {ax+50} {ay+44} {ax+40} {ay+44} L{ax-24} {ay+44} C{ax-32} {ay+44} {ax-34} {ay+36} {ax-32} {ay+26}Z")
    sola = f"M{ax-32} {ay+34} L{ax+55} {ay+34} L{ax+52} {ay+44} L{ax-28} {ay+44}Z"
    g = (P(tenis, ta, tl, 2) + clip(tenis, sh(sola, tl, .5)) +
         f'<path d="M{ax-4} {ay+4} L{ax+18} {ay+8} M{ax} {ay+12} L{ax+24} {ay+16}" stroke="{tl}" stroke-width="1.6" opacity=".7"/>')
    a = -coxa + joelho + pe
    return o + f'<g transform="rotate({a:.1f} {ax:.1f} {ay:.1f})">{g}</g>'

TORSO_L = "M180 370 C202 362 228 362 242 372 C256 396 258 440 254 498 L164 500 C160 450 160 404 180 370Z"

def corpo_lado(p, expr, ar, al, pernas, piscar=False):
    ga, gl, gs = p["roupa"]; k = uid()
    (c1, j1), (c2, j2) = pernas
    o = _braco(p, "r", al, -54, sombra=.22)                                          # braço de trás
    o += _perna_lado(p, (204, 512), c2, j2, atras=True)                               # perna de trás
    o += _perna_lado(p, (212, 512), c1, j1)                                           # perna da frente
    ca, cl, cs = p["calca"]
    o += P("M162 494 L256 494 L258 516 Q210 524 162 516Z", ca, cl)                    # quadril/cós
    o += P("M196 316 L232 316 L234 372 L194 372Z", p["sk"][0], p["sk"][1])            # pescoço
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{gs}"/>'
          f'<stop offset=".7" stop-color="#3A3C44"/><stop offset="1" stop-color="{gs}"/></linearGradient></defs>')
    o += P(TORSO_L, f"url(#{k})", gl) + clip(TORSO_L, sh("M150 360 L186 360 L176 510 L150 510Z", gs, .9))
    o += P("M186 334 Q210 328 234 334 L238 376 Q212 384 184 376Z", p["gola"][0], gl, 1.6)   # gola alta
    o += f'<path d="M192 350 Q212 356 236 350" stroke="#40424C" stroke-width="1.4" fill="none"/>'
    o += cabeca_lado(p, expr, piscar)
    o += _braco(p, "l", ar, -54, espelho=True)    # braço da frente = lado direito do personagem (com o relógio)
    return o

def corpo_costas(p, ar, al):
    ga, gl, gs = p["roupa"]; ca, cl, cs = p["calca"]; ta, tl, ts = p["tenis"]; k = uid()
    o = ""
    CP = "M150 500 L250 500 C254 560 254 660 256 742 L204 742 C204 680 202 610 201 556 L199 556 C198 610 196 680 196 742 L144 742 C146 660 146 560 150 500Z"
    o += P(CP, ca, cl) + clip(CP, sh("M196 540 L204 540 L204 760 L196 760Z", cs, .9) + sh("M136 496 L264 496 L264 520 L136 520Z", cs, .6))
    for sx in (-1, 1):   # calcanhares
        hx = 200 + sx*28
        o += P(f"M{hx-14} 736 L{hx+14} 736 L{hx+14} 760 L{hx-14} 760Z", p["meia"], "#08090C", 1.1)
        o += P(f"M{hx-20} 754 C{hx-22} 770 {hx-22} 790 {hx-18} 800 L{hx+18} 800 C{hx+22} 790 {hx+22} 770 {hx+20} 754 Q{hx} 748 {hx-20} 754Z", ta, tl, 2)
        o += f'<path d="M{hx-20} 790 L{hx+20} 790" stroke="{tl}" stroke-width="2"/><rect x="{hx-6}" y="758" width="12" height="16" rx="3" fill="{ts}"/>'
    o += P("M181 318 L219 318 L221 372 L179 372Z", p["sk"][0], p["sk"][1])
    MT = "M164 366 Q200 360 236 366 C252 370 258 382 258 398 C256 430 254 460 254 498 Q200 506 146 498 C146 460 144 430 142 398 C142 382 148 370 164 366Z"
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{gs}"/>'
          f'<stop offset=".5" stop-color="#30323A"/><stop offset="1" stop-color="{gs}"/></linearGradient></defs>')
    o += P(MT, f"url(#{k})", gl) + f'<path d="M200 380 L200 496" stroke="#3A3C46" stroke-width="1.4" opacity=".6"/>'
    o += f'<path d="M156 420 Q178 410 190 430 M244 420 Q222 410 210 430" stroke="#3A3C46" stroke-width="1.3" fill="none" opacity=".6"/>'   # omoplatas
    o += P("M170 334 Q200 328 230 334 L232 372 Q200 380 168 372Z", p["gola"][0], gl, 1.6)
    # de costas o lado esquerdo do personagem fica à esquerda da tela: troca os lados
    o += f'<g transform="matrix(-1 0 0 1 400 0)">{_braco(p, "l", ar) + _braco(p, "r", al)}</g>'
    o += cabeca_costas(p)
    return o

def vista(kind, lado, expr, x, y, s, ar=(5, 0), al=(5, 0), pernas=((0, 0), (0, 0)), flip=False, rot=0.0, T=0.0,
          piscar=False, respira=True, **kw):
    """lado: 'frente' (arte da base), 'lado' (perfil para a direita), 'costas'. Devolve (defs, svg) já posicionado."""
    import lshots as L
    if lado == "frente":
        L.DEFS.clear(); b = L.FIG(kind, expr, x, y, s, ar=ar, al=al, rot=rot, T=T, flip=flip, **kw)
        d = "".join(L.DEFS); L.DEFS.clear(); return d, b
    p = PAL[kind]
    corpo = corpo_lado(p, expr, ar, al, pernas, piscar) if lado == "lado" else corpo_costas(p, ar, al)
    ky = L.BODY_S.get(kind, (1, 1))[1]          # mesma proporção da vista de frente
    corpo = f'<g transform="translate(200,806) scale(1,{ky}) translate(-200,-806)">{corpo}</g>'
    sy = 1 + .012*math.sin(T*3.2 + x*.01) if respira else 1
    f = " translate(400,0) scale(-1,1)" if flip else ""
    sombra = f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{110*s:.0f}" ry="{15*s:.0f}" fill="#000" opacity="0.18"/>'
    return "", sombra + f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.4f},{s*sy:.4f}) translate(-200,-806){f}">{corpo}</g>'


# ------------------------------------------------------------------ ciclo de caminhada (vista de lado)
COXA, CANELA = 124, 122
def andar(ph, amp=1.0):
    """pose de caminhada na fase ph (radianos). Devolve dict(pernas, ar, al, dy) — dy mantém o pé de apoio no chão.
    Passo sem patinar: o corpo avança PASSO*s pixels por ciclo completo (2π)."""
    def perna(f):
        c = 24*amp*math.sin(f)
        j = 42*amp*max(0.0, math.cos(f))**1.5            # joelho dobra só na fase de balanço (perna indo para a frente)
        return c, j
    (c1, j1), (c2, j2) = perna(ph), perna(ph + math.pi)
    def alt(c, j): return COXA*math.cos(math.radians(c)) + CANELA*math.cos(math.radians(c - j))
    dy = (COXA + CANELA) - max(alt(c1, j1), alt(c2, j2))  # desce o quadril quando as pernas abrem
    ar = (-22*amp*math.sin(ph), -18 - 14*amp*max(0, math.sin(ph)))    # braço oposto à perna da frente
    al = (22*amp*math.sin(ph), -18 - 14*amp*max(0, -math.sin(ph)))
    return dict(pernas=((c1, j1), (c2, j2)), ar=ar, al=al, dy=dy)
def passo(amp=1.0): return 4*(COXA + CANELA)*math.sin(math.radians(24*amp))   # avanço por ciclo (espaço local)
PASSO = passo()
