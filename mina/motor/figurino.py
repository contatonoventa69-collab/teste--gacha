"""Mina V3 — figurinos/acessórios por gênero, desenhados no espaço local do corpo (400×806, pés em 200,806).
Cabeça: topo em y≈0–45, largura x≈80–320. Pescoço em y≈350.

    svg = vestir(["chapeu_cowboy", "bandana"], x, y, s, T=t, rot=r, flip=f)   # desenhar DEPOIS do corpo
"""
import math
from . import nucleo as N

def _hat(cor="#8A5A34", esc="#5E3A20", faixa="#2A1A12"):
    return (f'<g transform="translate(200,96)">'
            f'<path d="M-168 6 Q-150 -18 -96 -16 L96 -16 Q150 -18 168 6 Q120 26 0 24 Q-120 26 -168 6Z" fill="{cor}" stroke="{esc}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-92 -14 Q-96 -92 -44 -104 Q0 -86 44 -104 Q96 -92 92 -14Z" fill="{cor}" stroke="{esc}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-44 -104 Q0 -70 44 -104" fill="none" stroke="{esc}" stroke-width="4"/>'
            f'<path d="M-92 -34 Q0 -22 92 -34 L92 -14 Q0 -4 -92 -14Z" fill="{faixa}"/>'
            f'<path d="M-80 -60 Q-70 -90 -40 -96" stroke="#FFF" stroke-width="5" fill="none" opacity=".25" stroke-linecap="round"/></g>')

def _bandana(cor="#B8323A", esc="#7A1A22"):
    return (f'<path d="M150 338 Q200 356 250 338 L246 360 Q200 400 154 360Z" fill="{cor}" stroke="{esc}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M176 368 Q200 420 224 368" fill="{cor}" stroke="{esc}" stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFF" opacity=".8"/>' for x, y in ((180, 354), (200, 372), (220, 354), (200, 392))))

def _faixa(T, cor="#D8283A", esc="#8A1020", vira=0.0):
    """faixa na testa; as pontas do nó ficam SEMPRE atrás da cabeça (lado oposto ao olhar) e caem com o vento."""
    s = math.sin(T*9)*6
    pontas = (f'<path d="M300 126 Q340 {124 + s} 372 {150 + s*1.5} L362 {164 + s*1.5} Q334 {144 + s} 302 142Z" fill="{cor}" stroke="{esc}" stroke-width="4"/>'
              f'<path d="M302 132 Q332 {156 + s} 352 {196 + s*2} L340 {200 + s*2} Q324 {164 + s} 300 140Z" fill="{cor}" stroke="{esc}" stroke-width="4"/>')
    if vira > 0: pontas = f'<g transform="translate(400,0) scale(-1,1)">{pontas}</g>'
    return pontas + f'<path d="M86 118 Q200 96 314 118 L312 144 Q200 122 88 144Z" fill="{cor}" stroke="{esc}" stroke-width="4"/>'

def _estrela(cor="#E8B840", esc="#9A7010"):
    pts = " ".join(f"{240 + (16 if i % 2 == 0 else 7)*math.sin(i*math.pi/5):.1f},{440 - (16 if i % 2 == 0 else 7)*math.cos(i*math.pi/5):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{cor}" stroke="{esc}" stroke-width="2.5"/>'

def _rubor(k=1.0, vira=0.0):
    a = min(1, abs(vira))
    return "".join(f'<ellipse cx="{x + d*vira:.0f}" cy="296" rx="{22*w:.0f}" ry="9" fill="#FF6A8A" opacity="{.45*k:.2f}"/>'
                   for x, d, w in ((140, 40, 1 - .2*a), (260, 24, 1 - .5*a)))

ITENS = {"chapeu_cowboy": lambda T, **k: _hat(**k), "chapeu_preto": lambda T, **k: _hat("#2E2A2E", "#141014", "#7A1A22"),
         "bandana": lambda T, **k: _bandana(**k), "faixa": lambda T, **k: _faixa(T, **k), "estrela": lambda T, **k: _estrela(),
         "rubor": lambda T, k=1.0, **kw: _rubor(k, **kw)}

def vestir(itens, x, y, s, T=0.0, rot=0.0, flip=False, breath=True, sq=1.0, vira=0.0, **kw):
    """itens: lista de nomes ou (nome, dict). Mesma transformação do corpo (inclui respiração e o giro 'vira')."""
    sy = sq*N.respiro(T, x) if breath else sq
    corpo = ""
    for it in itens:
        nome, a = (it, {}) if isinstance(it, str) else it
        if nome in ("faixa", "rubor"): a = dict(a, vira=vira)
        peca = ITENS[nome](T, **a)
        if vira and nome in ("bandana", "estrela"):   # peças do tronco acompanham o corpo mais estreito
            peca = f'<g transform="translate(200,340) scale({N.V.estreita(vira):.3f},1) translate(-200,-340)">{peca}</g>'
        corpo += peca
    f = " translate(400,0) scale(-1,1)" if flip else ""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.4f},{s*sy:.4f}) translate(-200,-806){f}">{corpo}</g>'
