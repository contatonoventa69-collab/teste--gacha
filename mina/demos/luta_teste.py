"""Teste de luta: Kenzo × Bruno de lado (3/4), guarda de boxe, jab com antecipação e contato real (sem atravessar)."""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import fx as FX, figurino as F, render as R, movimento as M

PES, CH, S, VR = 1700, 1330, 1.3, .75
RCAB = 118*S            # raio da cabeça na tela (largura do rosto)
ALT = 600*S             # altura do centro da cabeça acima dos pés
K = M.Atuacao([(0, "guarda"), (1.0, "recolhe_d", "normal"), (1.18, "jab_d", "estalo"), (1.42, "guarda", "normal"),
               (2.36, "defesa", "rapido"), (3.3, "guarda", "macio")])
B = M.Atuacao([(0, "guarda"), (1.27, "atingido", "estalo"), (1.75, "guarda", "macio"), (2.3, "recolhe_d", "normal"),
               (2.5, "jab_d", "estalo"), (2.78, "guarda", "normal")])
CAM = Camera([(0, 540, 1080, 1.0), (1.1, 560, 1070, 1.03), (1.25, 590, 1045, 1.1), (2.0, 575, 1065, 1.05), (5.0, 545, 1085, 1.0)],
             tremores=[(1.27, 16)])

def cabeca(x, r): return x + math.sin(math.radians(r))*ALT

def resolver(t):
    """posições com mola + restrições de contato (cabeças não se cruzam, soco encosta e não atravessa)."""
    bob = lambda ph: -abs(math.sin(t*6.5 + ph))*10
    xk = M.corpo([(0, 280), (1.0, 262), (1.15, 380, (5, .6)), (1.5, 330), (2.45, 312, (5, .6)), (3.3, 300)], t)
    rk = M.corpo([(0, 3), (1.0, -5), (1.15, 8, (6, .5)), (1.5, 3), (2.45, -7, (6, .5)), (3.3, 3)], t)
    xb = M.corpo([(0, 800), (1.27, 860, (6, .45)), (1.8, 810), (2.3, 820), (2.45, 720, (5, .6)), (2.9, 790)], t)
    rb = M.corpo([(0, -3), (1.27, -13, (6, .4)), (1.8, -3), (2.3, 4), (2.45, -9, (6, .5)), (2.9, -3)], t)
    ka, ba = K(t), B(t)
    # 1) cabeças nunca se sobrepõem (respeita a largura dos dois rostos + folga)
    d = cabeca(xb, rb) - cabeca(xk, rk); dmin = 2*RCAB + 40
    if d < dmin: xk -= (dmin - d)/2; xb += (dmin - d)/2
    # 2) o punho de Kenzo para na borda do rosto de Bruno
    fx, fy = mao("kenzo", ka["ar"], "r", xk, PES, S, rot=rk, vira=VR)
    borda = cabeca(xb, rb) - RCAB*.72
    if fx > borda + 4: xk -= fx - borda - 4; fx = borda + 4
    # 3) o punho de Bruno para na guarda de Kenzo (antebraços diante do rosto)
    gx, gy = mao("bruno", ba["ar"], "r", xb, PES, S, flip=True, rot=rb, vira=VR)
    luva = mao("kenzo", ka["ar"], "r", xk, PES, S, rot=rk, vira=VR)[0]   # luva da frente de Kenzo
    guarda = max(luva + 18*S, cabeca(xk, rk) + RCAB*.6)
    if gx < guarda - 4: xb += guarda - 4 - gx; gx = guarda - 4
    return dict(xk=xk, rk=rk, xb=xb, rb=rb, ka=ka, ba=ba, bk=bob(0), bb=bob(1.6), soco_k=(fx, fy), soco_b=(gx, gy))

def plano(t):
    P = resolver(t)
    ek = "determinado" if t < 1.1 or t > 1.6 else "furioso"
    dk = fig("kenzo", ek, P["xk"], PES + P["bk"], S, T=t, rot=P["rk"], vira=VR, **M.aplicar(P["ka"]))
    dk = (dk[0], dk[1] + F.vestir(["faixa"], P["xk"], PES + P["bk"], S, T=t, rot=P["rk"], vira=VR))
    eb = "serio" if t < 1.27 else ("nocaute" if t < 1.8 else "irritado")
    db = fig("bruno", eb, P["xb"], PES + P["bb"], S, T=t, flip=True, rot=P["rb"], vira=VR, **M.aplicar(P["ba"]))
    (kx, ky), (bx, by) = P["soco_k"], P["soco_b"]
    fxs = (FX.impacto(kx, ky, t - 1.27, .7) + FX.faiscas(kx, ky, t - 1.27, 18) +
           FX.impacto(bx, by, t - 2.6, .5, "#DDE8FF") + FX.poeira(P["xb"], PES, t - 1.3, s=1.0) + FX.poeira(P["xk"], PES, t - 1.15, s=.7, seed=8))
    atacando_b = 2.3 <= t < 2.95
    corpos = [dk, db] if atacando_b else [db, dk]       # quem ataca fica por cima
    return dict(fundo=(48, 44, 64), chao=dict(y=CH, cor=(72, 66, 92)), cam=CAM, corpos=corpos, fx=fxs, pes_y=[PES],
                luz=dict(amb=(.85, .88, 1.1), amb_k=.3, rim=(.6, .8, 1), rim_k=1, dir=(1, -.4), rim_px=7, sombra_k=.6, sombra_px=24),
                grade="luta", bloom=.3, sombra_inclina=-.6)
FILME = R.Filme([(5.0, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    else: FILME.render(sys.argv[2])
