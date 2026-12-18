import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.som import *
M = Mix(16.0); au = lambda n: ler(os.path.join(A, "audio", n + ".wav"))
# LUTA 0–4
M.add(0, pad([55, 82.4, 110], 4, .5), .5, "mus"); M.add(1.05, whoosh(.35), .7); M.add(1.36, soco(), 1.0); M.add(1.36, boom(1.2, 45), .6)
M.add(1.45, pb(ruido(.6), 20)*np.exp(-np.arange(int(.6*SR))/SR*5), .35); M.add(1.2, whoosh(.25), .4)
for k in range(4): M.add(.1 + k*.9, tom(1200, .05, .01), .05)
# FAROESTE 4–8
M.add(4, vento(4, .8), .35)
for t0, f in [(4.2, 110), (4.9, 146.8), (5.5, 130.8), (6.1, 98)]: M.add(t0, corda(f, 1.4), .45, "mus")
M.add(6.7, tiro(), 1.0); M.add(6.75, whoosh(.5), .45); M.add(7.45, baque(), .4); M.add(7.1, corda(196, .8), .25, "mus")
# COMÉDIA 8–12
for k in range(8): M.add(8.05 + k*.155, corda(392 if k % 2 else 523, .2, .99), .35)
M.add(9.38, au("nina_buu"), 1.0, "voz"); M.add(9.5, deslize(400, 1500, .45), .45); M.add(9.52, boing(), .35)
M.add(10.05, baque(), .7); M.add(10.15, tom(2400, .08, .02), .3); M.add(10.25, tom(1800, .08, .02), .25)
M.add(10.45, au("leo_quase"), 1.0, "voz")
for k in range(6): M.add(10.3 + k*.11, tom(660 + 40*(k % 2), .1, .05), .15)
# ROMANCE 12–16
M.add(12, pad([261.6, 329.6, 392, 493.9], 4, .35), .7, "mus"); M.add(12.35, au("rafael_flor"), 1.0, "voz")
for t0, f in [(12.2, 1046), (13.0, 1318), (14.3, 1568), (14.6, 2093), (15.6, 1318)]: M.add(t0, sino(f, 1.2), .25, "mus")
M.add(15.0, au("helena_linda"), 1.0, "voz")
gravar(os.path.join(A, "audio", "generos.wav"), M.final())
print("ok")
