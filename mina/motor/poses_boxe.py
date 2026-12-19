"""Biblioteca de poses de BOXE (vista de lado; personagem olhando para +z). Referências: guarda alta, jab sem
telegrafar, direto com giro do quadril, gancho com cotovelo na altura do ombro, uppercut saindo de uma flexão
dos joelhos, gancho no fígado com o tronco abaixado; defesas: aparar (parry), cobrir (high guard), pêndulo (snap back)."""
from . import acoes as AC, coreo as CO

D = 330          # distância de trabalho entre os dois (pés a pés, unidades locais)

def P(base=None, **m):
    """mistura camadas (dicts aninhados somam/substituem) e põe os pés no chão."""
    p = {}
    for k, v in (base or {}).items(): p[k] = dict(v) if isinstance(v, dict) else v
    for k, v in m.items():
        if isinstance(v, dict) and isinstance(p.get(k), dict): p[k] = dict(p[k], **v)
        else: p[k] = v
    return CO.assentar(p)

def soco(p, chave, alvo, cot=None, est_max=.8, mao="punho"):
    lado = -1 if chave == "d" else 1
    corpo = {k: v for k, v in p.items() if not isinstance(v, dict)}
    av = p.get("avanco", 0.0); alvo = (alvo[0], alvo[1], alvo[2] - av)          # o quadril já avançou com o peso
    p = dict(p); p[chave] = CO.ik(lado, alvo, corpo, base=p.get(chave), cotovelo=cot, est_max=est_max, mao=mao)
    return p

PERNAS = dict(pd=dict(fle=-20, dobra=40, pe=22), pe=dict(fle=20, dobra=38))
# postura: joelhos flexionados, tronco um pouco à frente, queixo recolhido
G = P(AC.GUARDA, inc=8, cab_inc=6, **PERNAS)
G.pop("pulo", None)
G_BAIXA = P(G, pd=dict(fle=-18, dobra=44, pe=22), pe=dict(fle=22, dobra=44), inc=10)           # carregando (joelhos)

# ---------- ataques (Kenzo olhando para +z, oponente a D)
JAB = soco(P(G, giro=12, inc=10, avanco=16, pe=dict(fle=28, dobra=26), pd=dict(fle=-22, dobra=10, pe=16)), "e", (18, 286, D-118))
JAB_FINTA = soco(P(G, giro=4, inc=6), "e", (24, 300, 110))
DIR_ANT = P(G, giro=-18, inc=2, avanco=-10, d=dict(fle=24, dobra=128), pd=dict(fle=-20, dobra=52, pe=14), pe=dict(fle=20, dobra=30))
DIRETO = soco(P(G, giro=46, inc=14, avanco=30, pe=dict(fle=30, dobra=40), pd=dict(fle=-26, dobra=6, pe=36)), "d", (-4, 288, D-112))
GANCHO_ANT = P(G, giro=-28, inc=8, avanco=-4, e=dict(lev=40, fle=40, dobra=110, tor=60), pe=dict(fle=22, dobra=52), pd=dict(fle=-20, dobra=40, pe=20))
GANCHO = soco(P(G, giro=34, inc=10, avanco=10, pe=dict(fle=22, dobra=30, pe=-12), pd=dict(fle=-20, dobra=22, pe=26)), "e", (-30, 290, D-96),
              cot=(80, 300, 120))
UPPER_ANT = soco(P(G_BAIXA, giro=-24, inc=18, avanco=6, pd=dict(fle=-20, dobra=64, pe=24), pe=dict(fle=24, dobra=66)), "d", (-40, 470, 40))
UPPER = soco(P(G, giro=40, inc=-4, avanco=14, pe=dict(fle=16, dobra=8), pd=dict(fle=-24, dobra=0, pe=40), pulo=6), "d", (-6, 330, D-110),
             cot=(-40, 420, 90))
FIGADO_ANT = P(G_BAIXA, giro=-30, inc=12, avanco=8, pd=dict(fle=-24, dobra=60), pe=dict(fle=26, dobra=62))
FIGADO = soco(P(G_BAIXA, giro=26, inc=14, avanco=22, pd=dict(fle=-26, dobra=64), pe=dict(fle=30, dobra=66)), "e", (-14, 480, D-80), cot=(70, 480, 80))

# ---------- defesas e reações
APARA = soco(P(G, giro=-6), "d", (-30, 300, 118), mao="aberta")              # mão de trás bate o jab para baixo/fora
APARA_FIM = soco(P(G, giro=-10), "d", (-40, 360, 96), mao="aberta")
PENDULO = P(G, inc=-16, cab_inc=6, avanco=-24, pd=dict(fle=-24, dobra=58, pe=8), pe=dict(fle=26, dobra=8, pe=-8))       # snap back
COBRE = P(G, inc=4, cab_inc=10, avanco=-6, d=dict(lev=8, fle=40, dobra=140, tor=20), e=dict(lev=8, fle=46, dobra=136, tor=18),
          pd=dict(fle=-18, dobra=34), pe=dict(fle=18, dobra=30))
ATINGIDO_ROSTO = P(G, inc=-14, giro=-22, cab_inc=-12, avanco=-22, d=dict(fle=-6, dobra=60, mao="aberta"), e=dict(fle=4, dobra=40, mao="aberta"),
                   pd=dict(fle=-22, dobra=20), pe=dict(fle=10, dobra=12))
ATINGIDO_FIGADO = P(G_BAIXA, inc=16, giro=-10, cab_inc=10, avanco=-10, e=dict(lev=4, fle=30, dobra=118, tor=30, mao="aberta"),
                    d=dict(lev=6, fle=36, dobra=116, tor=40, mao="aberta"), pd=dict(fle=-16, dobra=66), pe=dict(fle=22, dobra=68))
ATINGIDO_UPPER = P(G, inc=-17, cab_inc=-16, giro=-8, avanco=-16, d=dict(lev=56, fle=-14, dobra=34, tor=0, mao="aberta"), e=dict(lev=64, fle=10, dobra=26, tor=0, mao="aberta"),
                   pd=dict(fle=-10, dobra=8, pe=-10), pe=dict(fle=16, dobra=4, pe=-14), pulo=10)
CAMBALEIA = P(G, inc=-12, cab_inc=-8, cab_rol=8, avanco=-26, d=dict(lev=20, fle=10, dobra=40, mao="aberta"), e=dict(lev=24, fle=20, dobra=40, mao="aberta"),
              pd=dict(fle=-30, dobra=30), pe=dict(fle=8, dobra=12))
DESEQUILIBRIO = P(G, inc=20, giro=36, cab_inc=4, avanco=30, pe=dict(fle=26, dobra=56), pd=dict(fle=-24, dobra=8, pe=34))                                    # depois de errar o gancho
VITORIA = P(G, inc=-4, giro=8, cab_inc=-8, d=dict(lev=14, fle=168, dobra=16, tor=0, mao="punho"),
            e=dict(lev=10, fle=30, dobra=100, tor=40, mao="punho"), pd=dict(fle=-8, dobra=6), pe=dict(fle=8, dobra=6))
RESPIRA = P(G, inc=14, cab_inc=6, d=dict(lev=10, fle=20, dobra=40, mao="punho"), e=dict(lev=10, fle=24, dobra=40, mao="punho"),
            pd=dict(fle=-10, dobra=22), pe=dict(fle=10, dobra=22))
