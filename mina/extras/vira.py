"""Mina V3 — personagem virado (3/4 e lado) sem redesenhar cada personagem.

vira = 0 → de frente;  0.35 → leve 3/4;  0.7 → 3/4 forte (lado, padrão chibi/gacha).
Positivo = olhando para a DIREITA da tela (sem flip). Com flip=True vira para a esquerda.

O que muda (como num turnaround de animação):
  * olhos, nariz, boca e blush deslizam para o lado do olhar; o olho de trás fica mais estreito;
  * o nariz passa a marcar a borda do rosto; a orelha de trás some e a da frente aparece;
  * tronco/quadril/pernas ficam mais estreitos (o corpo de perfil ocupa menos largura).
Não altera os arquivos originais da base: só envolve char() e eye() em tempo de execução.
"""
import re, sys
import chars as CH

VIRA = [0.0]
_char0 = CH.char
_G = _char0.__globals__
_BOCA0 = '<path d="M186 310 Q200 320 214 310 Q200 316 186 310Z" fill="#B44C5A" stroke="#9A3848" stroke-width="1.6" stroke-linejoin="round"/>'
_NARIZ = re.compile(r'(<path d="M202 292 Q205 296 201 298"[^>]*/>)')
_EAR = "M96 232 C80 228 78 252 84 266 C88 276 96 278 102 272Z"

def estreita(v): return 1 - .2*min(1.0, abs(v))      # largura do corpo virado

def _g(dx, inner, kx=1.0, cx=200):
    if kx == 1.0: return f'<g transform="translate({dx:.1f},0)">{inner}</g>'
    return f'<g transform="translate({cx+dx:.1f},0) scale({kx:.3f},1) translate({-cx},0)">{inner}</g>'

def char_v(C):
    v = VIRA[0]
    if abs(v) < 1e-3: return _char0(C)
    a = min(1.0, abs(v)); C = dict(C)
    C["mouth"] = _g(54*v, C.get("mouth", _BOCA0), 1 - .25*a, 200)
    C["face_extra"] = [_g(40*v, x) for x in C.get("face_extra", [])]
    bx, by = C.get("body_s") or (1, 1)
    C["body_s"] = (bx*estreita(v), by)
    fu = C.get("upper")
    if callable(fu): C["upper"] = lambda fu=fu: _g(9*v, fu(), 1 - .06*a, 200)   # detalhes do peito seguem o giro
    frente = C.get("front")
    # pernas mais juntas e pés apontando para o lado do olhar
    for chave, k, dx in (("lower", .86, 7), ("shoes", .86, 12)):
        f0 = C.get(chave)
        if callable(f0): C[chave] = (lambda f0=f0, k=k, dx=dx: _g(dx*v, f0(), 1 - (1 - k)*a, 200))
    # braço de trás vai para a camada de trás (atrás do tronco); o da frente fica na frente
    pose = C.get("pose")
    if pose and v > 0 and a > .2:
        b0, f0 = pose["back"], pose["front"]
        C["pose"] = dict(pose, back=lambda C_: _g(-10*v, f0(C_)), front=lambda C_: _g(6*v, b0(C_)))
    if C.get("ears") and a > .2:   # só a orelha do lado de trás da cabeça aparece
        C["ears"] = False
        ear = _EAR if v > 0 else CH.mirror(_EAR)
        sk, skl = C["sk"], C["skL"]
        C["behind"] = list(C.get("behind", [])) + [_g(18*v, CH.P(ear, sk, skl))]
    e0 = _G["eye"]
    def eye_v(cx, side, C_, k):
        o = e0(cx, side, C_, k)
        perto = (side < 0) == (v > 0)          # olho do lado de onde ele se afasta = o mais próximo da câmera
        dx = (46 if perto else 36)*v; kx = 1 - (.1 if perto else .5)*a
        return _g(dx, o, kx, cx)
    _G["eye"] = eye_v
    try: d, b = _char0(C)
    finally: _G["eye"] = e0
    if frente:   # franja acompanha o giro da cabeça
        def _fr(m):
            at = m.group(1)
            if ' transform="' in at: at = at.replace(' transform="', f' transform="translate({13*v:.1f},0) ', 1)
            else: at += f' transform="translate({13*v:.1f},0)"'
            return f'<path d="{frente}"{at}/>'
        b = re.sub(r'<path d="' + re.escape(frente) + r'"([^>]*?)/>', _fr, b)
    b = _NARIZ.sub(lambda m: _g(76*v, m.group(1)), b, count=1)
    b = b.replace('<ellipse cx="138" cy="292" rx="28"', f'<ellipse cx="{138+40*v:.0f}" cy="292" rx="{28*(1-.25*a):.0f}"')
    b = b.replace('<ellipse cx="262" cy="292" rx="28"', f'<ellipse cx="{262+24*v:.0f}" cy="292" rx="{28*(1-.5*a):.0f}"')
    return d, b

def install():
    """troca char() em todos os módulos da base que importaram a versão original."""
    for m in list(sys.modules.values()):
        try:
            if getattr(m, "char", None) is _char0: m.char = char_v
        except Exception: pass

_ROSTO = re.compile(r'd="(M(?:8|9)\d 200 C[^"]+)"')
_NUM = re.compile(r'(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)')
def rosto_virado(b, v):
    """leva o queixo para o lado do olhar (contorno do rosto em 3/4)."""
    if abs(v) < 1e-3: return b
    def mexe(m):
        def p(n):
            x, y = float(n.group(1)), float(n.group(2))
            w = max(0.0, (y - 250)/84)
            return f"{x + 26*v*w:.1f} {y}"
        return 'd="' + _NUM.sub(p, m.group(1)) + '"'
    return _ROSTO.sub(mexe, b)

_TXT = re.compile(r'<text x="(-?[\d.]+)"')
def texto_legivel(b):
    """com flip, devolve o texto da roupa para a leitura normal."""
    return re.sub(r'(<text x="(-?[\d.]+)"[^>]*>[^<]*</text>)',
                  lambda m: f'<g transform="translate({2*float(m.group(2)):.1f},0) scale(-1,1)">{m.group(1)}</g>', b)
