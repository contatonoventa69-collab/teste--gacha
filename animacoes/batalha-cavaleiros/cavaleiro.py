"""Cavaleiro animável no traço Mina V2.1 (base: Sir Lorenzo, pers_cav.py).

- corpo gerado SEM braços; os dois braços (braço V3 articulado) são desenhados uma vez, presos ao tronco;
- pernas próprias: base aberta (guarda), passada de frente (o pé que avança sobe e encurta) e agachamento;
- espada presa ao punho, com ângulo da lâmina controlado no espaço do corpo;
- "Cavaleiro Sombrio": a mesma armadura recolorida (aço escuro, sobreveste preta, capa roxa, elmo fechado,
  olhos acesos na fenda) para ter uma combinação de cores única.
Coordenadas do corpo: caixa 400×806, pés em (200, 806). O oponente fica sempre para +x (o rival é espelhado no mundo).
"""
import sys, os, math, re
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "..", "base-mina-v2.1", "original")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "helena-borboleta"), BASE, os.path.join(BASE, "animacao")]
import pers_n, pers_cav                       # registra Lorenzo (e o rig da base)
import braco_v3 as B3; B3.install()
import lshots as L
import pers_mina as PM
import armfix

# ---------------------------------------------------------------- paletas
RIVAL_MAP = {   # Lorenzo → Cavaleiro Sombrio
    "#B8C2D2": "#6E7688", "#3E4858": "#191C26", "#97A2B6": "#535B6E", "#F2F5FA": "#AEB4C4", "#C2CBDA": "#737B8E",
    "#7E8AA0": "#3C4254", "#F4F7FB": "#B4BACA", "#AEB8CA": "#666E82", "#C8D0DE": "#7C8498", "#D6DCE8": "#8A92A6",
    "#B4BED0": "#6A7286", "#6E7A90": "#30364A", "#7A8496": "#3E4456", "#2E3644": "#12141C", "#8A96AA": "#4C5468",
    "#1E6A4E": "#1E1C26", "#2A8A64": "#2E2A3A", "#0A2E20": "#08070C", "#165A40": "#16141C", "#4AB088": "#4A4458",
    "#8A1E2A": "#4A2A70", "#3A060E": "#160A26", "#5A0E18": "#2E1848",
    "#E8C048": "#A8AEC0", "#7A5A10": "#3A3E50", "#F2D27A": "#D0D4E0", "#B88A30": "#7A8094", "#FFF4C0": "#EEF0F8",
    "#4A2A14": "#1A1A22", "#1A0A04": "#050508", "#2A1608": "#0A0A10", "#C8303A": "#B04AE0",
}
_RX = re.compile("|".join(re.escape(k) for k in RIVAL_MAP), re.I)
def recolor(s): return _RX.sub(lambda m: RIVAL_MAP[m.group(0).upper()], s)

LOR = dict(sleeve=L.SLEEVES["lorenzo"][0], cuff=L.SLEEVES["lorenzo"][1], skin=pers_cav.GLV)
RIV = dict(sleeve=tuple(recolor(c) for c in LOR["sleeve"]), cuff=tuple(recolor(c) for c in LOR["cuff"]),
           skin=("#2A2A34", "#08080C", "#1C1C24"))
_omb, _cot = armfix.DECOR["#B8C2D2"]["l"]
armfix.DECOR[RIV["sleeve"][0]] = {s: (recolor(_omb), recolor(_cot)) for s in ("l", "r")}
KX, KY = L.BODY_S["lorenzo"]          # (1.08, 1.02): o tronco do Lorenzo é um pouco mais largo

SWORD = pers_cav.espada()
SWORD_R = recolor(SWORD)
SW_S = 0.56                            # escala da espada (lâmina ≈ 147 unidades do corpo, um braço de comprimento)
BLADE = 262*SW_S

def _bs(p):    # escala do tronco (body_s) aplicada a um ponto
    return (200+(p[0]-200)*KX, 340+(p[1]-340)*KY)

def norm(a):
    while a > 180: a -= 360
    while a < -180: a += 360
    return a

# ---------------------------------------------------------------- braço com espada
def sword_arm(a1, a2, phi, style, held_sword=True, curl=1.0, glow=0.0):
    """braço direito (o da espada). phi = ângulo da lâmina no espaço do corpo (0 = para o oponente, -90 = para cima).
    O punho gira para alinhar a mão com o cabo (limitado), o resto do ângulo fica na pegada."""
    phl = 180-phi                                   # o lado "r" é desenhado espelhado
    a3 = max(-75, min(75, norm(phl-(a1+a2))))
    rho = phl+90-(a1+a2+a3)
    sw = SWORD if style is LOR else SWORD_R
    g = ""
    if glow > 0.01:
        g = (f'<path d="M0 -36 L0 -262" stroke="#FFF6C8" stroke-width="{26*glow:.1f}" stroke-linecap="round" opacity="{0.55*glow:.2f}" filter="url(#glow)"/>'
             f'<path d="M0 -40 L0 -250" stroke="#FFFFFF" stroke-width="{8*glow:.1f}" stroke-linecap="round" opacity="{0.8*glow:.2f}"/>')
    held = (lambda F, ang: f'<g transform="translate({F[0]:.1f},{F[1]:.1f}) rotate({rho:.2f}) scale({SW_S})">{sw}{g}</g>') if held_sword else None
    B3.POSE["r"] = dict(a3=a3, curl=curl if held_sword else 0.3, spread=0.15 if held_sword else 0.6, thumb=0.9 if held_sword else 0.5)
    svg, p = B3.arm("r", a1, a2, style["sleeve"], style["cuff"], style["skin"], held)
    return svg, p

def free_arm(a1, a2, style, a3=-2, curl=0.6):
    B3.POSE["l"] = dict(a3=a3, curl=curl, spread=0.3, thumb=0.4)
    return B3.arm("l", a1, a2, style["sleeve"], style["cuff"], style["skin"])

def ik_r(target, bend=-1):
    return armfix.ik("r", target, bend)

# ---------------------------------------------------------------- pernas
def legs_layer(b, k, lift_l, lift_r, spread, crouch):
    """pernas recortadas abaixo do quadril. lift: 0..1 (o pé sobe e a perna encurta: joelho vindo para a câmera);
    spread: graus de abertura da base; crouch: 0..1 (agacha: pernas encolhem, pés ficam no chão)."""
    ys = 340+(566-340)*KY
    hipL, hipR = (200-22, ys), (200+22, ys)
    o = (f'<defs><clipPath id="{k}l"><rect x="-500" y="{ys-14}" width="700" height="1500"/></clipPath>'
         f'<clipPath id="{k}r"><rect x="200" y="{ys-14}" width="700" height="1500"/></clipPath></defs>')
    out = ""
    drop = (806-ys)*0.30*crouch                                           # o quadril desce quando agacha
    for side, lift, hip, sg in (("l", lift_l, hipL, 1), ("r", lift_r, hipR, -1)):
        sy = (1-0.30*lift)*(1-0.30*crouch)                                 # perna encurta: pé erguido / joelho dobrado
        rot = sg*(spread+10*crouch)
        tr = (f'translate(0,{drop:.1f}) rotate({rot:.2f} {hip[0]} {hip[1]}) '
              f'translate(0,{hip[1]}) scale(1,{sy:.3f}) translate(0,{-hip[1]})')
        out += f'<g transform="{tr}"><g clip-path="url(#{k}{side})">{b}</g></g>'
    return o+out, ys

# ---------------------------------------------------------------- o cavaleiro
def knight(P, style, T, k):
    """P: dict com expr, ra=(a1,a2), phi, la=(a1,a2), la3, lift_l, lift_r, spread, crouch, bob, sword(bool), glow, eyes(0..1).
    Devolve (svg no espaço do corpo, pontos úteis no espaço do corpo)."""
    kw = {"closed": True} if (style is LOR and L.blink(T)) else {}
    pose = dict(back=lambda C_: "", front=lambda C_: "")
    if style is LOR:
        d, b = PM.FN["lorenzo"](P["expr"], pose=pose, elmo="classico", **kw)
    else:
        d, b = PM.FN["lorenzo"]("determinado", pose=pose, elmo="fechado")
        d, b = recolor(d), recolor(b)
        e = P.get("eyes", 1.0)
        if e > 0.02:   # olhos acesos na fenda do elmo
            b += (f'<g opacity="{e:.2f}"><ellipse cx="158" cy="238" rx="26" ry="10" fill="#C06AFF" opacity="0.9" filter="url(#glow)"/>'
                  f'<ellipse cx="242" cy="238" rx="26" ry="10" fill="#C06AFF" opacity="0.9" filter="url(#glow)"/>'
                  '<path d="M146 238 Q158 233 170 238 Q158 242 146 238Z M230 238 Q242 233 254 238 Q242 242 230 238Z" fill="#F4DCFF"/></g>')
    L.DEFS.append(d)
    la, ra = P["la"], P["ra"]
    larm, _ = free_arm(la[0], la[1], style, P.get("la3", -2), P.get("lcurl", 0.6))
    rarm, palm = sword_arm(ra[0], ra[1], P["phi"], style, P.get("sword", True), glow=P.get("glow", 0.0))
    arms = f'<g transform="translate(200,340) scale({KX},{KY}) translate(-200,-340)">{larm}{rarm}</g>'
    legs, ys = legs_layer(b, k, P.get("lift_l", 0), P.get("lift_r", 0), P.get("spread", 0), P.get("crouch", 0))
    drop = (806-ys)*0.30*P.get("crouch", 0)                    # o tronco desce quando agacha
    up = (f'<defs><clipPath id="{k}u"><rect x="-500" y="-900" width="1400" height="{900+ys+2}"/></clipPath></defs>'
          f'<g transform="translate(0,{P.get("bob", 0)+drop:.2f})"><g clip-path="url(#{k}u)">{b}</g>{arms}</g>')
    svg = legs+up
    pal = _bs(palm); pal = (pal[0], pal[1]+P.get("bob", 0)+drop)
    a = math.radians(P["phi"])
    tip = (pal[0]+BLADE*KX*math.cos(a), pal[1]+BLADE*KY*math.sin(a))
    return svg, dict(palm=pal, tip=tip)

def place(svg, x, y, s, rot=0.0, flip=False, sy=1.0):
    f = -1 if flip else 1
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({s*f:.4f},{s*sy:.4f}) translate(-200,-806)">{svg}</g>'

def to_world(p, x, y, s, rot=0.0, flip=False, sy=1.0):
    f = -1 if flip else 1
    dx, dy = (p[0]-200)*s*f, (p[1]-806)*s*sy
    a = math.radians(rot)
    return (x+dx*math.cos(a)-dy*math.sin(a), y+dx*math.sin(a)+dy*math.cos(a))

def geom(P):
    """só a geometria (palma e ponta da lâmina, no espaço do corpo), sem desenhar o corpo: usada no rastro do golpe."""
    ra = P["ra"]
    _, palm = sword_arm(ra[0], ra[1], P["phi"], LOR, True)
    ys = 340+(566-340)*KY
    drop = (806-ys)*0.30*P.get("crouch", 0)
    pal = _bs(palm); pal = (pal[0], pal[1]+P.get("bob", 0)+drop)
    a = math.radians(P["phi"])
    return dict(palm=pal, tip=(pal[0]+BLADE*KX*math.cos(a), pal[1]+BLADE*KY*math.sin(a)))
