"""Teste do estilo "traço grosso" (motor/traco.py): a mesma luta de espada (demos/luta_espada.py),
com os personagens e o cenário redesenhados. Coreografia, tempo, câmera e som não mudam.
Uso: python demos/luta_traco.py saida.mp4 | still T saida.png
"""
import sys, os
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); sys.path.insert(0, os.path.dirname(A))
import luta_espada as LE
from motor import render as R, traco as TR

LE.BN.boneco = TR.boneco                 # só o desenho muda; a geometria (mãos, lâminas) é a mesma
LE.BN.espada_solta = TR.espada_solta
# cabeças maiores que as do chibi: afasta um pouco os dois para não encostarem (as lâminas continuam se encontrando)
AFASTA = 45
_estado = LE.estado
def _estado2(ta):
    r = _estado(ta)
    (pk, xk, vk, fk), (pb, xb, vb, fb) = r["k"], r["b"]
    return dict(k=(pk, xk - AFASTA, vk, fk), b=(pb, xb + AFASTA, vb, fb))
LE.estado = _estado2
CEN = TR.cenario(LE.PES, laje=(-1500, 2600))

def plano(t):
    p = LE.plano(t)
    p.update(fundo=(80, 80, 80), chao=dict(y=LE.PES + 600, cor=(46, 46, 46)), fundo_svg=CEN,
             luz=None, grade="neutro", bloom=0, vinheta=.25, grao=.02, sombra_k=0)
    return p

FILME = R.Filme([(LE.DUR, plano)])

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    else:
        wav = sys.argv[1] + ".wav"; LE.som(wav); FILME.render(sys.argv[1], audio=wav)
