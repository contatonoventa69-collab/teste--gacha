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
