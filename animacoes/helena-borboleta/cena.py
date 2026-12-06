"""Helena e a borboleta — 5 s, 9:16, traço Mina V2.1, câmera fluida (sem zoom de impacto).
Uso: python3 cena.py frames <pasta>   |   python3 cena.py still <t> <arquivo.png>"""
import sys, os, io, math, subprocess
from PIL import Image
from multiprocessing import Pool
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "base-mina-v2.1", "original")
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), BASE, os.path.join(BASE, "animacao")]
import pers_n, pers_nina, pers_caio, pers_lucia, pers_mina_n, pers_val, pers_kenzo, pers_trio, pers_rock, pers_vovo, pers_cav  # registra o elenco
import braco_v3 as B3; B3.install()          # braço redesenhado: ombro → cotovelo → punho → dedos
import lshots as L
import pers_mina as PM
import cenas_c as CC
import armfix
A1, A2 = armfix.ik("r", (395, 430), -1)   # pose final por IK: braço aberto para o lado, antebraço quase reto, mão oferecida
A3 = 200 - 92 - A1 - A2                   # punho: dedos para fora e para cima (palma para cima)

W, H, FPS, DUR = 1080, 1920, 30, 5.0
clamp = lambda v, a=0.0, b=1.0: max(a, min(b, v))
seg = lambda t, a, b: clamp((t - a) / (b - a))
eio = lambda u: 4*u*u*u if u < .5 else 1 - (-2*u + 2)**3 / 2        # ease in-out cúbica
mix = lambda a, b, u: a + (b - a) * u

# ---------------------------------------------------------------- câmera: spline com velocidade contínua
CAM = [(0.0, 520, 1010, 1.07), (1.2, 540, 1000, 1.09), (2.4, 560, 985, 1.15),
       (3.4, 590, 950, 1.29), (4.2, 612, 925, 1.41), (5.0, 618, 918, 1.47)]   # t, cx, cy, zoom
def cam(t):
    i = max(0, min(len(CAM) - 2, next((j for j in range(len(CAM) - 1) if t <= CAM[j + 1][0]), len(CAM) - 2)))
    k0, k1, k2, k3 = CAM[max(i - 1, 0)], CAM[i], CAM[i + 1], CAM[min(i + 2, len(CAM) - 1)]
    u = clamp((t - k1[0]) / (k2[0] - k1[0])); u2, u3 = u*u, u*u*u; dt = k2[0] - k1[0]
    out = []
    for c in (1, 2, 3):
        m1 = (k2[c] - k0[c]) / max(1e-6, k2[0] - k0[0]) * dt
        m2 = (k3[c] - k1[c]) / max(1e-6, k3[0] - k1[0]) * dt
        out.append((2*u3 - 3*u2 + 1)*k1[c] + (u3 - 2*u2 + u)*m1 + (-2*u3 + 3*u2)*k2[c] + (u3 - u2)*m2)
    cx, cy, z = out   # a janela da câmera nunca sai do cenário
    return clamp(cx, 540/z, W - 540/z), clamp(cy, 960/z, H - 960/z), z

# ---------------------------------------------------------------- Helena
X0, X1, Y, S = 330, 540, 1560, 1.32
def back(u, k=1.25):                     # ease-out com leve ultrapassagem (overshoot) e assentamento
    u = clamp(u) - 1; return 1 + u*u*((k+1)*u + k)
bump = lambda t, a, b: math.sin(math.pi*seg(t, a, b)) if a < t < b else 0.0

def walk_amp(t):
    """intensidade da passada: entra rápido, sai suave quando ela para (sem saltos de pose)"""
    return eio(seg(t, 0.0, 0.3)) * (1 - eio(seg(t, 1.75, 2.5)))

def arms(t, ph, A):
    """ação sobreposta: ombro lidera, cotovelo atrasa, punho atrasa mais, dedos por último.
    A = intensidade da caminhada (0..1): o balanço some aos poucos, sem trocar de pose de repente."""
    s, c = math.sin(ph), math.sin(ph - 0.7)
    # --- braço direito (o que recebe a borboleta)
    r1, r2, r3 = 4 + 7*A*s, -6 - 5*A*max(0, s), -2 + 3*A*c
    curl, spread, thumb = 0.5, 0.2, 0.3
    if t >= 3.0:
        u1 = back(seg(t, 3.0, 3.7)); u2 = back(seg(t, 3.08, 3.85), 1.1); u3 = eio(seg(t, 3.25, 4.05))
        r1 = mix(4, A1, u1)                                    # o ombro lidera
        r2 = mix(-6, A2, u2)                                  # o cotovelo vem logo atrás, com leve ultrapassagem
        r3 = mix(-2, A3, u3) - 14*bump(t, 3.05, 3.6)            # a mão "arrasta" atrás do antebraço e depois vira a palma
        o = eio(seg(t, 3.5, 4.0))                              # dedos se abrem para receber
        curl, spread, thumb = mix(0.5, 0.05, o), mix(0.2, 0.8, o), mix(0.3, 0.85, o)
    if t >= 4.15:                                              # a borboleta pousa: a mão cede um pouco e se fecha em concha
        d = t - 4.15
        r2 -= 3.0*math.exp(-5*d)*math.sin(9*d)
        r3 += 4*math.exp(-5*d)*math.sin(9*d)
        k = eio(seg(t, 4.2, 4.8)); curl, spread = mix(0.05, 0.24, k), mix(0.8, 0.6, k)
    # --- braço esquerdo: balança ao andar (oposto ao direito); na surpresa leva a mão ao peito
    h = eio(seg(t, 3.15, 3.75)) * (1 - 0.35*eio(seg(t, 4.3, 4.9)))
    l1 = mix(4 - 7*A*s, 32, h)
    l2 = mix(-6 - 5*A*max(0, -s), -116, h)
    l3 = mix(-2 - 3*A*c, 4, h)
    B3.POSE["r"] = dict(a3=r3, curl=curl, spread=spread, thumb=thumb)
    B3.POSE["l"] = dict(a3=l3, curl=mix(0.5, 0.35, seg(t, 3.15, 3.7)), spread=0.2, thumb=0.3)
    return (r1, r2), (l1, l2)

# ---------------------------------------------------------------- caminhada para personagem de SAIA
# A caminhada da base (actors.articulate) corta o corpo no quadril e gira cada metade: com saia longa isso
# "reparte" o vestido como se fosse calça. Aqui a saia fica inteira e só os pés (canela + bota) passam por baixo.
SKIRT = ("M150 486 L250 486 C266 540 280 610 292 680 Q272 690 252 684 Q234 694 216 686 Q200 694 184 686 "
         "Q166 694 148 684 Q128 690 108 680 C120 610 134 540 150 486Z")
PIV = (200, 560)          # pivô do balanço do tronco (quadril)
def body_walk(b, arms_svg, ph, A, k):
    lL, lR = A*max(0, math.sin(ph)), A*max(0, -math.sin(ph))           # qual pé está no ar
    bob = -5*A*abs(math.sin(ph))                                         # o corpo sobe na passagem
    tilt = 1.2*A*math.sin(ph)                                            # leve gingado
    o = (f'<defs><clipPath id="{k}m"><rect x="-500" y="-900" width="1400" height="1500"/><path d="{SKIRT}"/></clipPath>'
         f'<clipPath id="{k}l"><rect x="-500" y="600" width="700" height="600"/></clipPath>'
         f'<clipPath id="{k}r"><rect x="200" y="600" width="700" height="600"/></clipPath></defs>')
    # pés por baixo da saia: o pé no ar sobe e avança um pouco, o pé de apoio fica no chão
    for side, l in (("l", lL), ("r", lR)):
        o += f'<g transform="translate({4*l:.1f},{-16*l:.1f})"><g clip-path="url(#{k}{side})">{b}</g></g>'
    up = f'<g clip-path="url(#{k}m)">{b}</g>{arms_svg}'
    o += f'<g transform="translate(0,{bob:.2f}) rotate({tilt:.2f} {PIV[0]} {PIV[1]})">{up}</g>'
    return o, (bob, tilt)

def body_pt(p, bob, tilt):
    a = math.radians(tilt); x, y = p[0]-PIV[0], p[1]-PIV[1]
    return (PIV[0] + x*math.cos(a) - y*math.sin(a), PIV[1] + x*math.sin(a) + y*math.cos(a) + bob)

def helena(t):
    w = eio(seg(t, 0.0, 2.5))                         # anda e desacelera até parar
    x = mix(X0, X1, w)
    ph = 2 * math.pi * 1.05 * t
    A = walk_amp(t)
    ar, al = arms(t, ph, A)
    if t < 2.1: expr = "sorriso"
    elif t < 3.2: expr = "curioso"
    elif t < 4.15: expr = "admirado"
    else: expr = "sorrindo"
    T = t + 0.3
    kw = {"closed": True} if L.blink(T) else {}
    sl, cf, sk = L.SLEEVES["helena"]
    # corpo SEM braços (cada braço é desenhado uma vez só, por cima, preso ao mesmo tronco)
    d, b = PM.FN["helena"](expr, pose=dict(back=lambda C_: "", front=lambda C_: ""), **kw)
    L.DEFS.append(d)
    armL, _ = B3.arm("l", al[0], al[1], sl, cf, sk)
    armR, pr = B3.arm("r", ar[0], ar[1], sl, cf, sk)
    body, (bob, tilt) = body_walk(b, armL + armR, ph, A, f"hw{int(t*1000)}")
    sy = 1 + 0.012*math.sin(T*3.2 + x*0.01)          # respiração (igual à base)
    fig = f'<ellipse cx="{x:.0f}" cy="{Y-4:.0f}" rx="{120*S:.0f}" ry="{16*S:.0f}" fill="#000" opacity="0.18"/>'
    inner = f'<g transform="translate({x:.1f},{Y:.1f}) scale({S:.4f},{S*sy:.4f}) translate(-200,-806)">{body}</g>'
    fig += f'<g filter="url(#olf)">{inner}</g>' if L.OUTLINE[0] else inner
    px, py = body_pt(pr, bob, tilt)                   # palma no mundo, acompanhando o sobe-e-desce do corpo
    hx, hy = x + (px-200)*S, Y + (py-806)*S*sy
    return fig, (hx, hy - 10*S), x

# ---------------------------------------------------------------- borboleta (asas batendo)
def butterfly(x, y, t, flap_hz, s=1.0, rot=0.0):
    f = abs(math.sin(t * flap_hz * math.pi)); kx = 0.25 + 0.75 * f
    wing = lambda sx: (f'<g transform="scale({sx*kx:.3f},1)">'
                       '<path d="M0 -4 Q40 -46 58 -14 Q50 4 0 2Z" fill="#F59A3A" stroke="#4A2410" stroke-width="2.4" stroke-linejoin="round"/>'
                       '<path d="M0 2 Q34 8 34 30 Q16 30 0 6Z" fill="#F7B45A" stroke="#4A2410" stroke-width="2.4" stroke-linejoin="round"/>'
                       '<circle cx="38" cy="-20" r="5" fill="#FFF6E0"/><circle cx="24" cy="-28" r="3" fill="#FFF6E0"/></g>')
    body = ('<ellipse cx="0" cy="2" rx="5" ry="16" fill="#3A1E10"/>'
            '<path d="M0 -12 Q-6 -26 -12 -30 M0 -12 Q6 -26 12 -30" stroke="#3A1E10" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.2f})">{wing(-1)}{wing(1)}{body}</g>'

def bfly_pos(t, hand):
    """voa de cima/direita em curvas suaves e pousa na ponta dos dedos em t=4,15 s"""
    if t < 0.9: return None
    hx, hy = hand
    if t < 4.15:
        u = eio(seg(t, 0.9, 4.15))
        p0, p3 = (1180, 620), (hx, hy - 14)
        p1, p2 = (760, 420), (400, 760)
        bx = (1-u)**3*p0[0] + 3*(1-u)**2*u*p1[0] + 3*(1-u)*u*u*p2[0] + u**3*p3[0]
        by = (1-u)**3*p0[1] + 3*(1-u)**2*u*p1[1] + 3*(1-u)*u*u*p2[1] + u**3*p3[1]
        by += 22 * math.sin(t * 5.2) * (1 - u)          # flutuação
        return bx, by, 7.0, 10 * math.sin(t * 3)
    return hx, hy - 14, mix(7.0, 1.6, seg(t, 4.15, 4.6)), -6

# ---------------------------------------------------------------- quadro
def frame_svg(t):
    L.DEFS.clear()
    cx, cy, z = cam(t)
    camx = (cx - 540) * 0.9
    bg = CC.clareira2(t, "zbg", camx, "por_do_sol", 1180, wind=0.8)
    L.DEFS.append(bg[0])
    layers = [bg[1], CC.polen(t, 36)]
    fig, hand, hx = helena(t)
    layers.append(fig)
    b = bfly_pos(t, hand)
    if b:
        bx, by, hz, r = b
        layers.append(butterfly(bx, by, t, hz, mix(0.75, 0.6, seg(t, 3.6, 4.15)), r))
    if t > 4.15:   # brilho suave no pouso
        a = seg(t, 4.15, 4.5) * (1 - 0.5 * seg(t, 4.5, 5.0))
        layers.append(f'<circle cx="{hand[0]:.0f}" cy="{hand[1]-30:.0f}" r="90" fill="#FFF4C8" opacity="{0.35*a:.2f}" filter="url(#glow)"/>')
    body = "".join(layers)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{L.BLR}{"".join(L.DEFS)}</defs>'
            f'{body}</svg>'), (cx, cy, z)

VIG = None
def vignette():
    global VIG
    if VIG is None:
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs><radialGradient id="zv" r="0.75">'
             '<stop offset="0.6" stop-color="#2A1A3A" stop-opacity="0"/><stop offset="1" stop-color="#2A1A3A" stop-opacity="0.45"/>'
             f'</radialGradient></defs><rect width="{W}" height="{H}" fill="url(#zv)"/></svg>')
        VIG = Image.open(io.BytesIO(subprocess.run(["rsvg-convert"], input=s.encode(), capture_output=True, check=True).stdout)).convert("RGBA")
    return VIG

def frame_png(t, outw=W):
    s, (cx, cy, z) = frame_svg(t)
    big = Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(round(W*z))], input=s.encode(), capture_output=True, check=True).stdout)).convert("RGBA")
    k = big.width / W
    x0, y0 = round((cx - 540/z)*k), round((cy - 960/z)*k)
    im = big.crop((x0, y0, x0 + round(1080*k/z), y0 + round(1920*k/z))).resize((W, H), Image.LANCZOS)
    im.alpha_composite(vignette())
    im = im.convert("RGB")
    return im if outw == W else im.resize((outw, round(outw*H/W)), Image.LANCZOS)

def render(args):
    i, out = args
    frame_png(i / FPS).save(os.path.join(out, f"f{i:04d}.png"))

if __name__ == "__main__":
    if sys.argv[1] == "still":
        frame_png(float(sys.argv[2]), 540).save(sys.argv[3])
    else:
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        with Pool(4) as pool: pool.map(render, [(i, out) for i in range(int(DUR * FPS))])
