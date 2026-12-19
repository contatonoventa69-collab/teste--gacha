"""DUELO DE INVOCAÇÃO (~11 s): Kenzo (TEMPESTADE) × Bruno (ARCANO). Criaturas e magias próprias da Mina.

  0.0  nuvens de tempestade se juntam sobre o Kenzo; runas flutuam em volta do Bruno
  0.6  Bruno junta as mãos e ergue os braços: CÍRCULO GIGANTE no chão → SERPENTE DE RUNAS sobe e se enrola
  1.9  Kenzo soca o chão: raios caem das nuvens e desenham um LOBO-TROVÃO; o lobo uiva
  3.0  a serpente dá o bote, o lobo salta: mordida no ar → serpente se desfaz em anéis (ZOOM 1)
  4.4  Bruno afunda num PORTAL e sai por outro ATRÁS do Kenzo; Kenzo se vira
  5.3  revoada de PÁSSAROS DE RUNA → Kenzo gira e levanta um TORNADO ELÉTRICO que desfaz os pássaros
  6.4  o tornado explode para fora: Bruno é arremessado, abre um portal no ar e cai de volta no seu lado
  7.3  Bruno ergue 3 PAREDES DE RUNAS; um raio do céu vira LANÇA na mão do Kenzo
  7.9  a lança atravessa as 3 paredes (uma a uma) e explode no Bruno (ZOOM 2 + câmera lenta)
  8.7  a tempestade abre; fragmentos de runa caem como neve; Bruno sentado ri; Kenzo sorri.
"""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, coreo as CO, magia as MG, poses_magia as PM, fx as FX

PES, CHAO, S = 1560, 1250, 1.0
X0K, X0B = 260, 960
XB_ATRAS = X0K - 560
T_MORDE, T_EXP = 3.35, 8.24
PAREDES = [(8.02, 170), (8.09, 260), (8.16, 350)]        # (instante da quebra, distância do Bruno)
TEMPO = CO.Tempo(congelas=[(T_MORDE, 4), (8.02, 2), (8.09, 2), (8.16, 2), (T_EXP, 4)], lentos=[(T_EXP - .08, T_EXP + .25, .35)])
DUR = 11.0

K = AC.Linha([
    (0, PM.BASE), (1.55, PM.BASE), (1.70, PM.SOCO_CHAO_ANT, "io"), (1.95, PM.SOCO_CHAO_ANT, "hold"), (2.06, PM.SOCO_CHAO, "in"),
    (2.50, PM.SOCO_CHAO, "hold"), (2.80, PM.BASE, "io"), (2.95, PM.COMANDA, "out"), (3.60, PM.COMANDA, "hold"), (3.90, PM.BASE, "io"),
    (5.40, PM.BASE), (5.55, PM.GIRA, "out"), (6.40, PM.GIRA, "hold"), (6.50, PM.COMANDA, "out"), (6.80, PM.COMANDA, "hold"),
    (7.05, PM.BASE, "io"), (7.30, PM.LANCA_ANT, "io"), (7.85, PM.LANCA_ANT, "hold"), (7.95, PM.LANCA, "out"), (8.40, PM.LANCA, "hold"),
    (8.90, PM.BASE, "io"), (9.60, PM.ALIVIO, "io"), (11, PM.ALIVIO),
])
B = AC.Linha([
    (0, PM.BASE), (.55, PM.BASE), (.75, PM.INVOCA_ANT, "io"), (1.00, PM.INVOCA, "back"), (1.90, PM.INVOCA, "hold"),
    (2.15, PM.REGE, "io"), (2.95, PM.REGE, "hold"), (3.05, PM.CONJURA, "out"), (3.35, PM.CONJURA, "hold"), (3.45, PM.ATINGIDO, "out"),
    (3.80, PM.BASE, "io"), (4.40, PM.INVOCA_ANT, "io"), (5.0, PM.INVOCA_ANT, "hold"), (5.20, PM.CONJURA_ANT, "io"), (5.35, PM.CONJURA, "out"),
    (5.90, PM.CONJURA, "hold"), (6.10, PM.ESCUDO, "io"), (6.42, PM.ESCUDO, "hold"), (6.48, PM.VOANDO, "out"), (7.0, PM.VOANDO, "hold"),
    (7.18, PM.ATERRA, "in"), (7.28, PM.ATERRA, "hold"), (7.40, PM.INVOCA, "out"), (7.70, PM.REGE, "io"), (8.20, PM.ESCUDO, "io"),
    (8.27, PM.ATINGIDO, "out"), (8.60, PM.ATINGIDO, "hold"), (8.95, PM.CAI, "in"), (11, PM.CAI),
])
PASSOS_K = [(.25, .3, 20), (2.80, .2, 30), (3.90, .25, -20), (7.05, .2, 30)]
PASSOS_B = [(.3, .3, -20), (3.45, .3, -40), (8.27, .5, -150)]

def trilha(t, passos):
    x = 0.0; sob = {}
    for t0, d, dist in passos:
        u = seg(t, t0, t0 + d); x += dist*(eout(u) if abs(dist) >= 100 else eio(u))
        if 0 < u < 1 and abs(dist) < 100:
            p1, p2 = ("pe", "pd") if dist > 0 else ("pd", "pe")
            a = math.sin(min(1, u*2)*math.pi)*(u < .5); b = math.sin(max(0, u*2 - 1)*math.pi)*(u >= .5)
            sob = {p1: dict(dobra=34*a, fle=8*a, solta=a), p2: dict(dobra=34*b, fle=-4*b, solta=b)}
    return x, sob

# ------------------------------------------------------------------ lados, viradas, teleporte
def lado_k(ta):
    """Kenzo olha para a direita, vira para a esquerda (5.05–5.3) quando o Bruno aparece atrás e volta (6.9–7.1).
    No tornado (5.55–6.4) gira passando pelas 4 vistas."""
    if 5.55 <= ta < 6.4:
        ciclo = [("lado", False), ("frente", False), ("lado", True), ("costas", False)]
        return ciclo[int((ta - 5.55)/.075) % 4]
    for t0, t1, ini in ((5.05, 5.30, False), (6.90, 7.10, True)):
        if t0 <= ta < t1:
            u = (ta - t0)/(t1 - t0); return [("lado", ini), ("frente", False), ("lado", not ini)][min(2, int(u*3))]
    return ("lado", 5.3 <= ta < 6.9)

def pos_b(ta):
    """(x, y, flip, rot, afunda, recorte) do Bruno: portal no chão → sai atrás do Kenzo; arremesso → portal no ar → volta."""
    if ta < 4.55: return X0B, PES, True, 0, 0, None
    if ta < 4.95:                                    # afunda no portal do chão
        u = ein(seg(ta, 4.55, 4.90)); return X0B, PES + 900*u, True, 0, 900*u, "chao"
    if ta < 6.45:                                    # sobe do portal atrás do Kenzo
        u = eout(seg(ta, 4.95, 5.25)); return XB_ATRAS, PES + 900*(1 - u), False, 0, 900*(1 - u), "chao"
    if ta < 6.86:                                    # arremessado para trás (para a esquerda), girando, até o portal no ar
        u = seg(ta, 6.45, 6.86); x = XB_ATRAS - 380*eout(u); y = PES - 520*math.sin(u*math.pi*.6)
        return x, y, False, -200*u, 0, ("ar", XB_ATRAS - 380, PES - 520*math.sin(math.pi*.6))
    if ta < 7.18:                                    # cai do portal no ar do lado direito
        u = seg(ta, 6.95, 7.18); y0 = PES - 620
        return X0B + 40, y0 + 620*ein(u), True, 40*(1 - u), 0, ("ar2", X0B + 40, y0)
    return X0B, PES, True, 0, 0, None

PIS_K = CO.Pisada(lambda t: (CO.neutras(AC.soma(K(t), AC.respiracao(t, .6))), trilha(t, PASSOS_K)[0]), limiar=12)
PIS_K.base_min = 26.0
PIS_B = CO.Pisada(lambda t: (CO.neutras(AC.soma(B(t), AC.respiracao(t, .6, 1.3))), trilha(t, PASSOS_B)[0]), limiar=12)
PIS_B.base_min = 26.0
_C = {}
def estado(ta):
    ta = round(ta, 4)
    if ta in _C: return _C[ta]
    dxk = trilha(ta, PASSOS_K)[0]; dxb = trilha(ta, PASSOS_B)[0]
    pk = PIS_K(ta); pb = PIS_B(ta)
    vk, fk = lado_k(ta); xk = X0K + dxk*S*(-1 if fk else 1)
    xb, yb, fb, rb, af, rec = pos_b(ta)
    if xb == X0B: xb -= dxb*S
    r = dict(k=(pk, xk, vk, fk), b=(pb, xb, yb, fb, rb, rec),
             mk=BN.pontos("kenzo", vk, pk, xk, PES, S, flip=fk), mb=BN.pontos("bruno", "lado", pb, xb, yb, S, flip=fb, rot=rb))
    _C[ta] = r
    return r
def mao(ta, q, m="d"): return estado(ta)["mk" if q == "k" else "mb"][m]

# ------------------------------------------------------------------ serpente
CX_S = X0B + 170
def cabeca_s(t):
    if t < 1.45: return (CX_S, PES + 40)
    if t < 2.2:
        u = eio(seg(t, 1.45, 2.2)); return (CX_S - 140*u + 70*math.sin(u*7), PES + 40 - 900*u)
    if t < 3.0:
        v = (t - 2.2)/.8*2*math.pi; return (CX_S - 140 - 150*math.sin(v), PES - 860 + 70*math.sin(2*v))
    p0 = cabeca_s(2.999); C = mordida()
    u = ein(seg(t, 3.0, T_MORDE)); return (mix(p0[0], C[0], u), mix(p0[1], C[1], u) - 120*math.sin(u*math.pi))
def mordida(): return ((X0K + X0B)/2 + 40, PES - 640)
def espinha(t, n=30, dt=.032): return [cabeca_s(t - i*dt) for i in range(n)]

# ------------------------------------------------------------------ lobo
W0 = (X0K + 300, PES - 175)
def lobo_estado(ta):
    """(x, y, rot, galope, forma, k)."""
    if ta < 2.12: return None
    forma = seg(ta, 2.12, 2.75)
    if ta < 3.05:
        uivo = bump(ta, 2.8, 3.05)
        return W0[0], W0[1], -18*uivo, 0, forma, 1
    C = mordida()
    if ta < T_MORDE:
        u = seg(ta, 3.05, T_MORDE); x = mix(W0[0], C[0] - 60, eio(u)); y = mix(W0[1], C[1] + 40, u) - 320*math.sin(u*math.pi)
        return x, y, -30 + 40*u, .5 + .5*math.sin(u*9), 1, 1
    u = seg(ta, T_MORDE, T_MORDE + .5)
    return C[0] - 60 + 60*u, C[1] + 40, 10, 1, 1, 1 - u

# ------------------------------------------------------------------ pássaros
import random
_RP = random.Random(5)
PASS = [(5.38 + i*.035, .42 + _RP.uniform(0, .18), _RP.uniform(-1, 1), _RP.uniform(-480, -40)) for i in range(14)]
def passaro_pos(i, ta):
    t0, d, curva, alt = PASS[i]
    a = mao(t0, "b"); xk = estado(5.6)["k"][1]
    b = (xk - 150, PES - 300 + alt*.8)
    c1 = (a[0] + 260, a[1] - 300 + 200*curva); c2 = (b[0] - 200, b[1] - 260*curva)
    u = (ta - t0)/d
    def bz(u): return ((1-u)**3*a[0] + 3*(1-u)**2*u*c1[0] + 3*(1-u)*u*u*c2[0] + u**3*b[0], (1-u)**3*a[1] + 3*(1-u)**2*u*c1[1] + 3*(1-u)*u*u*c2[1] + u**3*b[1])
    return bz(clamp(u)), bz(clamp(u - .02)), [bz(clamp(u - k*.03)) for k in range(6)]

def flash(ta):
    f = 0.0
    for t0, k in ((2.12, .5), (2.3, .4), (2.5, .4), (T_MORDE, .8), (6.42, .5), (7.4, .6), (T_EXP, .7)):
        if t0 - .02 < ta < t0 + .5: f = max(f, k*math.exp(-(ta - t0)*9)*(.75 + .25*math.sin(ta*120)))
    return f

EXP_K = [(0, "determinado"), (1.2, "surpreso"), (1.6, "furioso"), (2.0, "grito"), (2.55, "determinado"), (3.0, "grito"),
         (3.6, "sorrindo"), (4.5, "surpreso"), (5.0, "chocado"), (5.4, "furioso"), (5.6, "grito"), (6.5, "determinado"),
         (7.3, "furioso"), (7.9, "grito"), (8.6, "cansada"), (9.5, "feliz")]
EXP_B = [(0, "serio"), (.6, "determinado"), (1.0, "grito"), (1.9, "sorrindo"), (3.0, "grito"), (3.4, "choque"),
         (3.9, "irritado"), (4.4, "determinado"), (5.1, "sorrindo"), (5.35, "grito"), (6.1, "surpreso"), (6.45, "panico"),
         (7.2, "furioso"), (7.4, "grito"), (8.0, "chocado"), (8.25, "dor"), (9.2, "cansada"), (10.0, "sorrindo")]
def expr(lst, ta):
    e = lst[0][1]
    for t0, n in lst:
        if ta >= t0: e = n
    return e

def plano(t):
    ta = TEMPO(t)
    st = estado(ta)
    pk, xk, vk, fk = st["k"]; pb, xb, yb, fb, rb, rec = st["b"]
    dk, bk, _ = BN.boneco("kenzo", vk, pk, expr(EXP_K, ta), xk, PES, S, flip=fk, T=ta)
    db, bb, _ = BN.boneco("bruno", "lado", pb, expr(EXP_B, ta), xb, yb, S, flip=fb, rot=rb, T=ta, sombra=yb >= PES - 1 and rec is None)
    if rec == "chao":
        bb = f'<clipPath id="clb"><rect x="-4000" y="-4000" width="9000" height="{4000 + PES:.0f}"/></clipPath><g clip-path="url(#clb)">{bb}</g>'
    hk, hb = mao(ta, "k"), mao(ta, "b")
    fl = flash(ta)
    meio = (X0K + X0B)/2
    # ---- fundo: tempestade, chuva, brilho no chão
    tempest = eio(seg(ta, 0, 1.6))*(1 - eio(seg(ta, 8.7, 10.2)))
    ceu = MG.DEFS + MG.nuvens(meio - 1100, meio + 1100, PES - 1500, ta, tempest, fl)
    atras = ""
    ceu += f'<ellipse cx="{xk:.0f}" cy="{PES:.0f}" rx="240" ry="44" fill="{MG.CIANO}" opacity="{.18 + .2*bump(ta, 1.9, 3.4):.2f}" filter="url(#mg_b20)"/>'
    fx = MG.DEFS
    fx += MG.chuva(meio, PES - 700, 2600, 1800, ta, .7*tempest)
    # ---- runas flutuando no Bruno (estudo)
    if ta < 1.2: fx += MG.neve_glifos(X0B, PES - 450, 300, 500, ta, .8*(1 - seg(ta, .9, 1.2)), n=10, seed=3)
    # ---- círculo gigante + serpente
    if .9 < ta < 3.6:
        k = eout(seg(ta, .9, 1.4))*(1 - seg(ta, 3.3, 3.6))
        fx_c = MG.circulo_chao(CX_S, PES, 360, ta*90, k, seed=91) + MG.circulo_chao(CX_S, PES, 220, -ta*140, k, seed=92)
        for i in range(6):   # colunas de luz no aro
            a = ta*1.5 + i*math.pi/3; px = CX_S + math.cos(a)*330; h = 260*k*(.6 + .4*math.sin(ta*9 + i))
            fx_c += f'<rect x="{px - 8:.0f}" y="{PES - h + math.sin(a)*60:.0f}" width="16" height="{h:.0f}" rx="8" fill="{MG.VIOLETA}" opacity="{.5*k:.2f}" filter="url(#mg_b8)"/>'
        ceu += fx_c
    if 1.45 < ta < T_MORDE + .9:
        if ta < T_MORDE:
            fx += MG.serpente(espinha(ta), ta, 1, boca=seg(ta, 2.95, 3.2), r0=84)
        else:
            fx += MG.serpente(espinha(T_MORDE), ta, 1, r0=84, quebra=seg(ta, T_MORDE, T_MORDE + .9), centro=mordida())
    # ---- soco no chão + lobo-trovão
    if 2.06 <= ta < 2.8:
        fx += MG.onda_chao(xk + 120, PES, ta - 2.06, MG.CIANO, 1.2)
        fx += FX.poeira(xk + 120, PES - 6, ta - 2.06, n=12, s=1.3, cor="#8A86A8")
    if 2.1 < ta < 2.78:   # raios caindo nos pontos do contorno
        R_ = random.Random(int(ta*20))
        for _ in range(2):
            px, py = MG._LOBO_A[R_.randrange(len(MG._LOBO_A))]
            fx += MG.raio(W0[0] + px*1.8 + R_.uniform(-200, 200), PES - 1450, W0[0] + px*1.8, W0[1] + py*1.8, R_.randrange(1 << 30), .9, 1.1, ramos=2)
    lb = lobo_estado(ta)
    if lb:
        x, y, rot, gal, forma, k = lb
        fx += MG.lobo(x, y, 1.8, ta, k, gal, forma, rot, seed=7)
        if ta < T_MORDE + .5 and forma >= 1: fx += MG.aura_eletrica(x, y - 20, ta, .5*k, 160, 2, seed=8)
    if T_MORDE <= ta < T_MORDE + .8:
        C = mordida()
        fx += MG.explosao(C[0], C[1], ta - T_MORDE, .8, .8)
        fx += FX.faiscas(C[0], C[1], ta - T_MORDE, 34, seed=4, cor=MG.CIANO, vel=1200)
        fx += FX.faiscas(C[0], C[1], ta - T_MORDE, 24, seed=5, cor=MG.VIOLETA, vel=1000)
    # ---- portais e teleporte
    if 4.4 < ta < 5.05: fx_p = MG.portal(X0B, PES, 190, ta, eout(seg(ta, 4.4, 4.55))*(1 - seg(ta, 4.9, 5.05)), True, 51)
    else: fx_p = ""
    if 4.75 < ta < 5.45: fx_p += MG.portal(XB_ATRAS, PES, 190, ta, eout(seg(ta, 4.75, 4.92))*(1 - seg(ta, 5.28, 5.45)), True, 52)
    ceu += fx_p                                    # portal no chão fica atrás do corpo que afunda
    if 6.66 < ta < 7.0: fx += MG.portal(XB_ATRAS - 380, PES - 520*math.sin(math.pi*.6), 200, ta, eout(seg(ta, 6.66, 6.78))*(1 - seg(ta, 6.9, 7.0)), False, 53)
    if 6.86 < ta < 7.25: fx += MG.portal(X0B + 40, PES - 620, 200, ta, eout(seg(ta, 6.86, 6.96))*(1 - seg(ta, 7.12, 7.25)), False, 54)
    if rec and rec[0] == "ar" and ta > 6.78:   # some dentro do portal no ar
        db, bb = db, f'<g opacity="{1 - seg(ta, 6.78, 6.86):.2f}">{bb}</g>'
    if 6.86 <= ta < 6.95: bb = ""
    # ---- pássaros + tornado
    if 5.3 < ta < 5.6: fx += MG.circulo_runas(hb[0] + 70, hb[1], 140, ta*300, eout(seg(ta, 5.3, 5.4))*(1 - seg(ta, 5.5, 5.6)), seed=4)
    tk = eout(seg(ta, 5.55, 5.8))*(1 - eio(seg(ta, 6.4, 6.6)))
    if tk > 0: fx += MG.tornado(xk, PES, 760, ta, tk)
    for i, (t0, d, _, _) in enumerate(PASS):
        if t0 <= ta < t0 + d:
            (x, y), (px, py), ras = passaro_pos(i, ta)
            fx += MG.passaro(x, y, math.degrees(math.atan2(y - py, x - px)), ta + i, 1, ras)
        elif t0 + d <= ta < t0 + d + .5:
            (x, y), _, _ = passaro_pos(i, t0 + d)
            fx += FX.faiscas(x, y, ta - t0 - d, 10, seed=i, cor=MG.VIOLETA, vel=600, dur=.5)
            if ta < t0 + d + .08: fx += MG.raio(x + 80, y - 40, x, y, i*13 + int(ta*30), .9, .6, ramos=0, prof=4)
    if 6.4 <= ta < 7.1:
        fx += MG.onda_chao(xk, PES, ta - 6.4, MG.CIANO, 1.6, .7)
        fx += MG.explosao(xk, PES - 380, ta - 6.4, .6, .6)
    # ---- paredes de runa + lança
    for j, (tq, dd) in enumerate(PAREDES):
        tap = 7.42 + j*.1
        if tap < ta < tq + .05:
            k = eout(seg(ta, tap, tap + .12))
            fx += MG.circulo_runas(X0B - dd, PES - 450, 230, ta*(150 + 40*j)*(-1)**j, k, .3, seed=60 + j)
        if tq <= ta < tq + .9:
            fx += MG.cacos(X0B - dd, PES - 450, ta - tq, n=18, seed=j)
            fx += FX.impacto(X0B - dd, PES - 450, ta - tq, .5, "#E8FBFF")
    if 7.38 < ta < 7.62:   # raio do céu na mão erguida
        fx += MG.raio(hk[0] - 60, PES - 1500, hk[0], hk[1], int(ta*30), 1 - seg(ta, 7.52, 7.62), 1.6, ramos=4)
    if 7.45 < ta < 7.95:   # lança na mão (atrás da cabeça)
        k = eout(seg(ta, 7.45, 7.75))
        fx += MG.lanca(hk[0] - 150, hk[1] + 60, hk[0] + 170, hk[1] - 50, ta, k)
        fx += MG.aura_eletrica(*hk, ta, k*.6, 100, 2, seed=11)
    if 7.95 <= ta < T_EXP:
        u = seg(ta, 7.95, T_EXP); x0 = mix(hk[0] + 260, X0B - 60, ein(u)); y = PES - 450
        fx += MG.lanca(x0 - 340, y, x0, y, ta, 1)
        fx += f'<line x1="{x0 - 900:.0f}" y1="{y:.0f}" x2="{x0 - 300:.0f}" y2="{y:.0f}" stroke="{MG.CIANO}" stroke-width="30" opacity=".25" filter="url(#mg_b8)"/>'
    if T_EXP <= ta < T_EXP + 1.4:
        fx += MG.explosao(X0B - 40, PES - 430, ta - T_EXP, .8, 1.4)
        fx += FX.poeira(xb, PES - 6, ta - T_EXP - .1, n=14, s=1.6, cor="#8A86A8", vento=300, dur=1.4)
    # ---- depois: céu abre, runas caem como neve, brasas
    if ta > 8.8:
        k = seg(ta, 8.8, 9.6)
        fx += MG.neve_glifos(meio, PES - 600, 1800, 1300, ta, k*.9, n=34)
        fx += MG.brasas(meio, PES - 100, ta, 18, 6, k=k*(1 - .5*seg(ta, 10, 11)), raio_=600)
        ceu += f'<ellipse cx="{meio:.0f}" cy="{PES - 1500:.0f}" rx="900" ry="260" fill="#6F8BC8" opacity="{.35*k:.2f}" filter="url(#mg_b40)"/>'
    if fl > 0: fx += f'<rect x="-4000" y="-4000" width="10000" height="10000" fill="#DDF6FF" opacity="{.15*fl:.2f}"/>'
    # ---- câmera: chaves fluidas; 2 zooms de impacto (mordida, lança)
    cx, cy, z = chaves(ta, [(0, (610, PES - 560, .86)), (1.2, (640, PES - 640, .8)), (2.0, (680, PES - 780, .68)), (3.0, (640, PES - 740, .7)),
                            (4.0, (620, PES - 600, .82)), (4.6, (560, PES - 570, .84)), (5.1, (60, PES - 600, .82)), (6.3, (80, PES - 620, .76)),
                            (6.9, (420, PES - 700, .62)), (7.4, (610, PES - 640, .8)), (8.0, (640, PES - 600, .84)), (9.2, (700, PES - 580, .8)),
                            (11, (720, PES - 560, .82))])
    for tz, (px, py) in ((T_MORDE, mordida()), (T_EXP, (X0B - 40, PES - 430))):
        if tz - .1 < ta < tz + .9:
            u = eout(seg(ta, tz - .06, tz + .05))*(1 - eio(seg(ta, tz + .35, tz + .9)))
            cx = mix(cx, px, .4*u); cy = mix(cy, py, .3*u); z += .2*u
    cam = Camera([(0, cx, cy, z)], tremores=[(TEMPO.real(T_MORDE), 16), (TEMPO.real(6.42), 10), (TEMPO.real(T_EXP), 22)])
    fundo = tuple(int(mix(c, w, fl*.7)) for c, w in zip((18, 20, 36), (70, 86, 130)))
    return dict(fundo_svg=ceu, fundo=fundo, chao=dict(y=CHAO, cor=(32, 34, 54)), corpos=[("", atras), (db, bb), (dk, bk)], fx=fx, pes_y=[PES],
                cam=cam, luz=dict(amb=(.85 + .3*fl, .9 + .3*fl, 1.1), amb_k=.3, rim=(.8, .85, 1.12), rim_k=1.1, dir=(0, -1) if fl > .3 else (.4, -.6),
                                  rim_px=7, sombra_k=.5, sombra_px=20),
                grade="luta", bloom=.45, sombra_inclina=-.6, mb=2 if (3.05 < ta < 3.4 or 7.95 < ta < 8.3 or 6.45 < ta < 6.86) else 1)

# ------------------------------------------------------------------ som
def som(saida):
    from motor.som import Mix, whoosh, tom, sino, pad, ruido, pb, gravar, SR, baque, boom, deslize, vento
    import numpy as np
    rt = TEMPO.real
    def crack(d=.6, k=1.0):
        n = int(d*SR); t = np.arange(n)/SR; r = ruido(d)[:n]
        return ((r - pb(r, 8))*np.exp(-t*18)*1.2*k + .7*boom(d, 42)[:n]*k).astype(np.float32)
    def coro(f, d):   # acorde arcano (invocação)
        return sum(sino(f*r, d) for r in (1, 1.26, 1.5, 2.0))*.3
    def uivo():
        return (deslize(300, 620, .35).tolist() + deslize(620, 480, .6).tolist())
    M = Mix(DUR)
    M.add(0, pad([49, 73.4, 98], DUR, .34), .45, "mus")
    M.add(0, vento(DUR, .5), .25)
    M.add(rt(.9), deslize(110, 440, .6), .3); M.add(rt(1.0), coro(220, 2.5), .45)
    M.add(rt(1.45), deslize(80, 300, .8), .35)
    M.add(rt(2.06), boom(1.2, 40), .9); M.add(rt(2.06), baque(), .8)
    for t0 in (2.12, 2.24, 2.36, 2.48, 2.6, 2.7): M.add(rt(t0), crack(.4, .6), .55)
    M.add(rt(2.8), np.array(uivo(), np.float32), .35)
    M.add(rt(3.0), whoosh(.4), .6); M.add(rt(3.05), whoosh(.35), .5)
    M.add(rt(T_MORDE), boom(2.0, 36), 1.0); M.add(rt(T_MORDE), crack(1.0, 1.0), .8); M.add(rt(T_MORDE + .05), coro(330, 1.2), .3)
    M.add(rt(4.4), deslize(500, 90, .6), .35); M.add(rt(4.8), deslize(90, 500, .5), .35)
    M.add(rt(5.05), whoosh(.3), .35)
    for i, (t0, d, _, _) in enumerate(PASS):
        M.add(rt(t0), deslize(1200, 700, .2), .08)
        M.add(rt(t0 + d), crack(.2, .3), .25)
    M.add(rt(5.55), vento(1.0, 2.0), .5)
    M.add(rt(6.42), boom(1.4, 44), .8); M.add(rt(6.45), whoosh(.5), .6)
    M.add(rt(6.7), deslize(500, 90, .3), .3); M.add(rt(6.9), deslize(90, 500, .3), .3); M.add(rt(7.18), baque(), .7)
    for j in range(3): M.add(rt(7.42 + j*.1), sino(520 + 80*j, .8), .3)
    M.add(rt(7.4), crack(1.0, 1.0), .9); M.add(rt(7.5), deslize(200, 900, .4), .3)
    M.add(rt(7.95), whoosh(.3), .7)
    for tq, _ in PAREDES: M.add(rt(tq), crack(.4, .6), .6); M.add(rt(tq), sino(900, .5), .3)
    M.add(rt(T_EXP), boom(2.6, 32), 1.2); M.add(rt(T_EXP), crack(1.0, 1.0), .8)
    M.add(rt(8.95), baque(), .5)
    M.add(rt(9.5), sino(784, 2.0), .2); M.add(rt(9.9), sino(1046, 1.6), .15)
    gravar(saida, M.final())

FILME = R.Filme([(DUR, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[2] + ".wav"; som(wav); FILME.render(sys.argv[2], audio=wav)
