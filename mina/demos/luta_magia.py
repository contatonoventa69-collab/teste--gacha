"""DUELO DE MAGIA coreografado (~8 s): Kenzo (TEMPESTADE: raios ciano) × Bruno (ARCANO: runas violeta/douradas).
Personagens e estilos de magia próprios da Mina.

Roteiro (ação → reação; cada magia tem antecipação, lançamento e consequência):
  0.0  estudo: faíscas na mão do Kenzo, runas girando na mão do Bruno
  0.45 Bruno puxa a mão, abre um CÍRCULO DE RUNAS e dispara 3 ORBES em curva
  1.0  Kenzo ESQUIVA o 1º (inclina para trás), REBATE o 2º e o 3º com tapas elétricos (estouros)
  1.75 Kenzo agacha e carrega (aura cresce) → ergue o braço: RELÂMPAGO DO CÉU (2.32)
  2.0  Bruno ergue o ESCUDO HEXAGONAL; o raio acerta, o escudo racha e ele cede (tremor)
  2.8  Bruno bate a mão: PILARES DE RUNAS brotam do chão em fila até o Kenzo
  3.0  Kenzo PULA por cima dos pilares e, no ar, lança um raio → o escudo do Bruno QUEBRA, ele é empurrado
  4.0  FEIXE contra FEIXE: ponto de choque disputa o meio; Bruno ganha terreno; Kenzo cede…
  5.15 Kenzo grita e empurra tudo → EXPLOSÃO no Bruno (único ZOOM de impacto + câmera lenta)
  5.9  Bruno cai de joelhos; brasas no ar; Kenzo respira e sorri.
"""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, coreo as CO, magia as MG, poses_magia as PM, fx as FX

PES, CHAO, S = 1560, 1250, 1.0
D = 660
TEMPO = CO.Tempo(congelas=[(2.33, 3), (3.36, 2), (5.62, 4)], lentos=[(5.5, 5.82, .35)])
DUR = 8.4

K = AC.Linha([
    (0, PM.BASE), (.95, PM.BASE), (1.04, PM.ESQUIVA, "out"), (1.16, PM.ESQUIVA, "hold"),
    (1.22, PM.REBATE_ANT, "io"), (1.30, PM.REBATE, "out"), (1.37, PM.REBATE_ANT, "io"), (1.46, PM.REBATE, "out"),
    (1.62, PM.BASE, "io"),
    (1.78, PM.CEU_ANT, "io"), (2.08, PM.CEU_ANT, "hold"), (2.20, PM.CEU, "back"), (2.62, PM.CEU, "hold"), (2.80, PM.BASE, "io"),
    (2.98, PM.CARREGA_PULO, "io"), (3.10, PM.PULO, "out"), (3.28, PM.PULO_LANCA, "out"), (3.42, PM.PULO_LANCA, "hold"),
    (3.56, PM.ATERRA, "in"), (3.66, PM.ATERRA, "hold"), (3.88, PM.BASE, "io"),
    (4.02, PM.DUAS, "out"), (4.50, PM.DUAS, "hold"), (4.70, PM.DUAS_CEDE, "io"), (5.05, PM.DUAS_CEDE, "hold"),
    (5.22, PM.DUAS_FORCA, "back"), (5.64, PM.DUAS_FORCA, "hold"), (5.95, PM.BASE, "io"), (6.70, PM.ALIVIO, "io"), (8.4, PM.ALIVIO),
])
B = AC.Linha([
    (0, PM.BASE), (.42, PM.BASE), (.62, PM.CONJURA_ANT, "io"), (.86, PM.CONJURA_ANT, "hold"), (.95, PM.CONJURA, "out"),
    (1.30, PM.CONJURA, "hold"), (1.62, PM.BASE, "io"),
    (1.98, PM.ESCUDO, "out"), (2.33, PM.ESCUDO, "hold"), (2.42, PM.ESCUDO_CEDE, "out"), (2.62, PM.ESCUDO_CEDE, "hold"),
    (2.76, PM.CONJURA_ANT, "io"), (2.90, PM.CONJURA, "out"), (3.18, PM.CONJURA, "hold"),
    (3.28, PM.ESCUDO, "out"), (3.36, PM.ESCUDO, "hold"), (3.44, PM.ATINGIDO, "out"), (3.62, PM.ATINGIDO, "hold"), (3.86, PM.BASE, "io"),
    (4.02, PM.DUAS, "out"), (4.40, PM.DUAS, "hold"), (4.62, PM.DUAS_FORCA, "io"), (5.10, PM.DUAS_FORCA, "hold"),
    (5.30, PM.DUAS, "io"), (5.45, PM.DUAS_CEDE, "out"), (5.62, PM.DUAS_CEDE, "hold"), (5.68, PM.ATINGIDO, "out"),
    (6.00, PM.ATINGIDO, "hold"), (6.30, PM.CAI, "in"), (8.4, PM.CAI),
])
# passos (t0, dur, dist; + = em direção ao outro). |dist| >= 100 = empurrão (desliza, sem passo)
PASSOS_K = [(.20, .30, 30), (1.00, .14, -30), (1.62, .25, 30), (3.56, .14, 40), (4.70, .3, -50), (5.22, .3, 60)]
PASSOS_B = [(.25, .30, -20), (2.36, .22, -30), (3.42, .35, -110), (4.62, .3, 40), (5.62, .55, -180)]

def trilha(t, passos):
    x = 0.0; sob = {}
    for t0, d, dist in passos:
        u = seg(t, t0, t0 + d); x += dist*(eout(u) if abs(dist) >= 100 else eio(u))
        if 0 < u < 1 and abs(dist) < 100:
            p1, p2 = ("pe", "pd") if dist > 0 else ("pd", "pe")
            a = math.sin(min(1, u*2)*math.pi)*(u < .5); b = math.sin(max(0, u*2 - 1)*math.pi)*(u >= .5)
            sob = {p1: dict(dobra=34*a, fle=8*a, solta=a), p2: dict(dobra=34*b, fle=-4*b, solta=b)}
    return x, sob

X0K, X0B = 260, 260 + D*S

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
    if 4.05 < ta < 5.62:     # tremem segurando o feixe
        tr = 2.2*math.sin(ta*80); pk["giro"] = pk.get("giro", 0) + tr; pb["giro"] = pb.get("giro", 0) - tr
    xk = X0K + dxk*S; xb = X0B - dxb*S
    r = dict(k=(pk, xk), b=(pb, xb),
             mk=BN.pontos("kenzo", "lado", pk, xk, PES, S), mb=BN.pontos("bruno", "lado", pb, xb, PES, S, flip=True))
    _C[ta] = r
    return r

def mao(ta, quem, m="d"): return estado(ta)["mk" if quem == "k" else "mb"][m]
def maos(ta, quem):
    a, b = mao(ta, quem, "d"), mao(ta, quem, "e"); return ((a[0] + b[0])/2, (a[1] + b[1])/2)

# ------------------------------------------------------------------ magias
ORBES = [(.95, 1.42, "passa"), (1.07, 1.30, "rebate"), (1.19, 1.46, "rebate")]
def _bez(a, c, b, u): return ((1-u)**2*a[0] + 2*(1-u)*u*c[0] + u*u*b[0], (1-u)**2*a[1] + 2*(1-u)*u*c[1] + u*u*b[1])
def orbe_pos(i, ta):
    t0, t1, tipo = ORBES[i]
    a = mao(t0, "b"); xk = estado(t1)[ "k"][1]
    b = (xk - 480, PES - 640*S) if tipo == "passa" else mao(t1, "k")
    c = ((a[0] + b[0])/2, (a[1] + b[1])/2 + (-260, 200, -200)[i])
    u = (ta - t0)/(t1 - t0)
    return _bez(a, c, b, u), [_bez(a, c, b, max(0, u - k*.04)) for k in range(8)]

T_CEU, T_BOLT, T_PIL, T_EXP = 2.32, 3.32, 2.92, 5.62
def escudo_b(ta):
    """(x, y, k, rachadura) do escudo do Bruno."""
    xb = estado(ta)["b"][1]; x = xb - 200*S; y = PES - 450*S
    if 1.98 < ta < 2.78:
        k = eout(seg(ta, 1.98, 2.1))*(1 - seg(ta, 2.62, 2.78)); return x, y, k, eout(seg(ta, T_CEU, T_CEU + .2))*.8
    if 3.26 < ta < 3.37:
        return x, y, eout(seg(ta, 3.26, 3.31)), eout(seg(ta, T_BOLT, 3.36))
    return x, y, 0, 0

def choque_u(ta):
    """fração (0 = mãos do Kenzo, 1 = mãos do Bruno) do ponto de choque dos feixes."""
    return chaves(ta, [(4.08, .5), (4.45, .55), (5.0, .28), (5.2, .25), (5.6, 1.0)])

def flash(ta):
    f = 0.0
    for t0, k in ((T_CEU, 1.0), (T_BOLT, .5), (T_EXP, .6)):
        if t0 - .02 < ta < t0 + .5: f = max(f, k*math.exp(-(ta - t0)*9)*(.75 + .25*math.sin(ta*120)))
    return f

EXP_K = [(0, "determinado"), (.98, "surpreso"), (1.22, "irritado"), (1.75, "furioso"), (2.18, "grito"), (2.62, "determinado"),
         (3.05, "grito"), (3.6, "determinado"), (4.0, "furioso"), (4.6, "dor"), (5.12, "grito"), (5.95, "cansada"), (6.8, "feliz")]
EXP_B = [(0, "serio"), (.45, "determinado"), (.9, "grito"), (1.5, "sorrindo"), (1.95, "surpreso"), (2.33, "choque"),
         (2.72, "furioso"), (2.88, "grito"), (3.34, "dor"), (3.75, "irritado"), (4.0, "furioso"), (4.55, "sorrindo"),
         (5.18, "surpreso"), (5.4, "panico"), (5.62, "dor"), (6.3, "nocaute")]
def expr(lst, ta):
    e = lst[0][1]
    for t0, n in lst:
        if ta >= t0: e = n
    return e

def plano(t):
    ta = TEMPO(t)
    st = estado(ta)
    pk, xk = st["k"]; pb, xb = st["b"]
    dk, bk, _ = BN.boneco("kenzo", "lado", pk, expr(EXP_K, ta), xk, PES, S, T=ta)
    db, bb, _ = BN.boneco("bruno", "lado", pb, expr(EXP_B, ta), xb, PES, S, flip=True, T=ta)
    hk, hb = mao(ta, "k"), mao(ta, "b")
    atras = ""; fx = MG.DEFS
    # brilho no chão embaixo de quem está conjurando
    ck = .35 + .65*max(bump(ta, 1.7, 2.7), bump(ta, 3.9, 5.9)); cb = .35 + .65*max(bump(ta, .45, 1.6), bump(ta, 2.7, 3.3), bump(ta, 3.9, 5.7))
    atras += f'<ellipse cx="{xk:.0f}" cy="{PES:.0f}" rx="260" ry="46" fill="{MG.CIANO}" opacity="{.22*ck:.2f}" filter="url(#mg_b20)"/>'
    atras += f'<ellipse cx="{xb:.0f}" cy="{PES:.0f}" rx="260" ry="46" fill="{MG.VIOLETA}" opacity="{.22*cb:.2f}" filter="url(#mg_b20)"/>'
    # ---- estudo: faíscas e runas nas mãos
    if ta < 1.0: fx += MG.aura_eletrica(*hk, ta, .7, 70, 2, seed=1)
    if ta < .7: fx += MG.circulo_runas(hb[0] - 30, hb[1], 60, ta*160, .8, seed=21, n=6)
    # ---- círculo + orbes
    if .55 < ta < 1.5:
        k = eout(seg(ta, .55, .8))*(1 - seg(ta, 1.3, 1.5))
        fx += MG.circulo_runas(hb[0] - 80*S, hb[1], 150*S, ta*220, k, seed=4)
    for i, (t0, t1, tipo) in enumerate(ORBES):
        if t0 <= ta < t1 + (.25 if tipo == "passa" else 0):
            (x, y), ras = orbe_pos(i, min(ta, t1 + .25))
            fx += MG.orbe(x, y, 26*S, ta, 1 - seg(ta, t1, t1 + .25) if tipo == "passa" else 1, ras)
        if tipo == "rebate" and t1 <= ta < t1 + .6:
            px, py = orbe_pos(i, t1)[0]
            fx += FX.faiscas(px, py, ta - t1, 22, seed=i*7, cor=MG.VIOLETA, vel=800)
            fx += FX.impacto(px, py, ta - t1, .35, "#E9D2FF")
            if ta < t1 + .12: fx += MG.raio(px - 120, py + 60, px + 40, py - 30, int(ta*30) + i, 1 - (ta - t1)/.12, .8, ramos=1)
    # ---- carga e relâmpago do céu
    if 1.78 < ta < 2.7:
        k = eout(seg(ta, 1.78, 2.15))*(1 - seg(ta, 2.45, 2.7))
        fx += MG.aura_eletrica(xk - 20, PES - 290*S, ta, k, 240*S, 5, seed=3) + MG.aura_eletrica(*hk, ta, k, 100, 3, seed=9)
    ex, ey, ek, er = escudo_b(ta)
    if ek > 0: fx += MG.escudo_hex(ex, ey, 560*S, ek, er, (ex, ey - 200*S) if ta < 3 else (ex + 10, ey - 60), seed=6, t=ta)
    if T_CEU - .1 < ta < T_CEU + .32:
        k = 1 if ta >= T_CEU else seg(ta, T_CEU - .1, T_CEU)*.4
        k *= 1 - seg(ta, T_CEU + .18, T_CEU + .32)
        fx += MG.relampago_ceu(ex, ey - 270*S, ta, k, seed=11)
        fx += MG.raio(hk[0], hk[1], hk[0] + 60, hk[1] - 900, int(ta*30), k*.8, 1.0, ramos=2)
    if T_CEU <= ta < T_CEU + .7:
        fx += FX.faiscas(ex, ey - 270*S, ta - T_CEU, 30, seed=5, cor=MG.CIANO, vel=1100)
        fx += FX.poeira(xb, PES - 6, ta - T_CEU, n=10, s=1.2, cor="#8A86A8")
    # ---- pilares de runas
    if T_PIL - .1 < ta < T_PIL + 1.0:
        x0 = xb - 160*S; alvo = estado(3.3)["k"][1] + 40
        fx += MG.pilares_runa(x0, PES, -1, ta, T_PIL, n=6, passo=(x0 - alvo)/5, seed=40)
        if ta < T_PIL + .2: fx += MG.circulo_chao(hb[0], PES, 160, ta*300, eout(seg(ta, T_PIL - .1, T_PIL)), seed=33)
    # ---- raio lançado no ar + escudo quebrando
    if T_BOLT - .02 < ta < T_BOLT + .14:
        fx += MG.raio(hk[0], hk[1], ex, ey - 60, int(ta*30) + 3, 1 - seg(ta, T_BOLT + .06, T_BOLT + .14), 1.4, ramos=3)
    if T_BOLT + .04 <= ta < T_BOLT + .9:
        fx += MG.cacos(ex, ey - 40, ta - T_BOLT - .04, seed=12)
        fx += FX.impacto(ex, ey - 60, ta - T_BOLT - .04, .5, "#E8FBFF")
    if 3.5 < ta < 4.3: fx += FX.poeira(xk, PES - 6, ta - 3.56, n=10, s=1.1, cor="#8A86A8")
    if 3.44 < ta < 4.2: fx += FX.poeira(xb, PES - 6, ta - 3.44, n=8, s=1.0, cor="#8A86A8", vento=200)
    # ---- feixe contra feixe
    if 4.04 < ta < T_EXP:
        k = eout(seg(ta, 4.04, 4.14))
        a, b = maos(ta, "k"), maos(ta, "b"); u = choque_u(ta)
        P = (mix(a[0], b[0], u), mix(a[1], b[1], u) - 30*math.sin(u*math.pi))
        fx += MG.circulo_runas(b[0] - 50*S, b[1], 130*S, ta*260, k, seed=4)
        fx += MG.aura_eletrica(xk - 20, PES - 290*S, ta, k*.6, 230*S, 3, seed=5)
        fx += MG.feixe(*a, *P, ta, MG.CIANO, MG.CIANO_E, 1 + .4*seg(ta, 5.15, 5.5), k, 1)
        fx += MG.feixe(*b, *P, ta + .3, MG.VIOLETA, MG.VIOLETA_E, 1.1 - .4*seg(ta, 5.15, 5.5), k, 2)
        fx += MG.bola_choque(*P, ta, 70*S*(1 + .5*seg(ta, 5.2, 5.6)), k, 7)
        fx += FX.faiscas(*P, (ta*3) % .5, 14, seed=int(ta*6), cor="#E9F6FF", vel=700)
    if 5.12 < ta < T_EXP:
        fx += MG.aura_eletrica(xk - 30, PES - 300*S, ta, 1, 280*S, 6, seed=8)
    # ---- explosão e depois
    if T_EXP <= ta < T_EXP + 1.4:
        b0 = maos(T_EXP, "b")
        fx += MG.explosao(b0[0], b0[1], ta - T_EXP, 1.0, 1.4)
        fx += FX.poeira(xb, PES - 6, ta - T_EXP - .1, n=14, s=1.6, cor="#8A86A8", vento=300, dur=1.4)
    if ta > 5.9:
        fx += MG.brasas((xk + xb)/2, PES - 120, ta, 20, 5, k=1 - .6*seg(ta, 7.4, 8.4), raio_=500)
        fx += MG.aura_eletrica(*hk, ta, .5*(1 - seg(ta, 6.2, 7.2)), 60, 2, seed=13)
    fl = flash(ta)
    if fl > 0: fx += f'<rect x="-3000" y="-3000" width="9000" height="9000" fill="#DDF6FF" opacity="{.16*fl:.2f}"/>'
    # ---- câmera: fluida no meio; sobe no relâmpago; ÚNICO zoom de impacto na explosão
    cx = (xk + xb)/2; cy = PES - 560*S; z = .92 + .04*seg(ta, 0, 2)
    cy -= 110*bump(ta, 1.9, 2.8)
    cy -= 60*bump(ta, 2.95, 3.7)
    z += .06*eio(seg(ta, 4.1, 5.4))
    if T_EXP - .08 < ta < 6.6:
        b0 = maos(T_EXP, "b"); u = eout(seg(ta, T_EXP - .06, T_EXP + .05))*(1 - eio(seg(ta, 5.95, 6.6)))
        cx = mix(cx, b0[0] - 80, .4*u); cy = mix(cy, b0[1] + 60, .3*u); z += .2*u
    if ta > 5.7:
        u = eio(seg(ta, 5.9, 6.7)); esq, dir_ = xk - 220*S, xb + 220*S
        cx = mix(cx, (esq + dir_)/2, u); z = mix(z, min(z, 1000/(dir_ - esq)), u)
    cam = Camera([(0, cx, cy, z)], tremores=[(TEMPO.real(T_CEU), 12), (TEMPO.real(T_EXP), 22)])
    fundo = tuple(int(mix(c, w, fl)) for c, w in zip((20, 22, 40), (70, 86, 130)))
    rim = (.75, .9, 1.1) if not (4.0 < ta < T_EXP) else (.95, .8, 1.15)
    return dict(fundo=fundo, chao=dict(y=CHAO, cor=(34, 36, 58)), corpos=[("", atras), (db, bb), (dk, bk)], fx=fx, pes_y=[PES],
                cam=cam, luz=dict(amb=(.85 + .3*fl, .9 + .3*fl, 1.1), amb_k=.3, rim=rim, rim_k=1.1, dir=(0, -1) if fl > .3 else (.4, -.6),
                                  rim_px=7, sombra_k=.5, sombra_px=20),
                grade="luta", bloom=.45, sombra_inclina=-.6, mb=2 if (3.05 < ta < 3.35 or 5.6 < ta < 5.8) else 1)

# ------------------------------------------------------------------ som
def som(saida):
    from motor.som import Mix, whoosh, tom, sino, pad, ruido, pb, gravar, SR, baque, boom, deslize
    import numpy as np
    rt = TEMPO.real
    def crack(d=.6, k=1.0):      # estalo de raio: ruído agudo + estrondo
        n = int(d*SR); t = np.arange(n)/SR; r = ruido(d)[:n]
        return ((r - pb(r, 8))*np.exp(-t*18)*1.2*k + .7*boom(d, 42)[:n]*k).astype(np.float32)
    def zumbido(d, f0=110, f1=180):   # feixe: dente-de-serra + tremolo + chiado
        n = int(d*SR); t = np.arange(n)/SR; f = f0*(f1/f0)**(t/d); ph = np.cumsum(f)/SR
        saw = 2*(ph % 1) - 1; saw2 = 2*((ph*1.5) % 1) - 1
        e = np.minimum(1, t/.08)*np.minimum(1, (d - t)/.03)
        return ((.5*saw + .3*saw2)*(.7 + .3*np.sin(t*2*np.pi*14)) + .25*pb(ruido(d)[:n], 3)).astype(np.float32)*e*.35
    M = Mix(DUR)
    M.add(0, pad([55, 82.4, 110], DUR, .32), .45, "mus")
    M.add(rt(.55), deslize(220, 880, .45), .25)                         # círculo abrindo
    for t0, t1, _ in ORBES:
        M.add(rt(t0), deslize(900, 320, .3), .3); M.add(rt(t0), whoosh(.3), .3)
    M.add(rt(1.30), crack(.3, .5), .7)
    M.add(rt(1.46), crack(.3, .5), .7); M.add(rt(1.30), sino(700, .6), .25); M.add(rt(1.46), sino(760, .6), .25)
    M.add(rt(1.78), deslize(120, 600, .5), .3)                          # carga
    M.add(rt(T_CEU), crack(1.4, 1.2), 1.0); M.add(rt(T_CEU), boom(2.0, 36), .8); M.add(rt(T_CEU + .02), sino(480, 1.2), .35)
    for i in range(6): M.add(rt(T_PIL + i*.09), baque(), .5); M.add(rt(T_PIL + i*.09), deslize(400, 160, .2), .15)
    M.add(rt(3.0), whoosh(.4), .5)
    M.add(rt(T_BOLT), crack(.7, .9), .9); M.add(rt(T_BOLT + .04), sino(900, .8), .3); M.add(rt(3.56), baque(), .7)
    M.add(rt(4.04), zumbido(rt(T_EXP) - rt(4.04)), .9)
    M.add(rt(5.12), deslize(200, 700, .5), .4)
    M.add(rt(T_EXP), boom(2.6, 34), 1.2); M.add(rt(T_EXP), crack(1.0, 1.0), .8); M.add(rt(T_EXP + .1), whoosh(.9), .5)
    M.add(rt(6.3), baque(), .5)
    M.add(rt(6.8), sino(1046, 1.6), .2)
    gravar(saida, M.final())

FILME = R.Filme([(DUR, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[2] + ".wav"; som(wav); FILME.render(sys.argv[2], audio=wav)
