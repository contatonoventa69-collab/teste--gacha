import numpy as np, wave
SR = 44100; SEG = 5.0; T = 22 * SEG; N = int(SR * T)
rng = np.random.default_rng(7)
mix = np.zeros(N); bed = np.zeros(N)
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; return a
def add(buf, t, x, g=1.0):
    i = int(t * SR); j = min(N, i + len(x)); buf[i:j] += g * x[:j - i]
def env(n, a=.005, d=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, k):  # passa-baixa simples (média móvel exponencial)
    y = np.empty_like(x); s = 0.0; a = k
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def lpf(x, a):  # versão vetorizada via scipy-less IIR por blocos (aprox.)
    from numpy.lib.stride_tricks import sliding_window_view
    w = max(1, int(1 / a)); k = np.ones(w) / w; return np.convolve(x, k, 'same')
def noise(d): return rng.standard_normal(int(d * SR))
def whoosh(d=.5, up=True):
    n = int(d * SR); x = lpf(noise(d), .02); t = np.linspace(0, 1, n); e = np.sin(np.pi * t) ** 2; return x * e * 2.2
def boom(d=1.2, f=55):
    n = int(d * SR); t = np.arange(n) / SR; s = np.sin(2 * np.pi * f * t * (1 + .6 * np.exp(-t * 8))) * np.exp(-t * 3.2); return s + .4 * lpf(noise(d), .01) * np.exp(-t * 4)
def tone(f, d, dec=.3, wav='sin'):
    n = int(d * SR); t = np.arange(n) / SR; s = np.sin(2 * np.pi * f * t)
    if wav == 'tri': s = 2 / np.pi * np.arcsin(s)
    return s * env(n, .004, dec)
def chime(f=880, d=1.6): return (tone(f, d, .5) + .5 * tone(f * 2.01, d, .35) + .25 * tone(f * 3.02, d, .25)) * .5
def click(d=.03): n = int(d * SR); return rng.standard_normal(n) * env(n, .0005, .006)
def tick(f=2400): return tone(f, .06, .015)
def pop(f=600): n = int(.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-t * 40))) * env(n, .002, .04)
def kick(): n = int(.35 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 50 * t * (1 + 3 * np.exp(-t * 30))) * np.exp(-t * 9)
def snap(): return lpf(noise(.15), .3) * env(int(.15 * SR), .001, .03)
def scratch(d):
    n = int(d * SR); x = noise(d) - lpf(noise(d), .05); m = .5 + .5 * np.abs(np.sin(np.arange(n) / SR * 2 * np.pi * 6)); return x * m * .25
def thump(): n = int(.4 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 80 * t) * np.exp(-t * 12) + .3 * snap()[:n] if False else np.sin(2 * np.pi * 80 * t) * np.exp(-t * 12)
S = lambda k: (k - 1) * SEG  # início do segmento k
# --- trilha base: pad Am F C G, 100 bpm
notes = {'A': 220, 'F': 174.61, 'C': 261.63, 'G': 196}
ch = [('A', [1, 1.189, 1.498]), ('F', [1, 1.26, 1.498]), ('C', [1, 1.26, 1.498]), ('G', [1, 1.26, 1.498])]
bar = 2.4; tt = np.arange(N) / SR
for b in range(int(T / bar) + 1):
    root, iv = ch[b % 4]; n = int(bar * SR); t = np.arange(n) / SR; e = np.minimum(1, t / .4) * np.minimum(1, (bar - t) / .4)
    s = sum(np.sin(2 * np.pi * notes[root] * r * t) + .3 * np.sin(2 * np.pi * notes[root] * r * 2.003 * t) for r in iv) / 3
    s += .5 * np.sin(2 * np.pi * notes[root] / 2 * t)
    add(bed, b * bar, s * e * .5)
for k in np.arange(0, T, .6): add(bed, k, kick() * .35); add(bed, k + .3, tick(6000) * .05)
# abaixa a trilha onde há voz ou trilha própria
duck = np.ones(N)
for k, g in [(10, .25), (21, .0), (22, .35)]:
    a, b = int(S(k) * SR), int((S(k) + SEG) * SR); duck[a:b] = g
duck = lpf(duck, .0005)
mix += bed * duck * .18
# --- efeitos por segmento
add(mix, S(1) + .2, whoosh(.6), .5); add(mix, S(1) + 1.1, whoosh(.8), .5); add(mix, S(1) + 2.6, boom(1.5, 45), .6); add(mix, S(1) + 2.9, chime(660, 2), .25)
add(mix, S(2) + .2, lpf(noise(4.6), .01) * np.sin(np.linspace(0, np.pi, int(4.6 * SR))) * 2, .25); add(mix, S(2) + 3.6, chime(990, 1.4), .3)
add(mix, S(3) + .3, whoosh(1.2), .6); add(mix, S(3) + 3.4, boom(1.6, 60), .7); add(mix, S(3) + 3.4, lpf(noise(1.2), .2) * env(int(1.2 * SR), .002, .3), .25)
for i in range(30): add(mix, S(4) + 3.0 + i * .04, click(), .25 * (1 if i % 7 in (0, 2, 4, 6) else .4))
add(mix, S(4) + 1.5, whoosh(.7), .45); add(mix, S(4) + 4.3, thump(), .6); add(mix, S(4) + 4.5, thump(), .6)
add(mix, S(5) + .9, whoosh(.5), .4); add(mix, S(5) + 2.4, whoosh(.6), .4); add(mix, S(5) + 4.5, click(.06), .8); add(mix, S(5) + 4.55, click(.04), .6)
for i in range(8): add(mix, S(6) + .3 + i * .12, tick(1800 + i * 150), .25)
for i in range(10): add(mix, S(6) + 1.6 + i * .12, pop(500 + i * 40), .25)
add(mix, S(6) + 3.3, lpf(noise(1.7), .02) * np.sin(np.linspace(0, np.pi, int(1.7 * SR))) * 2, .35)
add(mix, S(7), lpf(noise(5), .006) * (0.7 + 0.3 * np.sin(np.linspace(0, 9, int(5 * SR)))) * 3, .3)
add(mix, S(8) + .1, whoosh(.9), .4); add(mix, S(8) + 1.0, tone(1400, .3, .08), .3); add(mix, S(8) + 1.6, tone(1200, .3, .08), .3); add(mix, S(8) + 4.1, thump(), .7)
add(mix, S(9), scratch(2.6), .5); add(mix, S(9) + 2.6, lpf(noise(1), .02) * np.sin(np.linspace(0, np.pi, SR)) , .3); add(mix, S(9) + 3.5, chime(784, 1.4), .3)
add(mix, S(10), rd('fala.wav')[:int(5 * SR)], .9)
add(mix, S(11) + 1.0, whoosh(.8), .5); add(mix, S(11) + 3.8, chime(1175, 1.1), .25)
add(mix, S(12) + .2, scratch(3.8), .2); add(mix, S(12) + 4.1, chime(523, 1), .3)
for i in range(22): add(mix, S(13) + .3 + i * .19 + .03 * np.sin(i * 3), click(.02), .35)
add(mix, S(14) + .6, whoosh(.4), .5); add(mix, S(14) + 1.25, pop(220), .8); add(mix, S(14) + 1.3, thump(), .4); add(mix, S(14) + 3.3, whoosh(1.2), .4)
for i in range(24): add(mix, S(15) + .1 + i * .035, tick(1500 + 40 * i), .12)
add(mix, S(15) + 1.6, whoosh(.6), .4); add(mix, S(15) + 2.8, whoosh(.5), .4); add(mix, S(15) + 4.0, boom(.8, 90), .3)
for i in range(1, 5): add(mix, S(16) + i * .98 - .2, whoosh(.35), .55)
for tt0 in [.15, 1.2, 3.07, 4.27]: add(mix, S(17) + tt0, kick(), .7); add(mix, S(17) + tt0, snap(), .4)
add(mix, S(18) + .1, whoosh(.8), .3); add(mix, S(18) + 1.2, whoosh(.6), .4)
for tt0 in [1.9, 2.05, 2.2, 2.75]: add(mix, S(18) + tt0, pop(700), .35)
add(mix, S(18) + 4.15, chime(880, 1.2), .35)
add(mix, S(19) + .1, whoosh(.5), .3); add(mix, S(19) + 2.45, whoosh(.6), .5); add(mix, S(19) + 2.6, thump(), .4); add(mix, S(19) + 4.2, chime(1318, .8), .25)
for i in range(1, 4): add(mix, S(20) + i * .6, whoosh(.2), .4); add(mix, S(20) + i * .6, tick(900), .3)
for i in range(60): add(mix, S(20) + 3.4 + i * .025, click(.015), .2)
for b in np.arange(0, 4.4, .3): add(mix, S(21) + b, kick(), .8); add(mix, S(21) + b + .15, tick(7000), .1)
for b in [.6, 1.1, 1.5, 1.85, 2.15, 2.4, 2.6, 2.8, 3.0, 3.15, 3.3, 3.45, 3.6, 3.72, 3.84, 3.96, 4.08, 4.2]: add(mix, S(21) + b, snap(), .3)
add(mix, S(21) + 4.4, chime(1046, .7), .3)
rain = lpf(noise(3.8), .3) * np.minimum(1, np.linspace(4, 0, int(3.8 * SR))); add(mix, S(22), rain, .3)
add(mix, S(22) + 1.12, boom(2.5, 38), .8); add(mix, S(22) + 1.8, lpf(noise(1.8), .008) * np.sin(np.linspace(0, np.pi, int(1.8 * SR))) * 3, .5)
add(mix, S(22) + 4.35, chime(523, 1.5), .35); add(mix, S(22) + 4.4, chime(659, 1.3), .25)
for i, t0 in enumerate([.5, 2.1, 3.7]): add(mix, S(22) + t0, rd(f'n44_{i}.wav'), .9)
mix = np.tanh(mix * 1.1) * .9
st = np.stack([mix, mix], 1)
w = wave.open('vitrine_audio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
print('ok', T, np.abs(mix).max())
