"""Mina V3 — ações animadas sobre o esqueleto 3D (motor/boneco.py). Baseado em referências de animação:

CAMINHADA (método das poses-chave contact / down / passing / up):
  * contato: perna da frente esticada com o calcanhar tocando (bico levantado); a de trás empurra na ponta;
  * down: logo após o contato o corpo desce e o joelho de apoio absorve o peso;
  * passing: a perna livre passa dobrada; up: o corpo sobe ao máximo empurrando com a perna de trás;
  * braços opostos às pernas e ATRASADOS alguns quadros (drag); cabeça atrasa um pouco mais;
  * ciclo simétrico (sem ‘engasgo’), bounce exagerado para chibi.
IDLE: respiração em onda (barriga → peito → ombros), inspirar mais lento que expirar, cabeça com atraso.
SOCOS: jab sem preparação telegrafada (rápido), direto com antecipação curta + giro do tronco;
  impacto segurado 2–3 quadros; recuperação mais longa que o golpe.
"""
import math
from . import nucleo as N

FPS = 30
def _s(x): return math.sin(x)

# ------------------------------------------------------------------ utilidades de pose
def mistura(a, b, u):
    """interpola duas poses (dicts aninhados de números; textos trocam no meio)."""
    out = {}
    for k in set(a) | set(b):
        va, vb = a.get(k), b.get(k)
        if isinstance(va, dict) or isinstance(vb, dict):
            out[k] = mistura(va or {}, vb or {}, u)
        elif isinstance(va, (int, float)) and isinstance(vb, (int, float)):
            out[k] = va + (vb - va)*u
        elif va is None: out[k] = vb if u > 0 else (0 if isinstance(vb, (int, float)) else vb)
        elif vb is None: out[k] = va if u < 1 else (0 if isinstance(va, (int, float)) else va)
        else: out[k] = vb if u >= .5 else va
    return out

def soma(a, b):
    """soma camadas (ex.: respiração por cima da pose)."""
    out = dict(a)
    for k, vb in b.items():
        va = out.get(k)
        if isinstance(vb, dict): out[k] = soma(va or {}, vb)
        elif isinstance(vb, (int, float)) and isinstance(va, (int, float)): out[k] = va + vb
        elif va is None: out[k] = vb
    return out

EASE = {
    "lin": lambda u: u,
    "io": lambda u: u*u*(3 - 2*u),
    "out": lambda u: 1 - (1 - u)**3,          # golpe: sai rápido e freia no alvo
    "in": lambda u: u**3,
    "back": lambda u: 1 + 2.4*(u - 1)**3 + 1.4*(u - 1)**2,   # passa do ponto e volta (follow-through)
    "hold": lambda u: 0.0,
}

class Linha:
    """linha do tempo de poses: [(t, pose, ease_de_chegada)]; arrasto por grupo de articulação (overlap)."""
    ATRASO = {"cab_inc": .05, "cab_rol": .05}           # cabeça atrasa
    def __init__(self, chaves, atraso_braco=.035, atraso_mao=.06):
        self.k = sorted(chaves, key=lambda c: c[0]); self.ab = atraso_braco
    def _em(self, t):
        k = self.k
        if t <= k[0][0]: return k[0][1]
        for i in range(1, len(k)):
            if t <= k[i][0]:
                t0, p0 = k[i-1][0], k[i-1][1]; t1, p1, e = k[i][0], k[i][1], (k[i][2] if len(k[i]) > 2 else "io")
                u = (t - t0)/max(1e-6, t1 - t0)
                return mistura(p0, p1, EASE[e](u))
        return k[-1][1]
    LIDERA = ("pd", "pe", "giro", "avanco", "dy")          # cadeia cinética: pernas e quadril saem antes dos braços
    lidera = .035
    def __call__(self, t):
        base = self._em(t)
        if self.lidera:
            ant = self._em(t + self.lidera)
            for c in self.LIDERA:
                if c in ant: base[c] = ant[c]
        # overlap: o cotovelo chega um pouco depois do ombro
        for lado in ("d", "e"):
            if lado in base:
                atr = self._em(t - self.ab).get(lado, {})
                if "dobra" in atr: base[lado] = dict(base[lado], dobra=atr["dobra"])
        for c, a in self.ATRASO.items():
            v = self._em(t - a).get(c)
            if v is not None: base[c] = v
        return base

# ------------------------------------------------------------------ IDLE (respiração em onda)
def respiracao(t, k=1.0, fase=0.0):
    """camada aditiva. Inspira ~60% do ciclo, expira ~40% (mais rápido)."""
    per = 3.4; u = ((t + fase) % per)/per
    r = math.sin(u/.6*math.pi/2)**2 if u < .6 else math.cos((u - .6)/.4*math.pi/2)**2   # 0..1
    ombro = r*k
    return dict(dy=-2.2*ombro, sq=1 + .006*ombro,
                d=dict(lev=1.2*ombro, dobra=-1.5*ombro), e=dict(lev=1.2*ombro, dobra=-1.5*ombro),
                cab_rol=.8*math.sin(2*math.pi*(t + fase)/5.1))

# ------------------------------------------------------------------ CAMINHADA
def andar(t, amp=1.0, ciclo=.9, fase=0.0):
    """pose de caminhada (camada completa) + deslocamento por segundo. Um ciclo = 2 passos."""
    from . import boneco as BN
    ph = 2*math.pi*((t + fase)/ciclo)
    A = 26*amp
    def perna(f):
        fle = A*_s(f)                                       # +A: perna à frente (contato); −A: atrás (empurra)
        balanco = max(0.0, math.cos(f))                     # indo para a frente = perna livre
        dobra = 58*amp*balanco**1.6 + 10*amp*max(0.0, -math.cos(f))*max(0.0, _s(f + .6))**2   # passing + absorção (down)
        # pé: bico levanta no contato, calcanhar sobe ao empurrar
        pe = -14*amp*max(0.0, _s(f))**6 + 26*amp*max(0.0, -_s(f + .5))**4*(1 - balanco)
        return dict(fle=fle, dobra=dobra, pe=pe, lev=0)
    pd, pe = perna(ph), perna(ph + math.pi)
    # altura do quadril pela geometria (pé de apoio no chão) + bounce extra chibi
    L1, L2 = BN.L_PERNA
    def alt(p):
        a = math.radians(p["fle"]); b = math.radians(p["fle"] - p["dobra"])
        return L1*math.cos(a) + L2*math.cos(b)
    dy = (L1 + L2) - max(alt(pd), alt(pe))
    dy += 5*amp*max(0.0, math.cos(2*ph + .9))            # desce no ‘down’ (logo após o contato)
    dy -= 4*amp*max(0.0, -math.cos(2*ph + .9))           # sobe no ‘up’
    # braços opostos às pernas, com arrasto de ~2 quadros; o da frente dobra mais
    atr = 2/FPS/ciclo*2*math.pi
    bd = dict(lev=7, fle=-24*amp*_s(ph - atr), dobra=14 + 22*amp*max(0.0, -_s(ph - atr)), tor=8, mao="relaxada")
    be = dict(lev=7, fle=24*amp*_s(ph - atr), dobra=14 + 22*amp*max(0.0, _s(ph - atr)), tor=8, mao="relaxada")
    pose = dict(pd=pd, pe=pe, d=bd, e=be, dy=dy, giro=6*amp*_s(ph - atr), inc=4*amp,
                cab_inc=-2*amp*math.cos(2*ph + .3), cab_rol=2.2*amp*_s(ph - 2*atr))
    passo = 2*2*(L1 + L2)*math.sin(math.radians(A))*.92      # avanço por ciclo sem patinar
    return pose, passo/ciclo

# ------------------------------------------------------------------ LUTA (vista de lado)
GUARDA = dict(d=dict(lev=10, fle=32, dobra=122, tor=46, mao="punho"),     # mão de trás (direita) perto do queixo
              e=dict(lev=10, fle=44, dobra=104, tor=40, mao="punho"),     # mão da frente um pouco mais adiante
              pd=dict(fle=-15, dobra=24, pe=18), pe=dict(fle=16, dobra=22), inc=6, giro=-12, dy=8)
def guarda(t, k=1.0):
    """guarda com o ‘quique’ de boxeador (joelhos)."""
    q = abs(_s(t*2*math.pi*1.6))
    return soma(GUARDA, dict(dy=-7*q*k, pd=dict(dobra=6*q*k), pe=dict(dobra=6*q*k), d=dict(fle=2*q*k), e=dict(fle=2*q*k)))

JAB = soma(GUARDA, dict(e=dict(fle=86 - 44, dobra=4 - 104, tor=-40, lev=-6, est=.3), giro=10, inc=6))
DIRETO = soma(GUARDA, dict(d=dict(fle=88 - 32, dobra=4 - 122, tor=-46, lev=-4, est=.4), giro=46, inc=10, pd=dict(fle=10, dobra=-6), dy=-2))
DIRETO_ANT = soma(GUARDA, dict(giro=-14, inc=-2, d=dict(fle=-8, dobra=8), dy=4))    # antecipação curta do direto
ATINGIDO = soma(GUARDA, dict(inc=-16, giro=-20, d=dict(fle=-22, dobra=-50, mao="aberta"), e=dict(fle=-28, dobra=-60, mao="aberta"),
                              cab_inc=-7, pd=dict(fle=-6), dy=-4))
DEFESA = soma(GUARDA, dict(d=dict(fle=24, dobra=18, tor=10), e=dict(fle=16, dobra=26, tor=10), inc=-10, cab_inc=8, dy=4))

def jab(t0):
    """chaves de um jab começando em t0 (sem telegrafar): 3 quadros de ida, 2 segurando, 6 voltando."""
    f = 1/FPS
    return [(t0, GUARDA, "io"), (t0 + 3*f, JAB, "out"), (t0 + 5*f, JAB, "hold"), (t0 + 11*f, GUARDA, "io")]

def direto(t0):
    """direto (cruzado): antecipação de 4 quadros girando o tronco para trás, golpe com giro, hold, recuperação."""
    f = 1/FPS
    return [(t0, GUARDA, "io"), (t0 + 4*f, DIRETO_ANT, "io"), (t0 + 8*f, DIRETO, "out"), (t0 + 11*f, DIRETO, "hold"),
            (t0 + 20*f, GUARDA, "back")]
