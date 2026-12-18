"""Base de animação: Kenzo de frente, lado e costas (giro) + ciclo de caminhada de lado. Fundo liso + chão."""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, movimento as M
import vistas as VS

PES, CH, S = 1640, 1300, 1.25
CAM = Camera([(0, 540, 1000, 1.0), (7.0, 540, 1000, 1.0)])
GIRO = [("frente", False), ("lado", False), ("costas", False), ("lado", True), ("frente", False)]

def plano(t):
    if t < 2.5:   # giro no lugar: troca de vista com um pequeno "quique" (antecipação + assentamento)
        i = min(int(t/.5), 4); u = t - i*.5
        lado, fl = GIRO[i]
        sq = 1 - .05*math.exp(-u*14)*math.cos(u*30)          # assenta depois de cada troca
        d, b = VS.vista("kenzo", lado, "sorrindo", 540, PES, S, flip=fl, T=t, sq=sq) if lado == "frente" else \
               VS.vista("kenzo", lado, "sorrindo", 540, PES, S, flip=fl, T=t)
    elif t < 4.9:   # caminhada de lado: acelera, anda e desacelera sem patinar
        tt = t - 2.5
        amp = lambda u: .8*min(1, u/.35)*(1 - M.N.seg(u, 1.4, 1.8))
        n = 60; x = 160 + sum(VS.passo(amp(k*tt/n))*S*(tt/n) for k in range(n))   # integra a velocidade
        ph = 2*math.pi*tt
        w = VS.andar(ph, amp(tt))
        d, b = VS.vista("kenzo", "lado", "sorrindo", x, PES + w["dy"]*S, S, ar=w["ar"], al=w["al"], pernas=w["pernas"], T=t)
    else:         # para e vira de frente
        n = 200; x = 160 + sum(VS.passo(.8*min(1, (k*3.1/n)/.35)*(1 - M.N.seg(k*3.1/n, 1.4, 1.8)))*S*(3.1/n) for k in range(n))
        d, b = VS.vista("kenzo", "frente", "sorrindo", x, PES, S, T=t)
    return dict(fundo=(58, 54, 78), chao=dict(y=CH, cor=(80, 74, 102)), cam=CAM, corpos=[(d, b)], pes_y=[PES],
                luz=dict(amb=(.9, .9, 1.05), amb_k=.25, rim=(.7, .8, 1), rim_k=.8, dir=(1, -.4), rim_px=6, sombra_k=.5, sombra_px=20),
                grade="neutro", bloom=.2, sombra_inclina=-.5)
FILME = R.Filme([(5.8, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    else: FILME.render(sys.argv[2])
