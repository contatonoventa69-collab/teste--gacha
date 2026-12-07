"""Batalha de cavaleiros — 10 s, 9:16, traço Mina V2.1.
Sir Lorenzo (aço claro, verde e dourado) × Cavaleiro Sombrio (aço escuro, preto e roxo).
Câmera fluida (spline de velocidade contínua) e só DOIS zooms de impacto: o 1º choque (3,2 s) e o golpe final (7,95 s).
Uso: python3 cena.py frames <pasta>  |  python3 cena.py still <t> <arquivo.png>"""
import sys, os, io, math, random, subprocess
from PIL import Image
from multiprocessing import Pool
import cavaleiro as K
import lshots as L
import cenas_c as CC

W, H, FPS, DUR = 1080, 1920, 30, 10.0
clamp = lambda v, a=0.0, b=1.0: max(a, min(b, v))
seg = lambda t, a, b: clamp((t-a)/(b-a))
mix = lambda a, b, u: a+(b-a)*u
EASE = {
    "io": lambda u: 4*u*u*u if u < .5 else 1-(-2*u+2)**3/2,        # movimento comum
    "snap": lambda u: 1-(1-u)**4,                                 # golpe: sai rápido e assenta
    "in": lambda u: u*u*u,                                        # acelera até o impacto
    "back": lambda u: 1+(u-1)**2*(2.6*(u-1)+1.6),                 # passa um pouco e volta
    "lin": lambda u: u,
}
GROUND = 1640
SC = 1.05
T_CL1, T_CL2 = 3.2, 7.95       # os dois impactos

# ---------------------------------------------------------------- poses de braço (espaço do corpo: oponente em +x)
#             alvo da mão, cotovelo, ângulo da lâmina
GUARD = ((300, 470), -1, -60)
RAISE = ((335, 322), 1, -104)      # espada erguida ao lado do elmo (preparação)
CLASH = ((352, 412), -1, -36)
BIND = ((346, 402), -1, -50)
SLASH = ((356, 442), -1, -6)
BLOCK = ((322, 372), -1, -96)
DOWN = ((338, 522), -1, 34)
POINT = ((342, 432), -1, -6)
HIGH = ((318, 350), -1, -102)
DROP = ((292, 520), -1, 60)
def arm_angles(p):
    a1, a2 = K.ik_r(p[0], p[1]); return (a1, a2, p[2])

# ---------------------------------------------------------------- coreografia (t, campos, curva de chegada)
LOR_KEYS = [
    (0.0, dict(x=215, rot=0, arm=GUARD, la=(8, -34), spread=7, expr="bravo")),
    (1.6, dict(x=215, rot=0, arm=GUARD, la=(8, -34), spread=7)),
    (2.45, dict(x=290, rot=6, arm=GUARD, la=(20, -20), spread=0), "io"),
    (2.95, dict(x=320, rot=8, arm=RAISE, la=(30, -16), spread=2, expr="furioso"), "io"),
    (3.2, dict(x=316, rot=10, arm=CLASH, la=(16, -40), spread=9), "in"),
    (4.1, dict(x=320, rot=9, arm=BIND, la=(16, -44), spread=10, expr="bravo"), "io"),
    (4.32, dict(x=300, rot=2, arm=GUARD, la=(10, -36), spread=8), "snap"),
    (4.62, dict(x=306, rot=-2, arm=BLOCK, la=(10, -36), spread=9), "snap"),
    (4.95, dict(x=308, rot=-4, arm=RAISE, la=(16, -30), spread=8, expr="furioso"), "io"),
    (5.22, dict(x=330, rot=8, arm=CLASH, la=(10, -40), spread=10), "in"),
    (5.55, dict(x=318, rot=2, arm=GUARD, la=(8, -36), spread=8, expr="bravo"), "io"),
    (5.92, dict(x=250, rot=-7, arm=HIGH, la=(26, -22), spread=7), "snap"),
    (6.45, dict(x=275, rot=0, arm=GUARD, la=(8, -36), spread=8), "io"),
    (7.15, dict(x=262, rot=-4, arm=RAISE, la=(30, -60), spread=10, expr="berrando"), "io"),
    (7.8, dict(x=254, rot=-6, arm=((328, 318), 1, -112), la=(34, -66), spread=11), "io"),
    (7.95, dict(x=350, rot=10, arm=CLASH, la=(12, -40), spread=12), "in"),
    (8.3, dict(x=358, rot=6, arm=DOWN, la=(12, -40), spread=11), "snap"),
    (9.0, dict(x=400, rot=0, arm=POINT, la=(6, -30), spread=8, expr="heroico"), "io"),
    (10.0, dict(x=404, rot=0, arm=POINT, la=(6, -30), spread=8), "io"),
]
RIV_KEYS = [
    (0.0, dict(x=865, rot=0, arm=GUARD, la=(8, -34), spread=8)),
    (1.6, dict(x=865, rot=0, arm=GUARD, la=(8, -34), spread=8)),
    (2.45, dict(x=800, rot=6, arm=GUARD, la=(20, -20), spread=0), "io"),
    (2.95, dict(x=765, rot=8, arm=RAISE, la=(30, -16), spread=2), "io"),
    (3.2, dict(x=764, rot=10, arm=CLASH, la=(16, -40), spread=9), "in"),
    (4.1, dict(x=760, rot=11, arm=BIND, la=(16, -44), spread=10), "io"),
    (4.35, dict(x=790, rot=-2, arm=((335, 330), 1, -80), la=(24, -24), spread=8), "snap"),
    (4.62, dict(x=755, rot=10, arm=SLASH, la=(12, -40), spread=10), "in"),
    (5.0, dict(x=775, rot=2, arm=GUARD, la=(8, -36), spread=8), "io"),
    (5.22, dict(x=793, rot=-4, arm=BLOCK, la=(8, -36), spread=9), "snap"),
    (5.6, dict(x=777, rot=-3, arm=((328, 318), 1, -112), la=(30, -60), spread=9), "io"),
    (5.92, dict(x=740, rot=12, arm=DOWN, la=(16, -40), spread=12), "in"),
    (6.45, dict(x=775, rot=0, arm=GUARD, la=(8, -34), spread=8), "io"),
    (7.6, dict(x=780, rot=-1, arm=GUARD, la=(8, -34), spread=9), "io"),
    (7.92, dict(x=775, rot=-2, arm=HIGH, la=(10, -40), spread=10), "snap"),
    (8.55, dict(x=820, rot=-9, arm=((292, 330), 1, -130), la=(40, -10), spread=6), "snap"),
    (9.15, dict(x=812, rot=0, arm=DROP, la=(14, -60), spread=10, crouch=1.0), "io"),
    (10.0, dict(x=812, rot=0, arm=DROP, la=(14, -60), spread=10, crouch=1.0), "io"),
]
for keys in (LOR_KEYS, RIV_KEYS):     # converte as poses de braço em ângulos (interpolar ângulos dá arcos naturais)
    for k in keys: k[1]["A"] = arm_angles(k[1]["arm"])

def lerp_ang(a, b, u):
    return a+K.norm(b-a)*u

def sample(keys, t):
    i = max(0, max(j for j in range(len(keys)) if keys[j][0] <= t) if t >= keys[0][0] else 0)
    k0 = keys[i]; k1 = keys[min(i+1, len(keys)-1)]
    if k1 is k0 or t >= k1[0]: u = 1.0; k1 = k0
    else: u = EASE[k1[2] if len(k1) > 2 else "io"]((t-k0[0])/(k1[0]-k0[0]))
    a, b = k0[1], k1[1]
    P = {}
    for f in ("x", "rot", "spread"): P[f] = mix(a[f], b[f], u)
    P["crouch"] = mix(a.get("crouch", 0), b.get("crouch", 0), u)
    P["la"] = (mix(a["la"][0], b["la"][0], u), mix(a["la"][1], b["la"][1], u))
    A0, A1 = a["A"], b["A"]
    P["ra"] = (lerp_ang(A0[0], A1[0], u), lerp_ang(A0[1], A1[1], u)); P["phi"] = lerp_ang(A0[2], A1[2], u)
    ex = next(k[1]["expr"] for k in reversed(keys) if k[0] <= t and "expr" in k[1]) if any("expr" in k[1] for k in keys) else "bravo"
    P["expr"] = ex
    return P

def walk(P, t, side):
    """passada da investida (1,6–3,1 s): o pé que avança sobe; o corpo quica um pouco."""
    A = (lambda u: u*u*(3-2*u))(seg(t, 1.6, 1.8))*(1-(lambda u: u*u*(3-2*u))(seg(t, 2.85, 3.12)))
    ph = 2*math.pi*2.3*(t-1.6)+(0 if side == "l" else math.pi)
    P["lift_l"], P["lift_r"] = A*max(0, math.sin(ph)), A*max(0, -math.sin(ph))
    P["bob"] = -9*A*abs(math.sin(ph))
    return P

def lorenzo(t):
    P = walk(sample(LOR_KEYS, t), t, "l")
    if 3.25 < t < 4.1: P["ra"] = (P["ra"][0]+1.2*math.sin(t*70), P["ra"][1]); P["rot"] += 0.8*math.sin(t*55)   # força no travamento
    P["glow"] = seg(t, 6.9, 7.8)*(1-seg(t, 8.0, 8.5))                                                         # a lâmina carrega luz
    return P
def rival(t):
    P = walk(sample(RIV_KEYS, t), t, "r")
    if 3.25 < t < 4.1: P["ra"] = (P["ra"][0]-1.2*math.sin(t*70), P["ra"][1]); P["rot"] -= 0.8*math.sin(t*55)
    P["sword"] = t < T_CL2+0.02
    P["eyes"] = 0.7+0.3*math.sin(t*6) if t < 9.0 else mix(1.0, 0.35, seg(t, 9.0, 9.6))
    P["expr"] = "x"
    return P

def place_args(P, flip):
    return P["x"], GROUND, SC, (-P["rot"] if flip else P["rot"]), flip

def world_blade(P, flip, info=None):
    info = info or K.geom(P)
    x, y, s, r, f = place_args(P, flip)
    return K.to_world(info["palm"], x, y, s, r, f), K.to_world(info["tip"], x, y, s, r, f)

def closest(a0, a1, b0, b1, n=24):
    best = None
    for i in range(n+1):
        p = (mix(a0[0], a1[0], i/n), mix(a0[1], a1[1], i/n))
        for j in range(n+1):
            q = (mix(b0[0], b1[0], j/n), mix(b0[1], b1[1], j/n))
            d = (p[0]-q[0])**2+(p[1]-q[1])**2
            if best is None or d < best[0]: best = (d, ((p[0]+q[0])/2, (p[1]+q[1])/2))
    return best[1]

CONTACTS = []    # (t, ponto) dos choques de lâmina — calculado das próprias poses
def _contacts():
    for tc in (T_CL1, 4.62, 5.22, T_CL2):
        lp, lt = world_blade(lorenzo(tc), False); rp, rt = world_blade(rival(tc), True)
        CONTACTS.append((tc, closest(lp, lt, rp, rt)))
_contacts()
GROUND_HIT = (5.92, world_blade(rival(5.92), True)[1])

# ---------------------------------------------------------------- efeitos
def sparks(cx, cy, age, big=1.0, seed=1):
    if age < 0 or age > 0.45: return ""
    random.seed(seed); u = age/0.45
    o = f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{(40+160*u)*big:.0f}" fill="#FFF2B0" opacity="{0.75*(1-u)**2:.2f}" filter="url(#glow)"/>'
    o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{(18+40*u)*big:.0f}" fill="none" stroke="#FFFFFF" stroke-width="{6*(1-u):.1f}" opacity="{(1-u):.2f}"/>'
    for i in range(int(16*big)):
        a = random.uniform(0, 2*math.pi); sp = random.uniform(260, 620)*big; g = 900
        x0, y0 = cx+math.cos(a)*sp*age, cy+math.sin(a)*sp*age+0.5*g*age*age
        x1, y1 = cx+math.cos(a)*sp*max(0, age-0.05), cy+math.sin(a)*sp*max(0, age-0.05)+0.5*g*max(0, age-0.05)**2
        o += f'<path d="M{x1:.0f} {y1:.0f} L{x0:.0f} {y0:.0f}" stroke="{random.choice(("#FFE070", "#FFFFFF", "#FFB040"))}" stroke-width="{random.uniform(3, 6):.1f}" stroke-linecap="round" opacity="{1-u:.2f}"/>'
    return o

def dust(cx, cy, age, s=1.0, seed=3):
    if age < 0 or age > 0.9: return ""
    random.seed(seed); u = age/0.9; o = ""
    for i in range(9):
        dx = random.uniform(-1, 1); r = (20+60*u)*s*random.uniform(0.7, 1.2)
        o += f'<circle cx="{cx+dx*(30+110*u)*s:.0f}" cy="{cy-abs(dx)*10-30*u*s:.0f}" r="{r:.0f}" fill="#E8D2B0" opacity="{0.55*(1-u):.2f}"/>'
    return o

def smear(Pnow, Pprev, flip):
    """rastro do golpe: cunha entre a lâmina agora e 1/30 s antes (só quando o movimento é rápido)."""
    p1, t1 = world_blade(Pnow, flip); p0, t0 = world_blade(Pprev, flip)
    d = math.hypot(t1[0]-t0[0], t1[1]-t0[1])
    if d < 28: return ""
    op = min(0.4, (d-28)/140)
    return f'<path d="M{p0[0]:.0f} {p0[1]:.0f} L{t0[0]:.0f} {t0[1]:.0f} L{t1[0]:.0f} {t1[1]:.0f} L{p1[0]:.0f} {p1[1]:.0f}Z" fill="#FFFFFF" opacity="{op:.2f}"/>'

def flying_sword(t):
    """a espada do rival voa girando e crava no chão em 9,0 s (gira em torno do centro; termina com a ponta para baixo)."""
    if t < T_CL2+0.02: return ""
    sz = K.SW_S*SC*1.06
    P = rival(T_CL2); p, tp = world_blade(P, True)
    c0 = ((p[0]+tp[0])/2, (p[1]+tp[1])/2)
    c1 = (610, GROUND+70-131*sz*math.cos(math.radians(15)))
    u = seg(t, T_CL2, 9.0)
    x = mix(c0[0], c1[0], u); y = mix(c0[1], c1[1], u)-620*4*u*(1-u)
    a0 = math.degrees(math.atan2(tp[1]-p[1], tp[0]-p[0]))+90          # ângulo inicial = o da lâmina na mão
    ang = mix(a0, 195+720, 1-(1-u)**1.5)
    sv = f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({sz:.3f}) translate(0,131)">{K.SWORD_R}</g>'
    if u >= 1:
        sv = f'<clipPath id="stk"><rect x="0" y="0" width="{W}" height="{GROUND+40}"/></clipPath><g clip-path="url(#stk)">{sv}</g>'
    return sv

# ---------------------------------------------------------------- câmera
CAM = [(0.0, 540, 1000, 1.00), (1.6, 540, 1030, 1.05), (2.8, 540, 1080, 1.12), (3.2, 540, 1110, 1.18),
       (4.1, 540, 1100, 1.28), (4.6, 540, 1110, 1.22), (5.6, 530, 1120, 1.20), (6.4, 505, 1100, 1.22),
       (7.4, 460, 1080, 1.30), (7.9, 520, 1110, 1.26), (8.6, 590, 1110, 1.16), (9.3, 590, 1090, 1.10), (10.0, 588, 1085, 1.08)]
def cam(t):
    i = max(0, min(len(CAM)-2, next((j for j in range(len(CAM)-1) if t <= CAM[j+1][0]), len(CAM)-2)))
    k0, k1, k2, k3 = CAM[max(i-1, 0)], CAM[i], CAM[i+1], CAM[min(i+2, len(CAM)-1)]
    u = clamp((t-k1[0])/(k2[0]-k1[0])); u2, u3 = u*u, u*u*u; dt = k2[0]-k1[0]
    out = []
    for c in (1, 2, 3):
        m1 = (k2[c]-k0[c])/max(1e-6, k2[0]-k0[0])*dt; m2 = (k3[c]-k1[c])/max(1e-6, k3[0]-k1[0])*dt
        out.append((2*u3-3*u2+1)*k1[c]+(u3-2*u2+u)*m1+(-2*u3+3*u2)*k2[c]+(u3-u2)*m2)
    cx, cy, z = out
    for tc, amp, sh in ((T_CL1, 0.08, 14), (T_CL2, 0.12, 20)):     # os 2 zooms de impacto (punch + tremor que decai)
        if t >= tc:
            e = math.exp(-(t-tc)*7); z *= 1+amp*e
            cx += sh*e*math.sin((t-tc)*90); cy += sh*0.7*e*math.cos((t-tc)*75)
        elif t > tc-0.12: z *= 1-0.025*seg(t, tc-0.12, tc)          # recuo mínimo antes (antecipação)
    return clamp(cx, 540/z, W-540/z), clamp(cy, 960/z, H-960/z), z

# ---------------------------------------------------------------- quadro
def frame_svg(t):
    L.DEFS.clear()
    cx, cy, z = cam(t)
    camx = (cx-540)*0.9
    bg = CC.clareira2(t, "zbg", camx, "por_do_sol", 1180, wind=1.4)
    L.DEFS.append(bg[0])
    layers = [bg[1], CC.god_rays(t, 760, 760, "#FFF0C0", 0.14)]
    PL, PR = lorenzo(t), rival(t)
    for P, flip in ((PL, False), (PR, True)):   # sombras no chão
        layers.append(f'<ellipse cx="{P["x"]:.0f}" cy="{GROUND-4}" rx="{125*SC:.0f}" ry="{17*SC:.0f}" fill="#000" opacity="0.2"/>')
    layers.append(flying_sword(t) if t >= 9.0 else "")
    tg, gp = GROUND_HIT
    layers.append(dust(gp[0], GROUND-10, t-tg, 1.0))
    layers.append(dust(610, GROUND+60, t-9.0, 0.8, 5))
    # quem está "na frente": o que avança no golpe
    order = [(PR, K.RIV, True, "r"), (PL, K.LOR, False, "l")]
    for P, st, flip, k in order:
        svg, _ = K.knight(P, st, t+(0.3 if k == "l" else 1.1), f"kn{k}{int(t*1000)}")
        x, y, s, r, f = place_args(P, flip)
        layers.append(K.place(svg, x, y, s, r, f))
    dt = 1/FPS
    if t > dt:
        layers.append(smear(PL, lorenzo(t-dt), False))
        if PR.get("sword", True) and rival(t-dt).get("sword", True): layers.append(smear(PR, rival(t-dt), True))
    if t < 9.0: layers.append(flying_sword(t))
    for i, (tc, p) in enumerate(CONTACTS):
        big = 1.5 if tc in (T_CL1, T_CL2) else 0.9
        layers.append(sparks(p[0], p[1], t-tc, big, i+1))
    layers.append(sparks(gp[0], GROUND-20, t-tg, 0.7, 9))
    layers.append(CC.folhas(t, 9, "#E8A040", 7))
    for tc in (T_CL1, T_CL2):   # flash branco de 2 quadros, só nos 2 impactos
        if 0 <= t-tc < 2/FPS: layers.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{0.6 if t-tc < 1/FPS else 0.25}"/>')
    defs = (L.OLF if L.OUTLINE[0] else "")+L.BLR+"".join(L.DEFS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>'
            + "".join(layers)+'</svg>'), (cx, cy, z)

VIG = None
def vignette():
    global VIG
    if VIG is None:
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs><radialGradient id="zv" r="0.75">'
             '<stop offset="0.55" stop-color="#1A1028" stop-opacity="0"/><stop offset="1" stop-color="#1A1028" stop-opacity="0.5"/>'
             f'</radialGradient></defs><rect width="{W}" height="{H}" fill="url(#zv)"/></svg>')
        VIG = Image.open(io.BytesIO(subprocess.run(["rsvg-convert"], input=s.encode(), capture_output=True, check=True).stdout)).convert("RGBA")
    return VIG

def frame_png(t):
    s, (cx, cy, z) = frame_svg(t)
    big = Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(round(W*z))], input=s.encode(), capture_output=True, check=True).stdout)).convert("RGBA")
    k = big.width/W
    x0, y0 = round((cx-540/z)*k), round((cy-960/z)*k)
    im = big.crop((x0, y0, x0+round(W/z*k), y0+round(H/z*k))).resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, vignette()).convert("RGB")

def _job(a):
    i, d = a
    frame_png(i/FPS).save(os.path.join(d, f"f{i:04d}.png"))

if __name__ == "__main__":
    if sys.argv[1] == "frames":
        os.makedirs(sys.argv[2], exist_ok=True)
        with Pool(4) as p: p.map(_job, [(i, sys.argv[2]) for i in range(int(DUR*FPS))], chunksize=4)
    else:
        frame_png(float(sys.argv[2])).save(sys.argv[3])
