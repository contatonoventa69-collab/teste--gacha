"""O POSTE — curta original, ~19 s, 9:16, sem narração (estilo traço grosso).

Feito com o que estudei no Stickman Video Director (B10), reescrito do zero no motor Mina:
  * cada beat = gatilho → preparo → contato → consequência visível → reação → volta;
  * caminhada com pé de apoio travado no mundo, rolagem calcanhar/ponta e centro contínuo (motor/rig2d.py);
  * passagem de tempo grande e clara (DIA 1 → DIA 100) com céu e rachadura mudando juntos;
  * legenda curta e semântica (padrão do projeto) com entrada discreta;
  * som: ambiente por cena, Foley em cada contato real, música baixa e um corte de som antes do golpe final.

Beats
  0.0  DIA 1. Kenzo já está andando até o poste (5 passos, para firme).
  3.4  chuta → o pé quica, ele segura o pé e pula de dor.
  5.6  DIA 12 / 47 / 73 / 99: um chute por dia; a rachadura cresce e ele sofre cada vez menos.
  9.6  DIA 100. Respira de olhos fechados, abre, guarda, preparo longo (câmera aproxima).
 13.75 contato: o poste QUEBRA (hit-stop + tremor, único zoom de impacto). O topo cai na pedra.
 14.6  olha o pedaço, olha o próprio pé, sorri; faz uma reverência ao poste.
Uso: python demos/o_poste.py saida.mp4 | still T saida.png | folha t1,t2,... saida.png
"""
import sys, os, math, random
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A))
import numpy as np
from motor.nucleo import *
from motor import render as R, traco as TR, rig2d as RG, fx as FX, coreo as CO, legenda as LG

# ------------------------------------------------------------------ mundo
FLOOR, K, X0 = 1100, 1.69, 40           # chão (mundo), escala u→px, origem do personagem
T_WALK = [0.05, 0.55, 1.03, 1.51, 1.99, 2.40]
STRIDE = 60
_W_END = RG.walking(T_WALK, STRIDE, 4.0)
C_END, F_END, H_END = _W_END["center"], _W_END["feet"], _W_END["height"]
KF = 1 if F_END[1][0] < F_END[0][0] else 0    # pé que chuta = o de trás
FR = F_END[KF]                                 # posição de descanso do pé que chuta
SUP = 1 - KF
HY = -95                                       # altura do contato (u)
PX_U = C_END + 116                             # face esquerda do poste (u)
PX = X0 + PX_U*K; PW = 76; PTOP = 540          # poste no mundo
YC = FLOOR + HY*K                              # altura da rachadura / contato

T_HIT = 13.75
TEMPO = CO.Tempo(congelas=[(T_HIT, 5)])
DUR = 19.4 + 5/30

DIAS = [(0.0, 1), (5.6, 12), (6.6, 47), (7.6, 73), (8.6, 99), (9.6, 100)]
KICKS = [(4.15, "volta", 0.0), (6.1, "volta", .2), (7.1, "volta", .42), (8.1, "firme", .62), (9.1, "firme", .8), (T_HIT, "quebra", 1.0)]

GUARDA = (35, 150, 22, 138)
SOLTO = (-5, 13, -11, 2)

# ------------------------------------------------------------------ chute (preparo → contato → resultado → volta)
def chute(t, tc, modo):
    fx, fy, fa = FR
    tip = (PX_U - 10, HY)
    K0 = [(-0.50, 0, 0, 3, fx, fy, fa) + GUARDA,
          (-0.24, -8, 5, -2, fx + 4, -52, 35) + GUARDA,
          (-0.05, 4, 2, -13, tip[0] - 8, tip[1] + 10, -70, -25, 45, 75, 110),
          (0.00, 6, 2, -16, tip[0], tip[1], -82, -30, 40, 80, 115)]
    if modo == "volta":
        K1 = [(0.10, 0, 3, -6, tip[0] - 34, tip[1] + 22, -55) + GUARDA,
              (0.28, -4, 4, 0, fx + 6, -48, 30) + GUARDA,
              (0.48, 0, 0, 3, fx, fy, 0) + GUARDA]
    elif modo == "firme":
        K1 = [(0.16, 3, 2, -10, tip[0] - 6, tip[1] + 6, -78, -28, 42, 78, 112),
              (0.40, -4, 4, -1, fx + 6, -48, 30) + GUARDA,
              (0.62, 0, 0, 3, fx, fy, 0) + GUARDA]
    else:   # quebra: atravessa, segura, recolhe devagar
        K1 = [(0.08, 12, 1, -18, tip[0] + 22, tip[1] - 4, -86, -34, 38, 84, 118),
              (0.45, 8, 2, -12, tip[0] + 10, tip[1] + 4, -80, -30, 40, 80, 114),
              (0.80, -4, 4, -2, fx + 6, -48, 30) + GUARDA,
              (1.05, 0, 0, 3, fx, fy, 0) + GUARDA]
    v = RG.keys(t - tc, K0 + K1)
    return dict(dx=v[0], sink=v[1], bend=v[2], pe=(v[3], v[4], v[5]), arms=tuple(v[6:10]))

def kick_ativo(t):
    for tc, modo, _ in KICKS:
        ini = tc - (1.15 if modo == "quebra" else .5); fim = tc + (1.05 if modo == "quebra" else .62)
        if ini <= t <= fim: return tc, modo
    return None

def racha(t):
    """estágio da rachadura (0..1), cresce logo depois de cada contato."""
    c = 0.0
    for tc, _, alvo in KICKS:
        if t >= tc: c = mix(c, alvo, RG.ease((t - tc)/.12))
    return c

# ------------------------------------------------------------------ pose por tempo
def pose(t):
    expr, piscar, dy_pulo = "determinado", False, 0.0
    mao_near = None
    if t < 2.9:     # caminhada
        w = RG.walking(T_WALK, STRIDE, t)
        sw = w["sway"]
        arms = (-5 + sw*24, 13 + sw*25, -11 - sw*24, 2 - sw*25)
        hip = (w["center"], -w["height"]); bend = 4 + 3*w["weight"]; nod = 4
        feet = w["feet"]; kick = None
        if t < 1.2: expr = "serio"
        return RG.montar(hip, bend, nod, feet, arms[:2], arms[2:]), expr, piscar, 0.0
    feet = list(F_END)
    respira = math.sin(t*2.4)*1.2
    base = dict(dx=0, sink=respira, bend=-3, pe=None, arms=GUARDA)
    # entre a chegada e o 1º chute: sobe a guarda
    if t < 3.65:
        u = RG.step(t, 2.9, 3.4); base["arms"] = tuple(mix(a, b, u) for a, b in zip(SOLTO, GUARDA))
    k = kick_ativo(t)
    nod = 2
    if k:
        tc, modo = k; c = chute(t, tc, modo)
        base.update(dx=c["dx"], sink=c["sink"] + respira*.3, bend=c["bend"], pe=c["pe"], arms=c["arms"])
        if modo != "quebra" and t > tc: expr = {4.15: "dor", 6.1: "dor", 7.1: "irritado"}.get(tc, "determinado")
        if t < tc and modo != "quebra": expr = "furioso" if t > tc - .1 else "determinado"
    # dor do 1º dia: segura o pé e pula
    if 4.6 <= t < 5.6:
        u_in = RG.step(t, 4.6, 4.8); u_out = RG.step(t, 5.25, 5.55)
        lift = (FR[0] + 8, -44, 22)
        pe = tuple(mix(a, b, u_in*(1 - u_out)) for a, b in zip(FR, lift))
        base.update(pe=pe, dx=-20*u_in*(1 - u_out), bend=mix(-3, 8, u_in*(1 - u_out)), arms=GUARDA)
        mao_near = (pe[0] + 4, pe[1] - 8) if u_in*(1 - u_out) > .5 else None
        for a, b in ((4.78, 5.0), (5.02, 5.24)):
            if a < t < b: dy_pulo = -16*math.sin(math.pi*(t - a)/(b - a))
        expr = "dor"; nod = 14*u_in*(1 - u_out)
    # DIA 100: respira de olhos fechados, abre, sobe a guarda
    if 9.6 <= t < T_HIT - 1.15:
        u = RG.step(t, 11.5, 12.1)
        base["arms"] = tuple(mix(a, b, u) for a, b in zip(SOLTO, GUARDA))
        inspira = RG.win(t, 9.9, 10.6, 10.8, 11.4)
        base["bend"] = 3 - 5*inspira; base["sink"] = -4*inspira
        piscar = 10.1 < t < 11.3; expr = "serio" if t < 11.4 else "determinado"
    # depois da quebra
    if t >= T_HIT:
        if t > T_HIT + .1: expr = "surpreso"
        olha_peca = RG.win(t, 14.75, 15.05, 15.45, 15.75)
        olha_pe = RG.win(t, 15.55, 15.85, 16.15, 16.4)
        nod += 18*olha_peca + 30*olha_pe; base["bend"] += 6*olha_pe
        if t > 16.25: expr = "feliz"
        if t > 14.8:   # solta a guarda
            u = RG.step(t, 14.8, 15.3); base["arms"] = tuple(mix(a, b, u) for a, b in zip(GUARDA, SOLTO))
        rev = RG.win(t, 17.0, 17.45, 18.05, 18.55)     # reverência
        base["bend"] += 40*rev; nod += 10*rev
        base["arms"] = tuple(mix(a, b, rev) for a, b in zip(base["arms"], (-2, 0, -6, -2)))
        if rev > .3: expr = "sorrindo"
    # monta
    c = C_END + base["dx"]
    sup_feet = [feet[SUP]]
    h = RG.altura(c, sup_feet + ([] if base["pe"] else [feet[KF]]), H_END + 1 - base["sink"])
    hip = (c, -h)
    kick = (KF, base["pe"]) if base["pe"] else None
    a = base["arms"]
    p = RG.montar(hip, base["bend"], nod, feet, a[:2], a[2:], mao_near=mao_near, kick=kick)
    return p, expr, piscar, dy_pulo

# ------------------------------------------------------------------ poste, rachadura, pedaço que cai
def _zig(n, seed, x0, x1, y, amp):
    r = random.Random(seed); pts = []
    for i in range(n + 1):
        u = i/n; pts.append((mix(x0, x1, u), y + (r.uniform(-amp, amp) if 0 < i < n else 0) - 22*u))
    return pts
RACHA = _zig(7, 3, PX, PX + PW, YC, 12)

def madeira(pts, sombra_x=None):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    o = f'<path d="{d}" fill="#A87A48"/>'
    return o, d

def poste(t):
    c = racha(t); quebrou = t >= T_HIT
    o = ""
    base_pts = [(PX, FLOOR + 6), (PX, YC)] + (RACHA if quebrou else []) + [(PX + PW, YC - 22), (PX + PW, FLOOR + 6)]
    if not quebrou: base_pts = [(PX, FLOOR + 6), (PX, PTOP), (PX + PW, PTOP), (PX + PW, FLOOR + 6)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in base_pts) + "Z"
    k = "clipPoste"
    o += f'<defs><clipPath id="{k}"><path d="{d}"/></clipPath></defs>'
    o += f'<path d="{d}" fill="#A87A48"/>'
    o += f'<g clip-path="url(#{k})"><rect x="{PX + PW*.62:.0f}" y="0" width="{PW}" height="3000" fill="#7E5630"/>'
    for i, yy in enumerate(range(PTOP + 40, FLOOR, 95)):
        o += f'<path d="M{PX + 12 + (i % 3)*9:.0f} {yy} q 10 30 0 60" stroke="#6A4626" stroke-width="5" fill="none" opacity=".6"/>'
    o += "</g>"
    o += f'<rect x="{PX - 6}" y="{FLOOR - 150}" width="{PW + 12}" height="26" rx="6" fill="#D9C08A" stroke="{TR.TINTA}" stroke-width="7"/>'   # amarra de corda
    o += f'<path d="{d}" fill="none" stroke="{TR.TINTA}" stroke-width="9" stroke-linejoin="round"/>'
    if 0 < c and not quebrou:     # rachadura cresce da face do chute para dentro
        n = max(1, int(len(RACHA)*c + .5)); pts = RACHA[:n + 1]
        if len(pts) > 1:
            o += TR._linha(pts, 6 + 4*c)
            if c > .4: o += TR._linha([RACHA[2], (RACHA[2][0] + 8, RACHA[2][1] - 40*c)], 5)
            if c > .6: o += TR._linha([RACHA[4], (RACHA[4][0] + 4, RACHA[4][1] + 34*c)], 5)
    if quebrou: o += peca(t)
    return o

def peca_estado(t):
    """o topo do poste: gira no canto da rachadura, cai e para deitado na pedra."""
    d = t - T_HIT; cx0, cy0 = PX + PW/2, (PTOP + YC)/2; hp = YC - PTOP
    TQ = .62
    if d < TQ:
        u = d/TQ; ang = 92*u*u; x = cx0 + 300*u**1.6; y = cy0 + (FLOOR - PW/2 - 6 - cy0)*u*u
    else:
        e = d - TQ; ang = 92 - 10*math.exp(-6*e)*abs(math.sin(14*e)); x = cx0 + 300 + 40*(1 - math.exp(-5*e))
        y = FLOOR - PW/2 - 6 - 14*math.exp(-7*e)*abs(math.sin(12*e))
    return x, y, ang, T_HIT + TQ

def peca(t):
    x, y, ang, _ = peca_estado(t); cx0, cy0 = PX + PW/2, (PTOP + YC)/2
    pts = [(PX, PTOP), (PX + PW, PTOP), (PX + PW, YC - 22)] + list(reversed(RACHA)) + [(PX, YC)]
    d = "M" + " L".join(f"{px - cx0:.1f} {py - cy0:.1f}" for px, py in pts) + "Z"
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">'
            f'<defs><clipPath id="clipPeca"><path d="{d}"/></clipPath></defs>'
            f'<path d="{d}" fill="#A87A48"/><g clip-path="url(#clipPeca)"><rect x="{PW*.12:.0f}" y="-600" width="{PW}" height="1200" fill="#7E5630"/></g>'
            f'<path d="{d}" fill="none" stroke="{TR.TINTA}" stroke-width="9" stroke-linejoin="round"/></g>')

def lascas(t):
    d = t - T_HIT
    if not 0 <= d < .9: return ""
    r = random.Random(21); o = ""
    for i in range(14):
        a = r.uniform(-1.2, .5); v = r.uniform(500, 1100); x = PX + 10 + math.cos(a)*v*d; y = YC + math.sin(a)*v*d + 1500*d*d
        if y > FLOOR: continue
        s = r.uniform(8, 18); rot = r.uniform(0, 360) + 900*d
        o += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})" opacity="{1 - d/.9:.2f}">'
              f'<path d="M{-s} {-s*.3:.0f} L{s} 0 L{-s} {s*.3:.0f}Z" fill="#A87A48" stroke="{TR.TINTA}" stroke-width="3"/></g>')
    return o

# ------------------------------------------------------------------ céu por dia
PAL = {
    "amanhecer": dict(ceu=("#56546A", "#C8957A"), m=("#6E6676", "#5A5463", "#45404D"), mato="#2E2A33", chao="#2B2830", laje=("#BDB2A6", "#857A70", "#A39889")),
    "dia":       dict(ceu=("#6C7F8E", "#B7C3C8"), m=("#7A8893", "#66737D", "#4E5961"), mato="#313A40", chao="#2D3236", laje=("#C4C4C0", "#8A8A88", "#A8A8A4")),
    "tarde":     dict(ceu=("#5A506C", "#D2896A"), m=("#665A6E", "#54495C", "#40384A"), mato="#2C2633", chao="#2A2530", laje=("#C2A892", "#806C5E", "#A08A78")),
    "noite":     dict(ceu=("#121827", "#2B3450"), m=("#283046", "#202739", "#191E2C"), mato="#0F121B", chao="#14171F", laje=("#69707F", "#3E4350", "#565C6A")),
}
CEU_DIA = {1: "amanhecer", 12: "dia", 47: "tarde", 73: "noite", 99: "dia", 100: "amanhecer"}
ASTRO = {"amanhecer": ("sol", 170, 690, "#FFD9A0"), "dia": ("sol", 860, 300, "#FFF4D6"), "tarde": ("sol", 930, 720, "#FFB27A"), "noite": ("lua", 250, 330, "#EEF2FF")}

def dia(t):
    n = DIAS[0][1]
    for t0, d in DIAS:
        if t >= t0: n = d
    return n

def ceu_extra(nome, t):
    tipo, x, y, cor = ASTRO[nome]
    o = f'<circle cx="{x}" cy="{y}" r="260" fill="{cor}" opacity=".10"/><circle cx="{x}" cy="{y}" r="150" fill="{cor}" opacity=".16"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{70 if tipo == "sol" else 56}" fill="{cor}"/>'
    if tipo == "lua":
        o += f'<circle cx="{x + 22}" cy="{y - 12}" r="50" fill="#2B3450" opacity=".0"/>'
        r = random.Random(4)
        for i in range(70):
            sx, sy = r.uniform(-200, 1300), r.uniform(-300, 760); a = .4 + .4*math.sin(t*3 + i)
            o += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{r.uniform(1.5, 3.5):.1f}" fill="#FFFFFF" opacity="{a:.2f}"/>'
    if nome == "amanhecer":     # pássaros ao longe
        for i, (bx, by) in enumerate(((330, 560), (390, 530), (450, 575))):
            bx += 40*t; w = 10*math.sin(t*9 + i)
            o += f'<path d="M{bx-14} {by} Q{bx-7} {by-8-w} {bx} {by} Q{bx+7} {by-8-w} {bx+14} {by}" stroke="#3A3440" stroke-width="4" fill="none"/>'
    return o

_CEN = {}
def cenario(t):
    nome = CEU_DIA[dia(t)]
    return TR.cenario(FLOOR, laje=(-700, 2000), cores=PAL[nome], extra_ceu=ceu_extra(nome, t))

# ------------------------------------------------------------------ cartão DIA (tempo grande e legível)
def cartao(t):
    n = dia(t); t0 = max(a for a, d in DIAS if d == n)
    if t > 12.6: a = 1 - RG.step(t, 12.6, 13.0)
    else: a = RG.step(t, t0 + .02, t0 + .14) if n == 1 else 1.0
    if a <= 0: return ""
    pop = 1 + .22*math.exp(-9*(t - t0))*(t >= t0)
    y = 300; cor = "#FFD65A" if n == 100 else "#FFFFFF"
    return (f'<g opacity="{a:.2f}" transform="translate(540,{y}) scale({pop:.3f})">'
            f'<text x="0" y="0" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="#FFFFFF" opacity=".75" letter-spacing="6">DIA</text>'
            f'<text x="0" y="118" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="128" fill="#000" opacity=".35" transform="translate(0,6)">{n}</text>'
            f'<text x="0" y="118" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="128" fill="{cor}">{n}</text></g>')

# ------------------------------------------------------------------ plano
def corpo_svg(t):
    p, expr, piscar, dy = pose(t)
    g = RG.desenhar(p, "kenzo", expr, piscar)
    sombra = f'<ellipse cx="{X0 + p["hip"][0]*K:.0f}" cy="{FLOOR + 4}" rx="{70}" ry="11" fill="#000" opacity=".25"/>'
    return sombra + f'<g transform="translate({X0},{FLOOR + dy*K:.1f}) scale({K})">{g}</g>', p

def plano(tr):
    t = TEMPO(tr)
    cs, p = corpo_svg(t)
    fx = lascas(t)
    for tc, modo, _ in KICKS:
        if tc <= t < tc + .5:
            fx += FX.impacto(PX - 6, YC, t - tc, .45 if modo != "quebra" else .8, "#FFFFFF")
    if 4.15 <= t < 5.6: fx += FX.gota_suor(X0 + (p["head"][0] + 60)*K, FLOOR + (p["head"][1] - 40)*K, t - 4.3, 1.2)
    fx += FX.poeira(PX + 60, FLOOR, t - T_HIT, n=8, s=1.0, cor="#CFC6B8")
    _, _, _, t_land = peca_estado(T_HIT + 5)
    fx += FX.poeira(PX + 340, FLOOR, t - t_land, n=10, s=1.3, cor="#CFC6B8")
    # câmera: parada na maior parte; aproxima no DIA 100; tremor só no golpe final
    ks = [(0, 420, 930, 1.12), (2.8, 600, 930, 1.12), (9.6, 600, 930, 1.12), (12.0, 625, 940, 1.18), (T_HIT, 650, 950, 1.30),
          (T_HIT + .5, 680, 950, 1.22), (15.2, 720, 930, 1.06), (DUR, 715, 925, 1.06)]
    cam = Camera([(TEMPO.real(a) if a < DUR else a, x, y, z) for a, x, y, z in ks], tremores=[(TEMPO.real(T_HIT), 18)])
    return dict(fundo=(80, 80, 80), chao=dict(y=FLOOR + 900, cor=(40, 40, 40)), fundo_svg=cenario(t),
                corpos=[("", poste(t)), ("", cs)], fx=fx, fx_tela=cartao(t), cam=cam, pes_y=[],
                luz=None, grade="neutro", bloom=0, vinheta=.28, grao=.025,
                mb=2 if any(tc - .1 < t < tc + .05 for tc, _, _ in KICKS) else 1)

# ------------------------------------------------------------------ legendas (padrão do projeto, com entrada discreta)
class LegSobe(LG.Legendas):
    def __call__(self, t):
        out = super().__call__(t)
        if out is None: return None
        for t0, t1, _ in self.itens:
            if t0 <= t < t1:
                dy = int(round(16*(1 - eout((t - t0)/.28))))
                if dy: out = np.roll(out, dy, axis=0)
        return out

rt = lambda a: TEMPO.real(a)
LEG = LegSobe([(rt(.35), rt(2.9), "Todo dia, o mesmo *poste*."),
               (rt(3.3), rt(5.5), "E todo dia, ele *perdia*."),
               (rt(5.75), rt(9.45), "Mas ele *voltava*."),
               (rt(10.1), rt(13.4), "Até que um dia..."),
               (rt(13.95), rt(15.9), "o poste *cedeu*."),
               (rt(16.3), DUR - .1, "Quem volta todo dia, *vence*.")])

FILME = R.Filme([(DUR, plano)], legendas=LEG)

# ------------------------------------------------------------------ som (roteiro de som no fim do arquivo)
def som(saida):
    from motor.som import Mix, whoosh, tom, sino, pad, ruido, pb, gravar, SR, baque, boom, vento
    def madeira_baque(k=1.0):
        n = int(.45*SR); tt = np.arange(n)/SR
        x = (np.sin(2*np.pi*170*tt)*np.exp(-tt*22) + .6*np.sin(2*np.pi*410*tt)*np.exp(-tt*40)
             + .5*np.sin(2*np.pi*95*tt)*np.exp(-tt*12) + .5*pb(ruido(.45), 4)[:n]*np.exp(-tt*70))
        return (x*.6*k).astype(np.float32)
    def passo(k=1.0):
        n = int(.16*SR); tt = np.arange(n)/SR
        return ((.6*pb(ruido(.16), 10)[:n]*np.exp(-tt*45) + .5*np.sin(2*np.pi*75*tt)*np.exp(-tt*30))*.5*k).astype(np.float32)
    def estalo(d=.9):
        n = int(d*SR); tt = np.arange(n)/SR; x = np.zeros(n, np.float32); r = np.random.default_rng(3)
        for i in range(26):
            j = int(r.uniform(0, .35)**1.6*SR); m = int(.02*SR)
            if j + m < n: x[j:j+m] += r.uniform(.3, 1)*pb(ruido(.02), 2)[:m]*np.exp(-np.arange(m)/SR*180)
        return x + madeira_baque(1.6)[:n] if len(madeira_baque()) >= n else x
    def passaro(f=3200):
        n = int(.16*SR); tt = np.arange(n)/SR; fr = f + 900*np.sin(2*np.pi*14*tt)
        return (np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/.16)*.12).astype(np.float32)
    def grilo(d):
        n = int(d*SR); tt = np.arange(n)/SR
        return (np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*30*tt) > .6)*(np.sin(2*np.pi*1.3*tt) > 0)*.03).astype(np.float32)
    M = Mix(DUR)
    # ambiente: vento por todo o filme, com corte antes do golpe final
    v = vento(DUR, .35); tt = np.arange(len(v))/SR
    corte = 1 - .9*np.clip((tt - rt(T_HIT - .3))/.2, 0, 1)*(1 - np.clip((tt - rt(T_HIT))/.05, 0, 1))
    M.add(0, v*corte[:len(v)], .5)
    for a in (.5, 1.7, 2.3, 10.2, 11.1): M.add(rt(a), passaro(2900 + 300*(a % 1)), 1)
    M.add(rt(7.6), grilo(1.0), 1)
    # Foley: passos nos pousos reais; chutes; pulos de dor
    for a in T_WALK[1:]: M.add(rt(a), passo(1.0 if a != T_WALK[-1] else .7), .8)
    for tc, modo, _ in KICKS:
        M.add(rt(tc - .12), whoosh(.22), .35 if modo != "quebra" else .55)
        if modo != "quebra": M.add(rt(tc), madeira_baque(.8 + .3*(tc > 6)), .9)
    for a in (5.0, 5.24, 5.55): M.add(rt(a), passo(.8), .7)
    M.add(rt(T_HIT), estalo(), 1.1); M.add(rt(T_HIT), boom(1.0, 48), .5)
    _, _, _, t_land = peca_estado(T_HIT + 5)
    M.add(rt(t_land), madeira_baque(1.3), 1.0); M.add(rt(t_land), baque(), .7)
    # cartão de cada dia: um toque curto
    for t0, d in DIAS[1:]: M.add(rt(t0), tom(1320 if d < 100 else 1760, .25, .08), .25)
    # música: pad baixo; cresce no DIA 100; some no corte; volta resolvida no sorriso
    M.add(0, pad([110, 164.8, 220], rt(9.6), .5), .35, "mus")
    M.add(rt(9.6), pad([98, 146.8, 196, 293.7], rt(T_HIT - .3) - rt(9.6), .6), .45, "mus")
    M.add(rt(T_HIT + .7), pad([130.8, 196, 261.6, 329.6], DUR - rt(T_HIT + .7), .6), .45, "mus")
    M.add(rt(16.3), sino(1046.5, 2.0), .35); M.add(rt(16.45), sino(1318.5, 2.0), .25)
    gravar(saida, M.final())

# Roteiro de som (resumo)
# [0–5.6]   ambiente: vento fraco + pássaros ao longe (amanhecer). Foley: 5 passos na pedra, assobio + baque seco
#           de madeira no chute; 3 pulinhos. Emoção: pad baixo, neutro.
# [5.6–9.6] cada DIA: toque curto no cartão; chute = assobio + baque (mais firme a cada dia); grilos na noite.
# [9.6–13.75] DIA 100: pássaros; pad mais aberto que cresce; 0,3 s antes do golpe tudo some (corte de som).
# [13.75]   estalo de madeira (lascas) + grave; [≈14.4] o topo bate na pedra (baque de madeira + peso).
# [16.3]    sino curto no sorriso; pad resolvido até o fim.

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        wav = sys.argv[1] + ".wav"; som(wav); FILME.render(sys.argv[1], audio=wav)
