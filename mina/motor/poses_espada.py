"""Biblioteca de poses de ESPADA (uma mão, estilo esgrima/sabre; vista de lado olhando para +z).
Referências: guarda com a ponta para o oponente, estocada com a perna da frente (lunge), cortes em arco limpo
(preparação → corte → follow-through), aparar curto (4–8 quadros), bloqueio alto com a lâmina na horizontal,
braço livre atrás para equilíbrio."""
from . import coreo as CO
from .poses_boxe import P

D = 470
LIVRE = dict(lev=34, fle=-34, dobra=70, tor=10, mao="aberta")              # braço livre atrás (equilíbrio)
PERNAS = dict(pd=dict(fle=-28, dobra=42, pe=24), pe=dict(fle=26, dobra=44))
def A(ang, lat=0.0): return dict(mao="d", ang=ang, lat=lat)

GUARDA = P(PERNAS, giro=-24, inc=8, cab_inc=4, e=LIVRE, d=dict(lev=10, fle=52, dobra=48, tor=10, mao="punho"), arma=A(22))
ESTOCADA_ANT = P(GUARDA, avanco=-10, giro=-30, inc=0, d=dict(lev=8, fle=40, dobra=90, tor=10, mao="punho"), arma=A(8))
ESTOCADA = P(GUARDA, avanco=30, giro=20, inc=12, d=dict(lev=4, fle=86, dobra=2, tor=0, mao="punho"), arma=A(0),
             pe=dict(fle=56, dobra=64, pe=-6), pd=dict(fle=-40, dobra=2, pe=30), e=dict(lev=20, fle=-60, dobra=10, mao="aberta"))
ALTO = P(GUARDA, avanco=-8, giro=-34, inc=-4, d=dict(lev=24, fle=150, dobra=40, tor=0, mao="punho"), arma=A(125))
DESCE = P(GUARDA, avanco=24, giro=30, inc=14, d=dict(lev=6, fle=48, dobra=8, tor=0, mao="punho"), arma=A(-35),
          pe=dict(fle=36, dobra=44), pd=dict(fle=-30, dobra=12, pe=26))
DESCE_FIM = P(DESCE, d=dict(lev=6, fle=10, dobra=10, tor=0, mao="punho"), arma=A(-70), inc=18)
BAIXO_ANT = P(GUARDA, avanco=-8, giro=-30, inc=8, d=dict(lev=10, fle=-30, dobra=20, tor=0, mao="punho"), arma=A(-150),
              pd=dict(fle=-24, dobra=48), pe=dict(fle=26, dobra=50))
SOBE = P(GUARDA, avanco=12, giro=26, inc=-6, d=dict(lev=10, fle=130, dobra=10, tor=0, mao="punho"), arma=A(72),
         pe=dict(fle=20, dobra=16), pd=dict(fle=-26, dobra=8, pe=24))
BLOQ_ALTO = P(GUARDA, avanco=-12, giro=0, inc=-6, d=dict(lev=12, fle=128, dobra=24, tor=20, mao="punho"), arma=A(150, 30),
              pd=dict(fle=-26, dobra=44), pe=dict(fle=22, dobra=46))
APARA = P(GUARDA, giro=-10, d=dict(lev=10, fle=56, dobra=70, tor=20, mao="punho"), arma=A(82))
APARA_FORA = P(GUARDA, giro=-26, d=dict(lev=24, fle=40, dobra=60, tor=40, mao="punho"), arma=A(108))
BLOQ_BAIXO = P(GUARDA, avanco=-6, giro=-6, inc=8, arma=A(-100), d=dict(lev=8, fle=20, dobra=40, tor=0, mao="punho"),
               pd=dict(fle=-24, dobra=44), pe=dict(fle=24, dobra=46))
RECUA = P(GUARDA, avanco=-24, inc=-10, arma=A(30), pd=dict(fle=-30, dobra=56), pe=dict(fle=30, dobra=10))
PULO = P(GUARDA, inc=-6, pd=dict(fle=-30, dobra=90), pe=dict(fle=40, dobra=100), pulo=110, arma=A(40),
         d=dict(lev=12, fle=70, dobra=40, tor=10, mao="punho"))
ATERRA = P(GUARDA, inc=12, arma=A(-20), pd=dict(fle=-26, dobra=74), pe=dict(fle=30, dobra=76))
DESARMADO = P(GUARDA, inc=-16, cab_inc=-10, giro=-30, d=dict(lev=30, fle=120, dobra=30, tor=0, mao="aberta"), arma=None,
              e=dict(lev=30, fle=40, dobra=40, mao="aberta"), pd=dict(fle=-30, dobra=20), pe=dict(fle=14, dobra=10))
RENDE = P(GUARDA, inc=-10, cab_inc=-6, giro=-10, arma=None, d=dict(lev=10, fle=74, dobra=84, tor=0, mao="aberta"),
          e=dict(lev=12, fle=90, dobra=70, tor=0, mao="aberta"), pd=dict(fle=-22, dobra=8), pe=dict(fle=12, dobra=8))
PONTA_GARGANTA = P(GUARDA, giro=10, inc=6, d=dict(lev=4, fle=84, dobra=6, tor=0, mao="punho"), arma=A(4),
                   pe=dict(fle=34, dobra=34), pd=dict(fle=-30, dobra=8, pe=24))

# giro com corte horizontal (braço aberto para o lado, lâmina para fora)
GIRO = P(GUARDA, giro=0, inc=6, d=dict(lev=80, fle=10, dobra=10, tor=0, mao="punho"), arma=A(-10, 70),
         e=dict(lev=40, fle=-10, dobra=40, mao="aberta"), pd=dict(fle=-20, dobra=36), pe=dict(fle=20, dobra=36))
CORTE_H = P(GUARDA, avanco=18, giro=30, inc=10, d=dict(lev=10, fle=80, dobra=6, tor=0, mao="punho"), arma=A(-14),
            pe=dict(fle=36, dobra=44), pd=dict(fle=-30, dobra=12, pe=26))
BATE = P(GUARDA, giro=-16, d=dict(lev=10, fle=60, dobra=30, tor=10, mao="punho"), arma=A(-8))
DESVIADO = P(GUARDA, giro=-30, inc=-4, d=dict(lev=20, fle=30, dobra=30, tor=10, mao="punho"), arma=A(-60))
PRESSIONA = P(DESCE, avanco=14, d=dict(lev=6, fle=80, dobra=30, tor=0, mao="punho"), arma=A(40), inc=16)
OMBRO_F = CO.assentar(dict(d=dict(lev=40, fle=40, dobra=140, tor=-40, mao="punho"), e=dict(lev=10, fle=6, dobra=30, mao="relaxada"),
                           arma=dict(mao="d", ang=100, lat=-50)))
SOBE_MEIO = P(GUARDA, giro=10, inc=2, d=dict(lev=8, fle=62, dobra=10, tor=0, mao="punho"), arma=A(-8),
              pe=dict(fle=26, dobra=30), pd=dict(fle=-26, dobra=14, pe=24))
DESCE_MEIO = P(GUARDA, giro=20, inc=10, d=dict(lev=6, fle=90, dobra=10, tor=0, mao="punho"), arma=A(30),
               pe=dict(fle=32, dobra=40), pd=dict(fle=-28, dobra=12, pe=24))
