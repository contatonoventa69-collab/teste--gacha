"""Estilo "traço grosso": cabeça grande e redonda com contorno preto grosso, corpo de linha grossa,
punhos redondos e pés pretos. Usa o mesmo esqueleto e as mesmas poses da Mina (boneco.py),
então qualquer luta já coreografada pode ser desenhada neste estilo trocando BN.boneco por traco.boneco.

Também traz o cenário do estilo (cinza, montanhas em camadas, mato e laje de pedra).
"""
import math
from . import esqueleto as E, boneco as BN

TINTA = "#151515"
LW_MEMBRO = 22          # espessura de braço/perna/tronco (unidades locais; ×s na tela)
LW_CAB = 13             # contorno da cabeça
R_CAB = 140             # raio da cabeça
R_PUNHO = 21
PELE = {"kenzo": ("#F5F4F0", "#D9D7D0"), "bruno": ("#F5F4F0", "#D9D7D0")}

def _pt_rot(p, c, ang):
    a = math.radians(ang); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0] + x*math.cos(a) - y*math.sin(a), c[1] + x*math.sin(a) + y*math.cos(a))

def _linha(pts, w=LW_MEMBRO, cor=TINTA):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def _pe(ax, ay, fx, solto, pe_ang=0.0):
    """pé: bota preta arredondada apontando para fx (+1 direita, -1 esquerda, 0 de frente)."""
    if abs(fx) < .5:
        return f'<ellipse cx="{ax:.1f}" cy="{ay+8:.1f}" rx="22" ry="15" fill="{TINTA}"/>'
    s = 1 if fx > 0 else -1
    rot = (pe_ang if solto else 0)*s
    return (f'<g transform="translate({ax:.1f},{ay:.1f}) rotate({rot:.1f}) scale({s},1)">'
            f'<path d="M-16 -6 C-4 -14 22 -10 36 0 C46 8 46 20 34 22 L-18 22 C-28 22 -30 4 -16 -6Z" fill="{TINTA}"/></g>')

# ------------------------------------------------------------------ rosto
# (sobrancelha: ângulo interno; olho: forma; boca)
ROSTO = {
    "neutro": ("reta", "ponto", "reta"), "serio": ("reta", "ponto", "reta"),
    "determinado": ("brava", "ponto", "brava"), "irritado": ("brava", "ponto", "brava"),
    "furioso": ("muito", "ponto", "dentes"), "grito": ("muito", "ponto", "grito"),
    "surpreso": ("alta", "redondo", "o"), "choque": ("alta", "redondo", "o"),
    "panico": ("triste", "redondo", "tremida"), "dor": ("triste", "fechado", "dentes"),
    "cansada": ("triste", "meio", "aberta"), "feliz": ("alta", "feliz", "sorriso"),
    "sorrindo": ("reta", "ponto", "sorriso"), "nocaute": ("nada", "x", "aberta"),
}

def _rosto(cx, cy, r, o, expr, piscar):
    sb, ol, bo = ROSTO.get(expr, ROSTO["neutro"])
    if piscar and ol in ("ponto", "redondo"): ol = "fechado_reto"
    g = ""
    # dois olhos (3/4): o de lá mais perto do contorno e um pouco menor
    olhos = [(cx + o - .30*r, cy + .02*r, .86), (cx + o + .22*r, cy + .02*r, 1.0)] if o else \
            [(cx - .27*r, cy + .02*r, 1.0), (cx + .27*r, cy + .02*r, 1.0)]
    for i, (ex, ey, k) in enumerate(olhos):
        lado = -1 if i == 0 else 1            # -1 = olho da esquerda da tela
        if ol == "ponto":   g += f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{11*k:.1f}" ry="{17:.1f}" fill="{TINTA}"/>'
        elif ol == "redondo":
            g += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{20*k:.1f}" fill="#fff" stroke="{TINTA}" stroke-width="7"/>'
            g += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{6*k:.1f}" fill="{TINTA}"/>'
        elif ol == "fechado":   # >  <
            d = 13*k
            g += _linha([(ex - lado*d, ey - d), (ex + lado*d, ey), (ex - lado*d, ey + d)], 8)
        elif ol == "fechado_reto": g += _linha([(ex - 12*k, ey), (ex + 12*k, ey)], 8)
        elif ol == "meio":
            g += f'<path d="M{ex-12*k:.1f} {ey:.1f} A{12*k:.1f} {12*k:.1f} 0 0 0 {ex+12*k:.1f} {ey:.1f}Z" fill="{TINTA}"/>'
            g += _linha([(ex - 15*k, ey), (ex + 15*k, ey)], 6)
        elif ol == "feliz": g += f'<path d="M{ex-13*k:.1f} {ey+5:.1f} Q{ex:.1f} {ey-15:.1f} {ex+13*k:.1f} {ey+5:.1f}" fill="none" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/>'
        elif ol == "x":
            d = 12*k; g += _linha([(ex-d, ey-d), (ex+d, ey+d)], 7) + _linha([(ex-d, ey+d), (ex+d, ey-d)], 7)
        # sobrancelha: lado de dentro fica perto do centro do rosto
        dentro = 1 if (ex < cx + o - .04*r) else -1    # para onde fica o meio do rosto
        bx0, bx1 = ex - dentro*20*k, ex + dentro*17*k    # fora -> dentro
        alt = {"reta": (0, 0), "brava": (-4, 12), "muito": (-8, 20), "alta": (-12, -12), "triste": (6, -10)}.get(sb)
        if alt:
            by = ey - 38
            g += _linha([(bx0, by + alt[0]), (bx1, by + alt[1])], 12 if sb in ("brava", "muito") else 10)
    # boca
    mx, my = cx + o*.9 - .03*r, cy + .42*r
    if bo == "reta":    g += _linha([(mx - 16, my), (mx + 16, my)], 8)
    elif bo == "brava": g += f'<path d="M{mx-20:.1f} {my+6:.1f} Q{mx:.1f} {my-12:.1f} {mx+20:.1f} {my+6:.1f}" fill="none" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/>'
    elif bo == "sorriso": g += f'<path d="M{mx-22:.1f} {my-6:.1f} Q{mx:.1f} {my+18:.1f} {mx+22:.1f} {my-6:.1f}" fill="none" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/>'
    elif bo == "o":     g += f'<ellipse cx="{mx:.1f}" cy="{my+4:.1f}" rx="11" ry="15" fill="{TINTA}"/>'
    elif bo in ("grito", "aberta"):
        h = 22 if bo == "grito" else 12
        g += f'<path d="M{mx-22:.1f} {my-6:.1f} Q{mx:.1f} {my-14:.1f} {mx+22:.1f} {my-6:.1f} Q{mx+12:.1f} {my+h+10:.1f} {mx:.1f} {my+h+10:.1f} Q{mx-12:.1f} {my+h+10:.1f} {mx-22:.1f} {my-6:.1f}Z" fill="{TINTA}"/>'
        if bo == "grito": g += f'<path d="M{mx-10:.1f} {my+h+4:.1f} Q{mx:.1f} {my+h-6:.1f} {mx+10:.1f} {my+h+4:.1f}Z" fill="#C8404A"/>'
    elif bo == "dentes":
        g += f'<rect x="{mx-21:.1f}" y="{my-9:.1f}" width="42" height="18" rx="6" fill="#fff" stroke="{TINTA}" stroke-width="7"/>'
        g += _linha([(mx - 18, my), (mx + 18, my)], 4)
    elif bo == "tremida": g += _linha([(mx - 22, my), (mx - 11, my - 6), (mx, my + 2), (mx + 11, my - 6), (mx + 22, my)], 7)
    return g

def _cabeca(kind, cx, cy, vista, expr, piscar, mola=0.0, flip_local=False):
    pele, somb = PELE.get(kind, PELE["kenzo"])
    r = R_CAB
    o = .34*r if vista == "lado" else 0.0
    k = BN.CH.uid() if hasattr(BN, "CH") else f"c{abs(hash((cx, cy, kind))) % 10**8}"
    g = f'<clipPath id="{k}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath>'
    g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{pele}"/>'
    # sombra chapada: meia-lua embaixo, do lado de trás
    g += f'<g clip-path="url(#{k})"><circle cx="{cx - .32*r:.1f}" cy="{cy + .30*r:.1f}" r="{r*1.02:.1f}" fill="{somb}"/>' \
         f'<circle cx="{cx + .06*r:.1f}" cy="{cy - .08*r:.1f}" r="{r*1.0:.1f}" fill="{pele}"/></g>'
    if vista != "costas": g += _rosto(cx, cy, r, o, expr, piscar)
    if kind == "bruno":   # faixa na testa com pontas que balançam atrás (mola do cabelo)
        g += f'<g clip-path="url(#{k})"><rect x="{cx-r:.1f}" y="{cy - .62*r:.1f}" width="{2*r:.1f}" height="{.2*r:.1f}" fill="#C8303A"/></g>'
        if vista != "frente":
            bx, by = cx - .93*r, cy - .52*r
            a = 12 + mola*1.6
            for i, (L, da) in enumerate(((95, 0), (78, 16))):
                ang = math.radians(180 + a + da)
                tx, ty = bx + math.cos(ang)*L, by - math.sin(ang)*L*.55 + 22 + i*10
                g += f'<path d="M{bx:.1f} {by-10:.1f} Q{(bx+tx)/2:.1f} {by - 18 + i*8:.1f} {tx:.1f} {ty:.1f} L{tx+6:.1f} {ty+14:.1f} Q{(bx+tx)/2:.1f} {by + 8 + i*8:.1f} {bx:.1f} {by+10:.1f}Z" fill="#C8303A" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round"/>'
        g += f'<path d="M{cx-r:.1f} {cy - .62*r:.1f} H{cx+r:.1f} M{cx-r:.1f} {cy - .42*r:.1f} H{cx+r:.1f}" stroke="{TINTA}" stroke-width="6" clip-path="url(#{k})"/>'
    g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{TINTA}" stroke-width="{LW_CAB}"/>'
    return g

# ------------------------------------------------------------------ espada (lâmina larga, contorno grosso)
def _espada(P3, vista):
    pp = {k: E.proj(P3[k], vista) for k in ("pomo", "guarda", "ponta")}
    gx, gy = pp["guarda"][:2]; tx, ty = pp["ponta"][:2]; px, py = pp["pomo"][:2]
    dx, dy = tx - gx, ty - gy; l = math.hypot(dx, dy) or 1; ux, uy = dx/l, dy/l; nx, ny = -uy, ux
    w = 17
    p2 = (tx - ux*min(46, l*.3), ty - uy*min(46, l*.3))
    lam = (f"M{gx+nx*w:.1f} {gy+ny*w:.1f} L{p2[0]+nx*w:.1f} {p2[1]+ny*w:.1f} L{tx:.1f} {ty:.1f} "
           f"L{p2[0]-nx*w:.1f} {p2[1]-ny*w:.1f} L{gx-nx*w:.1f} {gy-ny*w:.1f}Z")
    meia = f"M{gx:.1f} {gy:.1f} L{p2[0]:.1f} {p2[1]:.1f} L{tx:.1f} {ty:.1f} L{p2[0]-nx*w:.1f} {p2[1]-ny*w:.1f} L{gx-nx*w:.1f} {gy-ny*w:.1f}Z"
    o = _linha([(px, py), (gx, gy)], 20, TINTA) + _linha([(px, py), (gx, gy)], 9, "#8A2A22")
    o += f'<path d="{lam}" fill="#D7D7D7"/><path d="{meia}" fill="#A9A9A9"/>'
    o += f'<path d="{lam}" fill="none" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'
    c = 30
    o += f'<path d="M{gx+nx*c:.1f} {gy+ny*c:.1f} L{gx-nx*c:.1f} {gy-ny*c:.1f}" stroke="{TINTA}" stroke-width="22" stroke-linecap="round"/>'
    o += f'<path d="M{gx+nx*c:.1f} {gy+ny*c:.1f} L{gx-nx*c:.1f} {gy-ny*c:.1f}" stroke="#C8303A" stroke-width="10" stroke-linecap="round"/>'
    return o

def espada_solta(x, y, ang, s, kind="bruno"):
    a = math.radians(ang); d = (math.sin(a), -math.cos(a), 0.0); G = (0.0, 0.0, 0.0)
    P3 = dict(pomo=E._add(G, d, -18), guarda=E._add(G, d, 13), ponta=E._add(G, d, 13 + BN.L_ESPADA))
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f}) translate(-200,0)">{_espada(P3, "frente")}</g>'

# ------------------------------------------------------------------ corpo
def corpo(kind, vista, pose, expr="neutro", T=0.0, piscar=False):
    giro = pose.get("giro", 0.0); inc = pose.get("inc", 0.0) if vista == "lado" else 0.0; dy = pose.get("dy", 0.0)
    hip = (200, BN.QUADRIL[1] + dy)
    itens = []
    # pernas
    for lado, chave in ((-1, "pd"), (1, "pe")):
        a = dict(BN.DEF_PERNA); a.update(pose.get(chave, {}))
        H = (lado*BN.QUADRIL[0]*.5, BN.QUADRIL[1] + dy, 0.0)
        ch = E.membro(H, *BN.L_PERNA, a["lev"], a["fle"], a["dobra"], 0, lado, "tras")
        ps = [E.proj(p, vista) for p in ch[:3]]
        fp = E.proj(E._rodr((0, 0, 1), (1, 0, 0), 0), vista); fx = (fp[0] - E.CX)
        solto = a.get("solta", 0) > .05 or pose.get("pulo", 0) > 0
        svg = _linha([(p[0], p[1]) for p in ps]) + _pe(ps[2][0], ps[2][1], fx if abs(fx) > .5 else 0, solto, a.get("pe", 0))
        itens.append((-40 + (ps[1][2] + ps[2][2])*.05, svg))
    # tronco (do quadril ao pescoço), inclina em volta do quadril
    pesc = _pt_rot((205, 372 + dy), hip, inc)
    itens.append((-15, _linha([hip, pesc])))
    # cabeça
    ci = pose.get("cab_inc", 0.0) if vista == "lado" else -pose.get("cab_rol", 0.0)
    c = _pt_rot((205, 222 + dy), (210, 330 + dy), ci)
    c = _pt_rot(c, hip, inc)
    itens.append((6, _cabeca(kind, c[0], c[1], vista, expr, piscar, pose.get("cabelo", 0.0))))
    # braços (+ espada)
    maos = {}
    for lado, chave in ((-1, "d"), (1, "e")):
        a, ch = BN._cadeia_braco(pose, chave, lado)
        ps = [E.proj(p, vista) for p in ch[:3]]
        pr = (ps[1][2] + ps[2][2])/2
        svg = _linha([(p[0], p[1]) for p in ps])
        arma = pose.get("arma"); sw = ""
        if arma and arma.get("mao", "d") == chave:
            P3 = BN._espada3d(ch, dict(arma, _inc=pose.get("inc", 0.0)))
            maos[chave + "_ponta"] = E.proj(P3["ponta"], vista)[:2]; maos[chave + "_guarda"] = E.proj(P3["guarda"], vista)[:2]
            sw = _espada(P3, vista)
        svg = sw + svg + f'<circle cx="{ps[2][0]:.1f}" cy="{ps[2][1]:.1f}" r="{R_PUNHO}" fill="{TINTA}"/>'
        maos[chave] = (ps[2][0], ps[2][1])
        # braço de lá: atrás do tronco; braço de cá: na frente de tudo
        itens.append(((-30 if pr < 0 else 10) + pr*.01, svg))
    itens.sort(key=lambda t: t[0])
    return "".join(s for _, s in itens), maos

def boneco(kind, vista, pose, expr, x, y, s, flip=False, rot=0.0, T=0.0, piscar=None, respira=True, sombra=True, **kw):
    """mesma assinatura de boneco.boneco: devolve (defs, svg, maos_tela)."""
    if piscar is None: piscar = any(a <= T % 4.2 < a + .1 for a in (1.3, 3.6))
    b, maos = corpo(kind, vista, pose, expr, T, piscar)
    if vista == "lado": x += pose.get("avanco", 0.0)*s*(-1 if flip else 1)
    sq = pose.get("sq", 1.0)
    sy = sq*(1 + .01*math.sin(T*3.2 + x*.01)) if respira else sq
    sx = 1/math.sqrt(sq) if sq != 1 else 1.0
    f = " translate(400,0) scale(-1,1)" if flip else ""
    o = ""
    if sombra: o += f'<ellipse cx="{x:.0f}" cy="{y+2:.0f}" rx="{80*s:.0f}" ry="{12*s:.0f}" fill="#000" opacity="0.25"/>'
    o += f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s*sx:.4f},{s*sy:.4f}) translate(-200,-806){f}">{b}</g>'
    def tela(p):
        px, py = p
        if flip: px = 400 - px
        px, py = (px-200)*s*sx, (py-806)*s*sy
        a = math.radians(rot)
        return (x + px*math.cos(a) - py*math.sin(a), y + px*math.sin(a) + py*math.cos(a))
    return "", o, {k: tela(v) for k, v in maos.items()}

# ------------------------------------------------------------------ cenário
CORES_CINZA = dict(ceu=("#5E5E5E", "#454545"), m=("#555555", "#4A4A4A", "#3D3D3D"), mato="#2C2C2C",
                   chao="#2E2E2E", laje=("#B4B4B4", "#7C7C7C", "#9C9C9C"))
def cenario(pes_y, x0=-2500, x1=3600, ceu_y=-2500, laje=(-600, 1700), cores=None, extra_ceu=""):
    """céu cinza em degradê, três camadas de montanha, mato escuro e uma laje de pedra clara sob os pés (mundo)."""
    import random
    rnd = random.Random(7); C = dict(CORES_CINZA, **(cores or {}))
    g = (f'<defs><linearGradient id="ceuTG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["ceu"][0]}"/>'
         f'<stop offset="1" stop-color="{C["ceu"][1]}"/></linearGradient></defs>'
         f'<rect x="{x0}" y="{ceu_y}" width="{x1-x0}" height="{pes_y - ceu_y + 600}" fill="url(#ceuTG)"/>') + extra_ceu
    def serra(base, alt, passo, cor, seed):
        r = random.Random(seed); pts = [(x0, base)]; x = x0
        while x < x1:
            x += passo*(.6 + r.random()*.8); pts.append((x, base - alt*(.35 + r.random()*.65)))
            x += passo*(.4 + r.random()*.5); pts.append((x, base - alt*(.05 + r.random()*.3)))
        pts += [(x1, base), (x1, base + 3000), (x0, base + 3000)]
        d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + "Z"
        return f'<path d="{d}" fill="{cor}" stroke="{cor}" stroke-width="30" stroke-linejoin="round"/>'
    g += serra(pes_y - 520, 1100, 620, C["m"][0], 1)
    g += serra(pes_y - 300, 700, 420, C["m"][1], 2)
    g += serra(pes_y - 130, 380, 280, C["m"][2], 3)
    # mato: tufos pontudos escuros
    tufos = ""
    x = x0
    while x < x1:
        w = 90 + rnd.random()*160; h = 70 + rnd.random()*120; by = pes_y - 30 + rnd.random()*30
        d = f"M{x:.0f} {by:.0f}"
        n = 5 + int(rnd.random()*4)
        for i in range(n):
            px = x + w*(i + .5)/n; d += f" L{px:.0f} {by - h*(.5 + rnd.random()*.5):.0f} L{x + w*(i+1)/n:.0f} {by - h*.15:.0f}"
        d += f" L{x+w:.0f} {by+40:.0f} L{x:.0f} {by+40:.0f}Z"
        tufos += f'<path d="{d}" fill="{C["mato"]}"/>'
        x += w*(.5 + rnd.random()*.8)
    g += tufos
    g += f'<rect x="{x0}" y="{pes_y - 10}" width="{x1-x0}" height="2000" fill="{C["chao"]}"/>'
    # laje de pedra (topo claro, face mais escura)
    lx0, lx1 = laje
    g += (f'<path d="M{lx0} {pes_y+20} L{lx0+60} {pes_y-14} L{lx1-80} {pes_y-22} L{lx1} {pes_y+8} L{lx1-40} {pes_y+170} L{lx1-300} {pes_y+230} L{lx0+260} {pes_y+215} L{lx0+30} {pes_y+160}Z" fill="{C["laje"][1]}"/>'
          f'<path d="M{lx0} {pes_y+20} L{lx0+60} {pes_y-14} L{lx1-80} {pes_y-22} L{lx1} {pes_y+8} Z" fill="{C["laje"][0]}"/>'
          f'<path d="M{lx0+200} {pes_y+2} L{lx0+520} {pes_y-4} M{lx1-500} {pes_y-6} L{lx1-260} {pes_y-2}" stroke="{C["laje"][2]}" stroke-width="5" stroke-linecap="round"/>')
    return g
