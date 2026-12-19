"""Poses de DUELO DE MAGIA (vista de lado, olhando para +z). Base larga e baixa; mão que conjura aberta,
a outra equilibra; conjuração com antecipação (puxa para trás) → lançamento (empurra com o quadril)."""
from .poses_boxe import P
from . import poses_espada as PE

AB = "aberta"
PERNAS = dict(pd=dict(fle=-28, dobra=42, pe=22), pe=dict(fle=26, dobra=44))
BASE = P(PERNAS, giro=-14, inc=8, cab_inc=4,
         d=dict(lev=16, fle=46, dobra=74, tor=20, mao=AB), e=dict(lev=22, fle=24, dobra=70, tor=30, mao=AB))
CONJURA_ANT = P(BASE, giro=-36, inc=4, d=dict(lev=20, fle=-24, dobra=80, tor=10, mao=AB),
                pd=dict(fle=-24, dobra=56, pe=20), pe=dict(fle=24, dobra=58))
CONJURA = P(BASE, giro=26, inc=14, d=dict(lev=6, fle=86, dobra=4, tor=0, mao=AB), e=dict(lev=30, fle=-40, dobra=30, mao=AB),
            pe=dict(fle=44, dobra=56, pe=-4), pd=dict(fle=-38, dobra=10, pe=30))
DUAS = P(BASE, giro=4, inc=16, d=dict(lev=4, fle=84, dobra=6, tor=0, mao=AB), e=dict(lev=4, fle=80, dobra=12, tor=0, mao=AB),
         pe=dict(fle=46, dobra=58, pe=-4), pd=dict(fle=-40, dobra=12, pe=32))
DUAS_FORCA = P(DUAS, inc=22, cab_inc=10, pe=dict(fle=52, dobra=70), pd=dict(fle=-46, dobra=8, pe=36))
DUAS_CEDE = P(DUAS, inc=2, cab_inc=-6, pe=dict(fle=34, dobra=40), pd=dict(fle=-32, dobra=30, pe=20))
CEU_ANT = P(BASE, giro=-20, inc=20, cab_inc=8, d=dict(lev=10, fle=-36, dobra=90, tor=0, mao="punho"),
            e=dict(lev=20, fle=10, dobra=90, mao="punho"), pd=dict(fle=-28, dobra=76, pe=20), pe=dict(fle=28, dobra=78))
CEU = P(BASE, giro=10, inc=-10, cab_inc=-12, d=dict(lev=8, fle=168, dobra=6, tor=0, mao=AB), e=dict(lev=34, fle=-30, dobra=30, mao="punho"),
        pd=dict(fle=-26, dobra=16, pe=20), pe=dict(fle=24, dobra=18))
ESCUDO = P(BASE, giro=-4, inc=-8, cab_inc=10, d=dict(lev=18, fle=74, dobra=26, tor=20, mao=AB), e=dict(lev=14, fle=70, dobra=34, tor=20, mao=AB),
           pd=dict(fle=-34, dobra=56, pe=24), pe=dict(fle=24, dobra=50))
ESCUDO_CEDE = P(ESCUDO, inc=-20, cab_inc=-8, pd=dict(fle=-24, dobra=70, pe=16), pe=dict(fle=34, dobra=40))
REBATE_ANT = P(BASE, giro=-30, inc=2, d=dict(lev=40, fle=60, dobra=90, tor=-70, mao=AB))
REBATE = P(BASE, giro=30, inc=10, d=dict(lev=14, fle=70, dobra=20, tor=60, mao=AB), e=dict(lev=30, fle=-20, dobra=40, mao=AB))
ESQUIVA = P(BASE, inc=-22, cab_inc=-10, pd=dict(fle=-30, dobra=56, pe=20), pe=dict(fle=26, dobra=8),
            d=dict(lev=40, fle=20, dobra=60, mao=AB), e=dict(lev=50, fle=10, dobra=50, mao=AB))
CARREGA_PULO = P(BASE, inc=14, pd=dict(fle=-22, dobra=80), pe=dict(fle=28, dobra=82), d=dict(lev=20, fle=-30, dobra=60, mao=AB))
PULO = P(PE.PULO, arma=None, d=dict(lev=20, fle=40, dobra=80, tor=10, mao=AB), e=dict(lev=40, fle=-20, dobra=40, mao=AB))
PULO_LANCA = P(PULO, giro=24, inc=10, d=dict(lev=6, fle=80, dobra=4, tor=0, mao=AB))
ATERRA = P(PE.ATERRA, arma=None, d=dict(lev=30, fle=30, dobra=40, mao=AB), e=dict(lev=40, fle=-10, dobra=40, mao=AB))
ATINGIDO = P(BASE, giro=-24, inc=-26, cab_inc=-16, d=dict(lev=56, fle=-10, dobra=30, mao=AB), e=dict(lev=64, fle=10, dobra=30, mao=AB),
             pd=dict(fle=-34, dobra=30, pe=10), pe=dict(fle=30, dobra=10))
CAI = P(BASE, giro=-10, inc=34, cab_inc=14, d=dict(lev=10, fle=20, dobra=30, mao=AB), e=dict(lev=14, fle=40, dobra=50, mao=AB),
        pd=dict(fle=-10, dobra=110, pe=30), pe=dict(fle=50, dobra=100))
ALIVIO = P(BASE, giro=-6, inc=2, cab_inc=-4, d=dict(lev=10, fle=10, dobra=40, mao=AB), e=dict(lev=10, fle=6, dobra=30, mao=AB),
           pd=dict(fle=-18, dobra=20, pe=10), pe=dict(fle=16, dobra=18))
for _p in (PULO, PULO_LANCA, ATERRA): _p.pop("arma", None)

# ---------- invocação
INVOCA_ANT = P(BASE, giro=-10, inc=12, cab_inc=10, d=dict(lev=10, fle=60, dobra=124, tor=40, mao=AB), e=dict(lev=10, fle=56, dobra=120, tor=40, mao=AB),
               pd=dict(fle=-26, dobra=60, pe=20), pe=dict(fle=24, dobra=62))
INVOCA = P(BASE, giro=0, inc=-10, cab_inc=-14, d=dict(lev=34, fle=150, dobra=10, tor=0, mao=AB), e=dict(lev=44, fle=138, dobra=14, tor=0, mao=AB),
           pd=dict(fle=-24, dobra=24, pe=16), pe=dict(fle=24, dobra=26))
REGE = P(BASE, giro=10, inc=0, cab_inc=-4, d=dict(lev=14, fle=112, dobra=24, tor=10, mao=AB), e=dict(lev=40, fle=120, dobra=20, mao=AB))
SOCO_CHAO_ANT = P(BASE, giro=-24, inc=-6, cab_inc=-8, avanco=-10, d=dict(lev=14, fle=160, dobra=70, tor=0, mao="punho"),
                  e=dict(lev=30, fle=40, dobra=60, mao=AB), pd=dict(fle=-24, dobra=30, pe=16), pe=dict(fle=30, dobra=34))
SOCO_CHAO = P(BASE, giro=10, inc=42, cab_inc=10, avanco=24, d=dict(lev=4, fle=42, dobra=0, tor=0, mao="punho"),
              e=dict(lev=40, fle=-30, dobra=30, mao=AB), pd=dict(fle=-30, dobra=104, pe=34), pe=dict(fle=62, dobra=104))
COMANDA = P(BASE, giro=26, inc=10, avanco=20, d=dict(lev=6, fle=96, dobra=0, tor=0, mao=AB), e=dict(lev=34, fle=-30, dobra=30, mao="punho"),
            pe=dict(fle=40, dobra=50), pd=dict(fle=-34, dobra=12, pe=30))
GIRA = P(BASE, inc=-4, cab_inc=-8, d=dict(lev=82, fle=10, dobra=10, tor=0, mao=AB), e=dict(lev=82, fle=-10, dobra=10, tor=0, mao=AB),
         pd=dict(fle=-22, dobra=36, pe=10), pe=dict(fle=22, dobra=36))
LANCA_ANT = P(BASE, giro=-40, inc=-10, cab_inc=-6, avanco=-18, d=dict(lev=24, fle=176, dobra=56, tor=0, mao="punho"),
              e=dict(lev=10, fle=76, dobra=10, tor=0, mao=AB), pd=dict(fle=-30, dobra=60, pe=14), pe=dict(fle=30, dobra=22))
LANCA = P(BASE, giro=44, inc=12, cab_inc=4, avanco=20, d=dict(lev=6, fle=70, dobra=0, tor=0, mao=AB), e=dict(lev=40, fle=-40, dobra=30, mao="punho"),
          pe=dict(fle=36, dobra=46, pe=-6), pd=dict(fle=-36, dobra=8, pe=36))
VOANDO = P(BASE, inc=-30, cab_inc=-16, d=dict(lev=70, fle=40, dobra=40, mao=AB), e=dict(lev=76, fle=-20, dobra=40, mao=AB),
           pd=dict(fle=-30, dobra=70), pe=dict(fle=40, dobra=90), pulo=60)
SENTADO = P(BASE, giro=-6, inc=10, cab_inc=4, d=dict(lev=20, fle=-40, dobra=20, mao=AB), e=dict(lev=20, fle=-30, dobra=20, mao=AB),
            pd=dict(fle=70, dobra=80, pe=0), pe=dict(fle=60, dobra=70), pulo=0)
