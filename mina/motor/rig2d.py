"""Rig 2D de perfil para o estilo traço grosso, com caminhada que respeita o chão.

Método estudado no exemplo B10 do Stickman Video Director (código próprio, reescrito em Python):
  - os pés têm posição no MUNDO; o de apoio não desliza; o pé rola no calcanhar ao pousar e na ponta ao sair;
  - o centro do corpo anda contínuo (spline com velocidade nos pontos de apoio), sem parar a cada passo;
  - a altura do quadril é o mínimo suave do alcance das duas pernas (nunca estica osso), com a descida no apoio;
  - joelho por IK de dois ossos, sempre dobrando para a frente.

Unidades "u" (pernas 56+61); o desenho é escalado por K na hora de pôr no mundo. y para baixo, chão em 0.
"""
import math
from . import traco as TR

L, S = 56, 61                    # coxa, canela
TORSO, CAB_D, CAB_R = 90, 80, 78  # quadril→pescoço, pescoço→centro da cabeça, raio da cabeça
BRA, ANT = 37, 35                 # braço, antebraço
LW = 12.4                         # espessura do traço
NEAR0 = 13
R = math.pi/180

def sat(x): return min(1.0, max(0.0, x))
def ease(x): x = sat(x); return x*x*(3 - 2*x)
def step(t, a, b): return ease((t - a)/(b - a)) if b != a else float(t >= b)
def win(t, a, b, c, d): return step(t, a, b)*(1 - step(t, c, d))
def mix(a, b, u): return a + (b - a)*u
def to(p, l, deg): return (p[0] + l*math.sin(deg*R), p[1] + l*math.cos(deg*R))
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])

def keys(t, K):
    """K = [(t, v1, v2, ...), ...] → valores interpolados (smoothstep por trecho)."""
    if t <= K[0][0]: return list(K[0][1:])
    for a, b in zip(K, K[1:]):
        if t < b[0]: u = step(t, a[0], b[0]); return [mix(x, y, u) for x, y in zip(a[1:], b[1:])]
    return list(K[-1][1:])

def joint(a, b, r, s, side=-1):
    """IK de dois ossos: articulação entre a e b. Fora de alcance: estica até o limite (sem quebrar o osso)."""
    d = dist(a, b)
    if d >= r + s - .01:
        k = (r/(r + s)); return (mix(a[0], b[0], k), mix(a[1], b[1], k))
    d = max(d, abs(r - s) + .01)
    along = (r*r - s*s + d*d)/(2*d); off = side*math.sqrt(max(0, r*r - along*along))
    x, y = (b[0] - a[0])/d, (b[1] - a[1])/d
    return (a[0] + along*x - off*y, a[1] + along*y + off*x)

# ------------------------------------------------------------------ pé que rola (calcanhar/ponta)
TOE, HEEL = 14, -6
def roll(x, a):
    p = TOE if a > 0 else HEEL; rad = R*a
    return (x + p - p*math.cos(rad), -6 - p*math.sin(rad), a)

def foot(x, t, steps):
    for l, h, nxt in steps:
        if t < l: return roll(x, 0)
        leave = l + .16*(h - l)
        if t < leave: return roll(x, 24*step(t, l, leave))
        if t < h:
            q = (t - leave)/(h - leave); u = ease(q); a = roll(x, 24); b = roll(nxt, -14)
            return (mix(a[0], b[0], u), mix(a[1], b[1], u) - math.sin(math.pi*q)**2*16 - 4*math.sin(math.pi*q), mix(a[2], b[2], u))
        if t < h + .075: return roll(nxt, -14*(1 - step(t, h, h + .075)))
        x = nxt
    return roll(x, 0)

def walking(times, stride, t, x0=(-NEAR0, NEAR0), last=26):
    """times = [saída, pouso1, pouso2, ...]. Devolve centro, pés [(x, y, ang)], altura do quadril, balanço."""
    T = list(times); n = len(T) - 1; steps = [[], []]; xx = list(x0); contacts = [(xx[0] + xx[1])/2]
    center, rise, weight, sway = contacts[0], 0.0, 0.0, 0.0
    for j in range(n):
        f = j % 2
        dx = last if j == n - 1 else stride
        xx[f] = xx[1 - f] + dx
        steps[f].append((T[j] + (.018 if j else 0), T[j + 1], xx[f]))
        contacts.append((xx[0] + xx[1])/2)
    if n > 0:
        end = T[n] + .24
        contacts[n] -= min(13, stride*.22); contacts.append((xx[0] + xx[1])/2)
        tt = T + [end]
        i = min(n, sum(1 for v in tt[1:] if v <= t))
        dur = tt[i + 1] - tt[i]; u = sat((t - tt[i])/dur)
        def v(k): return 0 if k in (0, n + 1) else (contacts[k + 1] - contacts[k - 1])/(tt[k + 1] - tt[k - 1])
        center = mix(contacts[i], contacts[i + 1], ease(u)) + dur*(v(i)*u*(1 - u)**2 - v(i + 1)*u*u*(1 - u))
        for j in range(1, n + 1): rise += win(t, T[j] - .24, T[j] + .02, T[j] + .024, T[j] + .29)*(3.5 if j == n else 6.3)
        weight = win(t, T[0] - .15, T[0] + .23, T[n] - .12, end + .08)
        sway = (1 - ease(u) if i == n else 1)*math.cos(math.pi*(i + u))*weight
    feet = [foot(x0[0], t, steps[0]), foot(x0[1], t, steps[1])]
    h = altura(center, feet, 121.45 - rise)
    return dict(center=center, feet=feet, height=h, sway=sway, weight=weight, xx=xx)

def altura(center, feet, alvo):
    """mínimo suave entre a altura desejada e o alcance de cada perna de apoio."""
    y = alvo
    for x, y0, _ in feet:
        lim = math.sqrt(max(0.0, (L + S - .65)**2 - (center - x)**2)) - y0
        y = .5*(lim + y - math.sqrt((lim - y)**2 + .22))
    return y

# ------------------------------------------------------------------ desenho
def _sapato(x, y, a):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({a:.1f})">'
            f'<path d="M-9 -4 C-3 -10 12 -8 19 -2 C24 2 24 9 18 10 L-9 10 C-14 10 -15 0 -9 -4Z" fill="{TR.TINTA}"/></g>')

def _linha(pts, w=LW): return TR._linha(pts, w)

def desenhar(p, kind="kenzo", expr="determinado", piscar=False):
    """p: dict com hip, neck, head, feet[2]=(x,y,ang), knees[2], arms: near/far = [ombro, cotovelo, mão].
    Desenha em unidades u (mundo = translate + scale feitos por fora)."""
    o = ""
    far_arm, near_arm = p["far"], p["near"]
    o += _linha(far_arm) + f'<circle cx="{far_arm[2][0]:.1f}" cy="{far_arm[2][1]:.1f}" r="11.5" fill="{TR.TINTA}"/>'
    for j in (0, 1):     # perna 0 = de lá, 1 = de cá
        fx, fy, fa = p["feet"][j]
        o += _linha([p["hip"], p["knees"][j], (fx, fy)]) + _sapato(fx, fy, fa)
    o += _linha([p["hip"], p["neck"]])
    hx, hy = p["head"]; k = CAB_R/TR.R_CAB
    o += (f'<g transform="translate({hx:.2f},{hy:.2f}) rotate({p.get("head_rot", 0):.1f}) scale({k:.4f}) translate(-205,-222)">'
          + TR._cabeca(kind, 205, 222, "lado", expr, piscar, p.get("mola", 0.0)) + '</g>')
    o += _linha(near_arm) + f'<circle cx="{near_arm[2][0]:.1f}" cy="{near_arm[2][1]:.1f}" r="11.5" fill="{TR.TINTA}"/>'
    return o

def montar(hip, bend, nod, feet, arm_near, arm_far, mao_near=None, mao_far=None, kick=None):
    """monta os pontos do corpo. bend: inclinação do tronco (graus, + = para a frente); nod: cabeça.
    feet: [(x,y,ang)×2]; kick = (j, (x,y,ang)) substitui o pé j por um alvo livre.
    arm_*: (ombro→cotovelo, cotovelo→mão) em graus (0 = para baixo, 90 = para a frente);
    mao_*: alvo da mão (IK) — se dado, ignora os ângulos."""
    feet = list(feet)
    if kick: feet[kick[0]] = kick[1]
    neck = to(hip, TORSO, 180 - bend)
    head = to(neck, CAB_D, 180 - bend - nod)
    sh = to(hip, TORSO - 6, 180 - bend); sh_far = (sh[0] - 3, sh[1] + 2)
    knees = [joint(hip, (fx, fy), L, S, -1) for fx, fy, _ in feet]
    def braco(o, ang, alvo, lado):
        if alvo is not None:
            el = joint(o, alvo, BRA, ANT, lado); d = dist(o, alvo)
            if d > BRA + ANT: alvo = to(o, BRA + ANT - .01, math.degrees(math.atan2(alvo[0] - o[0], alvo[1] - o[1])))
            return [o, joint(o, alvo, BRA, ANT, lado), alvo]
        m = to(o, BRA, ang[0]); return [o, m, to(m, ANT, ang[1])]
    near = braco(sh, arm_near, mao_near, 1); far = braco(sh_far, arm_far, mao_far, 1)
    return dict(hip=hip, neck=neck, head=head, feet=feet, knees=knees, near=near, far=far, head_rot=nod*.4)
