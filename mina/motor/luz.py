"""Mina V3 — luz e pós-render (numpy). Integra o personagem à luz da cena.

As imagens são arrays float32 RGBA (0..1), do tamanho do quadro.
"""
import numpy as np
from PIL import Image, ImageFilter

def _blur(a, r):
    """desfoque gaussiano de um canal (float 0..1) usando o PIL."""
    if r <= 0: return a
    im = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0

def _blur_rgb(rgb, r):
    im = Image.fromarray((np.clip(rgb, 0, 1)*255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0

def _shift(a, dx, dy):
    out = np.zeros_like(a); h, w = a.shape
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    out[yd, xd] = a[ys, xs]; return out

def iluminar(px, luz):
    """luz de cena sobre a camada dos personagens.
    luz = dict(amb=(r,g,b), amb_k=0..1,           # cor ambiente multiplicada (integra no tom do fundo)
               rim=(r,g,b), rim_k=0..1, dir=(dx,dy), rim_px=6,   # luz de recorte vinda de 'dir'
               sombra_k=0..1, sombra_px=18)        # sombreamento suave do lado oposto à luz"""
    rgb, a = px[..., :3], px[..., 3]
    if luz.get("amb_k", 0):
        amb = np.array(luz.get("amb", (1, 1, 1)), np.float32)
        rgb = rgb*(1 - luz["amb_k"]) + rgb*amb*luz["amb_k"]
    dx, dy = luz.get("dir", (1, -1)); n = max(1e-6, (dx*dx + dy*dy)**.5); dx, dy = dx/n, dy/n
    if luz.get("sombra_k", 0):   # o lado de dentro, longe da luz, escurece (volume)
        r = luz.get("sombra_px", 18)
        lit = _shift(a, int(round(-dx*r)), int(round(-dy*r)))      # alfa deslocado para longe da luz
        som = (_blur((1 - lit)*a, r*.6)*a)[..., None]*luz["sombra_k"]
        tom = np.array(luz.get("sombra_cor", (0.62, 0.56, 0.82)), np.float32)   # sombra fria, não preta
        rgb = rgb*(1 - som) + rgb*tom*som
    if luz.get("rim_k", 0):      # recorte: borda do personagem virada para a luz
        r = luz.get("rim_px", 6)
        inside = _shift(a, int(round(-dx*r)), int(round(-dy*r)))
        rim = _blur(np.clip(a - inside, 0, 1), 1.2)*a
        rimc = np.array(luz.get("rim", (1, .9, .7)), np.float32)
        rgb = 1 - (1 - rgb)*(1 - rim[..., None]*rimc*luz["rim_k"])   # tela (screen)
    return np.dstack([np.clip(rgb, 0, 1), a])

def sobrepor(base, top):
    """alfa 'over': top (RGBA) sobre base (RGB ou RGBA)."""
    a = top[..., 3:4]; rgb = top[..., :3]*a + base[..., :3]*(1 - a)
    return rgb if base.shape[-1] == 3 else np.dstack([rgb, np.maximum(base[..., 3], top[..., 3])])

def sombra_contato(base, px, y_pes, cor=(0.15, 0.1, 0.2), k=.35, achata=.16, inclina=.5, r=8):
    """sombra projetada no chão a partir do alfa do personagem: achatada, saindo dos pés e
    inclinada para longe da luz (inclina > 0 = para a direita)."""
    a = px[..., 3]; h, w = a.shape
    rows = np.where(a.max(1) > .1)[0]
    if not len(rows): return base
    top, bot = rows[0], rows[-1]
    sil = a[top:bot + 1]; nh = max(2, int(sil.shape[0]*achata))
    sq = np.asarray(Image.fromarray((sil*255).astype(np.uint8)).resize((w, nh)), np.float32)/255
    m = np.zeros_like(a); y0 = int(y_pes) - 3
    for i in range(nh):            # linha 0 = pés; cada linha mais longe desloca para o lado
        y = y0 + i
        if not 0 <= y < h: continue
        dx = int(i*inclina*2.2); row = sq[nh - 1 - i]
        m[y] = np.roll(row, dx) if dx else row
    m = _blur(m, r)*k
    return base*(1 - m[..., None]) + np.array(cor, np.float32)*m[..., None]

def bloom(rgb, limiar=.78, raio=22, k=.35):
    br = np.clip((rgb.max(-1, keepdims=True) - limiar)/(1 - limiar), 0, 1)*rgb
    return 1 - (1 - rgb)*(1 - _blur_rgb(br, raio)*k)

GRADES = {   # (ganho rgb, gama, saturação, tom das sombras, tom das luzes)
    "neutro":   ((1, 1, 1), 1.0, 1.05, (0, 0, 0), (0, 0, 0)),
    "luta":     ((1.04, .98, .95), 1.05, 1.15, (0, .02, .06), (.05, .02, -.03)),
    "faroeste": ((1.08, .98, .82), .95, .8, (.05, .02, -.02), (.08, .04, -.04)),
    "comedia":  ((1.02, 1.02, 1.0), .95, 1.2, (0, 0, .02), (.02, .02, 0)),
    "romance":  ((1.04, .97, 1.0), .92, .95, (.04, 0, .06), (.06, .02, .03)),
}
def grade(rgb, nome="neutro"):
    g, gam, sat, sh, hi = GRADES[nome]
    rgb = np.clip(rgb*np.array(g, np.float32), 0, 1)**gam
    lum = rgb @ np.array([.299, .587, .114], np.float32)
    rgb = lum[..., None] + (rgb - lum[..., None])*sat
    rgb = rgb + np.array(sh, np.float32)*(1 - lum[..., None])**2 + np.array(hi, np.float32)*lum[..., None]**2
    return np.clip(rgb, 0, 1)

def vinheta(rgb, k=.28):
    h, w = rgb.shape[:2]; y, x = np.ogrid[:h, :w]
    d = ((x - w/2)/(w*.75))**2 + ((y - h/2)/(h*.7))**2
    return rgb*(1 - k*np.clip(d, 0, 1)[..., None])

_GR = {}
def grao(rgb, seed, k=.035):
    h, w = rgb.shape[:2]
    if (h, w) not in _GR: _GR[(h, w)] = np.random.default_rng(1).standard_normal((h + 64, w + 64)).astype(np.float32)
    g = _GR[(h, w)]; ox, oy = (seed*37) % 64, (seed*91) % 64
    return np.clip(rgb + g[oy:oy + h, ox:ox + w, None]*k, 0, 1)
