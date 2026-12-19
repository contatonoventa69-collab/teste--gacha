"""Luta de BOXE coreografada (Kenzo × Bruno), vista de lado, ~8 s.

Roteiro (ação → reação, combos por momento, separação com passos):
  0.0  estudo: os dois quicam na guarda, Kenzo avança um passo, Bruno recua e volta
  0.9  Kenzo JAB  → Bruno APARA          1.3  JAB → Bruno PÊNDULO (erra no ar)
  1.6  Kenzo DIRETO (com giro) → Bruno COBRE (bate na guarda, Bruno escorrega para trás)
  2.0  Bruno contra-ataca: GANCHO NO FÍGADO → acerta (hit-stop)
  2.5  Bruno DIRETO → Kenzo PÊNDULO; Bruno fica esticado e desequilibrado
  2.75 Kenzo abaixa e sobe com UPPERCUT → ZOOM DE IMPACTO 1 + hit-stop; Bruno cambaleia e balança a cabeça
  3.9  Bruno volta furioso: jab (coberto) – direto (aparado) – gancho (pêndulo, erra e desequilibra)
  4.8  Kenzo pune: FÍGADO → DIRETO → GANCHO final (câmera lenta + ZOOM DE IMPACTO 2) → Bruno cai
  6.4  Kenzo respira, vira de frente e levanta o punho.
"""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, fx as FX, coreo as CO, poses_boxe as PB

PES, CHAO, S = 1600, 1290, 1.25
F = 1/30
H = {}          # golpes que acertam: nome -> (t_anim, atacante, mão, força)

# ------------------------------------------------------------------ tempo (hit-stop e câmera lenta)
TEMPO = CO.Tempo(congelas=[(2.21, 3), (2.89, 4), (4.93, 2), (5.35, 5)], lentos=[(2.88, 3.02, .4), (5.32, 5.62, .35)])
DUR = 9.6

# ------------------------------------------------------------------ Kenzo
G = PB.G
K = AC.Linha([
    (0, G),
    (.90, G), (.97, PB.JAB, "out"), (1.03, PB.JAB, "hold"), (1.20, G, "io"),
    (1.28, G), (1.35, PB.JAB, "out"), (1.40, PB.JAB, "hold"), (1.52, G, "io"),
    (1.60, PB.DIR_ANT, "io"), (1.70, PB.DIRETO, "out"), (1.76, PB.DIRETO, "hold"), (1.98, G, "back"),
    (2.17, G), (2.24, PB.ATINGIDO_FIGADO, "out"), (2.36, PB.ATINGIDO_FIGADO, "hold"), (2.52, G, "io"),
    (2.56, G), (2.63, PB.PENDULO, "out"), (2.71, PB.PENDULO, "hold"),
    (2.79, PB.UPPER_ANT, "io"), (2.89, PB.UPPER, "out"), (2.98, PB.UPPER, "hold"), (3.35, G, "back"),
    (3.97, G), (4.03, PB.COBRE, "out"), (4.12, PB.COBRE, "hold"),
    (4.19, PB.APARA, "out"), (4.28, PB.APARA_FIM, "out"), (4.40, G, "io"),
    (4.47, PB.PENDULO, "out"), (4.60, PB.PENDULO, "hold"), (4.70, G, "io"),
    (4.80, PB.FIGADO_ANT, "io"), (4.92, PB.FIGADO, "out"), (4.98, PB.FIGADO, "hold"),
    (5.05, PB.DIR_ANT, "io"), (5.13, PB.DIRETO, "out"), (5.17, PB.DIRETO, "hold"),
    (5.24, PB.GANCHO_ANT, "io"), (5.35, PB.GANCHO, "out"), (5.48, PB.GANCHO, "hold"), (5.95, PB.RESPIRA, "io"),
    (6.40, PB.RESPIRA),
])
# ------------------------------------------------------------------ Bruno
B = AC.Linha([
    (0, G),
    (.93, G), (.98, PB.APARA, "out"), (1.06, PB.APARA_FIM, "out"), (1.22, G, "io"),
    (1.29, G), (1.35, PB.PENDULO, "out"), (1.42, PB.PENDULO, "hold"), (1.55, G, "io"),
    (1.62, PB.COBRE, "out"), (1.80, PB.COBRE, "hold"), (1.92, G, "io"),
    (2.00, PB.FIGADO_ANT, "io"), (2.12, PB.FIGADO, "out"), (2.24, PB.FIGADO, "hold"), (2.40, G, "io"),
    (2.46, PB.DIR_ANT, "io"), (2.58, PB.DIRETO, "out"), (2.70, PB.DESEQUILIBRIO, "io"), (2.86, PB.DESEQUILIBRIO, "hold"),
    (2.93, PB.ATINGIDO_UPPER, "out"), (3.05, PB.ATINGIDO_UPPER, "hold"), (3.40, PB.CAMBALEIA, "io"), (3.75, PB.CAMBALEIA, "hold"),
    (3.88, G, "io"),
    (3.95, G), (4.02, PB.JAB, "out"), (4.07, PB.JAB, "hold"), (4.14, PB.DIR_ANT, "io"),
    (4.22, PB.DIRETO, "out"), (4.30, PB.APARA_FIM, "io"), (4.38, PB.GANCHO_ANT, "io"), (4.50, PB.GANCHO, "out"),
    (4.62, PB.DESEQUILIBRIO, "io"), (4.86, PB.DESEQUILIBRIO, "hold"),
    (4.95, PB.ATINGIDO_FIGADO, "out"), (5.05, PB.ATINGIDO_FIGADO, "hold"),
    (5.15, PB.ATINGIDO_ROSTO, "out"), (5.24, PB.ATINGIDO_ROSTO, "hold"),
    (5.38, PB.ATINGIDO_UPPER, "out"), (5.55, PB.ATINGIDO_UPPER, "hold"),
    (5.75, PB.P(PB.ATINGIDO_UPPER, pd=dict(fle=40, dobra=120), pe=dict(fle=46, dobra=126)), "in"),
    (8.6, PB.P(PB.ATINGIDO_UPPER, pd=dict(fle=40, dobra=120), pe=dict(fle=46, dobra=126))),
])
H.update(jab_aparado=(.97, "k", "e", .35), direto_coberto=(1.70, "k", "d", .5), figado_b=(2.20, "b", "e", .8),
         upper=(2.89, "k", "d", 1.2), jab_coberto=(4.02, "b", "e", .35), direto_aparado=(4.22, "b", "d", .4),
         figado_k=(4.93, "k", "e", .8), direto_k=(5.13, "k", "d", .7), gancho_final=(5.35, "k", "e", 1.4))

# ------------------------------------------------------------------ passos (footwork) — (t0, dur, distância local)
PASSOS_K = [(.30, .32, 34), (1.56, .14, 18), (2.56, .14, -22), (3.40, .30, 40), (4.47, .14, -18), (4.78, .16, 26), (5.20, .14, 12), (6.0, .4, -30)]
PASSOS_B = [(.25, .30, -26), (.65, .28, 30), (1.30, .12, -18), (1.70, .12, -24), (1.98, .16, 26), (2.50, .18, 30),
            (2.93, .55, -120), (3.88, .30, 70), (4.40, .14, 16), (4.95, .12, -14), (5.38, .3, -40)]
def trilha(t, passos):
    x = 0.0; sob = {}
    for t0, d, dist in passos:
        u = seg(t, t0, t0 + d); x += dist*eio(u)
        if 0 < u < 1:   # perna da frente sai primeiro quando avança; a de trás quando recua
            p1, p2 = ("pe", "pd") if dist > 0 else ("pd", "pe")
            a = math.sin(min(1, u*2)*math.pi)*(u < .5); b = math.sin(max(0, u*2 - 1)*math.pi)*(u >= .5)
            sob = {p1: dict(dobra=34*a, fle=8*a, solta=a), p2: dict(dobra=34*b, fle=-4*b, solta=b)}
    return x, sob

def quique(t, fase=0.0, k=1.0):
    q = abs(math.sin((t + fase)*2*math.pi*1.55))
    return dict(pd=dict(dobra=9*q*k), pe=dict(dobra=9*q*k), d=dict(fle=2*q*k), e=dict(fle=2*q*k))

X0K, X0B = 280, 280 + PB.D*S

# ------------------------------------------------------------------ queda do Bruno
def queda(ta):
    """(ângulo, desce) — joelhos cedem e ele cai de costas em volta do quadril; quica no chão."""
    u = seg(ta, 5.55, 6.05)
    ang = 88*ein(u)
    if ta > 6.05: ang = 88 - 7*math.sin(min(1, (ta - 6.05)/.22)*math.pi)*math.exp(-(ta - 6.05)*3)
    return ang

# ------------------------------------------------------------------ posições + contato (nada atravessa)
# pés que andam: gingado de boxe (troca de base em ritmo) + passos automáticos a cada golpe
PIS_K = CO.Pisada(lambda t: (AC.soma(K(t), quique(t, 0, .8 if t < 5.9 else 0)), trilha(t, PASSOS_K)[0]),
                  ginga=lambda t: (14*(1 - seg(t, 5.8, 6.2)), 1.5))
PIS_B = CO.Pisada(lambda t: (AC.soma(B(t), quique(t, .27, .8 if t < 5.4 else 0)), trilha(t, PASSOS_B)[0]),
                  ginga=lambda t: (14*(1 - seg(t, 5.3, 5.5)), 1.5))
_C = {}
def posicoes(ta):
    ta = round(ta, 4)
    if ta in _C: return _C[ta]
    dxk = trilha(ta, PASSOS_K)[0]; dxb = trilha(ta, PASSOS_B)[0]
    pk = PIS_K(ta); pb = PIS_B(ta)
    pk["dy"] += K(ta).get("pulo", 0) * 0; pb["dy"] += 0
    xk = X0K + dxk*S; xb = X0B - dxb*S
    # cabeças nunca se sobrepõem
    ck = BN.cabeca_tela(pk, xk, PES, S); cb = BN.cabeca_tela(pb, xb, PES, S, flip=True)
    dmin = 2*118*S + 44
    vy = abs(cb[1]-ck[1])
    if vy < dmin and ta < 5.5:
        precisa = math.sqrt(dmin**2 - vy**2); dx = cb[0]-ck[0]
        if dx < precisa:
            e = (precisa - dx)/2; xk -= e; xb += e; ck = (ck[0]-e, ck[1]); cb = (cb[0]+e, cb[1])
    # punho para na superfície (rosto ou tronco): o braço ‘encolhe’ (est) em vez de atravessar
    def dentro(p, m, x, flip, alvo_c, corpo_alvo):
        pt = BN.pontos("kenzo", "lado", p, x, PES, S, flip=flip)[m]
        if math.hypot(pt[0]-alvo_c[0], pt[1]-alvo_c[1]) < BN.RAIO_CABECA*S*.86: return True
        if (PES - 456*S) < pt[1] < (PES - 258*S):
            return (pt[0] > corpo_alvo) if not flip else (pt[0] < corpo_alvo)
        return False
    def limita(p, x, flip, alvo_c, corpo_alvo, quem):
        p = dict(p)
        for m in ("d", "e"):
            acerta = any(q == quem and mm == m and t0 - .07 <= ta <= t0 + .12 for t0, q, mm, _ in H.values())
            if acerta and not dentro(p, m, x, flip, alvo_c, corpo_alvo):
                # golpe que ACERTA: o braço estica (smear) até tocar a superfície — contato garantido, sem atravessar
                for _ in range(16):
                    a = dict(p.get(m, {})); a["est"] = a.get("est", 0) + .05; q = dict(p); q[m] = a
                    if dentro(q, m, x, flip, alvo_c, corpo_alvo): break
                    p = q
                continue
            for _ in range(14):
                if not dentro(p, m, x, flip, alvo_c, corpo_alvo): break
                a = dict(p.get(m, {})); a["est"] = a.get("est", 0) - .05; p[m] = a
                if a["est"] < -.45: break
        return p
    if ta < 5.6:
        pk = limita(pk, xk, False, cb, xb - 48*S, "k")
        pb = limita(pb, xb, True, ck, xk + 48*S, "b")
    r = (pk, pb, xk, xb)
    _C[ta] = r
    return r

def pontos(ta):
    pk, pb, xk, xb = posicoes(ta)
    return BN.pontos("kenzo", "lado", pk, xk, PES, S), BN.pontos("bruno", "lado", pb, xb, PES, S, flip=True)

def rastros(ta):
    o = ""
    for i, quem in ((0, "k"), (1, "b")):
        for m in ("d", "e"):
            pts = [pontos(ta - k/90)[i][m] for k in range(7)]
            v = math.hypot(pts[0][0]-pts[2][0], pts[0][1]-pts[2][1])*45
            if v > 700: o += CO.rastro(pts, 34, "#FFFFFF", min(.55, (v - 700)/1600))
    return o

# ------------------------------------------------------------------ plano único
EXP_K = [(0, "determinado"), (.88, "furioso"), (1.68, "grito"), (1.9, "determinado"), (2.2, "dor"), (2.42, "irritado"),
         (2.75, "furioso"), (2.86, "grito"), (3.05, "determinado"), (3.95, "serio"), (4.2, "surpreso"), (4.5, "irritado"),
         (4.78, "furioso"), (5.1, "grito"), (5.9, "cansada"), (6.45, "feliz")]
EXP_B = [(0, "serio"), (.95, "determinado"), (1.32, "surpreso"), (1.6, "irritado"), (2.0, "furioso"), (2.1, "grito"),
         (2.4, "furioso"), (2.9, "dor"), (3.3, "nocaute"), (3.55, "cansada"), (3.9, "furioso"), (4.2, "grito"),
         (4.6, "chocado"), (4.93, "dor"), (5.14, "choque"), (5.36, "nocaute")]
def expr(lst, ta):
    e = lst[0][1]
    for t0, n in lst:
        if ta >= t0: e = n
    return e

T_VIRA = 6.45
COMEMORA_A = CO.assentar(dict(d=dict(lev=62, fle=14, dobra=96, tor=-78, mao="punho"), e=dict(lev=8, fle=12, dobra=40, tor=20, mao="punho"),
                              cab_rol=-4))
COMEMORA_B = CO.assentar(dict(d=dict(lev=88, fle=10, dobra=118, tor=-84, mao="punho"), e=dict(lev=10, fle=8, dobra=30, tor=20, mao="punho"),
                              cab_rol=-8, pulo=14))
def plano(t):
    ta = TEMPO(t)
    pk, pb, xk, xb = posicoes(ta)
    # Bruno: queda em volta do quadril
    ang = queda(ta)
    db, bb, _ = BN.boneco("bruno", "lado", pb, expr(EXP_B, ta), xb, PES, S, flip=True, T=ta, sombra=ang < 10)
    if ang > 0:
        qy = PES - (806 - BN.QUADRIL[1] - pb.get("dy", 0))*S
        bb = f'<g transform="translate(0,{(PES - 128*S - qy)*eio(seg(ta, 5.55, 6.05)):.1f}) rotate({ang:.1f} {xb:.1f} {qy:.1f})">{bb}</g>'
    # Kenzo: no fim respira, vira de frente e comemora
    if ta < T_VIRA:
        dk, bk, _ = BN.boneco("kenzo", "lado", pk, expr(EXP_K, ta), xk, PES, S, T=ta)
    else:
        u = ta - T_VIRA
        bomba = .5 - .5*math.cos(max(0, u - .3)*2*math.pi*1.8) if u < 1.7 else 1.0     # ‘yes!’ com o punho
        p = AC.mistura(COMEMORA_A, COMEMORA_B, bomba)
        p = AC.mistura(CO.assentar({}), p, AC.EASE["back"](min(1, u/.3)))
        p = AC.soma(p, AC.respiracao(ta)); p["sq"] = 1 + .07*math.exp(-u*7)*math.cos(u*16)
        dk, bk, _ = BN.boneco("kenzo", "frente", p, "sorrindo", xk, PES, S, T=ta)
    fx = rastros(ta) if ta < 5.9 else ""
    for nome, (t0, quem, m, forca) in H.items():
        if t0 - .02 < ta < t0 + .7:
            hx, hy = pontos(t0)[0 if quem == "k" else 1][m]
            fx += FX.impacto(hx, hy, ta - t0, .22 + .28*forca)
            if forca >= .7: fx += FX.faiscas(hx, hy, ta - t0, int(10 + 10*forca), seed=int(t0*100))
            if forca >= 1.2 and ta - t0 < .3: fx += FX.linhas_velocidade(hx, hy, ta - t0, .7*(1 - (ta - t0)/.3))
    if 5.95 < ta < 7.2: fx += FX.poeira(xb + 300*S, PES - 10, ta - 5.98, n=12, s=1.3)
    if 6.9 < ta: fx += FX.brilhos(xk, PES - 900*S, ta, n=8, raio=220, k=seg(ta, 6.9, 7.3))
    # câmera: acompanha o meio da luta; dois zooms de impacto (uppercut e gancho final); no fim abre para mostrar a queda
    meio = (xk + xb)/2
    cx = meio; cy = PES - 560*S; z = 1.0 + .04*seg(ta, 0, 2.5)
    t1, t2 = 2.89, 5.35
    if t1 - .1 < ta < 3.6:
        hx, hy = pontos(t1)[0]["d"]; u = eout(seg(ta, t1 - .05, t1 + .05))*(1 - eio(seg(ta, 3.1, 3.6)))
        cx = mix(cx, hx, .5*u); cy = mix(cy, hy, .4*u); z += .22*u
    if t2 - .1 < ta < 6.2:
        hx, hy = pontos(t2)[0]["e"]; u = eout(seg(ta, t2 - .06, t2 + .06))*(1 - eio(seg(ta, 5.6, 6.2)))
        cx = mix(cx, hx, .5*u); cy = mix(cy, hy, .4*u); z += .3*u
    abre = eio(seg(ta, 5.7, 6.6))
    cab_b = xb + 470*S                     # cabeça do Bruno no chão
    vao = (cab_b + 170*S) - (xk - 170*S)
    cx = mix(cx, (xk - 170*S + cab_b + 170*S)/2, abre); z = mix(z, min(1.0, 980/vao), abre); cy = mix(cy, PES - 520*S, abre)
    cam = Camera([(0, cx, cy, z)], tremores=[(TEMPO.real(t1), 16), (TEMPO.real(t2), 22)])
    ordem = [(db, bb), (dk, bk)] if not (2.0 < ta < 2.6 or 3.95 < ta < 4.6) else [(dk, bk), (db, bb)]
    return dict(fundo=(46, 42, 62), chao=dict(y=CHAO, cor=(70, 64, 90)), corpos=ordem, fx=fx, pes_y=[PES],
                cam=cam, luz=dict(amb=(.9, .9, 1.05), amb_k=.25, rim=(.6, .8, 1), rim_k=1, dir=(1, -.4), rim_px=6, sombra_k=.5, sombra_px=20),
                grade="luta", bloom=.25, sombra_inclina=-.6, mb=2 if (2.8 < ta < 3.1 or 5.25 < ta < 5.6) else 1)

# ------------------------------------------------------------------ som
def som(saida):
    from motor.som import Mix, whoosh, soco, boom, baque, tom, sino, pad, ruido, pb, gravar, SR
    import numpy as np
    M = Mix(DUR)
    rt = TEMPO.real
    M.add(.05, sino(1318, 1.2), .5, "mus"); M.add(.28, sino(1318, 1.4), .45, "mus")          # gongo do ringue
    M.add(0, pad([55, 82.4, 110], DUR, .35), .4, "mus")
    for t0 in (.92, 1.30, 1.62, 2.05, 2.50, 2.82, 3.97, 4.15, 4.42, 4.86, 5.07, 5.27):
        M.add(rt(t0), whoosh(.22), .45)
    for nome, (t0, _, _, f) in H.items():
        M.add(rt(t0), soco(), .5 + .4*min(1, f));
        if f >= .8: M.add(rt(t0), boom(.9, 48), .35*f)
    M.add(rt(1.33), whoosh(.18), .3)
    M.add(rt(6.02), baque(), 1.0); M.add(rt(6.02), boom(1.4, 40), .5); M.add(rt(6.2), baque(), .4)
    M.add(rt(6.9), sino(1318, 1.6), .45, "mus"); M.add(rt(7.15), sino(1568, 1.8), .4, "mus")
    gravar(saida, M.final())

FILME = R.Filme([(DUR, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[2] + ".wav"; som(wav); FILME.render(sys.argv[2], audio=wav)
