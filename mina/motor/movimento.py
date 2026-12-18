"""Mina V3 — movimento fluido (@PrincipiosDeMovimento).

Em vez de pular de pose em pose, cada articulação SEGUE a pose-alvo com uma mola amortecida:
  * ombro mais rápido, cotovelo um pouco depois, mão por último → ação sobreposta (overlap);
  * molas levemente sub-amortecidas → follow-through e assentamento natural;
  * golpes usam molas mais duras (estalo rápido) e voltam com molas macias.
Tudo é determinístico: a mola é integrada do instante 0 até t a cada quadro.

    anim = Atuacao(chaves=[(0, "guarda"), (1.2, "jab_d", "rapido"), (1.5, "guarda")])
    kw = anim(t)      # -> dict(ar=..., al=..., front_arm=..., mao_r=..., mao_l=...)
"""
import math
from . import nucleo as N

# pose = {lado: (ombro, cotovelo, mão)}. 'r' = braço que aparece à DIREITA da tela (sem espelhar).
POSES = {
    "repouso":   {"r": (5, -8, "relaxada"), "l": (5, -8, "relaxada")},
    "guarda":    {"r": (18, -150, "punho"), "l": (18, -150, "punho"), "frente": "both"},
    "guarda_alta": {"r": (28, -158, "punho"), "l": (28, -158, "punho"), "frente": "both"},
    "jab_d":     {"r": (112, -4, "punho"), "l": (18, -150, "punho"), "frente": "both"},      # soco reto com o braço da direita
    "jab_e":     {"r": (18, -150, "punho"), "l": (112, -4, "punho"), "frente": "both"},
    "recolhe_d": {"r": (40, -110, "punho"), "l": (18, -150, "punho"), "frente": "both"},     # antecipação: puxa o braço antes
    "defesa":    {"r": (30, -160, "punho"), "l": (30, -160, "punho"), "frente": "both"},     # antebraços cobrindo o rosto
    "atingido":  {"r": (60, -40, "aberta"), "l": (55, -35, "aberta")},
    "bracos_cima": {"r": (160, -12, "aberta"), "l": (160, -12, "aberta")},
    "comemora_d": {"r": (165, -8, "punho"), "l": (18, -150, "punho"), "frente": "l"},
    "oferece_d": {"r": (72, -28, "segura"), "l": (5, -8, "relaxada")},
    "aponta_d":  {"r": (88, -2, "segura"), "l": (8, -12, "relaxada")},
    "mao_peito_e": {"r": (5, -8, "relaxada"), "l": (22, -150, "aberta"), "frente": "l"},
    "maos_peito": {"r": (22, -150, "aberta"), "l": (22, -150, "aberta"), "frente": "both"},
    "celular_d": {"r": (20, -140, "segura"), "l": (5, -8, "relaxada"), "frente": "r"},
}
# (frequência Hz, amortecimento) por estilo de transição; cotovelo e mão atrasam um pouco
MOLAS = {"normal": (3.2, .62), "rapido": (9.0, .55), "macio": (2.0, .8), "estalo": (12.0, .5)}
ATRASO = {"ombro": 1.0, "cotovelo": .78, "mao": .6}

def _mola_1d(alvos, t, dt=1/240):
    """alvos: lista ordenada [(t0, valor, estilo)]. Integra uma mola de 2ª ordem até t."""
    x = alvos[0][1]; v = 0.0; i = 0; tt = 0.0
    while tt < t:
        while i + 1 < len(alvos) and tt >= alvos[i + 1][0]: i += 1
        tgt, est = alvos[i][1], alvos[i][2]
        f, z = est; w = 2*math.pi*f
        a = w*w*(tgt - x) - 2*z*w*v
        v += a*dt; x += v*dt; tt += dt
    return x

class Atuacao:
    """chaves: [(t, pose, estilo='normal')]. Pode passar pose como dict no lugar do nome."""
    def __init__(self, chaves):
        self.k = [(c[0], POSES[c[1]] if isinstance(c[1], str) else c[1], c[2] if len(c) > 2 else "normal") for c in chaves]
        self.cache = {}
    def _canal(self, lado, j, parte):
        key = (lado, j, parte)
        if key not in self.cache:
            al = []
            for t0, p, est in self.k:
                f, z = MOLAS[est]; al.append((t0, p[lado][j], (f*ATRASO[parte], z)))
            self.cache[key] = al
        return self.cache[key]
    def __call__(self, t):
        out = {}
        for lado in ("r", "l"):
            a1 = _mola_1d(self._canal(lado, 0, "ombro"), t)
            a2 = _mola_1d(self._canal(lado, 1, "cotovelo"), t)
            out["a" + lado] = (a1, a2)
        # mão e braço da frente: trocam no meio da transição
        cur = self.k[0]
        for c in self.k:
            if c[0] <= t - .04: cur = c
        p = cur[1]
        out["mao_r"], out["mao_l"] = p["r"][2], p["l"][2]
        out["frente"] = p.get("frente")
        return out

def aplicar(anim_kw):
    """converte a saída de Atuacao em kwargs de fig() e ajusta a forma das mãos."""
    N.B4.POSE["r"] = dict(mao=anim_kw["mao_r"]); N.B4.POSE["l"] = dict(mao=anim_kw["mao_l"])
    kw = dict(ar=anim_kw["ar"], al=anim_kw["al"])
    if anim_kw.get("frente"): kw["front_arm"] = anim_kw["frente"]
    return kw

def corpo(chaves, t, estilo=(2.6, .65)):
    """canal de corpo (x, inclinação, squash...) com mola: chaves [(t, valor)]."""
    return _mola_1d([(c[0], c[1], c[2] if len(c) > 2 else estilo) for c in chaves], t)
