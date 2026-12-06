"""Braços no jeito Gacha (desenho original Mina v2 girado no ombro/cotovelo), mão segurando o relógio, ator no mundo."""
import sys, math
sys.path.insert(0, "/home/claude/relogio"); sys.path.insert(0, "/home/claude/andar/estilo/v3"); sys.path.insert(0, "/home/claude/guardia/anim")
from personagens_r import *
from eng import C
from actors import articulate

M_ARM = "M150 372 C136 376 128 392 126 410 C122 440 120 470 120 500 L142 502 C142 472 146 444 150 420Z"
M_CUFF = "M119 496 L143 498 L143 512 L118 510Z"
M_HAND = "M121 510 C116 522 115 536 118 548 C120 556 124 561 129 561 C134 561 137 556 138 550 C140 540 141 528 142 512Z"
M_S, M_E, M_F = (141, 392), (131, 450), (129, 540)

def _rot(q, c, a):
    a = math.radians(a); x, y = q[0]-c[0], q[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))
def arm(side, a1, a2, sleeve, cuff, skin, held=None):
    """held(F) desenha algo na mão (por cima da palma)."""
    f = (lambda d: d) if side == "l" else mirror
    m = (lambda p: p) if side == "l" else (lambda p: (400-p[0], p[1]))
    S, E, F = m(M_S), m(M_E), m(M_F)
    s1, s2 = (a1, a2) if side == "l" else (-a1, -a2)
    sa, sl, ss = sleeve; ca, cl = cuff; ka, kl, ks = skin
    ar = f(M_ARM); shade = "M110 380 L132 380 L128 510 L110 510Z" if side == "l" else "M268 380 L290 380 L290 510 L272 510Z"
    piece = P(ar, sa, sl)+clip(ar, sh(shade, ss))
    lower = piece+P(f(M_CUFF), ca, cl)
    hand = f(M_HAND)
    hd = P(hand, ka, kl)+clip(hand, sh("M110 506 L150 506 L150 520 L110 518Z" if side == "l" else "M250 506 L290 506 L290 518 L250 520Z", ks))
    k = uid()
    up = f'<clipPath id="{k}u"><rect x="-400" y="-400" width="1200" height="{E[1]+6+400:.1f}"/></clipPath><g clip-path="url(#{k}u)">{piece}</g>'
    lo = f'<clipPath id="{k}l"><circle cx="{E[0]:.1f}" cy="{E[1]:.1f}" r="13"/><rect x="-400" y="{E[1]:.1f}" width="1200" height="800"/></clipPath><g clip-path="url(#{k}l)">{lower}</g>'
    g = f'<g transform="rotate({s1:.2f} {S[0]:.1f} {S[1]:.1f})">{up}<g transform="rotate({s2:.2f} {E[0]:.1f} {E[1]:.1f})">{lo}{hd}{held(F, s1+s2) if held else ""}</g></g>'
    return g, _rot(_rot(F, E, s2), S, s1)

def ik_angles(side, target, bend=1):
    m = (lambda p: p) if side == "l" else (lambda p: (400-p[0], p[1]))
    S, E, F = m(M_S), m(M_E), m(M_F)
    a = math.hypot(E[0]-S[0], E[1]-S[1]); b = math.hypot(F[0]-E[0], F[1]-E[1])
    dx, dy = target[0]-S[0], target[1]-S[1]; d = max(1e-3, min(a+b-0.01, math.hypot(dx, dy)))
    base = math.atan2(dy, dx); ca = max(-1, min(1, (a*a+d*d-b*b)/(2*a*d)))
    th1 = base-bend*math.acos(ca); E2 = (S[0]+a*math.cos(th1), S[1]+a*math.sin(th1))
    th2 = math.atan2(target[1]-E2[1], target[0]-E2[0])
    r1 = math.atan2(E[1]-S[1], E[0]-S[0]); r2 = math.atan2(F[1]-E[1], F[0]-E[0])
    def n(x):
        while x > 180: x -= 360
        while x < -180: x += 360
        return x
    s1 = n(math.degrees(th1-r1)); s2 = n(math.degrees(th2-r2)-s1)
    return (s1, s2) if side == "l" else (-s1, -s2)

def watch_in_hand(count="00:03", face="", s=0.42, open_=True, glow=0.6, chain_to=None):
    """relógio na palma (mão vista de frente); desenhado sem girar com o braço (fica de frente para a câmera)."""
    def h(F, ang):
        g = f'<g transform="rotate({-ang:.1f} {F[0]:.1f} {F[1]:.1f})"><g transform="translate({F[0]:.1f},{F[1]-8:.1f})">{relogio(count, face, open_, glow, s)}</g>'
        g += f'<path d="M{F[0]-12:.1f} {F[1]+10:.1f} Q{F[0]-16:.1f} {F[1]-6:.1f} {F[0]-8:.1f} {F[1]-14:.1f}" stroke="#B4866A" stroke-width="2" fill="#F6D6BE"/></g>'
        return g
    return h

RAF_COL = dict(sleeve=("#2E3442", "#0A0C12", "#1A1E28"), cuff=("#1A1E28", "#0A0C12"), skin=(R_SK, R_SKL, R_SKS))
def raf_pose(ar=(5, 0), al=(5, 0), held_r=None, held_l=None):
    c = RAF_COL
    return dict(back=lambda C_: arm("l", *al, c["sleeve"], c["cuff"], c["skin"], held_l)[0],
                front=lambda C_: arm("r", *ar, c["sleeve"], c["cuff"], c["skin"], held_r)[0])
def pose_for(sleeve, cuff, skin, ar=(5, 0), al=(5, 0), held_r=None, held_l=None):
    return dict(back=lambda C_: arm("l", *al, sleeve, cuff, skin, held_l)[0],
                front=lambda C_: arm("r", *ar, sleeve, cuff, skin, held_r)[0])

# poses prontas do Rafael com o relógio
LOOK = ik_angles("r", (232, 430), 1)        # relógio na frente do peito, olhando para ele

class Actor:
    def __init__(self, x, z, h, ky, flip=False, lift=0.0, top=40):
        self.x, self.z, self.h, self.flip, self.lift = x, z, h, flip, lift
        self.feet = 340+(806-340)*ky; self.top = top
        self.fx, self.fy = C.p(x, lift, z); self.sc = h*C.ppm(z)/(self.feet-top)
    def scr(self, X, Y):
        if self.flip: X = 400-X
        return (self.fx-200*self.sc+X*self.sc, self.fy-self.feet*self.sc+Y*self.sc)
    def wrap(self, body, shadow=True, op=1.0):
        fl = " translate(400,0) scale(-1,1)" if self.flip else ""
        g = f'<g opacity="{op:.2f}" transform="translate({self.fx-200*self.sc:.1f},{self.fy-self.feet*self.sc:.1f}) scale({self.sc:.4f}){fl}">{body}</g>'
        if shadow:
            sp = C.ppm(self.z); gy = C.p(self.x, self.lift, self.z)[1]
            g = f'<ellipse cx="{self.fx:.0f}" cy="{gy:.0f}" rx="{sp*0.33:.0f}" ry="{sp*0.06:.0f}" fill="#1E1A10" opacity="0.35"/>'+g
        return (self.z, g)

def walk(ph, amp=1.0):
    s = math.sin(ph); return 0.012*abs(math.cos(ph))*amp, 10*s*amp

def put(fn, x, z, h, ky, expr, pose=None, flip=False, walkph=None, lift=0.0, op=1.0, extra=None, **kw):
    d, b = fn(expr, pose=pose, **kw) if pose else fn(expr, **kw)
    if walkph is not None: b = articulate(b, 1.0, ky, walkph, False, None)
    A = Actor(x, z, h, ky, flip, lift)
    zz, g = A.wrap(b, op=op)
    if extra: g += extra(A)
    return A, d, (zz, g)


def run_art(b, ky, ph, amp=1.0):
    """corrida: passada ampla, quique e leve inclinação para frente (pernas recortadas no quadril)."""
    kx = 1.0
    ysplit = 340+(566-340)*ky; k = uid()
    hipL = (200-22*kx, 340+(552-340)*ky); hipR = (400-hipL[0], hipL[1])
    holes = f"M-500 -900 L900 -900 L900 1500 L-500 1500Z M-500 {ysplit} L900 {ysplit} L900 1500 L-500 1500Z"
    ov = 14*ky
    o = (f'<defs><clipPath id="{k}u"><path d="{holes}" clip-rule="evenodd"/></clipPath><clipPath id="{k}l"><rect x="-500" y="{ysplit-ov}" width="700" height="1500"/></clipPath>'
         f'<clipPath id="{k}r"><rect x="200" y="{ysplit-ov}" width="700" height="1500"/></clipPath></defs>')
    a = 24*amp*math.sin(ph); bob = -16*amp*abs(math.cos(ph)); sq = 1+0.03*amp*abs(math.sin(ph))
    o += f'<g transform="translate(0,{bob:.1f}) rotate({3*amp:.1f} 200 800) translate(200 {ysplit}) scale(1 {1/sq:.3f}) translate(-200 {-ysplit})">'
    o += f'<g transform="rotate({a:.1f} {hipL[0]:.1f} {hipL[1]:.1f})"><g clip-path="url(#{k}l)">{b}</g></g>'
    o += f'<g transform="rotate({-a:.1f} {hipR[0]:.1f} {hipR[1]:.1f})"><g clip-path="url(#{k}r)">{b}</g></g>'
    o += f'<g clip-path="url(#{k}u)">{b}</g></g>'
    return o

def put_run(fn, x, z, h, ky, expr, pose, ph, amp=1.0, flip=False, **kw):
    d, b = fn(expr, pose=pose, **kw)
    b = run_art(b, ky, ph, amp)
    A = Actor(x, z, h, ky, flip, 0.0)
    zz, g = A.wrap(b)
    return A, d, (zz, g)
