"""Mina V3 — legenda padrão do projeto (CLAUDE.md): Poppins 600, 50 px, branca, sombra suave,
palavra de destaque em amarelo, centralizada na faixa y 1130–1370 dentro da área segura (x 60–930).

    leg = Legendas([(0.4, 2.1, "Ela não esperava *aquilo*."), ...])   # *palavra* = destaque
    rgba = leg(t)     # camada RGBA float32 do quadro inteiro, ou None
"""
import os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from . import nucleo as N

X0, X1, Y0, Y1 = 60, 930, 1130, 1370
TAM, ENTRE, MAXC = 50, 1.25, 30
AMARELO = (255, 214, 90)

def _quebrar(txt, maxc=MAXC):
    linhas, l = [], ""
    for w in txt.split():
        if l and len((l + " " + w).replace("*", "")) > maxc: linhas.append(l); l = w
        else: l = (l + " " + w).strip()
    return linhas + [l]

class Legendas:
    def __init__(self, itens, fonte="Poppins_600SemiBold.ttf"):
        self.itens = itens; self.f = ImageFont.truetype(os.path.join(N.FONTES, fonte), TAM); self.cache = {}
    def _desenhar(self, txt):
        linhas = _quebrar(txt)[:2]
        im = Image.new("RGBA", (N.W, N.H)); sh = Image.new("L", (N.W, N.H)); d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh)
        lh = TAM*ENTRE; yc = (Y0 + Y1)/2 - lh*len(linhas)/2
        for i, ln in enumerate(linhas):
            partes = re.split(r"(\*[^*]+\*)", ln); tot = d.textlength(ln.replace("*", ""), font=self.f)
            x = (X0 + X1)/2 - tot/2; y = yc + i*lh
            for p in partes:
                if not p: continue
                dest = p.startswith("*"); p = p.strip("*")
                ds.text((x, y + 3), p, font=self.f, fill=150); ds.text((x, y), p, font=self.f, fill=255)
                d.text((x, y), p, font=self.f, fill=AMARELO if dest else (255, 255, 255))
                x += d.textlength(p, font=self.f)
        halo = np.asarray(sh.filter(ImageFilter.GaussianBlur(9)), np.float32)/255*.75
        aro = np.asarray(sh.filter(ImageFilter.GaussianBlur(2)), np.float32)/255*.8
        txt = np.asarray(im, np.float32)/255
        a_sh = np.clip(halo + aro, 0, 1)*(1 - txt[..., 3])
        a = np.clip(txt[..., 3] + a_sh, 0, 1)
        rgb = txt[..., :3]*txt[..., 3:4]/np.maximum(a[..., None], 1e-6)
        return np.dstack([rgb, a])
    def __call__(self, t):
        for t0, t1, txt in self.itens:
            if t0 <= t < t1:
                if txt not in self.cache: self.cache[txt] = self._desenhar(txt)
                fade = min(1.0, (t - t0)/.12, (t1 - t)/.12)
                out = self.cache[txt].copy(); out[..., 3] *= fade; return out
        return None
