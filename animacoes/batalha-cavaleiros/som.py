"""Trilha sintetizada da batalha (10 s): vento, tambor grave na tensão, passos de armadura, whooshes,
choques de metal (parciais inarmônicos), riser → silêncio → impacto no golpe final, espada girando e cravando."""
import numpy as np, wave, sys, math
import cena as C
SR = 48000; N = int(SR*C.DUR); rng = np.random.default_rng(3)
out = np.zeros((N, 2))
def at(t): return int(t*SR)
def add(sig, t, gain=1.0, pan=0.0):
    i = at(t); j = min(N, i+len(sig))
    if j <= i: return
    l, r = math.cos((pan+1)*math.pi/4), math.sin((pan+1)*math.pi/4)
    out[i:j, 0] += sig[:j-i]*gain*l*1.41; out[i:j, 1] += sig[:j-i]*gain*r*1.41
def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0; a = np.broadcast_to(np.asarray(a, float), x.shape)
    for k in range(len(x)): acc += a[k]*(x[k]-acc); y[k] = acc
    return y
def tt(d): return np.arange(int(d*SR))/SR
def noise(d): return rng.standard_normal(int(d*SR))

# vento contínuo (ruído filtrado, oscilando)
w = lowpass(noise(C.DUR), 0.02); w *= (0.6+0.4*np.sin(2*np.pi*0.23*tt(C.DUR)))
out[:, 0] += w*0.10; out[:, 1] += np.roll(w, 900)*0.10
# tambor grave na tensão inicial (0–1,6 s) e um segundo antes da investida
for t0, g in ((0.15, 0.5), (0.75, 0.6), (1.3, 0.75), (1.55, 0.9)):
    x = tt(0.7); add(np.sin(2*np.pi*(55+40*np.exp(-x*12))*x)*np.exp(-x*5), t0, g)
# passos de armadura na investida
for t0 in np.arange(1.75, 3.05, 1/(2*2.3)):
    x = tt(0.25); s = np.sin(2*np.pi*90*x)*np.exp(-x*30)+lowpass(noise(0.25), 0.3)*np.exp(-x*40)*0.6
    s += sum(np.sin(2*np.pi*f*x)*np.exp(-x*25)*0.12 for f in (1900, 2870))
    add(s, t0, 0.35, -0.3); add(s, t0+0.11, 0.3, 0.3)
def whoosh(t0, d, g, pan=0.0):
    x = tt(d); env = np.sin(np.pi*x/d)**2
    n = noise(d); band = lowpass(n, 0.25)-lowpass(n, 0.03)
    add(band*env, t0, g, pan)
for t0, d, g, p in ((2.85, 0.35, 0.7, 0), (4.45, 0.2, 0.6, 0.4), (5.02, 0.22, 0.6, -0.3), (5.7, 0.25, 0.7, 0.3), (5.92-0.02, 0.1, 0.3, 0), (7.82, 0.15, 0.9, -0.2)):
    whoosh(t0-d*0.7, d, g, p)
def clang(t0, g, f0=520, dec=4.0, pan=0.0):
    x = tt(2.2)
    s = sum(a*np.sin(2*np.pi*f0*r*x+ph)*np.exp(-x*dec*r**0.5) for r, a, ph in ((1, 1, 0), (2.76, 0.6, 1), (5.40, 0.4, 2), (8.93, 0.25, 0.5), (13.3, 0.15, 1.3)))
    s += noise(2.2)*np.exp(-x*60)*0.8
    add(s/2.2, t0, g, pan)
def boom(t0, g):
    x = tt(1.6); add(np.sin(2*np.pi*(38+50*np.exp(-x*6))*x)*np.exp(-x*2.6), t0, g)
clang(C.T_CL1, 0.9, 480); boom(C.T_CL1, 0.9)
for tc, f, p in ((4.62, 610, -0.2), (5.22, 560, 0.25)): clang(tc, 0.6, f, 5.5, p)
# lâmina contra o chão: baque + terra
x = tt(0.6); add(np.sin(2*np.pi*70*x)*np.exp(-x*10)+lowpass(noise(0.6), 0.2)*np.exp(-x*8)*0.8, 5.92, 0.7, -0.2)
clang(5.92, 0.25, 900, 9)
# travamento: raspar de metal
x = tt(0.85); scr = (lowpass(noise(0.85), 0.5)-lowpass(noise(0.85), 0.1))*(0.5+0.5*np.sin(2*np.pi*13*x))
add(scr*np.sin(np.pi*x/0.85), 3.25, 0.25)
# riser (carregando o golpe) → 0,15 s de silêncio → impacto
d = 7.8-6.85; x = tt(d); n = noise(d)
riser = (lowpass(n, 0.05+0.4*(x/d)**2))*(x/d)**2 + np.sin(2*np.pi*(200+700*(x/d)**2)*x)*0.15*(x/d)**3
add(riser, 6.85, 0.6)
duck = np.ones(N); i0, i1 = at(7.8), at(C.T_CL2); duck[i0:i1] = 0.15
out *= duck[:, None]
clang(C.T_CL2, 1.0, 430, 3.0); boom(C.T_CL2, 1.1)
# espada girando (whooshes periódicos) e cravando
for k, t0 in enumerate(np.arange(8.05, 8.95, 0.13)): whoosh(t0, 0.12, 0.25*(1-k/9), 0.3)
x = tt(0.5); add(np.sin(2*np.pi*95*x)*np.exp(-x*14)+lowpass(noise(0.5), 0.25)*np.exp(-x*12)*0.6, 9.0, 0.6, 0.1); clang(9.0, 0.2, 740, 6, 0.1)
# acorde final suave (vitória)
x = tt(1.3); ch = sum(np.sin(2*np.pi*f*x)*0.3 for f in (196, 246.9, 293.7, 392))*np.minimum(1, x/0.4)*np.exp(-np.maximum(0, x-0.5)*1.5)
add(ch, 8.7, 0.25)
out /= max(1e-6, np.abs(out).max())/0.89
pcm = (out*32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
