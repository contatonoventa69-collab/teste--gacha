"""Luta de ESPADA coreografada (Kenzo × Bruno), ~7 s.

Roteiro (ação → reação, arcos limpos, smear só no trecho rápido, faísca no ponto exato do choque):
  0.0  estudo: passos de esgrima; Kenzo bate na lâmina do Bruno (tique)
  0.75 Kenzo ESTOCADA (lunge) → Bruno APARA para fora (choque) → lâmina do Kenzo desviada
  1.05 Bruno riposta: corte descendente → Kenzo bloqueio alto (choque) → lâminas presas, empurra-empurra
  1.6  se separam; Bruno ataca GIRANDO (lado → costas → lado → frente → lado) com corte horizontal
  2.35 Kenzo PULA para trás, o corte passa por baixo; aterrissa com poeira
  2.85 Kenzo contra-ataca: corte ascendente (Bruno defende baixo) → troca rápida de 3 choques
  3.85 Kenzo DESARMA com corte de baixo para cima (ZOOM DE IMPACTO + câmera lenta): a espada do Bruno voa girando
  4.25 ponta para no pescoço do Bruno (sem tocar); Bruno levanta as mãos; a espada crava no chão atrás dele
  5.3  Kenzo vira de frente e apoia a espada no ombro.
"""
import sys, os, math
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
from motor.nucleo import *
from motor import render as R, boneco as BN, acoes as AC, fx as FX, coreo as CO, poses_espada as PE

PES, CHAO, S = 1600, 1290, 1.12
TEMPO = CO.Tempo(congelas=[(.92, 2), (1.24, 3), (3.03, 2), (3.85, 4)], lentos=[(3.84, 4.05, .3)])
DUR = 7.4
G = PE.GUARDA

K = AC.Linha([
    (0, G), (.50, G), (.56, PE.BATE, "out"), (.66, G, "io"),
    (.75, PE.ESTOCADA_ANT, "io"), (.88, PE.ESTOCADA, "out"), (.93, PE.ESTOCADA, "hold"), (1.02, PE.DESVIADO, "out"),
    (1.17, PE.BLOQ_ALTO, "out"), (1.24, PE.BLOQ_ALTO, "hold"), (1.58, PE.P(PE.BLOQ_ALTO, inc=-12), "io"),
    (1.75, PE.RECUA, "out"), (2.05, G, "io"),
    (2.30, PE.P(G, pd=dict(fle=-20, dobra=70), pe=dict(fle=26, dobra=72)), "io"),        # carrega o pulo
    (2.45, PE.PULO, "out"), (2.66, PE.PULO, "io"), (2.76, PE.ATERRA, "in"), (2.84, PE.ATERRA, "hold"),
    (2.94, PE.BAIXO_ANT, "io"), (3.03, PE.SOBE_MEIO, "out"), (3.12, PE.SOBE, "out"),
    (3.18, PE.ALTO, "io"), (3.30, PE.DESCE_MEIO, "out"), (3.36, PE.DESCE, "out"),
    (3.44, PE.APARA_FORA, "out"), (3.52, PE.APARA_FORA, "hold"), (3.60, G, "io"),
    (3.72, PE.BAIXO_ANT, "io"), (3.85, PE.SOBE_MEIO, "out"), (3.95, PE.SOBE, "out"), (4.02, PE.SOBE, "hold"),
    (4.10, G, "io"), (4.25, PE.PONTA_GARGANTA, "out"), (5.10, PE.PONTA_GARGANTA, "hold"), (5.30, G, "io"), (7.0, G),
])
B = AC.Linha([
    (0, G), (.56, G), (.60, PE.DESVIADO, "out"), (.72, G, "io"),
    (.84, G), (.92, PE.APARA_FORA, "out"), (.98, PE.APARA_FORA, "hold"),
    (1.08, PE.ALTO, "io"), (1.24, PE.PRESSIONA, "out"), (1.30, PE.PRESSIONA, "io"), (1.58, PE.PRESSIONA, "hold"),
    (1.75, PE.RECUA, "out"), (1.95, G, "io"),
    (2.12, PE.GIRO, "io"), (2.52, PE.GIRO, "hold"), (2.62, PE.CORTE_H, "out"), (2.80, PE.CORTE_H, "hold"), (2.90, G, "io"),
    (2.96, G), (3.03, PE.BLOQ_BAIXO, "out"), (3.10, PE.BLOQ_BAIXO, "hold"),
    (3.22, PE.APARA, "io"), (3.30, PE.APARA, "hold"),
    (3.36, PE.ESTOCADA_ANT, "io"), (3.45, PE.ESTOCADA, "out"), (3.52, PE.ESTOCADA, "hold"), (3.66, G, "io"),
    (3.78, PE.BLOQ_BAIXO, "io"), (3.85, PE.BLOQ_BAIXO, "hold"), (3.92, PE.DESARMADO, "out"), (4.20, PE.DESARMADO, "hold"),
    (4.32, PE.RENDE, "out"), (7.0, PE.RENDE),
])
CHOQUES = [(.56, .4), (.92, .7), (1.24, 1.0), (3.03, .8), (3.30, .7), (3.45, .7), (3.85, 1.2)]
# quem ajusta a lâmina para encontrar a do outro (o defensor), por quanto tempo fica em contato, e em que ponto da lâmina do atacante
AJUSTE = [(.56, "k", .05, .8), (.92, "b", .06, .7), (1.24, "k", .34, .6), (3.03, "b", .07, .7), (3.30, "b", .06, .7),
          (3.45, "k", .07, .5), (3.85, "b", .06, .6)]

# passos (t0, dur, dist local; + = em direção ao outro)
PASSOS_K = [(.10, .30, 40), (.40, .2, -20), (.80, .14, 60), (1.62, .3, -90), (2.30, .4, -100), (2.92, .12, 40),
            (3.20, .12, 40), (3.40, .14, -40), (3.75, .14, 40), (4.05, .25, 50), (5.3, .3, -40)]
PASSOS_B = [(.15, .25, -30), (.95, .14, 20), (1.05, .18, 40), (1.62, .3, -80), (1.95, .25, 70), (2.12, .4, 60),
            (3.10, .12, -30), (3.36, .14, 50), (3.60, .14, -30), (3.92, .3, -70)]
trilha = lambda t, ps: __import__("luta_boxe").trilha(t, ps) if False else _trilha(t, ps)
def _trilha(t, passos):
    x = 0.0; sob = {}
    for t0, d, dist in passos:
        u = seg(t, t0, t0 + d); x += dist*eio(u)
        if 0 < u < 1 and abs(dist) < 100:
            p1, p2 = ("pe", "pd") if dist > 0 else ("pd", "pe")
            a = math.sin(min(1, u*2)*math.pi)*(u < .5); b = math.sin(max(0, u*2 - 1)*math.pi)*(u >= .5)
            sob = {p1: dict(dobra=34*a, fle=8*a), p2: dict(dobra=34*b, fle=-4*b)}
    return x, sob

X0K, X0B = 250, 250 + PE.D*S

# giro do Bruno: sequência de vistas (ele olha para a esquerda = lado com flip)
def vista_b(ta):
    t0, t1 = 2.14, 2.52
    if not t0 <= ta < t1: return "lado", True
    u = (ta - t0)/(t1 - t0)
    return [("lado", True), ("costas", False), ("lado", False), ("frente", False), ("lado", True)][min(4, int(u*5))]

PIS_K = CO.Pisada(lambda t: (K(t), _trilha(t, PASSOS_K)[0]), ginga=lambda t: (10*(1 - seg(t, 4.1, 4.3)), 1.1))
PIS_B = CO.Pisada(lambda t: (B(t), _trilha(t, PASSOS_B)[0]), ginga=lambda t: (10*(1 - seg(t, 3.9, 4.1)), 1.1))
_C = {}
def estado(ta):
    ta = round(ta, 4)
    if ta in _C: return _C[ta]

    dxk = _trilha(ta, PASSOS_K)[0]; dxb = _trilha(ta, PASSOS_B)[0]
    pk = PIS_K(ta); pb = PIS_B(ta)
    # bind: empurra-empurra tremendo
    if 1.26 < ta < 1.6:
        tr = 3*math.sin(ta*90); pk["giro"] = pk.get("giro", 0) + tr; pb["giro"] = pb.get("giro", 0) - tr
    xk = X0K + dxk*S; xb = X0B - dxb*S
    vb, fb = vista_b(ta)
    ck = BN.cabeca_tela(pk, xk, PES, S); cb = BN.cabeca_tela(pb, xb, PES, S, flip=True)
    dmin = 2*118*S + 44; vy = abs(cb[1]-ck[1])
    if vy < dmin and cb[0] - ck[0] < math.sqrt(dmin**2 - vy**2):
        e = (math.sqrt(dmin**2 - vy**2) - (cb[0]-ck[0]))/2; xk -= e; xb += e
    # lâminas se encontram de verdade nos choques (faísca no ponto exato)
    for t0, quem, hold, frac in AJUSTE:
        w = eout(seg(ta, t0 - .09, t0))*(1 - eio(seg(ta, t0 + hold, t0 + hold + .14)))
        if w <= 0: continue
        for _ in range(2):
            pa, xa, fa = (pb, xb, True) if quem == "k" else (pk, xk, False)        # atacante
            pd_, xd, fd = (pk, xk, False) if quem == "k" else (pb, xb, True)      # defensor
            la = BN.pontos("kenzo", "lado", pa, xa, PES, S, flip=fa); ld = BN.pontos("kenzo", "lado", pd_, xd, PES, S, flip=fd)
            if "d_ponta" not in la or "d_guarda" not in ld: break
            P = (la["d_guarda"][0] + (la["d_ponta"][0]-la["d_guarda"][0])*frac, la["d_guarda"][1] + (la["d_ponta"][1]-la["d_guarda"][1])*frac)
            Gd = ld["d_guarda"]; dx, dy = P[0]-Gd[0], P[1]-Gd[1]
            if fd: dx = -dx
            alvo = math.degrees(math.atan2(-dy, dx))
            # inclinação do tronco gira a direção: compensa
            alvo += pd_.get("inc", 0.0)
            a0 = pd_["arma"].get("ang", 0.0); da = (alvo - a0 + 180) % 360 - 180
            pd_ = dict(pd_); pd_["arma"] = dict(pd_["arma"], ang=a0 + da*w, lat=pd_["arma"].get("lat", 0)*(1 - w))
            if quem == "k": pk = pd_
            else: pb = pd_
    r = dict(k=(pk, xk, "lado", False), b=(pb, xb, vb, fb))
    _C[ta] = r
    return r

def lamina(ta, quem):
    p, x, v, f = estado(ta)[quem]
    if not p.get("arma"): return None
    pt = BN.pontos("kenzo", v, p, x, PES, S, flip=f)
    return pt.get("d_guarda"), pt.get("d_ponta")

def ponto_choque(ta):
    a, b = lamina(ta, "k"), lamina(ta, "b")
    if not a or not b: return a[1] if a else (540, 1000)
    c = CO.cruza(a[0], a[1], b[0], b[1])
    if c: return c
    best = None   # ponto mais próximo entre as lâminas
    for i in range(11):
        p = (a[0][0] + (a[1][0]-a[0][0])*i/10, a[0][1] + (a[1][1]-a[0][1])*i/10)
        for j in range(11):
            q = (b[0][0] + (b[1][0]-b[0][0])*j/10, b[0][1] + (b[1][1]-b[0][1])*j/10)
            d = math.hypot(p[0]-q[0], p[1]-q[1])
            if best is None or d < best[0]: best = (d, ((p[0]+q[0])/2, (p[1]+q[1])/2))
    return best[1]

# espada do Bruno voando após o desarme
T_DES = 3.86
def espada_voando(ta):
    if ta < T_DES: return None
    g0, p0 = lamina(T_DES - .01, "b")
    a0 = math.degrees(math.atan2(p0[0]-g0[0], -(p0[1]-g0[1])))
    gx, gy = g0
    vx, vy, gr = 380, -1900, 3200
    y_fim = PES - 150*S
    # tempo de queda até o chão
    tq = (-vy + math.sqrt(vy*vy + 2*gr*(y_fim - gy)))/gr
    voltas = round(((a0 + 900*tq) - 180)/360); w = (180 + 360*voltas - a0)/tq
    u = min(ta - T_DES, tq)
    x = gx + vx*u; y = gy + vy*u + .5*gr*u*u; ang = a0 + w*u
    return x, y, ang, (ta - T_DES) >= tq, T_DES + tq

def smear(ta, quem):
    """área varrida pela lâmina nos últimos quadros (só no trecho rápido)."""
    ls = [lamina(ta - k/80, quem) for k in range(6)]
    if any(l is None or l[0] is None for l in ls): return ""
    v = math.hypot(ls[0][1][0]-ls[2][1][0], ls[0][1][1]-ls[2][1][1])*40
    if v < 900: return ""
    return CO.faixa(ls[:4], None, "#EEF4FF", min(.38, (v - 900)/2600))

EXP_K = [(0, "determinado"), (.74, "grito"), (1.0, "surpreso"), (1.24, "irritado"), (1.62, "determinado"), (2.38, "panico"),
         (2.8, "furioso"), (3.12, "grito"), (3.6, "furioso"), (3.8, "grito"), (4.2, "determinado"), (5.25, "feliz")]
EXP_B = [(0, "serio"), (.9, "surpreso"), (1.0, "grito"), (1.3, "furioso"), (2.0, "determinado"), (2.5, "grito"),
         (2.85, "surpreso"), (3.1, "irritado"), (3.4, "grito"), (3.7, "irritado"), (3.86, "choque"), (4.25, "panico"), (4.8, "cansada")]
def expr(lst, ta):
    e = lst[0][1]
    for t0, n in lst:
        if ta >= t0: e = n
    return e

T_VIRA = 5.35
def plano(t):
    ta = TEMPO(t)
    st = estado(ta)
    pk, xk, _, _ = st["k"]; pb, xb, vb, fb = st["b"]
    if ta < T_VIRA:
        dk, bk, _ = BN.boneco("kenzo", "lado", pk, expr(EXP_K, ta), xk, PES, S, T=ta)
    else:
        u = ta - T_VIRA
        p = AC.mistura(CO.assentar({}), PE.OMBRO_F, AC.EASE["back"](min(1, u/.35)))
        p = AC.soma(p, AC.respiracao(ta)); p["sq"] = 1 + .07*math.exp(-u*7)*math.cos(u*16)
        dk, bk, _ = BN.boneco("kenzo", "frente", p, "sorrindo", xk, PES, S, T=ta)
    db, bb, _ = BN.boneco("bruno", vb, pb, expr(EXP_B, ta), xb, PES, S, flip=fb, T=ta)
    fx = ""
    if ta < 4.4: fx += smear(ta, "k") + smear(ta, "b")
    for t0, forca in CHOQUES:
        if t0 - .01 < ta < t0 + .7:
            cx_, cy_ = ponto_choque(t0)
            fx += FX.faiscas(cx_, cy_, ta - t0, int(10 + 18*forca), seed=int(t0*100), cor="#FFE9A0", vel=700 + 500*forca)
            fx += FX.impacto(cx_, cy_, ta - t0, .14 + .2*forca, "#FFFFFF")
    if 2.74 < ta < 3.6: fx += FX.poeira(xk, PES - 6, ta - 2.76, n=10, s=1.1)
    ev = espada_voando(ta)
    atras = ""
    if ev:
        x, y, ang, cravada, t_cr = ev
        atras = BN.espada_solta(x, y, ang, S, "bruno")
        if cravada: fx += FX.poeira(x, PES - 4, ta - t_cr, n=8, s=.9)
    # câmera fluida no meio dos dois; zoom de impacto só no desarme; depois aproxima devagar no impasse
    cx = (xk + xb)/2; cy = PES - 520*S; z = 1.0 + .03*seg(ta, 0, 2)
    if 2.1 < ta < 2.9: cy -= 60*bump(ta, 2.1, 2.9)                     # acompanha o pulo
    td = 3.85
    if td - .1 < ta < 4.7:
        px, py = ponto_choque(td); u = eout(seg(ta, td - .05, td + .06))*(1 - eio(seg(ta, 4.15, 4.7)))
        cx = mix(cx, px, .45*u); cy = mix(cy, py, .35*u); z += .24*u
    z += .1*eio(seg(ta, 4.3, 5.2))*(1 - eio(seg(ta, 5.3, 6.0)))
    if ev:
        esq, dir_ = xk - 270*S, max(xb + 160*S, ev[0] + 110)
        u = eio(seg(ta, 4.4, 5.2)); cx = mix(cx, (esq + dir_)/2, u); z = mix(z, min(z, 1000/(dir_ - esq)), u)
    cam = Camera([(0, cx, cy, z)], tremores=[(TEMPO.real(td), 14)])
    corpos = [(db, bb), (dk, bk)] if not (1.0 < ta < 1.6 or 2.0 < ta < 2.9 or 3.36 < ta < 3.6) else [(dk, bk), (db, bb)]
    corpos = [("", atras)] + corpos
    return dict(fundo=(40, 46, 66), chao=dict(y=CHAO, cor=(62, 68, 92)), corpos=corpos, fx=fx, pes_y=[PES],
                cam=cam, luz=dict(amb=(.9, .95, 1.08), amb_k=.25, rim=(.7, .85, 1), rim_k=1, dir=(1, -.4), rim_px=6, sombra_k=.5, sombra_px=20),
                grade="luta", bloom=.3, sombra_inclina=-.6, mb=2 if (3.8 < ta < 4.05 or 2.15 < ta < 2.55) else 1)

# ------------------------------------------------------------------ som
def som(saida):
    from motor.som import Mix, whoosh, tom, sino, pad, ruido, pb, gravar, SR, baque, boom
    import numpy as np
    def tim(f=1800, d=.9, k=1.0):     # choque metálico: parciais inarmônicos + ataque de ruído
        n = int(d*SR); t = np.arange(n)/SR
        x = sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*dec) for r, a, dec in ((1, 1, 5), (2.76, .6, 7), (5.4, .4, 10), (8.9, .25, 14)))
        x = x + .6*ruido(d)[:n]*np.exp(-t*60)
        return (x*.35*k).astype(np.float32)
    M = Mix(DUR); rt = TEMPO.real
    M.add(0, pad([73.4, 110, 146.8], DUR, .3), .4, "mus")
    for t0, f in CHOQUES: M.add(rt(t0), tim(1500 + 300*f, .9, .6 + .4*f), 1.0)
    for t0 in (.80, 1.12, 2.20, 2.40, 2.56, 2.96, 3.22, 3.38, 3.76):
        M.add(rt(t0), whoosh(.25), .45)
    M.add(rt(2.76), baque(), .6)
    tq = espada_voando(5.0)[4]
    for k in range(6): M.add(rt(T_DES + .1 + k*.11), whoosh(.12), .25)
    M.add(rt(tq), baque(), .9); M.add(rt(tq), tim(900, .5, .5), .6)
    M.add(rt(3.86), boom(1.0, 55), .5)
    M.add(rt(5.35), tim(2400, .6, .3), .4)
    gravar(saida, M.final())

FILME = R.Filme([(DUR, plano)])
if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[2] + ".wav"; som(wav); FILME.render(sys.argv[2], audio=wav)
