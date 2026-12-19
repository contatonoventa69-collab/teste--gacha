"""Mina V3 — renderização de planos: fundo liso + chão simples, personagens com luz, pós e legenda.

Um plano é uma função f(t) -> dict com:
    fundo=(r,g,b) 0..255, chao=dict(y=1500, cor=(r,g,b)),     # sem cenário: cor lisa e chão simples
    cam=Camera,                                                # câmera fluida
    corpos=[(defs, svg), ...] em coordenadas de mundo,         # personagens (fig)
    fx="" (svg mundo, por cima), fx_tela="" (svg de tela),
    luz=dict(...) (ver luz.iluminar), grade="neutro", bloom=0.3, mb=1 (subquadros de motion blur)
Filme([(dur, f), ...], legendas=Legendas|None).render("saida.mp4", audio="x.wav")
"""
import os, subprocess, time
import numpy as np
from multiprocessing import Pool
from . import nucleo as N, luz as LZ

def _fundo(p, t):
    cam = p["cam"]; r, g, b = p.get("fundo", (230, 226, 236)); ch = p.get("chao", {"y": 1500, "cor": (200, 194, 210)})
    y = ch["y"]; cr, cg, cb = ch["cor"]
    mundo = (f'<rect x="-3000" y="-3000" width="8000" height="{3000 + y}" fill="rgb({r},{g},{b})"/>'
             f'<rect x="-3000" y="{y}" width="8000" height="4000" fill="rgb({cr},{cg},{cb})"/>'
             f'<rect x="-3000" y="{y}" width="8000" height="5" fill="rgb({int(cr*.85)},{int(cg*.85)},{int(cb*.85)})"/>'
             + p.get("fundo_svg", ""))                     # elementos de fundo sem luz de personagem (céu, brilho no chão)
    return N.raster(N.doc(cam.g(t, mundo)))[..., :3]

def _corpos(p, t):
    defs = "".join(d for d, _ in p["corpos"]); body = "".join(b for _, b in p["corpos"])
    return N.raster(N.doc(p["cam"].g(t, body + p.get("fx_atras", "")), defs))

def quadro(plano_fn, t, seed=0, legenda=None, tg=None):
    p = plano_fn(t)
    base = _fundo(p, t)
    mb = p.get("mb", 1)
    if mb > 1:   # motion blur: média de subquadros (alfa pré-multiplicado)
        acc = None
        for k in range(mb):
            q = plano_fn(t - (k/mb)*(1/N.FPS)*.6); c = _corpos(q, t - (k/mb)*(1/N.FPS)*.6)
            if acc is None: acc = np.zeros(c.shape, np.float32)
            acc[..., :3] += c[..., :3]*c[..., 3:4]; acc[..., 3] += c[..., 3]
        acc /= mb; ch = np.dstack([acc[..., :3]/np.maximum(acc[..., 3:4], 1e-6), acc[..., 3]])
    else:
        ch = _corpos(p, t)
    if p.get("luz"): ch = LZ.iluminar(ch, p["luz"])
    cam = p["cam"]; cx, cy, z = cam(t)
    for yw in p.get("pes_y", []):          # sombra projetada a partir dos pés (y de mundo)
        ys = ((yw - cy)*z + N.H/2)*N.ESC
        base = LZ.sombra_contato(base, ch, ys, k=p.get("sombra_k", .3), inclina=p.get("sombra_inclina", -.5))
    img = LZ.sobrepor(base, ch)
    if p.get("fx"): img = LZ.sobrepor(img, N.raster(N.doc(cam.g(t, p["fx"]))))
    if p.get("fx_tela"): img = LZ.sobrepor(img, N.raster(N.doc(p["fx_tela"])))
    if p.get("bloom", .25): img = LZ.bloom(img, k=p.get("bloom", .25))
    img = LZ.grade(img, p.get("grade", "neutro"))
    img = LZ.vinheta(img, p.get("vinheta", .22))
    if p.get("pos"): img = p["pos"](img)      # pós-processo do filme (separação de cor, negativo, calor, zoom)
    img = LZ.grao(img, seed, p.get("grao", .03))
    if legenda is not None:
        lg = legenda(t if tg is None else tg)
        if lg is not None:
            if N.ESC != 1:
                from PIL import Image
                lg = np.asarray(Image.fromarray((lg*255).astype(np.uint8)).resize(img.shape[1::-1]), np.float32)/255
            img = LZ.sobrepor(img, lg)
    return (np.clip(img, 0, 1)*255 + .5).astype(np.uint8)

class Filme:
    def __init__(self, planos, legendas=None):
        self.planos = planos; self.leg = legendas
        self.dur = sum(d for d, _ in planos); self.nf = int(round(self.dur*N.FPS))
    def onde(self, T):
        a = 0.0
        for d, f in self.planos:
            if T < a + d or (d, f) == self.planos[-1]: return f, T - a
            a += d
    def _q(self, i):
        T = i/N.FPS; f, t = self.onde(T); return quadro(f, t, i, self.leg, T)
    def still(self, T, caminho):
        from PIL import Image; Image.fromarray(self._q(int(round(T*N.FPS)))).save(caminho)
    def render(self, saida, audio=None, proc=4, crf=None):
        tmp = saida + ".video.mp4"; t0 = time.time()
        rasc = N.ESC != 1; crf = crf or (28 if rasc else 17)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{int(N.W*N.ESC)}x{int(N.H*N.ESC)}",
                               "-r", str(N.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast" if rasc else "medium", "-crf", str(crf), "-pix_fmt", "yuv420p", tmp],
                              stdin=subprocess.PIPE)
        with Pool(proc) as pool:
            for k, buf in enumerate(pool.imap(self._q, range(self.nf), chunksize=2)):
                ff.stdin.write(buf.tobytes())
                if k % 30 == 0: print(f"  quadro {k}/{self.nf}  {time.time() - t0:.0f}s", flush=True)
        ff.stdin.close(); ff.wait()
        if audio:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                            "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            "-movflags", "+faststart", saida], check=True); os.remove(tmp)
        else: os.replace(tmp, saida)
        print("pronto", saida, f"{time.time() - t0:.0f}s")
