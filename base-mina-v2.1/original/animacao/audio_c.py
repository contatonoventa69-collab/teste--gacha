"""Ogro? Não, Ciclope! — áudio original + SFX + trilha onde não há fundo; voz sempre por cima."""
import sys, numpy as np, wave
sys.path.insert(0, "/home/claude/monstro/anim")
import synth as Y
from synth import t_, env, bp, lp, hp, noise, bell, whoosh, thump, click, step
SR = Y.SR; DUR = 65.42; N = int(SR*DUR); Y.N = N; Y.L = np.zeros(N); Y.R = np.zeros(N)
add = Y.add
def grab(): a = np.stack([Y.L.copy(), Y.R.copy()], 1); Y.L[:] = 0; Y.R[:] = 0; return a
def mixs(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n)
    for x in xs: o[:len(x)] += x
    return o
NOTE = {n: 440*2**((i-9)/12) for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def hz(s): return NOTE[s[:-1]]*2**(int(s[-1])-4)
def saw(f, d): t = t_(d); return 2*((t*f) % 1)-1
def power(root, d, g=0.5):
    s = saw(hz(root), d)+saw(hz(root)*1.4983, d)+0.6*saw(hz(root)*2, d)
    s = np.tanh(s*3.0); s = lp(s, 2600)
    return s*env(len(s), 0.005, 0.25)*g
def kick(): return thump(52, 0.32)*1.2
def snare(): return mixs(bp(noise(0.18), 1500, 6000)*np.exp(-t_(0.18)*22)*0.9, thump(190, 0.12)*0.5)
def tom(f): return thump(f, 0.3)
def piano(f, d=2.4, b=1.0):
    t = t_(d)
    s = sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(1.6+m*0.9)) for m, a in ((1, 1.0), (2, 0.45*b), (3, 0.18*b), (4, 0.08*b)))
    return lp(s*np.minimum(1, t/0.004), 3500)
def strings(fr, d, a=1.2, r=1.5): s = Y.pad(fr, d, 0.004, 0.2); return s*env(len(s), a, r)
def choir(fr, d, a=0.6, r=0.6):
    s = Y.pad(fr, d, 0.006, 0.3); s = bp(s, 400, 1400)*1.6+bp(s, 2200, 3000)*0.4
    return s*env(len(s), a, r)
def shing(): return mixs(bell(2637, 0.9)*0.5, bell(3520, 0.7)*0.3, hp(noise(0.25), 5000)*np.exp(-t_(0.25)*12)*0.5)
def fire(d): return lp(noise(d), 900)*(0.6+0.4*np.abs(np.sin(2*np.pi*3.1*t_(d))))+hp(noise(d), 3000)*(np.random.default_rng(2).random(int(d*SR)) > 0.997)*2
def wind(d): s = bp(noise(d), 300, 1400)*(0.6+0.4*np.sin(2*np.pi*0.3*t_(d))); return s*env(len(s), 0.8, 0.8)
def bird(): t = t_(0.18); return np.sin(2*np.pi*(2800+900*np.sin(2*np.pi*18*t))*t)*np.exp(-t*14)*0.5
def plink(): t = t_(0.15); return np.sin(2*np.pi*(1200+1600*t/0.15)*t)*np.exp(-t*20)
def skid(d=0.6): s = bp(noise(d), 700, 2600); return s*env(len(s), 0.01, 0.3)*(1-0.5*np.linspace(0, 1, int(d*SR)))
def chime(f=1568): return mixs(bell(f, 2.0)*0.5, bell(f*1.5, 1.6)*0.3, bell(f*2, 1.2)*0.2)
def clank(): return mixs(lp(noise(0.25), 1200)*np.exp(-t_(0.25)*18), thump(110, 0.2)*0.8, bell(900, 0.4)*0.15)

def music():
    # 0–1,25: guitarra pesada + bateria épica
    for i, t0 in enumerate((0.02, 0.32, 0.62, 0.92)):
        add(power("E2" if i < 3 else "G2", 0.34), t0, 0.32); add(kick(), t0, 0.45); add(snare(), t0+0.15, 0.28)
    add(power("E2", 0.3), 1.0, 0.3)
    # 4,45–9,3: trilha de batalha volta com força
    t0 = 4.5; i = 0
    riff = ["E2", "E2", "G2", "A2", "E2", "E2", "D2", "C2"]
    while t0 < 9.25:
        add(power(riff[i % 8], 0.28), t0, 0.42); add(kick(), t0, 0.6)
        if i % 2: add(snare(), t0, 0.38)
        t0 += 0.3; i += 1
    # 19,6–24,9: clímax — coro, tambores crescendo, riser
    add(choir([hz("E3"), hz("B3"), hz("E4"), hz("G4")], 5.3, 1.0, 0.1)*np.linspace(0.4, 1.0, int(5.3*SR)), 19.6, 0.5)
    t0 = 19.62; i = 0
    while t0 < 24.85:
        dt = max(0.12, 0.42-0.06*(t0-19.6))
        add(tom(90 if i % 2 else 70), t0, 0.55); add(kick(), t0, 0.5)
        if i % 4 == 2: add(power("E2", 0.3), t0, 0.35)
        t0 += dt; i += 1
    add(whoosh(1.6, 200, 5000), 23.2, 0.35)
    # 30–53,6: trilha contemplativa (sintetizador suave, acordes espaciais)
    for k, (ch, d) in enumerate(((["F3", "A3", "C4", "E4"], 6.6), (["D3", "F3", "A3", "C4"], 6.0), (["A#2", "D3", "F3", "A3"], 5.6), (["C3", "E3", "G3", "B3"], 5.4))):
        add(strings([hz(n) for n in ch], d+1.0, 1.6, 1.6), 30.0+sum((6.6, 6.0, 5.6, 5.4)[:k]), 0.48)
    for k, n in enumerate(["C5", "E5", "G5", "E5", "A5", "G5", "E5", "C5", "D5", "E5", "G5", "C6"]):
        add(piano(hz(n), 2.4, 0.5), 30.6+k*1.9, 0.15)
    # 53,6–64,1: piano triste com cordas
    add(strings([hz("A2"), hz("E3"), hz("A3"), hz("C4")], 5.6, 1.6, 1.0), 53.6, 0.44)
    add(strings([hz("F2"), hz("C3"), hz("A3"), hz("C4")], 5.4, 1.0, 0.2)*np.linspace(0.6, 1.0, int(5.4*SR)), 58.7, 0.5)
    for k, n in enumerate(["E5", "C5", "A4", "B4", "C5", "A4", "E4", "F4", "E4", "C4", "D4", "E4"]):
        add(piano(hz(n), 2.4, 0.7), 53.8+k*0.85, 0.24)
    return grab()

def sfx():
    add(whoosh(0.35, 400, 2500), 0.0, 0.3); add(mixs(thump(48, 0.5)*1.2, lp(noise(0.4), 500)*env(int(0.4*SR), 0.002, 0.35)*0.6), 0.32, 0.45)
    add(shing(), 0.5, 0.3)
    add(wind(3.2), 1.25, 0.10)
    for t0 in (1.9, 2.25, 3.6): add(bird(), t0, 0.12, 0.6)
    for k, t0 in enumerate((1.75, 2.55, 3.4)): add(plink()*0.6, t0, 0.15)            # "?"
    add(whoosh(0.25, 3000, 300), 4.45, 0.5)                                            # whip pan
    add(mixs(thump(220, 0.08), click(0.03, 1800)), 4.75, 0.35)                         # veia de raiva
    add(fire(4.8)*env(int(4.8*SR), 0.2, 0.3), 4.45, 0.10)
    add(step(), 6.9, 0.5); add(step(), 7.15, 0.5); add(whoosh(0.3, 1500, 400), 7.45, 0.3)
    add(whoosh(0.3, 600, 1800), 9.3, 0.25); add(thump(120, 0.15), 9.55, 0.35)         # polegar no peito
    add(whoosh(0.18, 2500, 500), 11.5, 0.35); add(whoosh(0.3, 500, 1200), 13.3, 0.2)
    add(thump(60, 0.4), 15.05, 0.4); add(whoosh(0.25, 800, 2000), 16.4, 0.25)
    add(fire(5.3)*env(int(5.3*SR), 0.4, 0.1), 19.6, 0.22)                             # aura de fogo
    add(lp(noise(5.3), 120)*np.linspace(0.5, 1.2, int(5.3*SR)), 19.6, 0.35)            # tremor
    for t0 in (20.6, 22.6, 23.6): add(thump(40, 0.6), t0, 0.6)
    add(whoosh(0.4, 300, 5000), 24.45, 0.6)                                            # se lança
    # 24,9: corte seco — silêncio
    add(skid(0.6), 25.5, 0.45)
    for t0 in (25.6, 25.75, 25.9): add(step()*0.8, t0, 0.35)
    add(plink(), 26.4, 0.25); add(plink(), 26.58, 0.25)                                # pisca duas vezes
    add(chime(2093)*0.5, 26.95, 0.18)                                                  # dedo acusador
    add(wind(6.4)*0.6, 30.0, 0.08)
    for t0 in (35.15, 36.4): add(thump(55, 0.35), t0, 0.5)                             # passos pesados
    for t0 in (40.4, 43.3, 45.6, 48.0, 50.1): add(chime((1568, 1760, 1318, 2093, 1975)[[40.4, 43.3, 45.6, 48.0, 50.1].index(t0)]), t0, 0.12)
    for t0 in (40.8, 41.3, 41.9, 42.6): add(bird(), t0, 0.14, -0.4)
    add(wind(17.0)*0.8, 36.5, 0.09)
    add(clank(), 54.15, 0.5)                                                           # espada cai na grama
    add(thump(50, 0.5), 63.15, 0.6)                                                    # cai de joelhos
    for k in range(6): add(bell(2637+300*k, 0.6)*0.25, 58.9+k*0.4, 0.08)               # brilhos das lágrimas
    add(mixs(thump(70, 0.15), click(0.02, 2000)), 64.1, 0.35)                          # corte seco final
    return grab()

def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64)/32768
    return x.reshape(-1, w.getnchannels())
src = rd("/home/claude/ciclope/src48.wav")[:N]
if len(src) < N: src = np.vstack([src, np.zeros((N-len(src), 2))])
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def norm(x, db): return x*10**((db-rms_db(x))/20)
mus = norm(music(), -29.0); fx = norm(sfx(), -29.0)
m = src.mean(1); ev = np.convolve(np.abs(m), np.ones(int(0.2*SR))/int(0.2*SR), mode="same")
from scipy.ndimage import maximum_filter1d
act = maximum_filter1d(np.clip((ev-0.02)/0.06, 0, 1), int(0.3*SR))
bed = mus*(1-0.6*act)[:, None]+fx*(1-0.65*act)[:, None]
mix = src*1.0+bed
cut = int(65.28*SR); mix[cut:] = 0                                                     # corte seco para o preto
f = int(0.006*SR); mix[cut-f:cut] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix*1.1)/np.tanh(1.1)
with wave.open("/home/claude/ciclope/out/ciclope_mix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1)*32767).astype(np.int16).tobytes())
for a, b in ((0.0, 1.25), (4.5, 9.3), (19.6, 24.9), (30.6, 36), (55, 60)):
    i, j = int(a*SR), int(b*SR); print(a, b, "voz", round(rms_db(src[i:j, 0]), 1), "adicionado", round(rms_db(bed[i:j, 0]), 1))
