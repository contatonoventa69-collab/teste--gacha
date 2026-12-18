"""Mina V3 — boneco completo por vista (frente / lado / costas) com o esqueleto 3D.

Cabeça e tronco de FRENTE vêm da arte original da base (separados por um gancho em char());
LADO e COSTAS são desenhos novos (extras/vistas.py). Braços, mãos e pernas são do esqueleto (motor/esqueleto.py),
iguais em todas as vistas — a animação é feita uma vez e funciona nas três.

    d, b = boneco("kenzo", "lado", pose, "determinado", x, y, s, T=t)
pose = dict(d=dict(lev, fle, dobra, tor, mao), e=..., pd=dict(lev, fle, dobra, pe), pe=..., giro, inc, cab_inc, cab_rol, dy, sq)
"""
import math, sys, re as _re
from . import nucleo as N, esqueleto as E
import chars as CH
import vistas as VS

# ------------------------------------------------------------------ gancho: separar partes da arte de frente
MODO = [None]
ROSTO = [None]
_char_orig = VS._char0 if hasattr(VS, "_char0") else CH.char
_VAZIO = dict(back=lambda C_: "", front=lambda C_: "")
_ESCONDE = ('<g display="none"><path d="' + "M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 "
            "C280 306 308 262 308 200 C308 128 262 92 200 92 C138 92 92 128 92 200Z" + '"/>'
            '<path d="M202 292 Q205 296 201 298" stroke="#000" stroke-width="1.8"/></g>')

def _char_gancho(C, _orig=[None]):
    m = MODO[0]
    if m is None: return _orig[0](C)
    C = dict(C)
    if m == "cabeca":
        C.update(shoes=lambda: "", lower=lambda: "", upper=lambda: "", legs="pants", pose=_VAZIO, body_s=None)
        d, b = _orig[0](C)
        return d, _re.sub(r'<path d="M181 318 L219 318 L221 372 L179 372Z"[^>]*/>', "", b)   # pescoço vai com o tronco
    if m == "rosto":   # olho/sobrancelha e boca do próprio personagem (mesmo estilo nas três vistas)
        g = CH.__dict__
        k = CH.uid()
        ROSTO[0] = dict(olho=g["eye"](150, -1, C, k), boca=C.get("mouth", ""), blush=C.get("blush"))
        return "", _ESCONDE
    if m == "tronco":
        kx, ky = C.get("body_s") or (1, 1)
        up = CH.P("M181 318 L219 318 L221 372 L179 372Z", C["sk"], C["skL"]) + C["upper"]()
        return "", f'<g transform="translate(200,340) scale({kx},{ky}) translate(-200,-340)">{up}</g>' + _ESCONDE
    return _orig[0](C)

def instalar():
    import vistas  # noqa
    for mod in list(sys.modules.values()):
        f = getattr(mod, "char", None)
        if f is None or f is _char_gancho or not callable(f): continue
        if getattr(f, "__name__", "") in ("char", "char_v") and getattr(f, "__module__", "") in ("chars", "vira"):
            _char_gancho.__defaults__[0][0] = f
            mod.char = _char_gancho
instalar()

def _parte_frente(kind, modo, expr="neutro", **kw):
    import lshots as L
    MODO[0] = modo
    try: d, b = L.FN[kind](expr, pose=_VAZIO, **kw)
    finally: MODO[0] = None
    return d, b

# ------------------------------------------------------------------ paletas do esqueleto
PAL = {
    "kenzo": dict(pele=VS.PAL["kenzo"]["sk"], manga=VS.PAL["kenzo"]["roupa"], punho_manga=VS.PAL["kenzo"]["gola"],
                  calca=VS.PAL["kenzo"]["calca"], tenis=VS.PAL["kenzo"]["tenis"], relogio="d", larg_perna=52),
    "bruno": dict(pele=VS.PAL["bruno"]["sk"], manga=VS.PAL["bruno"]["roupa"], calca=VS.PAL["bruno"]["calca"],
                  tenis=VS.PAL["bruno"]["tenis"], manga_frac=.3, larg_perna=54),
}

OMBRO = (54, 390); QUADRIL = (26, 524)
L_BRACO = (62, 56); L_PERNA = (116, 116)
DEF_BRACO = dict(lev=6, fle=4, dobra=10, tor=0, mao="relaxada")
DEF_PERNA = dict(lev=0, fle=0, dobra=0, pe=0)

def _torso_lado(p):
    ga, gl, gs = p["roupa"]; k = CH.uid()
    o = CH.P("M196 316 L232 316 L234 372 L194 372Z", p["sk"][0], p["sk"][1])
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{gs}"/>'
          f'<stop offset=".7" stop-color="#3A3C44"/><stop offset="1" stop-color="{gs}"/></linearGradient></defs>')
    o += CH.P(VS.TORSO_L, f"url(#{k})", gl) + CH.clip(VS.TORSO_L, CH.sh("M150 360 L186 360 L176 510 L150 510Z", gs, .9))
    if p.get("gola_alta", p is VS.PAL["kenzo"]):
        o += CH.P("M186 334 Q210 328 234 334 L238 376 Q212 384 184 376Z", p["gola"][0], gl, 1.6)
        o += f'<path d="M192 350 Q212 356 236 350" stroke="#40424C" stroke-width="1.4" fill="none"/>'
    else:
        o += f'<path d="M206 368 Q222 378 240 372" stroke="{p["gola"][0]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o

def _torso_costas(p):
    ga, gl, gs = p["roupa"]; k = CH.uid()
    o = CH.P("M181 318 L219 318 L221 372 L179 372Z", p["sk"][0], p["sk"][1])
    MT = "M164 366 Q200 360 236 366 C252 370 258 382 258 398 C256 430 254 460 254 498 Q200 506 146 498 C146 460 144 430 142 398 C142 382 148 370 164 366Z"
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{gs}"/>'
          f'<stop offset=".5" stop-color="#30323A"/><stop offset="1" stop-color="{gs}"/></linearGradient></defs>')
    o += CH.P(MT, f"url(#{k})", gl) + f'<path d="M200 380 L200 496" stroke="#3A3C46" stroke-width="1.4" opacity=".6"/>'
    o += f'<path d="M156 420 Q178 410 190 430 M244 420 Q222 410 210 430" stroke="#3A3C46" stroke-width="1.3" fill="none" opacity=".6"/>'
    if p is VS.PAL["kenzo"]: o += CH.P("M170 334 Q200 328 230 334 L232 372 Q200 380 168 372Z", p["gola"][0], gl, 1.6)
    else: o += f'<path d="M166 368 Q200 378 234 368" stroke="{p["gola"][0]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o

def _quadril(p, vista):
    ca, cl, cs = p["calca"]
    if vista == "lado":
        return CH.P("M160 494 L256 494 L258 536 Q208 548 162 536Z", ca, cl)
    return CH.P("M148 494 L252 494 L254 536 Q200 548 146 536Z", ca, cl)

def _pt_rot(p, c, ang):
    a = math.radians(ang); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

def corpo(kind, vista, pose, expr="neutro", T=0.0, piscar=False, **kw):
    """svg no espaço local (pés em 200,806) + defs + pontos úteis (mãos)."""
    pv = VS.PAL[kind]; pal = PAL[kind]
    giro = pose.get("giro", 0.0); inc = pose.get("inc", 0.0); dy = pose.get("dy", 0.0)
    itens = []; defs = ""
    hip_c = (0.0, QUADRIL[1] + dy, 0.0)
    # ----- pernas (não inclinam com o tronco; o quadril desce no dy)
    for lado, chave in ((-1, "pd"), (1, "pe")):
        a = dict(DEF_PERNA); a.update(pose.get(chave, {}))
        H = (lado*QUADRIL[0], QUADRIL[1] + dy, 0.0)
        ch = E.membro(H, *L_PERNA, a["lev"], a["fle"], a["dobra"], 0, lado, "tras")
        pr, svg, _ = E.perna(ch, vista, pal, pal.get("larg_perna", 44), a.get("pe", 0))
        itens.append((-40 + pr*.1, svg))
    # ----- tronco + cabeça (com inclinação no lado; o resto acompanha pelos pontos 3D)
    def inclina(p):
        q = E._rot_x(p, hip_c, -inc)   # positivo = inclina para a frente
        return q
    if vista == "frente":
        d0, tr = _parte_frente(kind, "tronco", expr, **kw); defs += d0
        dh, cab = _parte_frente(kind, "cabeca", expr, closed=True, **kw) if piscar else _parte_frente(kind, "cabeca", expr, **kw)
        defs += dh
        rol = pose.get("cab_rol", 0.0)
        cab = f'<g transform="translate(0,{dy:.1f}) rotate({rol:.1f} 200 330)">{cab}</g>'
        tr = f'<g transform="translate(0,{dy:.1f})">{tr}</g>'
    elif vista == "lado":
        tr = _torso_lado(pv)
        kw2 = dict(kw, closed=True) if piscar else kw
        _parte_frente(kind, "rosto", expr, **kw2); r = ROSTO[0]
        cab = VS.cabeca_lado(pv, expr, piscar, olho=r["olho"], boca=r["boca"])
        hc = E.proj(hip_c, "lado")
        tr = f'<g transform="translate(0,{dy:.1f}) rotate({inc:.1f} {hc[0]:.1f} {QUADRIL[1]:.1f})">{tr}</g>'
        ci = pose.get("cab_inc", 0.0)
        cab = f'<g transform="translate(0,{dy:.1f}) rotate({inc:.1f} {hc[0]:.1f} {QUADRIL[1]:.1f}) rotate({ci:.1f} 210 330)">{cab}</g>'
    else:
        tr = _torso_costas(pv); cab = VS.cabeca_costas(pv)
        rol = -pose.get("cab_rol", 0.0)
        tr = f'<g transform="translate(0,{dy:.1f})">{tr}</g>'
        cab = f'<g transform="translate(0,{dy:.1f}) rotate({rol:.1f} 200 330)">{cab}</g>'
    itens.append((-60, f'<g transform="translate(0,{dy:.1f})">{_quadril(pal | {"calca": pal["calca"]}, vista)}</g>'))
    itens.append((-15, tr))
    itens.append((6, cab))
    # ----- braços
    maos = {}
    for lado, chave in ((-1, "d"), (1, "e")):
        a = dict(DEF_BRACO); a.update(pose.get(chave, {}))
        S0 = (lado*OMBRO[0], OMBRO[1] + dy, 0.0)
        S0 = E._rot_y(S0, (0, 0, 0), giro)
        est = 1 + a.get("est", 0.0)                       # stretch do golpe (squash & stretch / smear)
        S, El, W, v, b = E.membro(S0, L_BRACO[0]*est, L_BRACO[1]*est, a["lev"], a["fle"], a["dobra"], a["tor"], lado, "frente", giro)
        if inc:
            S, El, W = inclina(S), inclina(El), inclina(W)
            v = E._rot_x(v, (0, 0, 0), -inc); b = E._rot_x(b, (0, 0, 0), -inc)
        pr, svg, palma = E.braco((S, El, W, v, b), vista, pal, a.get("mao", "relaxada"), pal.get("manga_frac", 1.0))
        itens.append((pr, svg)); maos[chave] = palma
    itens.sort(key=lambda t: t[0])
    return defs, "".join(s for _, s in itens), maos

def boneco(kind, vista, pose, expr, x, y, s, flip=False, rot=0.0, T=0.0, piscar=None, respira=True, sombra=True, **kw):
    """posiciona o corpo (pés em x,y). Devolve (defs, svg, maos_tela)."""
    if piscar is None: piscar = any(a <= T % 4.2 < a + .1 for a in (1.3, 3.6))
    defs, b, maos = corpo(kind, vista, pose, expr, T, piscar, **kw)
    sq = pose.get("sq", 1.0)
    sy = sq*(1 + .012*math.sin(T*3.2 + x*.01)) if respira else sq
    sx = 1/math.sqrt(sq) if sq != 1 else 1.0
    f = " translate(400,0) scale(-1,1)" if flip else ""
    o = ""
    if sombra: o += f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{105*s:.0f}" ry="{14*s:.0f}" fill="#000" opacity="0.16"/>'
    o += f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s*sx:.4f},{s*sy:.4f}) translate(-200,-806){f}">{b}</g>'
    def tela(p):
        px, py = p
        if flip: px = 400 - px
        px, py = (px-200)*s*sx, (py-806)*s*sy
        a = math.radians(rot)
        return (x + px*math.cos(a) - py*math.sin(a), y + px*math.sin(a) + py*math.cos(a))
    return defs, o, {k: tela(v) for k, v in maos.items()}


def cabeca_tela(pose, x, y, s, flip=False, vista="lado"):
    """centro da cabeça na tela (mesmas rotações do desenho) — para evitar sobreposição entre personagens."""
    dy = pose.get("dy", 0.0); inc = pose.get("inc", 0.0) if vista == "lado" else 0.0; ci = pose.get("cab_inc", 0.0) if vista == "lado" else 0.0
    c = _pt_rot((200, 205 + dy), (210, 330 + dy), ci)
    c = _pt_rot(c, (200, QUADRIL[1] + dy), inc)
    sq = pose.get("sq", 1.0); sx = 1/math.sqrt(sq) if sq != 1 else 1.0
    px = c[0] if not flip else 400 - c[0]
    return x + (px - 200)*s*sx, y + (c[1] - 806)*s*sq
RAIO_CABECA = 122
