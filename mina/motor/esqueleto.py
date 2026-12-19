"""Mina V3 — esqueleto 3D leve projetado em 2D (braços e pernas chibi).

Por que 3D: num desenho de frente o cotovelo NÃO dobra para o lado — ele dobra para a frente (na direção da câmera),
e o antebraço aparece mais curto (escorço). Com os ângulos em 3D, a MESMA pose serve de frente, de lado e de costas.

Referências usadas (pesquisa):
  * braço chibi = forma simples, curta (chega na coxa), mão em ‘luva’ com polegar; dedos só ao apontar/segurar;
  * articulação 2D sem ‘bolinha’ no cotovelo: tubo contínuo com dobra arredondada (mantém o volume);
  * ordem de desenho por profundidade (braço de trás atrás do tronco).

Espaço do corpo (unidades da base 400×806): x → esquerda do PERSONAGEM (direita da tela de frente), y ↓, z → frente dele.
Vistas: 'frente' (tela x = x), 'lado' (olha p/ direita: tela x = z, profundidade = −x), 'costas' (tela x = −x, prof. = −z).
"""
import math

CX = 200.0
def _v(a, b): return (b[0]-a[0], b[1]-a[1], b[2]-a[2])
def _add(a, b, k=1.0): return (a[0]+b[0]*k, a[1]+b[1]*k, a[2]+b[2]*k)
def _dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def _cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def _norm(a):
    l = math.sqrt(_dot(a, a)) or 1.0; return (a[0]/l, a[1]/l, a[2]/l)
def _rodr(v, eixo, ang):
    """gira v em torno de eixo (unitário) por ang graus."""
    a = math.radians(ang); c, s = math.cos(a), math.sin(a); k = eixo
    kv = _cross(k, v); kd = _dot(k, v)
    return (v[0]*c+kv[0]*s+k[0]*kd*(1-c), v[1]*c+kv[1]*s+k[1]*kd*(1-c), v[2]*c+kv[2]*s+k[2]*kd*(1-c))
def _rot_y(p, c, ang):   # giro do tronco (em torno do eixo vertical que passa por c)
    a = math.radians(ang); x, z = p[0]-c[0], p[2]-c[2]
    return (c[0]+x*math.cos(a)+z*math.sin(a), p[1], c[2]-x*math.sin(a)+z*math.cos(a))
def _rot_x(p, c, ang):   # inclinação para a frente (em torno do eixo x que passa por c)
    a = math.radians(ang); y, z = p[1]-c[1], p[2]-c[2]
    return (p[0], c[1]+y*math.cos(a)-z*math.sin(a), c[2]+y*math.sin(a)+z*math.cos(a))

def proj(p, vista):
    """ponto 3D (x relativo ao centro) -> (tela_x, tela_y, profundidade)."""
    x, y, z = p
    if vista == "frente": return (CX + x, y, z)
    if vista == "lado":   return (CX + z, y, -x)
    return (CX - x, y, -z)

# ------------------------------------------------------------------ cadeias
def membro(ombro, L1, L2, lev, fle, dobra, tor, lado, quebra_para="frente", giro_tronco=0.0, base_giro=(0, 0, 0)):
    """ombro/quadril 3D, ângulos em graus. lado = +1 (esquerda do personagem, +x) ou −1.
    lev: abre para o lado; fle: leva para a frente (+) ou para trás (−); dobra: cotovelo/joelho (0 = reto);
    tor: gira o plano da dobra (positivo = para dentro). quebra_para 'frente' (cotovelo) ou 'tras' (joelho)."""
    u = (lado*math.sin(math.radians(lev)), math.cos(math.radians(lev))*math.cos(math.radians(fle)),
         math.cos(math.radians(lev))*math.sin(math.radians(fle)))
    u = _norm(u)
    ref = (0, 0, 1) if quebra_para == "frente" else (0, 0, -1)
    b = _add(ref, u, -_dot(ref, u))
    if _dot(b, b) < 1e-4: b = _add((0, -1, 0), u, -_dot((0, -1, 0), u))
    b = _norm(b)
    if tor: b = _rodr(b, u, -lado*tor)                       # positivo leva a dobra para o centro do corpo
    v = _norm(_add(_add((0, 0, 0), u, math.cos(math.radians(dobra))), b, math.sin(math.radians(dobra))))
    if giro_tronco:
        u = _rot_y(u, (0, 0, 0), giro_tronco); v = _rot_y(v, (0, 0, 0), giro_tronco); b = _rot_y(b, (0, 0, 0), giro_tronco)
    E = _add(ombro, u, L1); W = _add(E, v, L2)
    return ombro, E, W, v, b

# ------------------------------------------------------------------ desenho
LW = 2.2
def _fillet(pts, r):
    """caminho por pts com cantos arredondados (dobra macia, sem ‘bolinha’ de articulação)."""
    if len(pts) < 3: return f"M{pts[0][0]:.1f} {pts[0][1]:.1f} L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts)-1):
        a, c, b = pts[i-1], pts[i], pts[i+1]
        la = math.hypot(c[0]-a[0], c[1]-a[1]); lb = math.hypot(b[0]-c[0], b[1]-c[1])
        rr = min(r, .45*la, .45*lb)
        if la < 1e-3 or lb < 1e-3: d += f" L{c[0]:.1f} {c[1]:.1f}"; continue
        p1 = (c[0]-(c[0]-a[0])/la*rr, c[1]-(c[1]-a[1])/la*rr); p2 = (c[0]+(b[0]-c[0])/lb*rr, c[1]+(b[1]-c[1])/lb*rr)
        d += f" L{p1[0]:.1f} {p1[1]:.1f} Q{c[0]:.1f} {c[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"

LUZ = (.6, -.8)   # luz de cima/direita: sombra no lado de baixo/esquerdo do tubo
def tubo(pts, w, cores, r=None, cap="round"):
    """tubo chibi: contorno + sombra + cor base deslocada para a luz."""
    a, l, s = cores
    d = _fillet(pts, r if r is not None else w*.9)
    dx, dy = LUZ[0]*w*.16, LUZ[1]*w*.16
    return (f'<path d="{d}" fill="none" stroke="{l}" stroke-width="{w+2*LW:.1f}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w:.1f}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
            f'<path d="{d}" transform="translate({dx:.1f},{dy:.1f})" fill="none" stroke="{a}" stroke-width="{w*.66:.1f}" stroke-linecap="{cap}" stroke-linejoin="round"/>')


# ------------------------------------------------------------------ tubo com largura variável (perna que afina: coxa -> tornozelo)
def _suave(pts, it=3):
    """Chaikin: arredonda os cantos (joelho) mantendo as pontas."""
    for _ in range(it):
        q = [pts[0]]
        for a, b in zip(pts[:-1], pts[1:]):
            q += [(a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75)]
        q.append(pts[-1]); pts = q
    return pts

def _contorno(pts, w0, w1, dx=0.0, dy=0.0):
    """contorno fechado de um tubo que vai de largura w0 a w1, com pontas redondas."""
    P = _suave(pts)
    L = [0.0]
    for a, b in zip(P[:-1], P[1:]): L.append(L[-1] + math.hypot(b[0]-a[0], b[1]-a[1]))
    tot = L[-1] or 1
    esq, dir_ = [], []
    for i, p in enumerate(P):
        a = P[max(0, i-1)]; b = P[min(len(P)-1, i+1)]
        tx, ty = b[0]-a[0], b[1]-a[1]; tl = math.hypot(tx, ty) or 1; nx, ny = -ty/tl, tx/tl
        r = (w0 + (w1-w0)*L[i]/tot)/2
        esq.append((p[0]+nx*r+dx, p[1]+ny*r+dy)); dir_.append((p[0]-nx*r+dx, p[1]-ny*r+dy))
    def cap(i, r, sgn):
        p = P[i]; a_ = P[max(0, i-1)]; b_ = P[min(len(P)-1, i+1)]
        tx, ty = b_[0]-a_[0], b_[1]-a_[1]; tl = math.hypot(tx, ty) or 1; tx, ty = tx/tl, ty/tl; nx, ny = -ty, tx
        out = []
        for k in range(1, 12):
            th = math.pi*k/12
            out.append((p[0]+sgn*(nx*math.cos(th)+tx*math.sin(th))*r+dx, p[1]+sgn*(ny*math.cos(th)+ty*math.sin(th))*r+dy))
        return out
    pts_ = esq + cap(len(P)-1, w1/2, 1) + list(reversed(dir_)) + cap(0, w0/2, -1)
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts_) + "Z"

def tubo_afina(pts, w0, w1, cores):
    a, l, s = cores
    dx, dy = LUZ[0]*w0*.14, LUZ[1]*w0*.14
    return (f'<path d="{_contorno(pts, w0, w1)}" fill="{s}" stroke="{l}" stroke-width="{2*LW:.1f}" stroke-linejoin="round"/>'
            f'<path d="{_contorno(pts, w0*.64, w1*.64, dx, dy)}" fill="{a}"/>')

def _ate(pts, frac):
    """sub-caminho do início até a fração do comprimento total."""
    segs = [math.hypot(pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)]
    tot = sum(segs) or 1; alvo = tot*frac; out = [pts[0]]; acc = 0
    for i, sl in enumerate(segs):
        if acc + sl >= alvo:
            k = (alvo-acc)/(sl or 1); out.append((pts[i][0]+(pts[i+1][0]-pts[i][0])*k, pts[i][1]+(pts[i+1][1]-pts[i][1])*k)); return out
        out.append(pts[i+1]); acc += sl
    return out

# --- mãos (luva chibi). Espaço local: punho em (0,0), mão apontando para +y. lado_pol = +1 polegar à direita.
def mao(forma, pele, ang, esc=1.0, pol=1, frontal=False):
    ka, kl, ks = pele; o = ""
    def P(d, f=ka): return f'<path d="{d}" fill="{f}" stroke="{kl}" stroke-width="{LW/esc:.2f}" stroke-linejoin="round"/>'
    if frontal and forma in ("punho",):     # punho visto de frente (antebraço apontando para a câmera)
        o += P("M-15 -12 Q-17 -1 -14 10 Q0 17 14 10 Q17 -1 15 -12 Q0 -17 -15 -12Z")
        o += f'<path d="M-8 -6 L-8 4 M-1 -7 L-1 5 M6 -6 L6 4" stroke="{kl}" stroke-width="1.5" opacity=".55"/>'
        o += P(f"M{-16*pol} 2 Q{-6*pol} 12 {6*pol} 8", ks)
        return f'<g transform="scale({esc:.3f})">{o}</g>'
    if forma == "punho":
        o += P("M-13 -2 Q-15 12 -12 22 Q0 28 12 22 Q15 12 13 -2Z")
        o += f'<path d="M{-13*pol} 14 Q{-4*pol} 18 {4*pol} 12" stroke="{kl}" stroke-width="1.8" fill="none"/>'   # polegar por cima
        o += f'<path d="M-6 20 l0 4 M0 21 l0 4 M6 20 l0 4" stroke="{kl}" stroke-width="1.4" opacity=".55"/>'
    elif forma == "aberta":
        o += P("M-13 -2 Q-15 14 -13 26 Q0 34 13 26 Q15 14 13 -2Z")
        o += f'<path d="M-6 18 L-6 30 M0 19 L0 32 M6 18 L6 30" stroke="{kl}" stroke-width="1.6" stroke-linecap="round"/>'
        o += P(f"M{12*pol} 2 Q{26*pol} 6 {24*pol} 14 Q{20*pol} 18 {12*pol} 12Z")
    elif forma == "aponta":
        o += P("M-13 -2 Q-15 12 -12 22 Q0 28 12 22 Q15 12 13 -2Z")
        o += P("M-3 18 L-3 40 Q0 44 4 40 L4 18Z")
        o += f'<path d="M{-13*pol} 12 Q{-4*pol} 16 {2*pol} 10" stroke="{kl}" stroke-width="1.8" fill="none"/>'
    else:   # relaxada / segura: luva com polegar
        cur = 4 if forma == "segura" else 0
        o += P(f"M-13 -2 Q-15 14 -12 {26-cur} Q0 {33-cur} 12 {26-cur} Q15 14 13 -2Z")
        o += P(f"M{11*pol} 0 Q{20*pol} 6 {17*pol} 15 Q{13*pol} 19 {9*pol} 13Z")
        o += f'<path d="M-4 {22-cur} l0 6 M3 {22-cur} l0 6" stroke="{kl}" stroke-width="1.3" opacity=".45"/>'
    o += f'<path d="M-9 3 Q0 7 9 3" stroke="{ks}" stroke-width="3" fill="none" opacity=".4"/>'
    return f'<g transform="rotate({ang:.1f}) scale({esc:.3f})">{o}</g>'

def braco(chain, vista, pal, forma="relaxada", manga=1.0, larg=24):
    """desenha um braço projetado. chain = membro(...). Devolve (profundidade, svg, ponto_da_mao_tela)."""
    S, E, W, v, b = chain
    ps = [proj(p, vista) for p in (S, E, W)]
    pts = [(p[0], p[1]) for p in ps]
    sk = pal["pele"]; ma = pal["manga"]
    # comprimento projetado do antebraço -> escorço; mão ligeiramente maior quando vem para a câmera
    vp = proj(_add((0, 0, 0), v, 1), vista); vx, vy = vp[0]-CX, vp[1]; lv = math.hypot(vx, vy)
    prof_mao = ps[2][2]; esc = 1 + max(-.12, min(.18, prof_mao*.0028))
    o = ""
    if manga < 1: o += tubo(pts, larg-2, sk)
    mp = _ate(pts, min(1.0, manga)) if manga > 0 else None
    if mp and len(mp) > 1: o += tubo(mp, larg, ma)
    if manga >= .85 and pal.get("punho_manga"):   # punho da manga perto do pulso
        a, l = pal["punho_manga"]; cp = _ate(pts, .9); q = cp[-1]; p0 = cp[-2] if len(cp) > 1 else pts[0]
        dd = math.hypot(q[0]-p0[0], q[1]-p0[1]) or 1; ux, uy = (q[0]-p0[0])/dd, (q[1]-p0[1])/dd
        o += (f'<path d="M{q[0]-ux*5:.1f} {q[1]-uy*5:.1f} L{q[0]+ux*5:.1f} {q[1]+uy*5:.1f}" stroke="{l}" stroke-width="{larg+2*LW+2:.1f}" stroke-linecap="butt"/>'
              f'<path d="M{q[0]-ux*5+ux*LW:.1f} {q[1]-uy*5+uy*LW:.1f} L{q[0]+ux*5-ux*LW:.1f} {q[1]+uy*5-uy*LW:.1f}" stroke="{a}" stroke-width="{larg+2:.1f}" stroke-linecap="butt"/>')
    if pal.get("relogio") and pal["relogio"] == chain_lado(chain):   # acessório no pulso
        cp = _ate(pts, .82); q = cp[-1]
        o += f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="5.5" fill="#C8CCD4" stroke="#5A5E6A" stroke-width="1.6"/>'
    # mão
    frontal = lv < .35
    ang = math.degrees(math.atan2(vy, vx)) - 90 if not frontal else 0
    tp = proj(_add((0, 0, 0), b, 1), vista); bx, by = tp[0]-CX, tp[1]
    pol = 1 if (vx*by - vy*bx) < 0 else -1          # polegar no lado para onde o cotovelo ‘quebra’ (frente da mão)
    # a mão desce um pouco além do pulso, na direção do antebraço
    hx, hy = pts[2][0] + vx*4, pts[2][1] + vy*4
    o += f'<g transform="translate({hx:.1f},{hy:.1f})">{mao(forma, sk, ang, esc, pol, frontal)}</g>'
    prof = (ps[1][2] + ps[2][2])/2
    palma = (hx + vx*14*esc, hy + vy*14*esc)
    return prof, o, palma

def chain_lado(chain):
    return "e" if chain[0][0] > 0 else "d"

def perna(chain, vista, pal, larg=44, pe_ang=0.0, solto=False):
    """perna (calça) + tênis. Devolve (profundidade, svg, ponto_do_tornozelo_tela)."""
    H, K, A, v, b = chain
    ps = [proj(p, vista) for p in (H, K, A)]
    pts = [(p[0], p[1]) for p in ps]
    o = tubo_afina(pts, larg, larg*.78, pal["calca"])
    # tênis conforme a direção do pé na vista
    f3 = _rodr((0, 0, 1), (1, 0, 0), 0)
    fp = proj(f3, vista); fx = fp[0]-CX; fz = fp[2]
    ax, ay = pts[2]
    o += tenis(vista, fx, fz, ax, ay, pal["tenis"], pe_ang, solto)
    prof = (ps[1][2] + ps[2][2])/2
    return prof, o, (ax, ay)


# ------------------------------------------------------------------ tênis (redesenhado: arredondado, biqueira, sola com ‘rocker’)
def tenis(vista, fx, fz, ax, ay, cores, pe_ang=0.0, solto=False):
    ta, tl, ts = cores
    def P(d, f=ta, w=LW): return f'<path d="{d}" fill="{f}" stroke="{tl}" stroke-width="{w}" stroke-linejoin="round"/>'
    if abs(fx) > .5:   # perfil
        sx = 1 if fx > 0 else -1
        cab = ("M-24 -12 C-12 -18 6 -16 14 -10 C24 -2 38 6 48 13 C58 20 62 30 59 38 "
               "L-26 38 C-34 38 -37 28 -35 16 C-34 4 -31 -6 -24 -12Z")
        sola = "M-36 32 C-10 35 30 35 61 31 C62 40 57 47 47 47 L-27 47 C-35 47 -38 41 -36 32Z"
        g = P(cab) + P(sola, ts)
        g += f'<path d="M34 8 C44 12 54 20 58 30" stroke="{tl}" stroke-width="1.6" fill="none" opacity=".55"/>'           # biqueira
        g += f'<path d="M2 -6 L12 2 M8 -9 L18 -1 M14 -11 L24 -4" stroke="{tl}" stroke-width="2" stroke-linecap="round" opacity=".7"/>'   # cadarço
        g += f'<ellipse cx="-10" cy="-12" rx="14" ry="4" fill="#3A3E48" opacity=".75"/>'                             # boca do tênis
        g += f'<path d="M-30 20 Q-20 14 -12 22" stroke="{tl}" stroke-width="1.6" fill="none" opacity=".5"/>'
        # girar no tornozelo por pe_ang leva a bola do pé exatamente a 47+ext abaixo dele,
        # e o assentar já ergueu o tornozelo em ext: a ponta fica no chão e o calcanhar sobe.
        ang = pe_ang if not solto else max(pe_ang, 18)      # no ar, a ponta aponta um pouco para baixo
        tr = f"translate({ax:.1f},{ay:.1f}) scale({sx},1) rotate({ang:.1f})"
        return f'<g transform="{tr}">{g}</g>'
    a_ = math.radians(max(0.0, pe_ang)) if not solto else 0.0
    ext = 47*math.cos(a_) + 38*math.sin(a_) - 47          # calcanhar alto: o tênis desce até o chão
    ay += ext
    if fz > 0:      # bico para a câmera
        g = (P("M-19 -8 C-27 4 -28 24 -22 36 Q0 46 22 36 C28 24 27 4 19 -8 Q0 -14 -19 -8Z") +
             P("M-24 30 Q0 42 24 30 C25 35 24 39 21 41 Q0 50 -21 41 C-24 39 -25 35 -24 30Z", ts) +
             f'<path d="M-9 4 L9 4 M-9 11 L9 11 M-8 18 L8 18" stroke="{tl}" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>'
             f'<path d="M-14 24 Q0 30 14 24" stroke="{tl}" stroke-width="1.4" fill="none" opacity=".5"/>')
        return f'<g transform="translate({ax:.1f},{ay:.1f})">{g}</g>'
    g = (P("M-18 -6 C-25 8 -25 28 -20 40 Q0 48 20 40 C25 28 25 8 18 -6 Q0 -12 -18 -6Z") +
         P("M-22 32 Q0 41 22 32 C23 37 22 41 19 43 Q0 50 -19 43 C-22 41 -23 37 -22 32Z", ts) +
         f'<rect x="-6" y="4" width="12" height="16" rx="6" fill="{ts}"/>')
    return f'<g transform="translate({ax:.1f},{ay:.1f})">{g}</g>'

