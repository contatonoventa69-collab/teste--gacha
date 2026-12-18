"""Mina V3 — efeitos (SVG) por gênero. Todos determinísticos: dependem só do tempo desde o evento (age).
Coordenadas de mundo (passam pela câmera) salvo indicação 'tela'."""
import math, random
from . import nucleo as N

def _r(seed): return random.Random(seed)

# ---------------------------------------------------------------- luta
def linhas_velocidade(cx, cy, T, k=1.0, cor="#FFFFFF", n=46, r0=380, seed=1):
    """linhas radiais de ação (tela). k = intensidade 0..1."""
    if k <= 0: return ""
    R = _r(seed + int(T*20)); o = ""
    for i in range(n):
        a = i/n*2*math.pi + R.uniform(-.05, .05); r1 = r0 + R.uniform(0, 160); L = R.uniform(400, 900)
        w = R.uniform(4, 14)*k; x1, y1 = cx + math.cos(a)*r1, cy + math.sin(a)*r1; x2, y2 = cx + math.cos(a)*(r1 + L), cy + math.sin(a)*(r1 + L)
        nx, ny = -math.sin(a)*w, math.cos(a)*w
        o += f'<path d="M{x1:.0f} {y1:.0f} L{x2 + nx:.0f} {y2 + ny:.0f} L{x2 - nx:.0f} {y2 - ny:.0f}Z" fill="{cor}" opacity="{.75*k:.2f}"/>'
    return o

def impacto(x, y, age, s=1.0, cor="#FFF4C0"):
    """estrela de impacto + anel que expande (0–0.35 s)."""
    if not 0 <= age < .35: return ""
    u = age/.35; r = (60 + 260*u)*s; o = ""
    pts = " ".join(f"{x + math.cos(i*math.pi/8)*(r if i % 2 == 0 else r*.45):.0f},{y + math.sin(i*math.pi/8)*(r if i % 2 == 0 else r*.45):.0f}" for i in range(16))
    o += f'<polygon points="{pts}" fill="{cor}" opacity="{(1 - u)*.95:.2f}"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r*1.15:.0f}" fill="none" stroke="#FFF" stroke-width="{14*(1 - u)*s:.1f}" opacity="{1 - u:.2f}"/>'
    return o

def faiscas(x, y, age, n=26, seed=3, cor="#FFD25A", vel=900, g=1400, dur=.6):
    if not 0 <= age < dur: return ""
    R = _r(seed); o = ""
    for i in range(n):
        a = R.uniform(-math.pi, math.pi); v = R.uniform(.35, 1)*vel
        px, py = x + math.cos(a)*v*age, y + math.sin(a)*v*age + .5*g*age*age
        vx, vy = math.cos(a)*v, math.sin(a)*v + g*age; L = .03
        op = 1 - age/dur
        o += f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px - vx*L:.0f}" y2="{py - vy*L:.0f}" stroke="{cor}" stroke-width="5" stroke-linecap="round" opacity="{op:.2f}"/>'
    return o

def poeira(x, y, age, n=9, seed=5, cor="#D8CCC0", s=1.0, dur=.9, vento=0.0):
    if not 0 <= age < dur: return ""
    R = _r(seed); o = ""; u = age/dur
    for i in range(n):
        a = R.uniform(math.pi*1.05, math.pi*1.95); v = R.uniform(80, 260)*s
        px = x + math.cos(a)*v*u*1.4 + vento*age*R.uniform(.6, 1.2); py = y + math.sin(a)*v*u*.45
        r = (18 + 50*u)*s*R.uniform(.7, 1.3)
        o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.0f}" fill="{cor}" opacity="{.55*(1 - u):.2f}"/>'
    return o

def flash_tela(age, dur=.12, cor="#FFFFFF"):
    if not 0 <= age < dur: return ""
    return f'<rect width="{N.W}" height="{N.H}" fill="{cor}" opacity="{(1 - age/dur)*.8:.2f}"/>'

# ---------------------------------------------------------------- comédia
def gota_suor(x, y, age, s=1.0, dur=.9):
    if not 0 <= age < dur: return ""
    u = age/dur; yy = y + 50*u*u*s; op = min(1, (1 - u)*2)
    return (f'<path d="M{x} {yy - 26*s:.0f} Q{x + 16*s:.0f} {yy:.0f} {x} {yy + 10*s:.0f} Q{x - 16*s:.0f} {yy:.0f} {x} {yy - 26*s:.0f}Z" '
            f'fill="#9AD8FF" stroke="#3A8AC8" stroke-width="{3*s:.1f}" opacity="{op:.2f}"/>')

def emote(x, y, age, tipo="!", s=1.0, dur=1.2):
    """ícone de mangá que salta (com ultrapassagem) e some."""
    if not 0 <= age < dur: return ""
    k = N.back(N.seg(age, 0, .22), 2.2)*s; op = 1 - N.seg(age, dur - .2, dur); bob = math.sin(age*14)*4*(1 - N.seg(age, 0, .5))
    g = f'<g transform="translate({x},{y + bob:.1f}) scale({k:.3f})" opacity="{op:.2f}">'
    if tipo == "!":
        g += '<path d="M-14 -90 L14 -90 L8 -20 L-8 -20Z" fill="#FF4A4A" stroke="#8A1010" stroke-width="5" stroke-linejoin="round"/><circle cx="0" cy="4" r="11" fill="#FF4A4A" stroke="#8A1010" stroke-width="5"/>'
    elif tipo == "?":
        g += '<path d="M-26 -60 Q-26 -96 4 -96 Q34 -96 32 -66 Q30 -44 6 -36 L6 -16" fill="none" stroke="#4A7AFF" stroke-width="16" stroke-linecap="round"/><circle cx="6" cy="8" r="10" fill="#4A7AFF"/>'
    elif tipo == "raiva":
        for r in range(4): g += f'<path d="M-30 -30 Q-8 -8 -30 14" transform="rotate({r*90})" fill="none" stroke="#E8283A" stroke-width="11" stroke-linecap="round"/>'
    elif tipo == "coracao":
        g += '<path d="M0 10 C-60 -30 -40 -80 0 -52 C40 -80 60 -30 0 10Z" fill="#FF5A8A" stroke="#B8204A" stroke-width="5"/>'
    return g + "</g>"

def linhas_susto(x, y, age, s=1.0, dur=.5):
    if not 0 <= age < dur: return ""
    op = 1 - age/dur; o = ""
    for i, a in enumerate((-60, -30, 0, 30, 60)):
        r = math.radians(a - 90); r1 = 120*s; r2 = (170 + 40*(age/dur))*s
        o += f'<line x1="{x + math.cos(r)*r1:.0f}" y1="{y + math.sin(r)*r1:.0f}" x2="{x + math.cos(r)*r2:.0f}" y2="{y + math.sin(r)*r2:.0f}" stroke="#2A2A3A" stroke-width="{7*s:.1f}" stroke-linecap="round" opacity="{op:.2f}"/>'
    return o

# ---------------------------------------------------------------- romance
def coracoes(x, y, T, n=7, seed=9, s=1.0, k=1.0):
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(n):
        ph = (T*.45 + R.random()) % 1; px = x + R.uniform(-200, 200)*s + math.sin(T*2 + i)*20; py = y - ph*420*s
        sc = R.uniform(.25, .5)*s*(.6 + .4*math.sin(ph*math.pi)); op = math.sin(ph*math.pi)*.85*k
        o += f'<path transform="translate({px:.0f},{py:.0f}) scale({sc:.2f})" d="M0 10 C-60 -30 -40 -80 0 -52 C40 -80 60 -30 0 10Z" fill="#FF7AA2" opacity="{op:.2f}"/>'
    return o

def brilhos(x, y, T, n=10, seed=11, raio=260, cor="#FFF6D0", k=1.0):
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(n):
        px, py = x + R.uniform(-raio, raio), y + R.uniform(-raio, raio)*.8
        tw = max(0, math.sin(T*R.uniform(3, 6) + R.uniform(0, 6))); r = R.uniform(8, 18)*tw
        if r < 1: continue
        o += (f'<path d="M{px} {py - r*2} L{px + r*.35} {py - r*.35} L{px + r*2} {py} L{px + r*.35} {py + r*.35} L{px} {py + r*2} '
              f'L{px - r*.35} {py + r*.35} L{px - r*2} {py} L{px - r*.35} {py - r*.35}Z" fill="{cor}" opacity="{.9*k:.2f}"/>')
    return o

# ---------------------------------------------------------------- faroeste
def vento_poeira(T, y0=1200, y1=1600, n=18, seed=13, k=1.0):
    """fios de poeira atravessando a tela com o vento (tela)."""
    if k <= 0: return ""
    R = _r(seed); o = ""
    for i in range(n):
        sp = R.uniform(500, 1100); x = (R.uniform(0, 1600) + T*sp) % 1700 - 300; y = R.uniform(y0, y1) + math.sin(T*2 + i)*12
        L = R.uniform(60, 220)
        o += f'<path d="M{x:.0f} {y:.0f} q{L/2:.0f} -8 {L:.0f} 0" stroke="#E8D2A8" stroke-width="{R.uniform(2, 5):.1f}" fill="none" opacity="{.45*k:.2f}" stroke-linecap="round"/>'
    return o
