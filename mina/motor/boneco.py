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
import perfil as PF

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
                  calca=VS.PAL["kenzo"]["calca"], tenis=VS.PAL["kenzo"]["tenis"], relogio="d", larg_perna=60),
    "bruno": dict(pele=VS.PAL["bruno"]["sk"], manga=VS.PAL["bruno"]["roupa"], calca=VS.PAL["bruno"]["calca"],
                  tenis=VS.PAL["bruno"]["tenis"], manga_frac=.3, larg_perna=62),
}

OMBRO = (54, 390); QUADRIL = (28, 548)
L_BRACO = (62, 56); L_PERNA = (104, 104)
DEF_BRACO = dict(lev=6, fle=4, dobra=10, tor=0, mao="relaxada")
DEF_PERNA = dict(lev=0, fle=0, dobra=0, pe=0)

# ------------------------------------------------------------------ tronco e quadril redesenhados (linguagem de formas)
# Estudo: chibi = tronco em ‘feijão/pera’ (mais estreito em cima, arredondado embaixo), pernas saindo da base do feijão,
# membros ‘macarrão’ sem joelho saltado, nada de quinas retas (círculo/curva = simpático, quadrado = rígido).
# As três vistas usam a MESMA silhueta-base (largura de frente/costas, profundidade ~70% no lado).
FEIJAO_F = ("M180 350 C164 352 152 362 149 378 C145 396 147 418 147 440 C145 470 143 508 152 527 "
            "C167 542 186 547 200 547 C214 547 233 542 248 527 C257 508 255 470 253 440 "
            "C253 418 255 396 251 378 C248 362 236 352 220 350 Q200 {gola} 180 350Z")
FEIJAO_L = ("M196 350 C180 352 170 366 168 388 C166 418 171 452 169 486 C167 510 173 532 192 541 "
            "C210 547 232 545 244 532 C252 514 251 488 249 460 C247 431 252 405 248 385 C244 363 230 350 212 348Z")
PESCOCO_F = "M187 320 L213 320 C213 336 215 348 219 358 Q200 366 181 358 C185 348 187 336 187 320Z"
PESCOCO_L = "M198 318 L222 318 C222 334 224 346 228 356 Q212 362 196 356 C198 346 198 334 198 318Z"
GOLA_F = "M178 332 Q200 325 222 332 C227 344 227 357 222 368 Q200 376 178 368 C173 357 173 344 178 332Z"
GOLA_L = "M190 334 Q212 328 233 334 C237 346 237 358 233 368 Q211 375 189 368 C186 357 186 345 190 334Z"
BACIA_F = "M150 508 C146 552 166 580 200 582 C234 580 254 552 250 508Z"
BACIA_L = "M170 508 C165 550 184 576 208 576 C232 576 252 550 248 508Z"

def _grad(cores, vert=False):
    ga, gl, gs = cores; k = CH.uid()
    x2, y2 = ("0", "1") if vert else ("1", "0")
    return k, (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{gs}"/>'
               f'<stop offset=".62" stop-color="{ga}"/><stop offset="1" stop-color="{gs}"/></linearGradient></defs>')

def _torso(p, vista):
    ga, gl, gs = p["roupa"]; ska, skl, sks = p["sk"]
    alta = p is VS.PAL["kenzo"]
    k, dg = _grad(p["roupa"])
    if vista == "lado":
        o = CH.P(PESCOCO_L, ska, skl) + dg
        o += CH.P(FEIJAO_L, f"url(#{k})", gl)
        o += CH.clip(FEIJAO_L, CH.sh("M150 340 C176 380 184 460 178 540 L150 540Z", gs, .9) +                     # costas na sombra
                     f'<path d="M232 392 C244 420 244 470 236 512" stroke="#FFFFFF" stroke-width="6" opacity=".07" fill="none"/>'
                     f'<path d="M180 514 Q210 526 246 512" stroke="{gl}" stroke-width="1.3" opacity=".35" fill="none"/>')
        if alta: o += CH.P(GOLA_L, p["gola"][0], gl, 1.6) + f'<path d="M192 351 Q212 357 235 351" stroke="#40424C" stroke-width="1.3" fill="none"/>'
        else:    o += f'<path d="M206 362 Q224 372 242 366" stroke="{p["gola"][0]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        return o
    gola = 346 if alta else 368
    T = FEIJAO_F.format(gola=gola)
    o = CH.P(PESCOCO_F, ska, skl) + dg
    o += CH.P(T, f"url(#{k})", gl)
    if vista == "frente":
        o += CH.clip(T, CH.sh("M140 350 C160 380 166 460 160 540 L140 540Z", gs, .85) +
                     f'<path d="M200 {gola+20} L200 520" stroke="{gl}" stroke-width="1.3" opacity=".35"/>'
                     f'<path d="M162 512 Q200 526 238 512" stroke="{gl}" stroke-width="1.3" opacity=".3" fill="none"/>'
                     f'<path d="M234 388 C242 420 242 460 238 500" stroke="#FFFFFF" stroke-width="7" opacity=".07" fill="none"/>')
    else:   # costas
        o += CH.clip(T, CH.sh("M240 350 C228 380 226 460 236 540 L262 540 L262 350Z", gs, .85) +
                     f'<path d="M200 382 L200 520" stroke="{gl}" stroke-width="1.3" opacity=".3"/>'
                     f'<path d="M160 418 Q180 408 192 428 M240 418 Q220 408 208 428" stroke="{gl}" stroke-width="1.2" fill="none" opacity=".35"/>')
    if alta: o += CH.P(GOLA_F, p["gola"][0], gl, 1.6) + f'<path d="M180 350 Q200 357 220 350" stroke="#40424C" stroke-width="1.3" fill="none"/>'
    else:    o += f'<path d="M181 352 Q200 {gola+2} 219 352" stroke="{p["gola"][0]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o

def _torso_lado(p): return _torso(p, "lado")
def _torso_costas(p): return _torso(p, "costas")

def _quadril(p, vista):
    ca, cl, cs = p["calca"]
    return CH.P(BACIA_L if vista == "lado" else BACIA_F, cs, cl)

def _pt_rot(p, c, ang):
    a = math.radians(ang); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

def corpo(kind, vista, pose, expr="neutro", T=0.0, piscar=False, **kw):
    if vista != "lado": expr = PF.NOME_FRENTE.get(expr, expr)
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
        pr, svg, _ = E.perna(ch, vista, pal, pal.get("larg_perna", 44), a.get("pe", 0), a.get("solta", 0) > .05 or pose.get("pulo", 0) > 0)
        itens.append((-40 + pr*.1, svg))
    # ----- tronco + cabeça (com inclinação no lado; o resto acompanha pelos pontos 3D)
    def inclina(p):
        q = E._rot_x(p, hip_c, -inc)   # positivo = inclina para a frente
        return q
    if vista == "frente":
        tr = _torso(pv, "frente")
        dh, cab = _parte_frente(kind, "cabeca", expr, closed=True, **kw) if piscar else _parte_frente(kind, "cabeca", expr, **kw)
        defs += dh
        rol = pose.get("cab_rol", 0.0)
        cab = f'<g transform="translate(0,{dy:.1f}) rotate({rol:.1f} 200 330)">{cab}</g>'
        tr = f'<g transform="translate(0,{dy:.1f})">{tr}</g>'
    elif vista == "lado":
        tr = _torso_lado(pv)
        kw2 = dict(kw, closed=True) if piscar else kw
        cab = PF.cabeca(pv, kind, expr, piscar, pose.get("cabelo", 0.0))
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
    # ----- braços (+ arma na mão)
    maos = {}
    for lado, chave in ((-1, "d"), (1, "e")):
        a, ch = _cadeia_braco(pose, chave, lado)
        pr, svg, palma = E.braco(ch, vista, pal, a.get("mao", "relaxada"), pal.get("manga_frac", 1.0))
        arma = pose.get("arma")
        if arma and arma.get("mao", "d") == chave:
            arma = dict(arma, _inc=pose.get("inc", 0.0))
            P3 = _espada3d(ch, arma)
            maos[chave + "_ponta"] = E.proj(P3["ponta"], vista)[:2]; maos[chave + "_guarda"] = E.proj(P3["guarda"], vista)[:2]
            itens.append((pr - .01, _espada_svg(P3, vista, arma, kind)))
        itens.append((pr, svg)); maos[chave] = palma
        # de lado, o braço de LÁ some atrás da cabeça; mas o que passa à frente do rosto (golpe) tem que aparecer:
        # cópia recortada só na faixa à frente da testa, por cima da cabeça (o tronco continua cobrindo o ombro)
        if vista == "lado" and pr < 0 and ch[2][2] > 30:
            k = CH.uid(); xf = 262 + 0.0
            defs += f'<clipPath id="{k}"><rect x="{xf}" y="-400" width="2000" height="{400 + OMBRO[1] + dy:.0f}"/></clipPath>'
            itens.append((7, f'<g clip-path="url(#{k})">{svg}</g>'))
    itens.sort(key=lambda t: t[0])
    return defs, "".join(s for _, s in itens), maos


# ------------------------------------------------------------------ geometria reaproveitável (desenho, rastros, contato)
def _cadeia_braco(pose, chave, lado):
    giro = pose.get("giro", 0.0); inc = pose.get("inc", 0.0); dy = pose.get("dy", 0.0)
    hip_c = (0.0, QUADRIL[1] + dy, 0.0)
    a = dict(DEF_BRACO); a.update(pose.get(chave, {}))
    S0 = E._rot_y((lado*OMBRO[0], OMBRO[1] + dy, 0.0), (0, 0, 0), giro)
    est = 1 + a.get("est", 0.0)                       # stretch do golpe (squash & stretch / smear)
    S, El, W, v, b = E.membro(S0, L_BRACO[0]*est, L_BRACO[1]*est, a["lev"], a["fle"], a["dobra"], a["tor"], lado, "frente", giro)
    if inc:
        S, El, W = (E._rot_x(p, hip_c, -inc) for p in (S, El, W))
        v = E._rot_x(v, (0, 0, 0), -inc); b = E._rot_x(b, (0, 0, 0), -inc)
    return a, (S, El, W, v, b)

L_ESPADA = 170
def _espada3d(ch, arma):
    """lâmina presa no punho: pulso=0 continua o antebraço (estocada); 90 = perpendicular (guarda); rol gira em volta do antebraço."""
    S, El, W, v, b = ch
    n = E._norm(E._add(b, v, -E._dot(b, v)))                 # perpendicular ao antebraço, no plano da dobra
    if arma.get("rol"): n = E._rodr(n, v, arma["rol"])
    if "ang" in arma:   # direção absoluta no corpo: ang 0 = para a frente, 90 = para cima, 180 = para trás, -90 = para baixo
        a, l = math.radians(arma["ang"]), math.radians(arma.get("lat", 0.0))
        d = (math.sin(l), -math.sin(a)*math.cos(l), math.cos(a)*math.cos(l))
        if arma.get("_inc"): d = E._rot_x(d, (0, 0, 0), -arma["_inc"])
    else:
        w = math.radians(arma.get("pulso", 80))
        d = E._norm(E._add(E._add((0, 0, 0), v, math.cos(w)), n, math.sin(w)))
    G = E._add(W, v, 13)
    return dict(pomo=E._add(G, d, -18), guarda=E._add(G, d, 13), ponta=E._add(G, d, 13 + arma.get("L", L_ESPADA)), dir=d, G=G)

ESPADA_COR = {"kenzo": ("#D8B24A", "#6A4A10"), "bruno": ("#A8AEB8", "#4A505A")}
def _espada_svg(P3, vista, arma, kind):
    pp = {k: E.proj(P3[k], vista) for k in ("pomo", "guarda", "ponta", "G")}
    gx, gy = pp["guarda"][:2]; tx, ty = pp["ponta"][:2]; px, py = pp["pomo"][:2]
    dx, dy = tx - gx, ty - gy; l = math.hypot(dx, dy) or 1; ux, uy = dx/l, dy/l; nx, ny = -uy, ux
    w = 6.5
    ga, gl = ESPADA_COR.get(kind, ESPADA_COR["bruno"])
    o = f'<path d="M{px:.1f} {py:.1f} L{gx:.1f} {gy:.1f}" stroke="#1A1008" stroke-width="12" stroke-linecap="round"/>'
    o += f'<path d="M{px:.1f} {py:.1f} L{gx:.1f} {gy:.1f}" stroke="#4A2C18" stroke-width="7.5" stroke-linecap="round"/>'
    ponta2 = (tx - ux*min(30, l*.25), ty - uy*min(30, l*.25))
    lam = (f"M{gx+nx*w:.1f} {gy+ny*w:.1f} L{ponta2[0]+nx*w*.9:.1f} {ponta2[1]+ny*w*.9:.1f} L{tx:.1f} {ty:.1f} "
           f"L{ponta2[0]-nx*w*.9:.1f} {ponta2[1]-ny*w*.9:.1f} L{gx-nx*w:.1f} {gy-ny*w:.1f}Z")
    o += f'<path d="{lam}" fill="#C9D2E0" stroke="#3A4250" stroke-width="2.2" stroke-linejoin="round"/>'
    o += f'<path d="M{gx+nx*w*.35:.1f} {gy+ny*w*.35:.1f} L{ponta2[0]+nx*w*.3:.1f} {ponta2[1]+ny*w*.3:.1f} L{tx:.1f} {ty:.1f}" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity=".85"/>'
    # guarda (cruzeta) perpendicular à lâmina na tela
    c = 19
    o += f'<path d="M{gx+nx*c:.1f} {gy+ny*c:.1f} L{gx-nx*c:.1f} {gy-ny*c:.1f}" stroke="{gl}" stroke-width="10" stroke-linecap="round"/>'
    o += f'<path d="M{gx+nx*c:.1f} {gy+ny*c:.1f} L{gx-nx*c:.1f} {gy-ny*c:.1f}" stroke="{ga}" stroke-width="5.5" stroke-linecap="round"/>'
    o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{ga}" stroke="{gl}" stroke-width="2"/>'
    return o

def espada_solta(x, y, ang, s, kind="bruno"):
    """espada fora da mão (desarme): centro em x,y (mundo), ângulo em graus (0 = ponta para cima)."""
    a = math.radians(ang); d = (math.sin(a), -math.cos(a), 0.0)
    G = (0.0, 0.0, 0.0)
    P3 = dict(pomo=E._add(G, d, -18), guarda=E._add(G, d, 13), ponta=E._add(G, d, 13 + L_ESPADA), G=G)
    P3 = {k: (v[0] + 200, v[1], v[2]) for k, v in P3.items()}
    svg = _espada_svg({k: (v[0] - 200, v[1], v[2]) for k, v in P3.items()}, "frente", {}, kind)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f}) translate(-200,0)">{svg}</g>'

def pontos(kind, vista, pose, x, y, s, flip=False, rot=0.0):
    """só a geometria (sem desenhar): mãos, ponta/guarda da espada e cabeça na tela — para rastros e contato."""
    out = {}
    for lado, chave in ((-1, "d"), (1, "e")):
        a, ch = _cadeia_braco(pose, chave, lado)
        hx, hy = E.proj(ch[2], vista)[:2]; vp = E.proj(E._add((0, 0, 0), ch[3], 1), vista)
        out[chave] = (hx + (vp[0]-E.CX)*18, hy + vp[1]*18)
        arma = pose.get("arma")
        if arma and arma.get("mao", "d") == chave:
            arma = dict(arma, _inc=pose.get("inc", 0.0))
            P3 = _espada3d(ch, arma)
            out[chave + "_ponta"] = E.proj(P3["ponta"], vista)[:2]; out[chave + "_guarda"] = E.proj(P3["guarda"], vista)[:2]
    sq = pose.get("sq", 1.0); sx = 1/math.sqrt(sq) if sq != 1 else 1.0
    if vista == "lado": x += pose.get("avanco", 0.0)*s*(-1 if flip else 1)
    def tela(p):
        px, py = p
        if flip: px = 400 - px
        px, py = (px-200)*s*sx, (py-806)*s*sq
        a = math.radians(rot)
        return (x + px*math.cos(a) - py*math.sin(a), y + px*math.sin(a) + py*math.cos(a))
    return {k: tela(v) for k, v in out.items()}

def boneco(kind, vista, pose, expr, x, y, s, flip=False, rot=0.0, T=0.0, piscar=None, respira=True, sombra=True, **kw):
    """posiciona o corpo (pés em x,y). Devolve (defs, svg, maos_tela)."""
    if piscar is None: piscar = any(a <= T % 4.2 < a + .1 for a in (1.3, 3.6))
    defs, b, maos = corpo(kind, vista, pose, expr, T, piscar, **kw)
    if vista == "lado": x += pose.get("avanco", 0.0)*s*(-1 if flip else 1)   # peso: o quadril vai junto, os pés ficam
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
    if vista == "lado": x += pose.get("avanco", 0.0)*s*(-1 if flip else 1)
    return x + (px - 200)*s*sx, y + (c[1] - 806)*s*sq
RAIO_CABECA = 122
