"""Mina V3 — som 2 (numpy puro): estéreo, filtros por FFT, reverb por convolução, camadas de impacto,
fogo, raio e trilha. Feito para lutas com magia. Não substitui som.py (os filmes antigos continuam nele)."""
import wave
import numpy as np
SR = 44100
_rng = np.random.default_rng(11)

# ------------------------------------------------------------------ básicos
def t_(d): return np.arange(int(d*SR))/SR
def ruido(d, seed=None):
    r = _rng if seed is None else np.random.default_rng(seed)
    return r.standard_normal(int(d*SR)).astype(np.float32)

def filtro(x, lo=None, hi=None, ordem=2):
    """passa-banda/alta/baixa sem fase, por FFT, com corte suave (tipo Butterworth de 'ordem')."""
    n = len(x)
    if n == 0: return x
    N = 1 << int(np.ceil(np.log2(n + 1)))
    X = np.fft.rfft(x, N); f = np.fft.rfftfreq(N, 1/SR) + 1e-6; g = np.ones_like(f)
    if lo: g *= 1/np.sqrt(1 + (lo/f)**(2*ordem))
    if hi: g *= 1/np.sqrt(1 + (f/hi)**(2*ordem))
    return np.fft.irfft(X*g, N)[:n].astype(np.float32)

def varre(x, f0, f1, q=3.0, blocos=48):
    """filtro passa-banda que varre de f0 a f1 (blocos com sobreposição)."""
    n = len(x); out = np.zeros(n, np.float32); L = max(256, n//blocos); w = np.hanning(2*L).astype(np.float32)
    for k, i in enumerate(range(-L, n, L)):
        a, b = max(0, i), min(n, i + 2*L)
        if b <= a: continue
        u = min(1, max(0, (i + L)/max(1, n))); fc = f0*(f1/f0)**u
        seg = filtro(x[a:b], fc/q**.5, fc*q**.5, 2)
        out[a:b] += seg*w[a - i:b - i]
    return out

def env(d, a=.005, dec=.3, sus=0.0):
    t = t_(d); return (np.minimum(1, t/max(a, 1e-4))*(sus + (1 - sus)*np.exp(-t/dec))).astype(np.float32)

def fade(x, a=.01, b=.05):
    n = len(x); e = np.ones(n, np.float32); na, nb = int(a*SR), int(b*SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nb: e[-nb:] *= np.linspace(1, 0, nb)
    return x*e

def seno(f, d, fase=0):
    """f pode ser número ou array (glissando)."""
    n = int(d*SR); f = np.broadcast_to(np.asarray(f, np.float32), (n,))
    return np.sin(2*np.pi*np.cumsum(f)/SR + fase).astype(np.float32)

def serra(f, d):
    n = int(d*SR); f = np.broadcast_to(np.asarray(f, np.float32), (n,)); ph = np.cumsum(f)/SR
    return (2*(ph % 1) - 1).astype(np.float32)

def satura(x, k=2.0): return (np.tanh(x*k)/np.tanh(k)).astype(np.float32)

# ------------------------------------------------------------------ espaço
def _ir(d, dec, seed, brilho=6000):
    t = t_(d); x = ruido(d, seed)*np.exp(-t*6.9/dec)
    x = filtro(x, 120, brilho, 1); x[:int(.012*SR)] *= np.linspace(0, 1, int(.012*SR))
    return x/np.sqrt(np.sum(x**2) + 1e-9)

def conv(x, h):
    n = len(x) + len(h) - 1; N = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, N)*np.fft.rfft(h, N), N)[:n].astype(np.float32)

# ------------------------------------------------------------------ mixer estéreo
class Mix2:
    """pistas: fx, mus, amb. add(t, x, g, pan=-1..1, largura=0..1, rev=0..1). Mono → estéreo com pan
    de potência constante e largura por atraso Haas + descorrelação. Reverb de sala grande em envio."""
    def __init__(self, dur, rev_dec=2.2):
        self.n = int(dur*SR)
        self.p = {k: np.zeros((2, self.n), np.float32) for k in ("fx", "mus", "amb")}
        self.envio = np.zeros((2, self.n), np.float32); self.rev_dec = rev_dec
        self.chave = np.zeros(self.n, np.float32)   # sidechain: impactos abaixam a música

    def add(self, t, x, g=1.0, pan=0.0, largura=0.0, rev=.15, pista="fx", chave=False):
        if x.ndim == 1:
            a = np.pi/4*(1 + np.clip(pan, -1, 1)); L, R = np.cos(a)*x, np.sin(a)*x
            if largura > 0:
                dly = int(.012*largura*SR); side = filtro(x, 400, None, 1)*.5*largura
                R = R.copy(); L = L.copy()
                R[dly:] += side[:len(side) - dly] if dly else side; L -= side*.6
            st = np.stack([L, R]).astype(np.float32)*np.float32(1.41)
        else: st = x
        i = int(t*SR)
        if i >= self.n or i + st.shape[1] <= 0: return
        a0 = max(0, -i); j = min(self.n, i + st.shape[1])
        self.p[pista][:, max(0, i):j] += g*st[:, a0:a0 + j - max(0, i)]
        if rev > 0: self.envio[:, max(0, i):j] += g*rev*st[:, a0:a0 + j - max(0, i)]
        if chave: self.chave[max(0, i):j] += g*np.abs(st[0, a0:a0 + j - max(0, i)])

    def final(self, lufs_rms=.16):
        hL, hR = _ir(self.rev_dec + .5, self.rev_dec, 1), _ir(self.rev_dec + .5, self.rev_dec, 2)
        rv = np.stack([conv(self.envio[0], hL)[:self.n], conv(self.envio[1], hR)[:self.n]])
        k = np.convolve(self.chave, np.ones(1323)/1323, "same")
        duck = 1 - .55*np.clip(k*3, 0, 1)
        duck = np.convolve(duck, np.ones(2205)/2205, "same").astype(np.float32)
        x = self.p["fx"] + self.p["amb"] + self.p["mus"]*duck + rv*.9
        return master(x, lufs_rms)

def master(x, alvo=.16):
    """EQ leve (corta < 28 Hz, brilho em 9 kHz), compressor de bus, limitador com antecipação."""
    x = np.stack([filtro(c, 28, None, 2) for c in x])
    ar = np.stack([filtro(c, 7000, None, 1) for c in x]); x = x + .25*ar
    rms = np.sqrt(np.mean(x**2) + 1e-12); x = x*(alvo/rms)
    # compressor (envelope rms ~30 ms, razão 3:1 acima de -12 dBFS)
    lv = np.sqrt(np.convolve((x**2).mean(0), np.ones(1323)/1323, "same") + 1e-9)
    thr = .25; g = np.where(lv > thr, (thr*(lv/thr)**(1/3))/lv, 1.0).astype(np.float32)
    x = x*g*1.25
    # limitador: pico máximo .95 com antecipação de 2 ms e soltura de 80 ms
    pk = np.abs(x).max(0); la = int(.002*SR)
    pk = np.maximum.reduce([np.roll(pk, -i) for i in range(0, la, 8)])
    gl = np.minimum(1, .95/np.maximum(pk, 1e-6))
    a = np.exp(-1/(.08*SR)); out = np.empty_like(gl); cur = 1.0
    # soltura (loop leve em blocos de 64 amostras)
    for i in range(0, len(gl), 64):
        m = gl[i:i + 64].min(); cur = m if m < cur else cur + (1 - a**64)*(m - cur)
        out[i:i + 64] = cur
    return np.clip(x*out, -.98, .98)

def gravar(p, st):
    a = (st.T*32767).astype(np.int16)
    w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes()); w.close()

# ------------------------------------------------------------------ peças de impacto
def click(k=1.0, seed=None):
    """transiente: estalo de 6 ms, só agudo. Dá a 'ponta' do golpe."""
    d = .03; x = filtro(ruido(d, seed), 2500, 14000, 2)*env(d, .0003, .004)
    return (x*2.2*k).astype(np.float32)

def sub_drop(d=.7, f0=90, f1=32, k=1.0):
    """grave que cai: o 'peso' do golpe, sente no peito."""
    t = t_(d); f = f1 + (f0 - f1)*np.exp(-t*9)
    return (seno(f, d)*env(d, .002, d*.45)*1.1*k).astype(np.float32)

def corpo(d=.35, f=140, k=1.0, seed=None):
    """o 'tum' do punho: médio-grave com ruído de pancada."""
    t = t_(d); s = seno(f*(1 + 1.2*np.exp(-t*40)), d)*env(d, .001, .07)
    n = filtro(ruido(d, seed), 150, 1800, 2)*env(d, .001, .05)
    return (satura(s*.9 + n*.9, 1.8)*k).astype(np.float32)

def crunch(d=.25, k=1.0, seed=None):
    """estalo/rachadura: médios-agudos saturados (osso de quadrinho)."""
    x = filtro(ruido(d, seed), 900, 5000, 2)*env(d, .0005, .035)
    return (satura(x*3, 2.5)*.5*k).astype(np.float32)

def cauda(d=1.2, k=1.0, seed=None):
    """poeira/ar depois do golpe."""
    x = filtro(ruido(d, seed), 200, 3000, 1)*env(d, .02, d*.3)
    return (x*.5*k).astype(np.float32)

def impacto(k=1.0, peso=1.0, seed=None):
    """golpe completo em 5 camadas alinhadas no 0."""
    d = 1.4; out = np.zeros(int(d*SR), np.float32)
    for x, g in ((click(1, seed), 1.0), (corpo(.35, 130, 1, seed), 1.0), (crunch(.25, 1, seed), .8),
                 (sub_drop(.8, 95, 34, 1), peso), (cauda(1.2, 1, seed), .5*peso)):
        out[:len(x)] += g*x
    return out*k

def whoosh(d=.3, k=1.0, f0=500, f1=3500, seed=None):
    """passagem de golpe: banda que varre (som de ar cortado), mais brilho no meio."""
    x = ruido(d, seed); t = np.linspace(0, 1, len(x))
    e = (np.sin(np.pi*t**.7)**2).astype(np.float32)
    return (varre(x, f0, f1, 2.5, 24)*e*2.2*k).astype(np.float32)

# ------------------------------------------------------------------ fogo
def _crepita(d, dens=30, seed=3):
    n = int(d*SR); x = np.zeros(n, np.float32); r = np.random.default_rng(seed)
    for j in r.integers(0, max(1, n - 600), int(d*dens)):
        L = int(r.uniform(80, 500)); a = r.uniform(.2, 1)
        x[j:j + L] += a*r.standard_normal(L).astype(np.float32)*np.exp(-np.arange(L)/(L/5))
    return filtro(x, 1800, 12000, 2)

def fogo_sopro(d=.8, k=1.0, seed=5):
    """jato de fogo (FWOOSH): rugido que abre o filtro, ar e estalos."""
    t = t_(d); x = ruido(d, seed)
    rug = varre(x, 180, 1400, 4, 24)*1.8 + filtro(x, 40, 220, 2)*1.6
    e = np.minimum(1, t/.04)*np.exp(-np.maximum(0, t - .12)/(d*.35))
    return ((rug + _crepita(d, 70, seed)*.9)*e*k).astype(np.float32)

def fogo_lp(d, k=1.0, seed=6):
    """fogo contínuo (loop de chama): rugido modulado lento + crepitar."""
    t = t_(d); x = ruido(d, seed)
    mod = .7 + .3*np.sin(2*np.pi*.9*t)*np.sin(2*np.pi*.37*t + 1)
    rug = (filtro(x, 60, 500, 2)*1.6 + filtro(x, 500, 2500, 1)*.4)*mod
    return (fade((rug + _crepita(d, 24, seed)*.8)*k, .15, .2)).astype(np.float32)

def bola_fogo(d=.6, k=1.0):
    return fogo_sopro(d, k*.9) + whoosh(d, .6*k, 300, 1500)

def explosao(d=2.4, k=1.0, seed=8):
    """explosão: estalo + soco + rugido de fogo + grave longo + destroços."""
    out = np.zeros(int(d*SR), np.float32); t = t_(d)
    boom = filtro(ruido(d, seed), 25, 250, 2)*np.exp(-t/.7)*3.2*np.minimum(1, t/.004)
    meio = filtro(ruido(d, seed + 1), 250, 2500, 2)*np.exp(-t/.25)*1.4
    out += boom + meio + _crepita(d, 40, seed)*np.exp(-t/.8).astype(np.float32)*.8
    for x, g in ((click(1.3, seed), 1), (sub_drop(min(d, 1.6), 70, 26, 1), 1.3), (crunch(.4, 1, seed), .8)):
        m = min(len(x), len(out)); out[:m] += g*x[:m]
    # destroços: pequenos estalos espalhados
    r = np.random.default_rng(seed)
    for _ in range(14):
        j = int(r.uniform(.15, min(1.4, d*.8))*SR); c = click(r.uniform(.15, .4))
        if j + len(c) < len(out): out[j:j + len(c)] += c
    return (satura(out, 1.3)*k).astype(np.float32)

# ------------------------------------------------------------------ raio
def raio_estalo(d=2.2, k=1.0, seed=9):
    """raio caindo: estalo seco (trem de impulsos) + chiado elétrico + trovão rolando."""
    n = int(d*SR); t = t_(d); out = np.zeros(n, np.float32); r = np.random.default_rng(seed)
    # trem de estalos nos primeiros 120 ms
    for j in np.sort(r.integers(0, int(.12*SR), 26)):
        c = click(r.uniform(.6, 1.4)); out[j:j + len(c)] += c[:n - j]
    chi = filtro(ruido(d, seed), 3000, 15000, 2)*np.exp(-t/.18)*1.3
    am = (np.abs(np.sin(2*np.pi*(60 + 40*r.random())*t)) > .3).astype(np.float32)
    zum = filtro(serra(120, d), 200, 3000, 2)*np.exp(-t/.25)*.5*am
    tr = filtro(ruido(d, seed + 3), 30, 280, 2)*np.minimum(1, t/.06)*np.exp(-t/.9)*2.8*(1 + .4*np.sin(2*np.pi*4*t))
    out += chi + zum + tr
    sd = sub_drop(.8, 80, 30, .9); m = min(len(sd), n); out[:m] += sd[:m]
    return (satura(out, 1.4)*k).astype(np.float32)

def eletrico(d, f=95, k=1.0, seed=10):
    """zumbido de carga elétrica: serra com AM nervosa + chiado em rajadas."""
    t = t_(d); r = np.random.default_rng(seed)
    base = filtro(serra(f*(1 + .01*np.sin(2*np.pi*6*t)), d) + .6*serra(f*2.01, d), 80, 2400, 2)
    am = .55 + .45*np.sign(np.sin(2*np.pi*(19 + 8*np.sin(t*2.3))*t))
    rajadas = np.zeros(len(t), np.float32)
    for j in r.integers(0, max(1, len(t) - 3000), int(d*14)):
        L = int(r.uniform(400, 2800)); rajadas[j:j + L] += r.standard_normal(L).astype(np.float32)*np.hanning(L)
    rajadas = filtro(rajadas, 2500, 12000, 2)*.6
    return fade((base*.45*am + rajadas)*k, .06, .1).astype(np.float32)

def trovao(d=4.0, k=1.0, seed=12):
    t = t_(d); x = filtro(ruido(d, seed), 25, 320, 2)
    rol = (1 + .6*np.sin(2*np.pi*2.6*t)*np.sin(2*np.pi*.7*t))
    return (x*rol*np.minimum(1, t/.25)*np.exp(-t/1.3)*3*k).astype(np.float32)

def chuva(d, k=1.0, seed=13):
    x = ruido(d, seed)
    return fade((filtro(x, 1500, 9000, 1)*.32 + filtro(x, 300, 1200, 1)*.12)*k, 1, 1).astype(np.float32)

# ------------------------------------------------------------------ transições
def riser(d=1.0, k=1.0, seed=14):
    """subida de tensão: ruído que abre + dois tons subindo (sem soar 'sirene')."""
    t = t_(d); u = t/d
    nz = varre(ruido(d, seed), 300, 7000, 3, 32)*u**1.6*1.6
    tom = filtro(serra(110*2**(u*2.0), d) + serra(110.7*2**(u*2.0), d), 100, 4000, 1)*u**2*.25
    return (fade(nz + tom, .05, .02)*k).astype(np.float32)

def reverso(d=.8, k=1.0, seed=15):
    """'chupão' antes do golpe: cauda de reverb ao contrário."""
    x = filtro(ruido(d, seed), 300, 8000, 1)*np.exp(-t_(d)/(d*.35))
    return (x[::-1]*1.3*k).astype(np.float32)

def silencio_tinido(d=1.4, k=1.0):
    """zunido agudo no ouvido depois da grande explosão."""
    return (seno(3200, d)*env(d, .1, .6)*.08*k + seno(3207, d)*env(d, .1, .6)*.05*k).astype(np.float32)

# ------------------------------------------------------------------ música
def taiko(k=1.0, f=62, seed=None):
    d = .9; t = t_(d)
    pele = seno(f*(1 + .9*np.exp(-t*30)), d)*np.exp(-t/.22)
    bat = filtro(ruido(d, seed), 120, 1600, 2)*np.exp(-t/.03)*.7
    return (satura(pele + bat, 1.6)*.8*k).astype(np.float32)

def caixa(k=1.0, seed=None):
    d = .35; t = t_(d)
    return ((filtro(ruido(d, seed), 1500, 9000, 2)*np.exp(-t/.07) + seno(190, d)*np.exp(-t/.04)*.6)*.6*k).astype(np.float32)

def metal(f, d=.5, k=1.0):
    """'brass stab': serras desafinadas com filtro abrindo e fechando."""
    t = t_(d); x = sum(serra(f*m, d) for m in (1, 1.004, .996, 2.002))
    e = np.minimum(1, t/.015)*np.exp(-t/(d*.5))
    lo = filtro(x, 60, 900, 2); hi = filtro(x, 900, 5000, 2)*np.exp(-t/.12)
    return ((lo + hi*.6)*e*.22*k).astype(np.float32)

def ostinato(notas, d_nota, rep, k=1.0):
    """cordas graves em semicolcheias (serra filtrada, ataque curto)."""
    out = []
    for i in range(rep):
        f = notas[i % len(notas)]; d = d_nota; t = t_(d)
        x = filtro(serra(f, d) + serra(f*1.003, d), 50, 1600, 2)*np.minimum(1, t/.01)*np.exp(-t/(d*.6))
        out.append(x*(1.0 if i % 4 == 0 else .7))
    return (np.concatenate(out)*.2*k).astype(np.float32)

def pad(freqs, d, k=1.0):
    t = t_(d); x = sum(filtro(serra(f, d) + serra(f*1.005, d), 60, 1200, 1) for f in freqs)
    return (fade(x, d*.3, d*.3)*.07*k).astype(np.float32)

# ------------------------------------------------------------------ amostras reais (Freesound CC0, mina/audio/sfx)
import os, subprocess
_PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "audio", "sfx")
_cache = {}
def _decod(nome):
    if nome not in _cache:
        p = os.path.join(_PASTA, nome if nome.endswith(".mp3") else f"fs-{nome}.mp3")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        _cache[nome] = np.frombuffer(raw, np.float32).copy()
    return _cache[nome]

def ataques(x, limiar=.25, sep=.15):
    """instantes (amostra) dos ataques: subidas da energia em 5 ms acima de limiar*pico."""
    w = int(.005*SR); e = np.sqrt(np.convolve(x**2, np.ones(w)/w, "same")); thr = limiar*e.max()
    acima = np.flatnonzero((e[1:] > thr) & (e[:-1] <= thr)) + 1
    if e[0] > thr: acima = np.concatenate([[0], acima])
    out = []
    for i in acima:
        if not out or i - out[-1] > sep*SR: out.append(int(i))
    return out

def amostra(nome, dur=None, qual=0, k=1.0, pre=.004, tom=1.0):
    """recorta o 'qual'-ésimo ataque do arquivo, já alinhado: o golpe cai em t=pre. tom ≠ 1 muda a altura (reamostra)."""
    x = _decod(nome); at = ataques(x); i0 = max(0, (at[qual % len(at)] if at else 0) - int(pre*SR))
    y = x[i0:] if dur is None else x[i0:i0 + int(dur*SR)]
    if tom != 1.0:
        n = int(len(y)/tom); y = np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)
    y = fade(y, .001, min(.08, len(y)/SR*.3)); pk = np.abs(y).max() or 1
    return (y/pk*.9*k).astype(np.float32)
