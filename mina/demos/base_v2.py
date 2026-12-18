"""Base de animação V2 (esqueleto 3D): idle → vira → caminhada → para → acena; luta de lado com contato."""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, fx as FX

PES, CH, S = 1640, 1300, 1.25
F = 1/30
def luz(): return dict(amb=(.9, .9, 1.05), amb_k=.25, rim=(.7, .8, 1), rim_k=.8, dir=(1, -.4), rim_px=6, sombra_k=.5, sombra_px=20)

# ---------------- plano 1: Kenzo
REP = {}
ACENO_A = dict(d=dict(lev=128, fle=8, dobra=40, tor=-70, mao="aberta"))
ACENO_B = dict(d=dict(lev=140, fle=8, dobra=18, tor=-70, mao="aberta"))
X0, T_ANDA, T_PARA = 190, 1.6, 3.2
def x_kenzo(t):
    """integra a velocidade da caminhada (amp sobe e desce) — pé não patina."""
    if t <= T_ANDA: return X0
    n = 80; tt = min(t, T_PARA + .4) - T_ANDA; x = X0
    for k in range(n):
        u = T_ANDA + (k + .5)*tt/n
        x += AC.andar(u - T_ANDA, amp_k(u))[1]*S*(tt/n)
    return x
def amp_k(t): return .72*min(1, (t - T_ANDA)/.35)*(1 - seg(t, T_PARA - .1, T_PARA + .35)) if t > T_ANDA else 0
def plano1(t):
    x = x_kenzo(t); expr = "sorrindo"
    if t < 1.35:                                    # idle de frente (respiração em onda)
        pose = AC.soma({}, AC.respiracao(t)); vista = "frente"
        if t > 1.2: pose["sq"] = 1 - .06*seg(t, 1.2, 1.35)        # antecipação do giro
    elif t < T_ANDA:                                # gira para o lado e assenta
        u = (t - 1.35)/(T_ANDA - 1.35); vista = "lado"
        pose = dict(sq=1 + .05*math.exp(-u*5)*math.cos(u*9))
    elif t < T_PARA + .45:                          # caminhada
        vista = "lado"; pose, _ = AC.andar(t - T_ANDA, amp_k(t))
        if t > T_PARA: pose = AC.mistura(pose, AC.respiracao(t), seg(t, T_PARA, T_PARA + .45))
    elif t < 3.8:                                   # assenta (follow-through) e vira de frente
        vista = "lado"; u = (t - T_PARA - .45)/.15; pose = dict(sq=1 - .05*math.sin(u*math.pi), inc=3*(1 - u))
    else:                                           # acena de frente
        vista = "frente"; u = t - 3.8
        lado_aceno = .5 + .5*math.sin(u*2*math.pi*2.2)
        braco = AC.mistura(ACENO_A, ACENO_B, lado_aceno)
        pose = AC.soma(AC.mistura({}, braco, AC.EASE["back"](min(1, u/.3))), AC.respiracao(t))
        pose["cab_rol"] = pose.get("cab_rol", 0) + 4*min(1, u/.3)
    d, b, _ = BN.boneco("kenzo", vista, pose, expr, x, PES, S, T=t)
    return dict(fundo=(58, 54, 78), chao=dict(y=CH, cor=(80, 74, 102)), cam=Camera([(0, 540, 1000, 1.0), (6, 560, 1000, 1.0)]),
                corpos=[(d, b)], pes_y=[PES], luz=luz(), grade="neutro", bloom=.2, sombra_inclina=-.5)

# ---------------- plano 2: luta de lado (Kenzo → direita; Bruno espelhado → esquerda)
G = AC.GUARDA
K = AC.Linha([(0, G)] + AC.jab(.55) + [(1.6, G), (1.66, AC.DEFESA, "out"), (2.05, AC.DEFESA, "hold"), (2.35, G, "io")]
             + AC.direto(2.7) + [(3.8, G)])
B = AC.Linha([(0, G), (.62, G), (.66, AC.ATINGIDO, "out"), (.78, AC.ATINGIDO, "hold"), (1.1, G, "back")]
             + AC.direto(1.5) + [(2.75, G), (2.97, AC.ATINGIDO, "out"), (3.15, AC.ATINGIDO, "hold"), (3.6, G, "back"), (4.5, G)])
def posicoes(t):
    pk = AC.soma(K(t), {k: v for k, v in AC.guarda(t).items() if k in ("dy",)})
    pb = AC.soma(B(t), {k: v for k, v in AC.guarda(t + .3).items() if k in ("dy",)})
    pk["dy"] = pk.get("dy", 0) - AC.GUARDA["dy"]; pb["dy"] = pb.get("dy", 0) - AC.GUARDA["dy"]
    xk = 300 + 30*seg(t, 2.6, 2.95) - 20*seg(t, 1.6, 1.75)
    xb = 760 - 40*seg(t, 1.45, 1.75) + 30*seg(t, 1.9, 2.2) + 40*AC.EASE["out"](seg(t, 2.95, 3.15)) - 20*seg(t, 3.3, 3.8)
    xb += 18*math.exp(-max(0, t - .66)*6)*(t > .66)
    # contato: punho para na borda do rosto/guarda do outro (nada atravessa)
    for _ in range(2):
        _, _, mk = BN.boneco("kenzo", "lado", pk, "furioso", xk, PES, S, T=t)
        _, _, mb = BN.boneco("bruno", "lado", pb, "serio", xb, PES, S, flip=True, T=t)
        cab_k = BN.cabeca_tela(pk, xk, PES, S)[0]; cab_b = BN.cabeca_tela(pb, xb, PES, S, flip=True)[0]
        dmin = 2*BN.RAIO_CABECA*S + 16
        if cab_b - cab_k < dmin:                       # cabeças nunca se sobrepõem
            e = (dmin - (cab_b - cab_k))/2; xk -= e; xb += e; cab_k -= e; cab_b += e
        borda_b = cab_b - 104*S; borda_k = cab_k + 104*S
        frente_k = max(mk["d"][0], mk["e"][0]); frente_b = min(mb["d"][0], mb["e"][0])
        if frente_k > borda_b: xk -= frente_k - borda_b
        if frente_b < borda_k: xb += borda_k - frente_b
    return pk, pb, xk, xb, mk, mb

_CONT = {}
def contato(t0):
    """posição do punho no instante do impacto (o efeito fica onde o golpe acertou, não segue a mão)."""
    if t0 not in _CONT: _CONT[t0] = posicoes(t0)
    return _CONT[t0]

def plano2(t):
    pk, pb, xk, xb, mk, mb = posicoes(t)
    ek = "furioso" if (.5 < t < 1.0 or 2.6 < t < 3.2) else "determinado"
    eb = "nocaute" if (.66 < t < 1.0 or 2.97 < t < 3.4) else ("furioso" if 1.4 < t < 1.9 else "serio")
    dk, bk, mk = BN.boneco("kenzo", "lado", pk, ek, xk, PES, S, T=t)
    db, bb, mb = BN.boneco("bruno", "lado", pb, eb, xb, PES, S, flip=True, T=t)
    fx = ""
    for t0, mao in ((.66, "e"), (2.97, "d")):
        hx, hy = contato(t0)[4][mao]
        fx += FX.impacto(hx, hy, t - t0, .6) + FX.faiscas(hx, hy, t - t0, 14)
    hx, hy = contato(1.77)[5]["d"]
    fx += FX.impacto(hx, hy, t - 1.77, .4, "#DDE8FF")
    ataca_b = 1.45 < t < 2.2
    corpos = [(dk, bk), (db, bb)] if ataca_b else [(db, bb), (dk, bk)]
    return dict(fundo=(48, 44, 64), chao=dict(y=CH, cor=(72, 66, 92)), corpos=corpos, fx=fx, pes_y=[PES],
                cam=Camera([(0, 540, 1000, 1.0), (2.9, 545, 995, 1.02), (3.0, 560, 990, 1.08), (4.5, 545, 1000, 1.03)], tremores=[(2.97, 14)]),
                luz=dict(luz(), rim=(.6, .8, 1), rim_k=1), grade="luta", bloom=.25, sombra_inclina=-.6)

FILME = R.Filme([(4.9, plano1), (4.5, plano2)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    else: FILME.render(sys.argv[2])
