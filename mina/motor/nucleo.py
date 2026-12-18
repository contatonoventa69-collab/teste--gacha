"""Mina V3 — núcleo: elenco, tempo/easing, molas, câmera, rasterização.

Uso:
    from motor.nucleo import *
    d, b = fig("mina", "sorriso", 540, 1500, 1.4, T=t)        # personagem (defs, corpo)
    img = raster(doc(b, d))                                    # numpy float32 RGBA 0..1
"""
import sys, os, io, math, subprocess
import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_B = os.path.join(RAIZ, "base")
sys.path[:0] = [os.path.join(RAIZ, "extras"), _B, os.path.join(_B, "animacao")]
import pers_n, pers_nina, pers_caio, pers_lucia, pers_mina_n, pers_val, pers_kenzo, pers_trio, pers_rock, pers_vovo, pers_cav  # noqa: E401,F401  (registra o elenco)
import braco_v4 as B4; B4.install()        # braço V4: ombro, cotovelo arredondado, mão chibi
import lshots as L                           # noqa: E402
import armfix                                # noqa: E402
import vira as V; V.install()                # personagem virado (3/4 e lado)

W, H, FPS = 1080, 1920, 30
# RASCUNHO (testes): MINA_RASCUNHO=1 renderiza em 540×960 e codifica leve — economiza tempo da sessão.
ESC = 0.5 if os.environ.get("MINA_RASCUNHO") else 1.0
FONTES = os.path.join(RAIZ, "fontes")
ELENCO = ["helena", "nina", "mina", "valentina", "lucia", "rafael", "caio", "dante", "kenzo", "bruno", "diego", "leo", "arlindo", "lorenzo"]

# ------------------------------------------------------------------ tempo e easing
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= b)
def mix(a, b, u): return a + (b - a) * u
def eio(u): u = clamp(u); return 4*u*u*u if u < .5 else 1 - (-2*u + 2)**3 / 2
def eout(u): u = clamp(u); return 1 - (1 - u)**3
def ein(u): u = clamp(u); return u**3
def back(u, k=1.4):
    """ease-out com ultrapassagem e assentamento (follow-through)."""
    u = clamp(u) - 1; return 1 + u*u*((k + 1)*u + k)
def bump(t, a, b): return math.sin(math.pi*seg(t, a, b)) if a < t < b else 0.0
def mola(t, t0, amp=1.0, freq=2.4, amort=5.0):
    """oscilação amortecida que começa em t0 (cabelo, capa, antena, susto)."""
    if t < t0: return 0.0
    d = t - t0; return amp*math.exp(-amort*d)*math.sin(2*math.pi*freq*d)

def chaves(t, ks, ease=eio):
    """interpola uma lista [(t, valor), ...] (valor número ou tupla) com easing por trecho."""
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            u = ease(seg(t, t0, t1))
            return tuple(mix(a, b, u) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else mix(v0, v1, u)
    return ks[-1][1]

# ------------------------------------------------------------------ câmera fluida (spline de Hermite com velocidade contínua)
class Camera:
    """chaves: [(t, cx, cy, zoom), ...]. Tremor só sob pedido (impacto), e no máximo 1–2 por vídeo."""
    def __init__(self, chaves, tremores=()):
        self.k = chaves; self.tremores = list(tremores)       # [(t0, força)]
    def __call__(self, t):
        k = self.k
        if len(k) == 1: cx, cy, z = k[0][1:]
        else:
            i = 0
            while i < len(k) - 2 and t > k[i + 1][0]: i += 1
            k0, k1, k2, k3 = k[max(i - 1, 0)], k[i], k[i + 1], k[min(i + 2, len(k) - 1)]
            dt = k2[0] - k1[0]; u = clamp((t - k1[0]) / dt) if dt else 1.0; u2, u3 = u*u, u*u*u
            out = []
            for c in (1, 2, 3):
                m1 = (k2[c] - k0[c]) / max(1e-6, k2[0] - k0[0]) * dt
                m2 = (k3[c] - k1[c]) / max(1e-6, k3[0] - k1[0]) * dt
                out.append((2*u3 - 3*u2 + 1)*k1[c] + (u3 - 2*u2 + u)*m1 + (-2*u3 + 3*u2)*k2[c] + (u3 - u2)*m2)
            cx, cy, z = out
        for t0, f in self.tremores:
            if t0 <= t < t0 + .45:
                a = f*math.exp(-9*(t - t0)); cx += a*math.sin(97*t); cy += a*math.cos(71*t)
        return cx, cy, z
    def g(self, t, corpo, prof=1.0):
        """aplica a câmera a um grupo SVG. prof < 1 = camada mais distante (paralaxe)."""
        cx, cy, z = self(t); z = 1 + (z - 1)*prof
        cx = W/2 + (cx - W/2)*prof; cy = H/2 + (cy - H/2)*prof
        return f'<g transform="translate({W/2},{H/2}) scale({z:.4f}) translate({-cx:.2f},{-cy:.2f})">{corpo}</g>'

# ------------------------------------------------------------------ personagens
def fig(kind, expr, x, y, s, vira=0.0, **kw):
    """desenha um personagem da base (pés em x,y). vira: 0 frente … 0.7 lado (positivo = olha p/ onde está virado;
    com flip=True olha para a esquerda). Devolve (defs, corpo)."""
    L.DEFS.clear()
    bs0 = L.BODY_S.get(kind); V.VIRA[0] = vira
    if vira:
        bx, by = bs0 or (1, 1); L.BODY_S[kind] = (bx*V.estreita(vira), by)
    try:
        if vira or kw.get("flip"):   # pós-processo no SVG local antes de posicionar
            _at0 = L.at
            def _at(body, *a, **k):
                body = V.rosto_virado(body, vira)
                if kw.get("flip"): body = V.texto_legivel(body)
                return _at0(body, *a, **k)
            L.at = _at
            try: b = L.FIG(kind, expr, x, y, s, **kw)
            finally: L.at = _at0
        else: b = L.FIG(kind, expr, x, y, s, **kw)
    finally:
        V.VIRA[0] = 0.0
        if bs0 is None: L.BODY_S.pop(kind, None)
        else: L.BODY_S[kind] = bs0
    d = "".join(L.DEFS); L.DEFS.clear()
    return d, b

def mao(kind, ang, lado, x, y, s, flip=False, rot=0.0, vira=0.0):
    """posição da mão na tela (para contato: soco encostando, objeto entregue) com o mesmo corpo de fig()."""
    bs0 = L.BODY_S.get(kind)
    if vira:
        bx, by = bs0 or (1, 1); L.BODY_S[kind] = (bx*V.estreita(vira), by)
    try: hx, hy = L.hand_pt(lado, ang, x, y, s, flip, kind)
    finally:
        if bs0 is None: L.BODY_S.pop(kind, None)
        else: L.BODY_S[kind] = bs0
    if rot:
        a = math.radians(rot); dx, dy = hx - x, hy - y
        hx, hy = x + dx*math.cos(a) - dy*math.sin(a), y + dx*math.sin(a) + dy*math.cos(a)
    return hx, hy

def ik(lado, alvo, dobra=-1):
    """ângulos (ombro, cotovelo) para a mão alcançar 'alvo' no espaço local do corpo (400×806)."""
    return armfix.ik(lado, alvo, dobra)

def respiro(T, x=0.0): return 1 + 0.012*math.sin(T*3.2 + x*0.01)
def local(px, py, x, y, s, rot=0.0, flip=False, sy=1.0):
    """ponto do espaço local do corpo (400×806, pés em 200,806) → tela."""
    if flip: px = 400 - px
    dx, dy = (px - 200)*s, (py - 806)*s*sy
    a = math.radians(rot)
    return x + dx*math.cos(a) - dy*math.sin(a), y + dx*math.sin(a) + dy*math.cos(a)

# ------------------------------------------------------------------ SVG → imagem
def doc(corpo, defs="", w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}"><defs>{L.BLR}{defs}</defs>{corpo}</svg>')

def raster(svg, w=None):
    w = w or int(W*ESC)
    p = subprocess.run(["rsvg-convert", "-w", str(w)], input=svg.encode(), capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr.decode()[:400])
    return np.asarray(Image.open(io.BytesIO(p.stdout)).convert("RGBA"), dtype=np.float32) / 255.0

def salvar(img, caminho):
    a = (np.clip(img[..., :3], 0, 1)*255 + .5).astype(np.uint8)
    Image.fromarray(a).save(caminho)
