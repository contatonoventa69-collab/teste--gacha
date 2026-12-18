"""Mina V3 — síntese de som (numpy): efeitos, notas e mixagem com abaixamento sob a voz."""
import wave
import numpy as np
SR = 44100
_rng = np.random.default_rng(7)

def ler(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    return a.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else a
def gravar(p, x):
    x = np.tanh(x*1.05)*.95; st = (np.stack([x, x], 1)*32767).astype(np.int16)
    w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()

class Mix:
    def __init__(self, dur): self.n = int(dur*SR); self.fx = np.zeros(self.n, np.float32); self.voz = np.zeros(self.n, np.float32); self.mus = np.zeros(self.n, np.float32)
    def add(self, t, x, g=1.0, pista="fx"):
        buf = getattr(self, pista); i = int(t*SR); j = min(self.n, i + len(x))
        if i < self.n: buf[i:j] += g*x[:j - i]
    def final(self, abaixa=.35):
        env = np.convolve(np.abs(self.voz), np.ones(2205)/2205, "same"); duck = 1 - (1 - abaixa)*np.clip(env*12, 0, 1)
        return self.voz + self.fx*(.6 + .4*duck) + self.mus*duck

def _env(n, a=.005, d=.2): t = np.arange(n)/SR; return np.minimum(1, t/a)*np.exp(-t/d)
def ruido(d): return _rng.standard_normal(int(d*SR)).astype(np.float32)
def pb(x, w):  # passa-baixa por média móvel (w amostras)
    return np.convolve(x, np.ones(w)/w, "same") if w > 1 else x
def whoosh(d=.45): n = int(d*SR); return pb(ruido(d), 30)*np.sin(np.linspace(0, np.pi, n))**2*2.5
def soco():
    n = int(.4*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*70*t*(1 + 2*np.exp(-t*30)))*np.exp(-t*10) + .8*pb(ruido(.4), 4)*np.exp(-t*30)).astype(np.float32)
def boom(d=1.2, f=50):
    n = int(d*SR); t = np.arange(n)/SR; return (np.sin(2*np.pi*f*t*(1 + .6*np.exp(-t*8)))*np.exp(-t*3) + .4*pb(ruido(d), 60)*np.exp(-t*4)).astype(np.float32)
def tiro():
    n = int(.9*SR); t = np.arange(n)/SR; return (pb(ruido(.9), 3)*np.exp(-t*18)*1.4 + .9*boom(.9, 60)[:n]*np.exp(-t*2)).astype(np.float32)
def tom(f, d, dec=.3): n = int(d*SR); t = np.arange(n)/SR; return (np.sin(2*np.pi*f*t)*_env(n, .004, dec)).astype(np.float32)
def sino(f, d=1.5): return (tom(f, d, .5) + .5*tom(f*2.01, d, .35) + .25*tom(f*3.02, d, .25))*.5
def corda(f, d=1.2, brilho=.996):
    """Karplus-Strong: violão/pizzicato."""
    n = int(d*SR); p = max(2, int(SR/f)); buf = _rng.uniform(-1, 1, p).astype(np.float32); out = np.empty(n, np.float32)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = brilho*.5*(buf[i % p] + buf[(i + 1) % p])
    return out*_env(n, .002, d*.6)
def deslize(f0, f1, d=.4):
    n = int(d*SR); t = np.arange(n)/SR; f = f0*(f1/f0)**(t/d); ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.sin(np.linspace(0, np.pi, n))).astype(np.float32)
def boing(): n = int(.5*SR); t = np.arange(n)/SR; return (np.sin(2*np.pi*(180 + 120*np.sin(t*40)*np.exp(-t*5))*t)*np.exp(-t*5)).astype(np.float32)
def baque(): n = int(.3*SR); t = np.arange(n)/SR; return (np.sin(2*np.pi*90*t)*np.exp(-t*14) + .3*pb(ruido(.3), 6)*np.exp(-t*30)).astype(np.float32)
def vento(d, k=1.0): n = int(d*SR); return pb(ruido(d), 120)*(0.6 + 0.4*np.sin(np.linspace(0, 7, n)))*3*k
def pad(freqs, d, vol=.2):
    n = int(d*SR); t = np.arange(n)/SR; e = np.minimum(1, t/.6)*np.minimum(1, (d - t)/.6)
    return (sum(np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*f*2.003*t) for f in freqs)/len(freqs)*e*vol).astype(np.float32)
