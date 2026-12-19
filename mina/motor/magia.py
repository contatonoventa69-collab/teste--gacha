"""Mina V3 — efeitos de MAGIA (SVG, coordenadas de mundo). Determinísticos: dependem só do tempo/semente.

Dois estilos próprios:
  tempestade (ciano/branco): raios com ramos, aura elétrica, relâmpago do céu, feixe trêmulo;
  arcano (violeta/dourado): círculos de runas girando (vistos de lado = elipse), orbes com rastro,
  escudo hexagonal que racha, pilares de runas que brotam do chão.
"""
import math, random

CIANO, CIANO_E, BRANCO = "#7FE6FF", "#2AA8FF", "#F4FDFF"
VIOLETA, VIOLETA_E, OURO = "#C78BFF", "#7A3CFF", "#FFD86B"

DEFS = ('<defs><filter id="mg_b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
        '<filter id="mg_b20" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="20"/></filter>'
        '<filter id="mg_b40" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="40"/></filter>'
        '<radialGradient id="mg_orbe"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#E9D2FF"/>'
        f'<stop offset=".7" stop-color="{VIOLETA}" stop-opacity=".8"/><stop offset="1" stop-color="{VIOLETA_E}" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="mg_choque"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".3" stop-color="#FFFFFF" stop-opacity=".95"/>'
        '<stop offset=".6" stop-color="#C9B8FF" stop-opacity=".6"/><stop offset="1" stop-color="#7FE6FF" stop-opacity="0"/></radialGradient>'
        '</defs>')

def _r(seed): return random.Random(seed)
def _pts(ps): return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)

# ------------------------------------------------------------------ raio (deslocamento de ponto médio)
def _zig(x0, y0, x1, y1, R, desvio, prof):
    ps = [(x0, y0), (x1, y1)]
    d = desvio
    for _ in range(prof):
        novo = [ps[0]]
        for (ax, ay), (bx, by) in zip(ps, ps[1:]):
            L = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay)/max(L, 1e-6), (bx - ax)/max(L, 1e-6)
            o = R.uniform(-1, 1)*L*d
            novo += [((ax + bx)/2 + nx*o, (ay + by)/2 + ny*o), (bx, by)]
        ps = novo; d *= .62
    return ps

def raio(x0, y0, x1, y1, seed, k=1.0, larg=1.0, cor=CIANO, ramos=3, desvio=.22, prof=6):
    """um raio com brilho (3 camadas) e ramos. k = opacidade."""
    if k <= 0: return ""
    R = _r(seed); main = _zig(x0, y0, x1, y1, R, desvio, prof)
    linhas = [(main, 1.0)]
    for _ in range(ramos):
        i = R.randrange(2, len(main) - 3); ax, ay = main[i]
        ang = math.atan2(y1 - y0, x1 - x0) + R.choice((-1, 1))*R.uniform(.4, 1.0)
        L = math.hypot(x1 - x0, y1 - y0)*R.uniform(.12, .3)
        linhas.append((_zig(ax, ay, ax + math.cos(ang)*L, ay + math.sin(ang)*L, R, .3, 4), .5))
    o = ""
    for ps, w in linhas:
        p = _pts(ps)
        o += (f'<polyline points="{p}" fill="none" stroke="{cor}" stroke-width="{30*larg*w:.1f}" opacity="{.35*k:.2f}" '
              f'stroke-linejoin="round" stroke-linecap="round" filter="url(#mg_b8)"/>'
              f'<polyline points="{p}" fill="none" stroke="{cor}" stroke-width="{11*larg*w:.1f}" opacity="{.8*k:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
              f'<polyline points="{p}" fill="none" stroke="{BRANCO}" stroke-width="{4*larg*w:.1f}" opacity="{k:.2f}" stroke-linejoin="round" stroke-linecap="round"/>')
    return o

def aura_eletrica(cx, cy, t, k=1.0, raio_=150, n=4, seed=0):
    """faíscas curtas que pulam em volta de um ponto (mão ou corpo); muda a cada 2 quadros."""
    if k <= 0: return ""
    R = _r(seed + int(t*15)); o = ""
    for i in range(n):
        a = R.uniform(0, 2*math.pi); r0 = raio_*R.uniform(.2, .6); r1 = raio_*R.uniform(.7, 1.1); da = R.uniform(-.8, .8)
        o += raio(cx + math.cos(a)*r0, cy + math.sin(a)*r0, cx + math.cos(a + da)*r1, cy + math.sin(a + da)*r1,
                  R.randrange(1 << 30), k*R.uniform(.5, 1), .45, ramos=0, prof=4, desvio=.35)
    o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{raio_*.5:.0f}" fill="{CIANO}" opacity="{.12*k:.2f}" filter="url(#mg_b20)"/>'
    return o

def relampago_ceu(x, y_chao, t, k=1.0, seed=0):
    """raio vindo do topo até (x, y_chao), com clarão no chão."""
    if k <= 0: return ""
    o = raio(x + 140, y_chao - 2400, x, y_chao, seed + int(t*20), k, 2.2, ramos=6, desvio=.16, prof=7)
    o += f'<ellipse cx="{x:.0f}" cy="{y_chao:.0f}" rx="{260*k:.0f}" ry="{60*k:.0f}" fill="{BRANCO}" opacity="{.7*k:.2f}" filter="url(#mg_b20)"/>'
    return o

# ------------------------------------------------------------------ runas
def _glifo(R, s):
    """símbolo original: 2–3 traços numa grade 3×3."""
    g = [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
    d = ""
    for _ in range(R.randint(2, 3)):
        a, b = R.sample(g, 2); d += f"M{a[0]*s:.1f} {a[1]*s:.1f} L{b[0]*s:.1f} {b[1]*s:.1f} "
    return d

def circulo_runas(x, y, r, rot, k=1.0, achata=.34, cor=VIOLETA, seed=4, n=10):
    """círculo mágico visto de lado (elipse vertical). rot = giro em graus; k = 0..1 (aparece crescendo)."""
    if k <= 0: return ""
    R = _r(seed); rr = r*(.6 + .4*k)
    g = ""
    g += f'<circle r="{rr:.0f}" fill="{cor}" opacity="{.10*k:.2f}"/>'
    g += f'<circle r="{rr:.0f}" fill="none" stroke="{cor}" stroke-width="7" opacity="{.95*k:.2f}"/>'
    g += f'<circle r="{rr*.86:.0f}" fill="none" stroke="{OURO}" stroke-width="3" opacity="{.8*k:.2f}"/>'
    g += f'<circle r="{rr*.52:.0f}" fill="none" stroke="{cor}" stroke-width="4" opacity="{.85*k:.2f}"/>'
    # hexagrama girando ao contrário
    tri = lambda f: _pts([(math.cos(math.radians(-rot*1.6 + f + i*120))*rr*.84, math.sin(math.radians(-rot*1.6 + f + i*120))*rr*.84) for i in range(3)])
    g += f'<polygon points="{tri(90)}" fill="none" stroke="{cor}" stroke-width="3.5" opacity="{.8*k:.2f}"/>'
    g += f'<polygon points="{tri(-90)}" fill="none" stroke="{cor}" stroke-width="3.5" opacity="{.8*k:.2f}"/>'
    # anel de glifos
    gl = ""
    for i in range(n):
        a = math.radians(rot + i*360/n)
        gl += (f'<g transform="translate({math.cos(a)*rr*.69:.1f},{math.sin(a)*rr*.69:.1f}) rotate({math.degrees(a) + 90:.1f})">'
               f'<path d="{_glifo(R, rr*.06)}" stroke="{OURO}" stroke-width="3.2" stroke-linecap="round" fill="none"/></g>')
    g += f'<g opacity="{k:.2f}">{gl}</g>'
    # marcas no aro
    for i in range(24):
        a = math.radians(rot*.5 + i*15)
        g += (f'<line x1="{math.cos(a)*rr:.1f}" y1="{math.sin(a)*rr:.1f}" x2="{math.cos(a)*rr*1.08:.1f}" y2="{math.sin(a)*rr*1.08:.1f}" '
              f'stroke="{cor}" stroke-width="3" opacity="{.7*k:.2f}"/>')
    glow = f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr*achata*1.1:.0f}" ry="{rr*1.1:.0f}" fill="{cor}" opacity="{.35*k:.2f}" filter="url(#mg_b20)"/>'
    return glow + f'<g transform="translate({x:.1f},{y:.1f}) scale({achata},1)">{g}</g>'

def circulo_chao(x, y, r, rot, k=1.0, cor=VIOLETA, seed=8):
    """círculo de runas deitado no chão (elipse achatada na vertical)."""
    if k <= 0: return ""
    c = circulo_runas(0, 0, r, rot, k, 1.0, cor, seed, 12)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale(1,.18)">{c}</g>'

def orbe(x, y, r, t, k=1.0, rastro=()):
    """esfera arcana com núcleo branco, rastro e mini-runas girando."""
    if k <= 0: return ""
    o = ""
    if len(rastro) > 1:
        for i, ((ax, ay), (bx, by)) in enumerate(zip(rastro, rastro[1:])):
            u = 1 - i/len(rastro)
            o += (f'<line x1="{ax:.0f}" y1="{ay:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{VIOLETA}" stroke-width="{r*1.4*u:.0f}" '
                  f'stroke-linecap="round" opacity="{.45*u*k:.2f}"/>')
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.2:.0f}" fill="{VIOLETA_E}" opacity="{.45*k:.2f}" filter="url(#mg_b20)"/>'
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*1.25:.0f}" fill="url(#mg_orbe)" opacity="{k:.2f}"/>'
    a = t*9
    o += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*1.6:.0f}" ry="{r*.5:.0f}" fill="none" stroke="{OURO}" stroke-width="3" '
          f'opacity="{.8*k:.2f}" transform="rotate({math.degrees(a):.0f} {x:.0f} {y:.0f})"/>')
    return o

def escudo_hex(x, y, h, k=1.0, rach=0.0, ponto=None, seed=2, cor=VIOLETA, achata=.36, t=0.0):
    """parede de hexágonos (de lado = oval vertical). rach 0..1 abre rachaduras a partir de 'ponto' (mundo)."""
    if k <= 0: return ""
    R = _r(seed); rr = h/2; s = rr/5.2; o = ""
    clip = f'<clipPath id="mg_cl{seed}"><circle r="{rr:.0f}"/></clipPath>'
    cel = ""
    for i in range(-7, 8):
        for j in range(-7, 8):
            cx_ = i*s*1.5; cy_ = j*s*math.sqrt(3) + (i % 2)*s*math.sqrt(3)/2
            d = math.hypot(cx_, cy_)
            if d > rr + s: continue
            pul = .5 + .5*math.sin(t*8 + d*.03 + i)
            hx = _pts([(cx_ + math.cos(math.radians(60*m))*s*.92, cy_ + math.sin(math.radians(60*m))*s*.92) for m in range(6)])
            cel += f'<polygon points="{hx}" fill="{cor}" fill-opacity="{(.06 + .12*pul)*k:.2f}" stroke="{cor}" stroke-width="3" stroke-opacity="{.75*k:.2f}"/>'
    g = clip + f'<g clip-path="url(#mg_cl{seed})">{cel}</g>'
    g += f'<circle r="{rr:.0f}" fill="none" stroke="#F0E0FF" stroke-width="6" opacity="{.9*k:.2f}"/>'
    if rach > 0 and ponto is not None:
        px, py = (ponto[0] - x)/achata, ponto[1] - y
        Rr = _r(seed + 77); cr = ""
        for m in range(7):
            a = Rr.uniform(0, 2*math.pi); L = rr*Rr.uniform(.4, 1.0)*rach
            ps = _zig(px, py, px + math.cos(a)*L, py + math.sin(a)*L, Rr, .25, 3)
            cr += f'<polyline points="{_pts(ps)}" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>'
        g += f'<g clip-path="url(#mg_cl{seed})" opacity="{k:.2f}">{cr}</g>'
    glow = f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr*achata:.0f}" ry="{rr:.0f}" fill="{cor}" opacity="{.25*k:.2f}" filter="url(#mg_b20)"/>'
    return glow + f'<g transform="translate({x:.1f},{y:.1f}) scale({achata},1)">{g}</g>'

def cacos(x, y, age, n=22, seed=9, cor=VIOLETA, dur=.8):
    """estilhaços hexagonais do escudo quebrando."""
    if not 0 <= age < dur: return ""
    R = _r(seed); o = ""; u = age/dur
    for _ in range(n):
        a = R.uniform(-math.pi*.8, math.pi*.8); v = R.uniform(300, 900)
        px = x + math.cos(a)*v*age; py = y + math.sin(a)*v*age + 900*age*age; s = R.uniform(8, 20)*(1 - u*.5)
        hx = _pts([(px + math.cos(math.radians(60*m + age*500))*s, py + math.sin(math.radians(60*m + age*500))*s) for m in range(6)])
        o += f'<polygon points="{hx}" fill="{cor}" fill-opacity=".5" stroke="#F0E0FF" stroke-width="2" opacity="{1 - u:.2f}"/>'
    return o

def pilares_runa(x0, y, direcao, t, t0, n=5, passo=120, seed=3):
    """pilares de luz violeta brotando do chão em sequência, avançando em 'direcao' (±1)."""
    o = ""
    for i in range(n):
        ti = t0 + i*.09; age = t - ti
        if not 0 <= age < .55: continue
        x = x0 + direcao*i*passo; u = age/.55
        h = 300*math.sin(min(1, age/.12)*math.pi/2)*(1 - u**3)
        w = 46*(1 - u*.4)
        o += circulo_chao(x, y, 90, t*200 + i*40, min(1, age/.08)*(1 - u), seed=seed + i)
        o += (f'<path d="M{x - w:.0f} {y:.0f} L{x - w*.3:.0f} {y - h:.0f} L{x:.0f} {y - h*1.15:.0f} L{x + w*.3:.0f} {y - h:.0f} L{x + w:.0f} {y:.0f}Z" '
              f'fill="{VIOLETA}" opacity="{.75*(1 - u):.2f}"/>'
              f'<path d="M{x - w*.35:.0f} {y:.0f} L{x:.0f} {y - h:.0f} L{x + w*.35:.0f} {y:.0f}Z" fill="#FFFFFF" opacity="{.8*(1 - u):.2f}"/>'
              f'<ellipse cx="{x:.0f}" cy="{y - h/2:.0f}" rx="{w*1.6:.0f}" ry="{h*.6 + 10:.0f}" fill="{VIOLETA_E}" opacity="{.35*(1 - u):.2f}" filter="url(#mg_b20)"/>')
    return o

# ------------------------------------------------------------------ feixes e choque
def feixe(x0, y0, x1, y1, t, cor, cor_e, larg=1.0, k=1.0, seed=0):
    """feixe contínuo com ondulação e núcleo branco."""
    if k <= 0: return ""
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0)/max(L, 1), (y1 - y0)/max(L, 1); nx, ny = -uy, ux
    o = (f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{cor_e}" stroke-width="{90*larg:.0f}" opacity="{.4*k:.2f}" '
         f'stroke-linecap="round" filter="url(#mg_b20)"/>')
    for m, (w, op, c) in enumerate(((44, .75, cor), (22, .95, "#FFFFFF"))):
        ps = []
        for i in range(25):
            u = i/24; a = math.sin(u*14 - t*40 + m)*(6 + 8*(1 - abs(u - .5)*2))*larg
            ps.append((x0 + ux*L*u + nx*a, y0 + uy*L*u + ny*a))
        o += f'<polyline points="{_pts(ps)}" fill="none" stroke="{c}" stroke-width="{w*larg:.0f}" opacity="{op*k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
    return o

def bola_choque(x, y, t, r=80, k=1.0, seed=0):
    """ponto onde os dois feixes se encontram: esfera pulsante + faíscas das duas cores."""
    if k <= 0: return ""
    p = 1 + .15*math.sin(t*50) + .08*math.sin(t*23)
    o = f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.6*p:.0f}" fill="#B9A6FF" opacity="{.45*k:.2f}" filter="url(#mg_b40)"/>'
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*p:.0f}" fill="url(#mg_choque)" opacity="{k:.2f}"/>'
    R = _r(seed + int(t*20))
    for _ in range(5):
        a = R.uniform(0, 2*math.pi); L = r*R.uniform(1.4, 2.6)
        o += raio(x, y, x + math.cos(a)*L, y + math.sin(a)*L, R.randrange(1 << 30), k*.9, .5,
                  cor=R.choice((CIANO, VIOLETA)), ramos=0, prof=4, desvio=.35)
    return o

def explosao(x, y, age, s=1.0, dur=1.1):
    """clarão + anéis + estilhaços de luz + fumaça."""
    if not 0 <= age < dur: return ""
    u = age/dur; o = ""
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(120 + 700*u**.5)*s:.0f}" fill="#FFFFFF" opacity="{max(0, 1 - u*3)*.9:.2f}" filter="url(#mg_b40)"/>'
    for i, (c, d) in enumerate(((CIANO, 0), (VIOLETA, .06), (OURO, .12))):
        v = max(0, u - d)
        if v <= 0: continue
        o += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{(80 + 900*v**.6)*s:.0f}" ry="{(60 + 520*v**.6)*s:.0f}" fill="none" '
              f'stroke="{c}" stroke-width="{(26*(1 - v))*s:.1f}" opacity="{(1 - v)*.9:.2f}"/>')
    R = _r(31)
    for _ in range(26):
        a = R.uniform(0, 2*math.pi); v = R.uniform(600, 1500)*s; L = .05
        px, py = x + math.cos(a)*v*age, y + math.sin(a)*v*age*.7
        o += (f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px - math.cos(a)*v*L:.0f}" y2="{py - math.sin(a)*v*L*.7:.0f}" '
              f'stroke="{R.choice((CIANO, VIOLETA, BRANCO))}" stroke-width="6" stroke-linecap="round" opacity="{1 - u:.2f}"/>')
    for _ in range(10):
        a = R.uniform(0, 2*math.pi); v = R.uniform(100, 300)*s
        px, py = x + math.cos(a)*v*u*1.6, y + math.sin(a)*v*u - 120*u
        o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{(40 + 120*u)*s:.0f}" fill="#6E6A8A" opacity="{.4*(1 - u)*min(1, u*5):.2f}"/>'
    return o

def brasas(x, y, t, n=14, seed=5, cores=(CIANO, VIOLETA), k=1.0, raio_=300):
    """partículas lentas que sobem e piscam (resto de magia no ar)."""
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(n):
        ph = R.uniform(0, 1); v = R.uniform(60, 140); x0 = x + R.uniform(-raio_, raio_)
        u = (t*v/400 + ph) % 1
        px = x0 + math.sin(t*2 + i)*30; py = y - u*400
        op = math.sin(u*math.pi)*k*(.5 + .5*math.sin(t*12 + i*3))
        o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{R.uniform(3, 7):.1f}" fill="{R.choice(cores)}" opacity="{op:.2f}"/>'
    return o


# ================================================================== INVOCAÇÕES (criaturas e cenas próprias)
def _eletrico(ps, seed, k, larg=1.0, cor=CIANO, fechar=False, jit=4.0):
    """contorno elétrico: cada aresta treme um pouco (muda a cada 2 quadros) + brilho."""
    if k <= 0 or len(ps) < 2: return ""
    R = _r(seed); q = []
    seq = list(ps) + ([ps[0]] if fechar else [])
    for (ax, ay), (bx, by) in zip(seq, seq[1:]):
        q += _zig(ax, ay, bx, by, R, .12, 2)[:-1]
    q.append(seq[-1]); p = _pts([(x + R.uniform(-jit, jit), y + R.uniform(-jit, jit)) for x, y in q])
    return (f'<polyline points="{p}" fill="none" stroke="{cor}" stroke-width="{26*larg:.1f}" opacity="{.3*k:.2f}" stroke-linejoin="round" filter="url(#mg_b8)"/>'
            f'<polyline points="{p}" fill="none" stroke="{cor}" stroke-width="{9*larg:.1f}" opacity="{.85*k:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{p}" fill="none" stroke="{BRANCO}" stroke-width="{3.2*larg:.1f}" opacity="{k:.2f}" stroke-linejoin="round" stroke-linecap="round"/>')

# ---- lobo-trovão (contorno próprio, de perfil olhando para +x; duas poses de galope)
_LOBO_A = [(150, -40), (122, -62), (100, -76), (92, -118), (74, -82), (40, -62), (-20, -56), (-90, -52), (-112, -46), (-196, -96),
           (-124, -26), (-112, 0), (-128, 50), (-150, 90), (-124, 92), (-96, 30), (-40, 10), (40, 14), (28, 90), (54, 92),
           (70, 20), (100, -4), (120, -20), (142, -26)]
_LOBO_B = [(156, -46), (128, -66), (106, -80), (100, -122), (80, -86), (44, -66), (-20, -62), (-90, -60), (-114, -54), (-206, -70),
           (-126, -32), (-118, -6), (-170, 36), (-214, 58), (-196, 70), (-104, 22), (-40, 6), (50, 8), (120, 44), (150, 52),
           (140, 64), (100, 6), (124, -22), (148, -30)]
def lobo(x, y, s, t, k=1.0, galope=0.0, forma=1.0, rot=0.0, flip=False, seed=0):
    """lobo de raios. forma 0..1 = quanto do contorno já se formou; galope 0..1 mistura as duas poses."""
    if k <= 0 or forma <= 0: return ""
    sx = -1 if flip else 1; a = math.radians(rot)
    def tr(p): px, py = p[0]*s*sx, p[1]*s; return (x + px*math.cos(a) - py*math.sin(a), y + px*math.sin(a) + py*math.cos(a))
    ps = [tr(((1-galope)*ax + galope*bx, (1-galope)*ay + galope*by)) for (ax, ay), (bx, by) in zip(_LOBO_A, _LOBO_B)]
    n = max(2, int(len(ps)*forma))
    o = ""
    if forma >= 1:
        o += f'<polygon points="{_pts(ps)}" fill="{CIANO_E}" opacity="{.22*k:.2f}" filter="url(#mg_b8)"/>'
    o += _eletrico(ps[:n] + ([ps[0]] if forma >= 1 else []), seed + int(t*15), k, s*1.6)
    if forma >= 1:   # olho, crina e linhas internas
        ex, ey = tr((112, -58))
        o += f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="{16*s:.0f}" fill="{BRANCO}" opacity="{k:.2f}" filter="url(#mg_b8)"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="{6*s:.0f}" fill="#FFFFFF" opacity="{k:.2f}"/>'
        o += _eletrico([tr(p) for p in ((60, -60), (20, -40), (-30, -40), (-70, -30))], seed + 3 + int(t*15), k*.6, s*.9)
        o += _eletrico([tr(p) for p in ((80, -70), (50, -100), (30, -66), (0, -96), (-20, -60))], seed + 5 + int(t*15), k*.8, s*.9)
    return o

# ---- serpente de runas (segue a trilha da cabeça)
def serpente(pts, t, k=1.0, boca=0.0, r0=52, r1=16, quebra=0.0, centro=None):
    """pts: espinha da cabeça para a cauda. quebra 0..1: os anéis se soltam e voam para fora a partir de 'centro'."""
    if k <= 0 or len(pts) < 3: return ""
    n = len(pts); o = ""
    if quebra <= 0:
        o += f'<polyline points="{_pts(pts)}" fill="none" stroke="{VIOLETA_E}" stroke-width="{r0*2.6:.0f}" opacity="{.35*k:.2f}" stroke-linecap="round" stroke-linejoin="round" filter="url(#mg_b20)"/>'
        o += f'<polyline points="{_pts(pts)}" fill="none" stroke="{VIOLETA}" stroke-width="{r0*1.1:.0f}" opacity="{.45*k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
        o += f'<polyline points="{_pts(pts)}" fill="none" stroke="#E9D2FF" stroke-width="{r0*.3:.0f}" opacity="{.5*k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
        o += f'<polyline points="{_pts(pts)}" fill="none" stroke="{OURO}" stroke-width="3" stroke-dasharray="4 14" opacity="{.9*k:.2f}"/>'
    R = _r(17)
    for i in range(n - 1, 0, -1):
        (ax, ay), (bx, by) = pts[i], pts[i - 1]
        ang = math.degrees(math.atan2(by - ay, bx - ax)); r = r0 + (r1 - r0)*i/(n - 1)
        x, y, rot, op = ax, ay, ang, k
        if quebra > 0:
            cx, cy = centro or pts[0]; d = math.hypot(ax - cx, ay - cy) + 1
            v = R.uniform(300, 800); x += (ax - cx)/d*v*quebra + R.uniform(-80, 80)*quebra; y += (ay - cy)/d*v*quebra + 500*quebra*quebra
            rot += R.uniform(-400, 400)*quebra; op = k*(1 - quebra)
        o += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*.32:.0f}" ry="{r:.0f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="none" '
              f'stroke="{VIOLETA if i % 3 else OURO}" stroke-width="{5 if i % 3 else 4}" opacity="{.9*op:.2f}"/>')
        if i % 4 == 0:
            o += f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})"><path d="{_glifo(_r(i), r*.18)}" stroke="{OURO}" stroke-width="3" fill="none" opacity="{op:.2f}"/></g>'
    if quebra <= 0:   # cabeça
        (hx, hy), (nx_, ny_) = pts[0], pts[1]; ang = math.degrees(math.atan2(hy - ny_, hx - nx_))
        b = 22*boca
        cab = (f'<path d="M-40 0 L-30 -30 L10 -40 L74 {-6 - b:.0f} L30 {-4 - b*.3:.0f} Z" fill="{VIOLETA}" fill-opacity=".45" stroke="#F1E2FF" stroke-width="4" stroke-linejoin="round"/>'
               f'<path d="M-40 0 L-30 26 L10 32 L66 {8 + b:.0f} L30 {4 + b*.3:.0f} Z" fill="{VIOLETA}" fill-opacity=".45" stroke="#F1E2FF" stroke-width="4" stroke-linejoin="round"/>'
               f'<path d="M-24 -30 L-70 -62 M-10 -36 L-48 -76" stroke="{OURO}" stroke-width="5" stroke-linecap="round"/>'
               f'<circle cx="6" cy="-18" r="9" fill="{OURO}"/><circle cx="6" cy="-18" r="18" fill="{OURO}" opacity=".5" filter="url(#mg_b8)"/>')
        o += f'<ellipse cx="{hx:.0f}" cy="{hy:.0f}" rx="110" ry="80" fill="{VIOLETA_E}" opacity="{.4*k:.2f}" filter="url(#mg_b20)"/>'
        o += f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({ang:.1f}) scale({r0/52:.2f})" opacity="{k:.2f}">{cab}</g>'
    return o

# ---- cenário de tempestade (atrás dos personagens)
def nuvens(x0, x1, y, t, k=1.0, clarao=0.0, seed=21):
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(26):
        x = x0 + (x1 - x0)*R.random() + math.sin(t*.6 + i)*30; yy = y + R.uniform(-90, 90); r = R.uniform(120, 260)*(.6 + .4*k)
        o += f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{r:.0f}" fill="#262B45" opacity="{.85*k:.2f}" filter="url(#mg_b20)"/>'
    if clarao > 0:
        Rc = _r(seed + int(t*8))
        for _ in range(3):
            x = x0 + (x1 - x0)*Rc.random()
            o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{Rc.uniform(160, 300):.0f}" fill="#BFE9FF" opacity="{.3*clarao*k:.2f}" filter="url(#mg_b40)"/>'
    return o

def chuva(cx, cy, w, h, t, k=1.0, seed=2):
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(70):
        x = cx - w/2 + R.random()*w; v = R.uniform(1800, 2600); y0 = R.random()*h
        y = cy - h/2 + (y0 + t*v) % h; x += -(y - cy)*.18
        o += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + 10:.0f}" y2="{y - 54:.0f}" stroke="#A9C8F0" stroke-width="2.5" opacity="{.35*k:.2f}"/>'
    return o

def onda_chao(x, y, age, cor=CIANO, s=1.0, dur=.6):
    if not 0 <= age < dur: return ""
    u = age/dur; r = (60 + 700*eo(u))*s
    return (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*.14:.0f}" fill="none" stroke="{cor}" stroke-width="{16*(1-u):.1f}" opacity="{1-u:.2f}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*.7:.0f}" ry="{r*.1:.0f}" fill="{cor}" opacity="{.25*(1-u):.2f}" filter="url(#mg_b8)"/>')
def eo(u): return 1 - (1 - u)**3

# ---- portal (deitado no chão ou em pé no ar)
def portal(x, y, r, t, k=1.0, deitado=True, seed=50):
    if k <= 0: return ""
    rr = r*k
    sw = ""
    for i in range(5):
        a0 = t*300 + i*72
        sw += (f'<path d="M0 0 Q{math.cos(math.radians(a0))*rr*.5:.0f} {math.sin(math.radians(a0))*rr*.5:.0f} {math.cos(math.radians(a0 + 70))*rr*.9:.0f} '
               f'{math.sin(math.radians(a0 + 70))*rr*.9:.0f}" stroke="{VIOLETA}" stroke-width="6" fill="none" opacity=".7"/>')
    g = (f'<circle r="{rr*1.05:.0f}" fill="{VIOLETA_E}" opacity=".5" filter="url(#mg_b20)"/>'
         f'<circle r="{rr*.92:.0f}" fill="#0B0618"/>{sw}')
    g = f'<g opacity="{k:.2f}">{g}</g>' + circulo_runas(0, 0, r*1.08, t*120, k, 1.0, seed=seed, n=12)
    sc = "scale(1,.2)" if deitado else "scale(.42,1)"
    return f'<g transform="translate({x:.1f},{y:.1f}) {sc}">{g}</g>'

# ---- pássaros de runa
def passaro(x, y, ang, t, k=1.0, rastro=()):
    if k <= 0: return ""
    o = ""
    if len(rastro) > 1:
        o += f'<polyline points="{_pts(rastro)}" fill="none" stroke="{VIOLETA}" stroke-width="6" opacity="{.35*k:.2f}" stroke-linecap="round"/>'
    f = math.sin(t*40)*16
    g = (f'<path d="M26 0 L-6 -8 L-16 0 L-6 8 Z" fill="#F1E2FF"/>'
         f'<path d="M4 -4 L-14 {-26 - f:.0f} L-22 {-20 - f*.6:.0f} L-8 -2 Z M4 4 L-14 {26 + f:.0f} L-22 {20 + f*.6:.0f} L-8 2 Z" fill="{VIOLETA}" stroke="{OURO}" stroke-width="2"/>')
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="{VIOLETA_E}" opacity="{.45*k:.2f}" filter="url(#mg_b8)"/>'
    o += f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale(1.3)" opacity="{k:.2f}">{g}</g>'
    return o

# ---- tornado elétrico
def tornado(x, y, h, t, k=1.0, seed=60):
    if k <= 0: return ""
    o = f'<ellipse cx="{x:.0f}" cy="{y - h/2:.0f}" rx="{220*k:.0f}" ry="{h/2:.0f}" fill="{CIANO_E}" opacity="{.16*k:.2f}" filter="url(#mg_b40)"/>'
    n = 16
    for i in range(n):
        u = i/(n - 1); yy = y - u*h*k; r = (90 + 230*u**1.3)*(.6 + .4*k); ph = t*14 + i*.7
        dx = math.sin(ph*.5 + i)*20
        o += (f'<ellipse cx="{x + dx:.0f}" cy="{yy:.0f}" rx="{r:.0f}" ry="{r*.16:.0f}" fill="none" stroke="{CIANO}" stroke-width="{4 + 4*u:.1f}" '
              f'stroke-dasharray="{r*1.2:.0f} {r*.8:.0f}" stroke-dashoffset="{-ph*80:.0f}" opacity="{(.35 + .5*u)*k:.2f}"/>')
    R = _r(seed + int(t*15))
    for _ in range(3):
        u0 = R.uniform(0, .6); u1 = u0 + R.uniform(.2, .4)
        a0, a1 = R.uniform(0, 6.3), R.uniform(0, 6.3)
        r0, r1 = 90 + 230*u0**1.3, 90 + 230*u1**1.3
        o += raio(x + math.cos(a0)*r0, y - u0*h*k, x + math.cos(a1)*r1, y - u1*h*k, R.randrange(1 << 30), k, .7, ramos=1, prof=5)
    Rd = _r(seed)
    for i in range(18):   # detritos girando
        u = Rd.random(); a = t*(6 + Rd.random()*4) + i; r = 90 + 230*u**1.3
        px, py = x + math.cos(a)*r, y - u*h*k + math.sin(a)*r*.16
        o += f'<rect x="{px:.0f}" y="{py:.0f}" width="9" height="9" fill="#9BA3C8" opacity="{.7*k:.2f}" transform="rotate({a*60:.0f} {px:.0f} {py:.0f})"/>'
    return o

# ---- lança de raio
def lanca(x0, y0, x1, y1, t, k=1.0, seed=70):
    """lança do cabo (x0,y0) à ponta (x1,y1)."""
    if k <= 0: return ""
    L = math.hypot(x1 - x0, y1 - y0); ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    g = (f'<rect x="0" y="-26" width="{L:.0f}" height="52" rx="26" fill="{CIANO_E}" opacity=".45" filter="url(#mg_b8)"/>'
         f'<rect x="0" y="-7" width="{L - 40:.0f}" height="14" rx="7" fill="{CIANO}"/><rect x="0" y="-3" width="{L - 40:.0f}" height="6" rx="3" fill="#FFFFFF"/>'
         f'<path d="M{L - 60:.0f} 0 L{L - 80:.0f} -26 L{L + 20:.0f} 0 L{L - 80:.0f} 26 Z" fill="{BRANCO}" stroke="{CIANO}" stroke-width="5"/>'
         f'<path d="M30 -24 L10 0 L30 24" fill="none" stroke="{CIANO}" stroke-width="6"/>')
    o = f'<g transform="translate({x0:.1f},{y0:.1f}) rotate({ang:.1f})" opacity="{k:.2f}">{g}</g>'
    R = _r(seed + int(t*20))
    for _ in range(3):
        u = R.uniform(.1, .9); px, py = x0 + (x1 - x0)*u, y0 + (y1 - y0)*u; a = R.uniform(0, 6.3)
        o += raio(px, py, px + math.cos(a)*70, py + math.sin(a)*70, R.randrange(1 << 30), k*.8, .45, ramos=0, prof=3)
    return o

def neve_glifos(cx, cy, w, h, t, k=1.0, seed=80, n=26):
    """fragmentos de runa caindo devagar (depois da magia)."""
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(n):
        x = cx - w/2 + R.random()*w + math.sin(t*1.5 + i)*25; y = cy - h/2 + (R.random()*h + t*R.uniform(60, 130)) % h
        op = k*(.5 + .5*math.sin(t*5 + i*2))
        o += f'<g transform="translate({x:.0f},{y:.0f}) rotate({t*60 + i*30:.0f})" opacity="{op:.2f}"><path d="{_glifo(_r(i + seed), 7)}" stroke="{OURO if i % 2 else VIOLETA}" stroke-width="3" fill="none"/></g>'
    return o
