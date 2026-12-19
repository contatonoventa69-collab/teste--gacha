"""FLUXO TOTAL (~8.5 s): o Kenzo sozinho numa sequência contínua onde TUDO se move.

Referências aplicadas (12 princípios / overlap e follow-through / movimento secundário):
  * nada para ao mesmo tempo: quadril e pernas lideram, tronco vem depois, braços depois, cabeça e cabelo por último
    (successive breaking of joints) — cadeia cinética da Linha + molas em tronco, cabeça e cabelo;
  * follow-through: ao parar, tronco, cabeça e cabelo passam do ponto e voltam (molas sub-amortecidas);
  * arcos: socos, chute e giros em arco; rastro só nos trechos rápidos;
  * peso: pés com lugar próprio (passos em arco), quadril desce ao transferir o peso, squash na aterrissagem
    e stretch na subida;
  * antecipação curta antes de cada ação e recuperação mais longa que a ação.

Roteiro: respira e ginga → entra em guarda com um passinho → jab, direto, gancho com passos → giro com
soco de costas (frente/costas/lado) → chute frontal (perna livre) → salto girando com aterrissagem →
sequência de dança em ondas (quadril em oito, braços em onda, pés trocando) → vira de frente e comemora.
"""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, coreo as CO, fx as FX, poses_boxe as PB, poses_espada as PE

PES, CHAO, S = 1560, 1250, 1.15
DUR = 8.6
P = PB.P
G = PB.G
RL = "relaxada"
IDLE = P(G, inc=2, cab_inc=-2, giro=-6, d=dict(lev=8, fle=8, dobra=26, tor=10, mao=RL), e=dict(lev=8, fle=12, dobra=22, tor=10, mao=RL),
         pd=dict(fle=-12, dobra=12, pe=4), pe=dict(fle=12, dobra=12))
BACK_ANT = P(G, giro=-50, inc=6, d=dict(lev=30, fle=40, dobra=120, tor=40, mao="punho"))
BACKFIST = P(G, giro=40, inc=-4, cab_inc=-4, avanco=16, d=dict(lev=14, fle=84, dobra=8, tor=-80, mao="punho"),
             e=dict(lev=10, fle=30, dobra=110, tor=40, mao="punho"), pd=dict(fle=-26, dobra=20, pe=24), pe=dict(fle=30, dobra=34))
CHUTE_ANT = P(G, giro=-16, inc=-8, cab_inc=4, pe=dict(fle=86, dobra=118, livre=1), pd=dict(fle=-6, dobra=22, pe=0),
              d=dict(lev=20, fle=30, dobra=110, tor=30, mao="punho"))
CHUTE = P(G, giro=22, inc=-22, cab_inc=10, avanco=-10, pe=dict(fle=92, dobra=6, livre=1, pe=-30), pd=dict(fle=-4, dobra=14, pe=26),
          d=dict(lev=30, fle=-30, dobra=40, mao="punho"), e=dict(lev=20, fle=50, dobra=100, tor=30, mao="punho"))
PULO_ANT = P(G, inc=18, cab_inc=10, pd=dict(fle=-22, dobra=86, pe=10), pe=dict(fle=26, dobra=88),
             d=dict(lev=30, fle=-40, dobra=40, mao=RL), e=dict(lev=30, fle=-30, dobra=40, mao=RL))
SALTO = P(G, inc=-6, cab_inc=-10, pulo=170, pd=dict(fle=10, dobra=110), pe=dict(fle=40, dobra=120),
          d=dict(lev=60, fle=30, dobra=90, mao="punho"), e=dict(lev=60, fle=20, dobra=90, mao="punho"))
ATERRA = P(G, inc=24, cab_inc=12, pd=dict(fle=-30, dobra=92, pe=14), pe=dict(fle=32, dobra=94),
           d=dict(lev=46, fle=10, dobra=40, mao="aberta"), e=dict(lev=50, fle=-10, dobra=40, mao="aberta"))
ONDA_A = P(G, giro=24, inc=8, cab_inc=-6, cab_rol=6, avanco=18, d=dict(lev=72, fle=20, dobra=50, tor=30, mao="aberta"),
           e=dict(lev=24, fle=110, dobra=70, tor=-20, mao="aberta"), pd=dict(fle=-24, dobra=34, pe=20), pe=dict(fle=30, dobra=40))
ONDA_B = P(G, giro=-24, inc=-6, cab_inc=6, cab_rol=-6, avanco=-18, d=dict(lev=24, fle=120, dobra=70, tor=-20, mao="aberta"),
           e=dict(lev=72, fle=-10, dobra=50, tor=30, mao="aberta"), pd=dict(fle=-30, dobra=44, pe=10), pe=dict(fle=24, dobra=30))
ONDA_BAIXA = P(ONDA_A, inc=20, giro=10, pd=dict(fle=-28, dobra=70, pe=20), pe=dict(fle=32, dobra=72),
               d=dict(lev=80, fle=-10, dobra=20, mao="aberta"), e=dict(lev=80, fle=10, dobra=20, mao="aberta"))
FINAL_A = CO.assentar(dict(d=dict(lev=62, fle=14, dobra=96, tor=-78, mao="punho"), e=dict(lev=8, fle=12, dobra=40, tor=20, mao="punho"),
                           pd=dict(fle=-6, dobra=8), pe=dict(fle=6, dobra=8)))
FINAL_B = CO.assentar(dict(d=dict(lev=88, fle=10, dobra=118, tor=-84, mao="punho"), e=dict(lev=10, fle=8, dobra=30, tor=20, mao="punho"),
                           pd=dict(fle=-8, dobra=14), pe=dict(fle=8, dobra=14)))

K = AC.Linha([
    (0, IDLE), (.85, IDLE), (1.0, PB.G_BAIXA, "io"), (1.18, G, "back"),
    (1.36, PB.JAB, "out"), (1.44, PB.JAB, "hold"), (1.56, G, "io"),
    (1.62, PB.DIR_ANT, "io"), (1.72, PB.DIRETO, "out"), (1.80, PB.DIRETO, "hold"),
    (1.90, PB.GANCHO_ANT, "io"), (2.00, PB.GANCHO, "out"), (2.08, PB.GANCHO, "hold"),
    (2.18, BACK_ANT, "io"), (2.48, BACKFIST, "out"), (2.56, BACKFIST, "hold"), (2.72, G, "io"),
    (2.86, CHUTE_ANT, "out"), (3.00, CHUTE, "out"), (3.10, CHUTE, "hold"), (3.24, CHUTE_ANT, "io"), (3.40, G, "io"),
    (3.56, PULO_ANT, "io"), (3.70, PULO_ANT, "hold"), (3.84, SALTO, "out"), (4.14, SALTO, "io"), (4.26, ATERRA, "in"),
    (4.40, ATERRA, "hold"), (4.66, G, "io"),
    (4.90, ONDA_A, "io"), (5.28, ONDA_B, "io"), (5.66, ONDA_A, "io"), (6.04, ONDA_BAIXA, "io"), (6.40, ONDA_B, "io"),
    (6.78, G, "io"), (7.0, G), (7.25, FINAL_A, "back"), (7.55, FINAL_B, "back"), (7.85, FINAL_A, "io"), (8.6, FINAL_A),
])
PASSOS = [(1.0, .2, 20), (1.32, .14, 18), (1.66, .14, 16), (2.4, .2, 16), (2.72, .2, -24), (3.24, .18, 30),
          (3.84, .4, 80), (4.9, .3, 24), (5.28, .3, -24), (5.66, .3, 24), (6.4, .3, -30), (6.78, .3, -30)]
def raiz(t):
    x = 0.0
    for t0, d, dist in PASSOS: x += dist*eio(seg(t, t0, t0 + d))
    return x

def neutras(p):
    """pernas NEUTRAS: pés perto, debaixo do corpo, joelhos quase retos. Só o chute e o salto fogem disso."""
    p = dict(p)
    if p.get("pulo", 0) > 30: return p
    for k in ("pd", "pe"):
        v = dict(p.get(k, {}))
        if v.get("livre", 0) > .3: continue
        v["fle"] = v.get("fle", 0)*.38; v["dobra"] = min(v.get("dobra", 0)*.4, 34); v["pe"] = v.get("pe", 0)*.4
        p[k] = v
    p["avanco"] = p.get("avanco", 0)*.4
    return p

def camadas(t):
    """respiração e pequenos balanços por cima da linha de poses (o corpo nunca congela)."""
    p = AC.soma(neutras(K(t)), AC.respiracao(t, 1.0))
    idle = 1 - seg(t, .85, 1.0)
    sway = math.sin(t*2*math.pi*.9)
    p = AC.soma(p, dict(giro=8*sway*idle, inc=3*math.sin(t*2*math.pi*1.8)*idle, cab_rol=4*sway*idle,
                        d=dict(fle=6*sway*idle), e=dict(fle=-6*sway*idle)))
    guarda = seg(t, 1.0, 1.2)*(1 - seg(t, 4.8, 4.9))
    q = abs(math.sin(t*2*math.pi*1.4))
    p = AC.soma(p, dict(pd=dict(dobra=5*q*guarda), pe=dict(dobra=5*q*guarda), d=dict(fle=3*q*guarda), e=dict(fle=3*q*guarda)))
    return p

PIS = CO.Pisada(lambda t: (camadas(t), raiz(t)), limiar=12)
PIS.base_min = 26.0                     # pés próximos (neutros), mas nunca trocam de lugar
MOL = CO.Molas(lambda t: camadas(t), {"inc": (3.0, .42), "giro": (3.4, .5), "cab_inc": (2.4, .32), "cab_rol": (2.0, .3)})

def vista(t):
    for t0, t1 in ((2.18, 2.48), (3.84, 4.20)):     # giros: lado → costas → lado(espelhado) → frente → lado
        if t0 <= t < t1:
            u = (t - t0)/(t1 - t0); return [("lado", False), ("costas", False), ("lado", True), ("frente", False), ("lado", False)][min(4, int(u*5))]
    if t >= 7.0: return ("frente", False)
    if 6.86 <= t < 7.0: return ("lado", False)
    return ("lado", False)

_C = {}
def estado(t):
    t = round(t, 4)
    if t in _C: return _C[t]
    p = MOL(t, PIS(t))
    # squash & stretch pela velocidade vertical do quadril
    p0 = PIS(max(0, t - 1/60)); v = (p.get("dy", 0) - p0.get("dy", 0))*60 - (p.get("pulo", 0) - p0.get("pulo", 0))*60
    p["sq"] = 1 + max(-.08, min(.1, v*.0009))
    x = 200 + raiz(t)*S
    if t >= 6.86:
        p = AC.mistura(p, AC.soma(FINAL_A if t < 7.25 else K(t), AC.respiracao(t)), eio(seg(t, 6.86, 7.1)))
    r = (p, x); _C[t] = r
    return r

def maos(t):
    p, x = estado(t); vk, fk = vista(t)
    return BN.pontos("kenzo", vk, p, x, PES, S, flip=fk)

EXP = [(0, "neutro"), (.95, "determinado"), (1.34, "furioso"), (1.7, "grito"), (2.1, "determinado"), (2.9, "grito"),
       (3.4, "determinado"), (3.84, "surpreso"), (4.26, "furioso"), (4.7, "sorrindo"), (6.0, "feliz"), (6.8, "sorrindo"), (7.2, "feliz")]
def expr(t):
    e = EXP[0][1]
    for t0, n in EXP:
        if t >= t0: e = n
    return e

def plano(t):
    p, x = estado(t); vk, fk = vista(t)
    pisca = (7.5 < t < 7.72) or None
    d, b, _ = BN.boneco("kenzo", vk, p, expr(t), x, PES, S, flip=fk, T=t, piscar=pisca)
    fx = ""
    # rastros nos trechos rápidos (mãos)
    for m in ("d", "e"):
        pts = [maos(t - k/90)[m] for k in range(7)]
        vel = math.hypot(pts[0][0] - pts[2][0], pts[0][1] - pts[2][1])*45
        if vel > 900: fx += CO.rastro(pts, 30, "#FFFFFF", min(.5, (vel - 900)/1800))
    if 3.0 <= t < 3.5: fx += FX.impacto(x + 330*S, PES - 300*S, t - 3.0, .5, "#FFFFFF")
    if 4.26 <= t < 5.3: fx += FX.poeira(x, PES - 6, t - 4.26, n=12, s=1.4)
    for t0 in (1.0, 2.72, 3.4, 6.78):
        if t0 <= t < t0 + .7: fx += FX.poeira(x, PES - 6, t - t0, n=6, s=.8)
    if t > 7.25: fx += FX.brilhos(x, PES - 520*S, t, n=10, raio=360, k=min(1, (t - 7.25)*2))
    # câmera: segue com atraso suave (média do passado), aproxima no final; 1 zoom leve no chute
    xs = [estado(max(0, t - k*.06))[1] for k in range(6)]
    cx = sum(xs)/len(xs) + 40; cy = PES - 470*S - 70*bump(t, 3.7, 4.3)
    z = 1.12 + .03*math.sin(t*.8) + .16*eio(seg(t, 6.9, 7.8))
    u = eout(seg(t, 2.95, 3.02))*(1 - eio(seg(t, 3.2, 3.7))); z += .1*u; cx += 80*u
    cam = Camera([(0, cx, cy, z)], tremores=[(4.26, 9)])
    return dict(fundo=(236, 224, 214), chao=dict(y=CHAO, cor=(212, 196, 186)), corpos=[(d, b)], fx=fx, pes_y=[PES], cam=cam,
                luz=dict(amb=(1.02, .98, .96), amb_k=.15, rim=(1, .92, .82), rim_k=.8, dir=(1, -.5), rim_px=6, sombra_k=.45, sombra_px=20),
                grade="comedia", bloom=.2, sombra_inclina=-.5, mb=2 if (2.3 < t < 2.5 or 2.9 < t < 3.05 or 3.84 < t < 4.2) else 1)

# ------------------------------------------------------------------ som: batida + passos de verdade (tirados da simulação dos pés)
def som(saida):
    from motor.som import Mix, whoosh, tom, sino, pad, ruido, pb, gravar, SR, baque, boom, soco
    import numpy as np
    M = Mix(DUR)
    bpm = 120; b = 60/bpm
    hat = lambda: (ruido(.05) - pb(ruido(.05), 4))*np.exp(-np.arange(int(.05*SR))/SR*80)[:int(.05*SR)]*.5
    for i in range(int(DUR/b*2)):
        t0 = i*b/2
        if i % 2 == 0: M.add(t0, boom(.25, 60)[:int(.25*SR)], .5 if t0 > .9 else .25, "mus")
        M.add(t0, hat(), .25 if t0 > .9 else .1, "mus")
        nota = [110, 110, 146.8, 130.8][(i//4) % 4]
        if i % 2 == 0: M.add(t0, tom(nota, .3, .15), .35 if t0 > .9 else .15, "mus")
    M.add(0, pad([220, 277, 330], DUR, .15), .35, "mus")
    for t0 in (1.36, 1.72, 2.0, 2.48, 3.0): M.add(t0 - .04, whoosh(.25), .5)
    M.add(3.84, whoosh(.5), .5); M.add(4.26, baque(), .8)
    for t0 in (4.9, 5.28, 5.66, 6.04, 6.4): M.add(t0 - .1, whoosh(.4), .25)
    # passos: cada pé que pousa na simulação vira um toque
    PIS(DUR)
    ant = {}
    for tt, st in PIS.hist:
        for k, (w, ps) in st.items():
            if ant.get(k) is not None and ps is None: M.add(tt, baque()[:int(.12*SR)], .35)
            ant[k] = ps
    M.add(7.25, sino(1046, 1.4), .3); M.add(7.55, sino(1318, 1.2), .25)
    gravar(saida, M.final())

FILME = R.Filme([(DUR, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[2] + ".wav"; som(wav); FILME.render(sys.argv[2], audio=wav)
