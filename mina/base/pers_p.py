"""História 4 — o homem (traço Mina v2 com contorno forte), os pombos e objetos."""
import sys, math
sys.path.insert(0, "/home/claude/batatas"); sys.path.insert(0, "/home/claude/relogio")
from pers_mina import *          # figure/held/at, EXPR, char, P, clip, sh, mirror, MTORSO, PANTS, short_front, _sneakers, pose_for, run_art...
from pers_mina import EXPR as _E
from personagens_r import _sneakers
from pers_mina import FN, SLEEVES
import toon as TN

# contorno preto forte em volta da silhueta inteira (dilata o alfa e põe preto atrás)
def outline_filter(fid="olf", r=5):
    return (f'<filter id="{fid}" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="{r}" result="d"/>'
            f'<feFlood flood-color="#111111"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')

# ---------------------------------------------------------------- O HOMEM (Seu Valdir)
VS = ("#F2C6A2", "#9A6A4C", "#DEA684")
def valdir(expr="sorriso", costume=False, **kw):
    GA, GB, GL = "#3AA86A", "#24804C", "#0C3A1E"
    def upper():
        T = MTORSO
        o = P(T, GA, GL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", GB, 0.7))
        o += P("M174 360 L200 384 L226 360 L216 354 L200 370 L184 354Z", "#F4F4EC", "#6A6A60", 1.6)   # gola polo
        o += P("M194 372 L206 372 L206 420 L194 420Z", "#2E9A5C", GL, 1.2)+"".join(f'<circle cx="200" cy="{y}" r="2.6" fill="#F4F4EC"/>' for y in (386, 404))
        o += P("M222 400 L246 400 L246 412 L222 412Z", "#F2C840", "#7A5A00", 1)   # bordado
        o += P("M146 486 L254 486 L254 500 L146 500Z", "#5A3A22", "#2A1608", 1.6)+'<rect x="192" y="487" width="16" height="12" fill="#C8B060" stroke="#5A4A10" stroke-width="1"/>'
        return o
    def lower():
        return P(PANTS, "#7A5A3A", "#3A2412")+clip(PANTS, sh("M140 496 L178 496 L174 780 L140 780Z", "#5E4428"))
    front = short_front([(98, 226), (110, 180), (130, 206), (146, 160), (168, 196), (190, 150), (212, 192), (232, 156), (254, 196), (274, 168), (302, 226)])
    mustache = ('<path d="M168 300 Q184 286 200 296 Q216 286 232 300 Q226 312 212 308 Q204 304 200 306 Q196 304 188 308 Q174 312 168 300Z" fill="#3A2414" stroke="#1A0E06" stroke-width="1.6"/>')
    C = dict(sk=VS[0], skL=VS[1], skS=VS[2], hairL="#2A1A0E", hairS="#4A3020", hairg=("#6A4A2E", "#3A2414", "#5A3C24"),
             irisg=("#1A100A", "#4A3A22", "#8A7A46"), iris=("#140A04",), blush="#E89A86", browc="#2A1A0E", brow_w=4.6,
             lash_t=0.4, flick=0.2, lashc="#1A100A", eye_s=0.86, ears=True, front=front, legs="pants",
             upper=upper, lower=lower, shoes=lambda: _sneakers("#3A2A20", "#1A0E06", "#5A4636"), sleeve=(GA, GL, GB), cuff=(GB, GL), body_s=(1.06, 0.9),
             face_extra=[mustache], back_extra=[P("M92 214 Q84 150 112 112 L130 146 Q108 176 110 216Z", "HAIR", "#2A1A0E"), P(mirror("M92 214 Q84 150 112 112 L130 146 Q108 176 110 216Z"), "HAIR", "#2A1A0E")])
    C = apply_expr(C, expr, kw)
    if costume:   # fantasia completa de falcão com máscara
        FA, FB, FL = "#8A5A2A", "#6A4018", "#2A1608"
        def fupper():
            T = MTORSO
            o = P(T, FA, FL)+clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", FB, 0.8))
            bib = "M164 362 Q200 352 236 362 Q246 430 230 490 Q200 506 170 490 Q154 430 164 362Z"
            o += P(bib, "#F4E6C8", "#8A6A3A", 2)
            o += "".join(f'<path d="M{x} {y} q6 8 0 14 q-6 -6 0 -14Z" fill="#6A4018"/>' for x, y in ((186, 392), (212, 400), (196, 424), (222, 438), (182, 452), (206, 466), (190, 484), (216, 482)))
            for i in range(4):   # penas nas laterais
                y = 380+i*28
                o += f'<path d="M138 {y} q-16 14 -4 26 q8 -12 18 -14Z" fill="{FB}" stroke="{FL}" stroke-width="1.4"/><path d="M262 {y} q16 14 4 26 q-8 -12 -18 -14Z" fill="{FB}" stroke="{FL}" stroke-width="1.4"/>'
            o += P("M146 486 L254 486 L254 500 L146 500Z", "#C89A30", FL, 1.6)
            return o
        C["upper"] = fupper
        C["sleeve"] = (FA, FL, FB); C["cuff"] = ("#F2C030", FL)
        hood = ('<path d="M76 210 C56 70 140 6 204 6 C276 6 350 70 326 210 L306 176 C300 100 256 60 202 60 C148 60 104 100 98 176Z" fill="#8A5A2A" stroke="#2A1608" stroke-width="3.4"/>'
                + "".join(f'<path d="M{x} {y} q14 -22 30 -6 q-12 2 -14 14Z" fill="#A87A44" stroke="#2A1608" stroke-width="2"/>' for x, y in ((110, 120), (150, 70), (196, 52), (244, 64), (284, 110), (300, 160), (94, 166)))
                + '<path d="M170 10 C176 -30 196 -44 206 -50 C204 -26 214 -10 226 8Z" fill="#F4E6C8" stroke="#2A1608" stroke-width="3"/>'
                + '<path d="M184 4 C190 -20 200 -28 204 -34" stroke="#C8A060" stroke-width="3" fill="none"/>')
        mask = ('<path fill-rule="evenodd" d="M86 226 Q120 196 200 214 Q280 196 314 226 Q318 262 296 288 Q250 300 214 284 L200 290 L186 284 Q150 300 104 288 Q82 262 86 226Z '
                'M112 254 Q150 222 186 254 Q150 282 112 254Z M214 254 Q250 222 288 254 Q250 282 214 254Z" fill="#4A2A10" stroke="#111" stroke-width="3.6"/>'
                '<path d="M96 232 Q120 210 170 214 M304 232 Q280 210 230 214" stroke="#F2C030" stroke-width="5" fill="none" stroke-linecap="round"/>'
                '<path d="M86 230 L60 214 L80 244Z M314 230 L340 214 L320 244Z" fill="#4A2A10" stroke="#111" stroke-width="3"/>'
                '<path d="M178 262 Q200 250 222 262 L218 296 Q210 318 196 326 Q204 308 200 300 Q190 292 182 296Z" fill="#F2C030" stroke="#111" stroke-width="3.4"/>'
                '<path d="M186 272 Q200 266 212 272" stroke="#FFE27A" stroke-width="4" fill="none"/>')
        C["top_extra"] = [hood]+list(C.get("top_extra", []))
        C["face_extra"] = [x for x in C.get("face_extra", []) if "M168 300" not in x]+[mask, mustache]
        tail = ('<path d="M150 470 L110 600 L150 580 L170 620 L200 580 L230 620 L250 580 L290 600 L250 470Z" fill="#6A4018" stroke="#2A1608" stroke-width="3"/>'
                '<path d="M150 590 L170 520 M200 590 L200 520 M250 590 L230 520" stroke="#F4E6C8" stroke-width="4"/>')
        wing = ('<path d="M132 384 C60 400 30 470 34 560 L60 540 L64 576 L90 548 L100 580 L118 540 L130 560 C120 500 130 440 146 420Z" fill="#6A4018" stroke="#2A1608" stroke-width="3"/>'
                '<path d="M60 520 L90 450 M86 530 L108 460 M110 528 L124 470" stroke="#A87A44" stroke-width="4"/>')
        C["back_extra"] = list(C.get("back_extra", []))+[tail, wing, f'<g transform="translate(400,0) scale(-1,1)">{wing}</g>']
        C["shoes"] = lambda: ('<path d="M146 770 L182 770 L186 800 L140 804Z M218 770 L254 770 L260 804 L214 800Z" fill="#F2C030" stroke="#2A1608" stroke-width="3"/>'
                              '<path d="M140 804 l-10 10 M156 806 l-4 14 M174 806 l2 14 M214 800 l-2 14 M232 804 l4 14 M250 806 l10 12" stroke="#2A1608" stroke-width="5" stroke-linecap="round"/>')
    return char(C)
FN["valdir"] = valdir
FN["falcao"] = lambda e, **k: valdir(e, costume=True, **k)
SLEEVES["valdir"] = (("#3AA86A", "#0C3A1E", "#24804C"), ("#24804C", "#0C3A1E"), VS)
SLEEVES["falcao"] = (("#8A5A2A", "#2A1608", "#6A4018"), ("#F2C030", "#2A1608"), VS)
EXPR.update({
    "indignado": {"lid": 2, "brow_tilt": -12, "brow_dy": 6, "pup": 0.24, "iris_s": 0.78, "mouth": '<path d="M184 314 Q200 304 216 314 Q212 326 200 326 Q188 326 184 314Z" fill="#5A1A1A" stroke="#3A0A0A" stroke-width="2"/>'},
    "derrotado": {"lid": 14, "brow_tilt": 8, "brow_dy": 4, "pup": 0.7, "mouth": '<path d="M186 318 Q200 310 214 318" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'},
    "engole": {"lid": 0, "brow_tilt": 10, "brow_dy": -6, "pup": 0.3, "iris_s": 0.74, "marks": ["sweat2"], "mouth": '<path d="M188 314 Q194 308 200 314 Q206 320 212 314" stroke="#7A3A30" stroke-width="2.6" fill="none" stroke-linecap="round"/>'},
})

# ---------------------------------------------------------------- POMBO
PG_BODY, PG_D, PG_L = "#9AA2B4", "#6E7690", "#1A1E2A"
def pombo(expr="normal", t=0.0, look=0.0, peck=0.0, wing=0.0, sign=None, glasses=False, warrior=False, beak_open=0.0, s=1.0, hold=None):
    """pombo de perfil (virado para a direita), pés em (0,0), altura ~260."""
    bob = 4*math.sin(t*6)
    o = f'<g transform="scale({s})">'
    # sombra
    o += '<ellipse cx="0" cy="0" rx="70" ry="10" fill="#000" opacity="0.18"/>'
    # pés
    for dx in (-18, 14):
        o += f'<path d="M{dx} -40 L{dx-4} -4 M{dx-4} -4 L{dx-24} 0 M{dx-4} -4 L{dx+16} 0 M{dx-4} -4 L{dx-2} 4" stroke="#E87A7A" stroke-width="7" stroke-linecap="round" fill="none"/>'
    # cauda
    o += f'<path d="M-70 -70 L-140 -50 L-128 -80 Z" fill="{PG_D}" stroke="{PG_L}" stroke-width="5" stroke-linejoin="round"/><path d="M-120 -54 L-136 -52" stroke="#3A4052" stroke-width="6"/>'
    # corpo
    o += f'<path d="M-90 -64 C-90 -120 -30 -150 20 -140 C70 -130 86 -90 74 -60 C60 -30 -40 -26 -90 -64Z" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<path d="M-40 -40 C0 -34 50 -40 70 -60" stroke="#C8CEDA" stroke-width="8" fill="none" opacity="0.6"/>'
    if warrior:   # capa
        o += f'<path d="M30 -130 C-40 -150 -150 -110 -160 -20 L-60 -40 Z" fill="#C8202A" stroke="{PG_L}" stroke-width="5"/>'
    if warrior:   # armadura
        o += f'<path d="M-70 -70 C-60 -118 10 -136 50 -120 C76 -96 70 -66 50 -52 C10 -40 -40 -42 -70 -70Z" fill="#B8BEC8" stroke="{PG_L}" stroke-width="5"/>'
        o += "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#E8C040" stroke="{PG_L}" stroke-width="1.5"/>' for x, y in ((-40, -90), (0, -110), (30, -80), (-10, -70)))
        o += f'<path d="M-50 -110 L60 -80" stroke="#C8202A" stroke-width="12"/>'
    # asa
    wa = -38*wing
    o += f'<g transform="rotate({wa:.1f} -10 -110)"><path d="M-70 -86 C-60 -130 10 -136 40 -112 C20 -96 -10 -70 -70 -86Z" fill="#7E869C" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<path d="M-50 -98 L0 -112 M-46 -88 L10 -100" stroke="#3A4052" stroke-width="6" stroke-linecap="round"/></g>'
    if warrior:   # espada erguida
        o += f'<g transform="rotate({-30+10*math.sin(t*4):.0f} 40 -90)"><rect x="34" y="-200" width="14" height="110" rx="3" fill="#E8ECF4" stroke="{PG_L}" stroke-width="4"/><rect x="20" y="-94" width="42" height="12" fill="#E8C040" stroke="{PG_L}" stroke-width="4"/><rect x="36" y="-82" width="10" height="26" fill="#5A3A1A" stroke="{PG_L}" stroke-width="3"/></g>'
    # pescoço iridescente + cabeça
    hx, hy = 52, -168+bob-30*peck
    o += f'<path d="M14 -126 C30 -156 {hx-20} {hy+20} {hx} {hy} C{hx+30} {hy+10} 70 -110 54 -96 Z" fill="#5AA88A" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<path d="M24 -126 C36 -146 {hx-10} {hy+30} {hx+4} {hy+24}" stroke="#9A6AC8" stroke-width="10" fill="none" opacity="0.7"/>'
    g = f'<g transform="translate({hx},{hy}) rotate({-10*look+40*peck:.1f})">'
    g += f'<circle cx="0" cy="0" r="40" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="5"/>'
    # bico
    bo = 14*beak_open
    g += f'<path d="M30 -8 L70 {2-bo/2:.0f} L32 6Z" fill="#3A3440" stroke="{PG_L}" stroke-width="4" stroke-linejoin="round"/>'
    if bo > 1: g += f'<path d="M32 8 L64 {10+bo:.0f} L30 16Z" fill="#3A3440" stroke="{PG_L}" stroke-width="4" stroke-linejoin="round"/><path d="M34 8 L56 {11+bo*0.6:.0f}" stroke="#C83A4A" stroke-width="4"/>'
    g += f'<path d="M28 -14 Q40 -18 42 -8" fill="#E8E6F0" stroke="{PG_L}" stroke-width="3"/>'
    # olho com expressão
    E = {"normal": (0, 0, 1.0), "bravo": (-24, 0, 0.8), "malandro": (-10, 1, 0.6), "assustado": (18, 0, 1.25), "feliz": (10, 2, 1.0), "serio": (-12, 0, 0.85)}[expr]
    ang, kind, es = E
    g += f'<circle cx="8" cy="-8" r="{15*es:.1f}" fill="#F28A2A" stroke="{PG_L}" stroke-width="4"/><circle cx="10" cy="-8" r="{7*es:.1f}" fill="#111"/><circle cx="13" cy="-11" r="2.5" fill="#FFF"/>'
    if kind == 1: g += f'<path d="M-10 -16 Q8 -10 26 -16 L26 -26 L-10 -26Z" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="3"/>'
    if kind == 2: g += f'<path d="M-6 0 Q8 -12 24 0 L24 12 L-6 12Z" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="3"/>'
    if ang: g += f'<g transform="rotate({ang} 8 -28)"><path d="M-12 -28 L28 -28" stroke="{PG_L}" stroke-width="9" stroke-linecap="round"/></g>'
    if glasses:
        g += f'<path d="M-14 -20 L34 -20 L30 2 Q10 8 -10 2Z" fill="#111" stroke="#000" stroke-width="3"/><path d="M-4 -16 L10 -16" stroke="#6A7A9A" stroke-width="4"/><path d="M-14 -16 L-40 -10" stroke="#111" stroke-width="5"/>'
    if warrior:
        g += (f'<path d="M-44 -6 C-46 -52 46 -56 44 -10 L30 -14 C26 -36 -22 -40 -30 -6Z" fill="#B8BEC8" stroke="{PG_L}" stroke-width="5"/>'
              f'<path d="M-10 -48 C-30 -90 20 -100 30 -76 C10 -80 0 -70 -10 -48Z" fill="#C8202A" stroke="{PG_L}" stroke-width="4"/>'
              f'<path d="M-6 -2 L22 -2" stroke="#C8202A" stroke-width="5"/><path d="M-4 6 L18 8" stroke="#C8202A" stroke-width="4"/>')
    g += "</g>"
    o += g
    if sign is not None:   # placa segurada no bico
        o += f'<path d="M{hx+66} {hy+2} L{hx+70} {hy-150}" stroke="#8A5A2A" stroke-width="8"/><g transform="translate({hx+70},{hy-250}) rotate({4*math.sin(t*3):.1f})">{sign}</g>'
    if hold is not None:
        o += f'<g transform="translate({hx+70},{hy+10})">{hold}</g>'
    return o+"</g>"

def pombo_flying(t, s=1.0, sandwich=False):
    f = math.sin(t*30)
    o = f'<g transform="scale({s})">'
    o += f'<path d="M-90 -10 L-150 0 L-140 -24Z" fill="{PG_D}" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<path d="M-90 -10 C-90 -50 40 -60 70 -20 C50 10 -60 20 -90 -10Z" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<g transform="translate(70,-30)"><circle r="34" fill="{PG_BODY}" stroke="{PG_L}" stroke-width="5"/><path d="M26 -6 L60 4 L28 10Z" fill="#3A3440" stroke="{PG_L}" stroke-width="4"/><circle cx="6" cy="-8" r="11" fill="#F28A2A" stroke="{PG_L}" stroke-width="3"/><circle cx="8" cy="-8" r="5" fill="#111"/></g>'
    wy = -130*f
    o += f'<path d="M-40 -24 C-60 {wy-40:.0f} 10 {wy-60:.0f} 50 {wy-10:.0f} C40 {wy*0.5:.0f} 20 -20 -40 -24Z" fill="#7E869C" stroke="{PG_L}" stroke-width="5"/>'
    o += f'<path d="M-20 {wy*0.5-20:.0f} L30 {wy*0.8-20:.0f}" stroke="#3A4052" stroke-width="6" stroke-linecap="round"/>' 
    if sandwich: o += f'<g transform="translate(150,-10) rotate(-10) scale(0.55)">{sanduiche()}</g>'
    return o+"</g>"

# ---------------------------------------------------------------- objetos
def sanduiche(bite=False):
    """sanduíche de pão francês comprido, recheio aparente; centro em (0,0), ~300×150."""
    o = ('<path d="M-150 6 Q-160 -40 -120 -60 Q0 -86 120 -60 Q160 -40 150 6Z" fill="#E8A850" stroke="#3A2008" stroke-width="7"/>'
         + "".join(f'<path d="M{x} -58 q18 -10 34 2" stroke="#C8783A" stroke-width="5" fill="none"/>' for x in (-100, -40, 20, 80))
         + '<path d="M-156 2 Q-136 26 -112 6 Q-90 28 -64 6 Q-40 28 -14 6 Q12 28 38 6 Q64 28 90 6 Q116 26 156 2 L150 18 L-150 18Z" fill="#6AC24A" stroke="#1E4A10" stroke-width="5"/>'
         + "".join(f'<path d="M{x-26} 16 A26 18 0 0 1 {x+26} 16Z" fill="#E8434A" stroke="#5A0A10" stroke-width="4"/>' for x in (-90, -10, 70))
         + '<path d="M-148 16 L148 16 L136 34 L110 26 L80 38 L40 26 L0 38 L-40 26 L-80 38 L-112 26 L-138 34Z" fill="#F2C840" stroke="#7A5A00" stroke-width="4"/>'
         + '<rect x="-146" y="30" width="292" height="16" rx="6" fill="#F2A0A8" stroke="#8A3A44" stroke-width="4"/>'
         + '<path d="M-146 44 L146 44 Q140 84 0 86 Q-140 84 -146 44Z" fill="#E8A850" stroke="#3A2008" stroke-width="7"/>')
    if bite:
        o += '<g fill="#FFF4E0" stroke="#3A2008" stroke-width="5"><circle cx="150" cy="-10" r="30"/><circle cx="160" cy="34" r="30"/></g>'
    return o

def cartaz(txt, sub="", w=420, h=300, col="#FFF6D8", ink="#2A1A0E", rot=0, red=False, pic=False):
    lines = txt.split("\n")
    fs = 70 if max(len(l) for l in lines) <= 10 else 52
    o = f'<g transform="rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{col}" stroke="#111" stroke-width="8"/>'
    for i, l in enumerate(lines):
        y = -h/2+fs*1.25+i*fs*1.1-(10 if sub else 0)
        o += f'<text x="0" y="{y:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="{"#C8202A" if red else ink}">{l}</text>'
    if sub: o += f'<text x="0" y="{h/2-26}" text-anchor="middle" font-family="Archivo Black" font-size="30" fill="{ink}">{sub}</text>'
    if pic: o += f'<g transform="translate(0,{h*0.12:.0f}) scale({h/900:.2f})">{pombo("malandro")}<path d="M-150 -260 L150 40 M150 -260 L-150 40" stroke="#C8202A" stroke-width="22"/></g>'
    return o+"</g>"

def contrato():
    o = ('<rect x="-230" y="-300" width="460" height="600" rx="8" fill="#FFFDF2" stroke="#111" stroke-width="8"/>'
         '<text x="0" y="-230" text-anchor="middle" font-family="Anton" font-size="56" fill="#2A1A0E">ACORDO DE PAZ</text>'
         '<text x="0" y="-80" text-anchor="middle" font-family="Anton" font-size="140" fill="#C8202A">50%</text>'
         '<text x="0" y="0" text-anchor="middle" font-family="Anton" font-size="62" fill="#2A1A0E">DOS SANDUÍCHES</text>'
         + "".join(f'<path d="M-170 {y} L170 {y}" stroke="#B8B0A0" stroke-width="5"/>' for y in (60, 90, 120))
         + '<path d="M-170 220 L-20 220 M30 220 L170 220" stroke="#111" stroke-width="4"/>'
         '<text x="-95" y="250" text-anchor="middle" font-family="DejaVu Sans" font-size="20" fill="#555">HUMANO</text><text x="100" y="250" text-anchor="middle" font-family="DejaVu Sans" font-size="20" fill="#555">POMBOS</text>'
         '<g transform="translate(100,200)"><path d="M-14 0 L-26 26 M0 0 L0 30 M14 0 L26 26" stroke="#E87A7A" stroke-width="6" stroke-linecap="round"/></g>')
    return o

def armadilha_caixa():
    return ('<path d="M-110 0 L-90 -150 L110 -150 L90 0Z" fill="#C8965A" stroke="#3A2008" stroke-width="7" transform="rotate(-14 -100 0)"/>'
            '<path d="M-100 0 L-60 -120" stroke="#6A4A2A" stroke-width="10" stroke-linecap="round"/><path d="M-60 -120 Q100 -60 220 -10" stroke="#EEE" stroke-width="3" fill="none"/>'
            '<g transform="translate(-10,-12) scale(0.25)">' + sanduiche() + '</g>')

def ratoeira_gigante():
    return ('<rect x="-150" y="-30" width="300" height="40" rx="6" fill="#D8A860" stroke="#3A2008" stroke-width="7"/>'
            '<path d="M-120 -30 Q-120 -120 0 -120 Q120 -120 120 -30" stroke="#AAB0BA" stroke-width="12" fill="none"/><circle cx="0" cy="-36" r="16" fill="#F2C840" stroke="#7A5A00" stroke-width="5"/>'
            '<text x="0" y="-48" text-anchor="middle" font-family="Anton" font-size="34" fill="#C8202A">MILHO GRÁTIS</text>')

def espantalho_cd():
    o = '<path d="M0 0 L0 -260" stroke="#6A4A2A" stroke-width="14"/>'
    for i in range(5):
        a = i*0.9
        o += f'<circle cx="{-80+40*i}" cy="{-200+20*math.sin(a)}" r="26" fill="#DDE4F0" stroke="#111" stroke-width="5"/><circle cx="{-80+40*i}" cy="{-200+20*math.sin(a)}" r="7" fill="#9AF"/>'
    o += '<path d="M-100 -230 L100 -170" stroke="#333" stroke-width="3"/>'
    return o

# ===================================================================== POMBO v2 (desenho melhorado)
PL = "#14141E"
_PGID = [0]
def _pid(): _PGID[0] += 1; return f"pg{_PGID[0]}"
def _pg_defs(k):
    return (f'<defs><linearGradient id="{k}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A8B0C4"/><stop offset="1" stop-color="#7E86A0"/></linearGradient>'
            f'<linearGradient id="{k}n" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3EB08A"/><stop offset="0.5" stop-color="#5A8AD0"/><stop offset="1" stop-color="#9A5AC0"/></linearGradient>'
            f'<radialGradient id="{k}h" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#9AA2BA"/><stop offset="1" stop-color="#6A7290"/></radialGradient>'
            f'<radialGradient id="{k}c" cx="0.5" cy="0.3" r="0.8"><stop offset="0" stop-color="#C8CEDC"/><stop offset="1" stop-color="#9098B0"/></radialGradient></defs>')

PEXPR = {   # (sobrancelha ang, pálpebra 0..1, pupila, boca)
    "normal": (0, 0.0, 0.55, 0), "bravo": (28, 0.35, 0.45, 0), "malandro": (-8, 0.5, 0.5, 0), "assustado": (-24, 0.0, 0.3, 0.6),
    "feliz": (-12, 0.0, 0.55, 0.3), "serio": (14, 0.3, 0.5, 0), "falando": (6, 0.15, 0.5, 1.0), "gritando": (30, 0.3, 0.42, 1.4), "orgulhoso": (-10, 0.55, 0.5, 0)}

def pg_eye(cx, cy, r, expr, look=(0, 0), blink=False, glasses=False):
    ba, lid, pu, _ = PEXPR[expr]
    o = f'<circle cx="{cx}" cy="{cy}" r="{r*1.18:.1f}" fill="#E8E4EE" stroke="{PL}" stroke-width="3"/>'   # anel do olho
    if blink: return o+f'<path d="M{cx-r} {cy} Q{cx} {cy+r*0.5} {cx+r} {cy}" stroke="{PL}" stroke-width="4" fill="none"/>'
    k = _pid()
    o += f'<clipPath id="{k}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#F07A1E" stroke="{PL}" stroke-width="3.5"/>'
    o += f'<g clip-path="url(#{k})"><circle cx="{cx+look[0]}" cy="{cy+look[1]}" r="{r*pu:.1f}" fill="#111"/><circle cx="{cx+look[0]+r*0.2:.1f}" cy="{cy+look[1]-r*0.25:.1f}" r="{r*0.18:.1f}" fill="#FFF"/>'
    if lid > 0: o += f'<rect x="{cx-r*1.2:.1f}" y="{cy-r*1.2:.1f}" width="{r*2.4:.1f}" height="{r*2.4*lid*0.6+r*0.2:.1f}" fill="#6A7290" stroke="{PL}" stroke-width="3"/>'
    o += "</g>"
    return o

def pg_brow(cx, cy, r, expr, side=1):
    ba = PEXPR[expr][0]
    if ba == 0: return ""
    a = ba*side
    return f'<g transform="rotate({a} {cx} {cy-r*1.35:.1f})"><path d="M{cx-r*1.1:.1f} {cy-r*1.35:.1f} L{cx+r*1.1:.1f} {cy-r*1.35:.1f}" stroke="{PL}" stroke-width="{r*0.42:.1f}" stroke-linecap="round"/></g>'

def pombo2(expr="normal", t=0.0, look=(0, 0), peck=0.0, wing=0.0, blink=False, glasses=False, warrior=False, sign=None, s=1.0, walk=0.0, ph=0.0, talk=None, sign_flip=False):
    """pombo de perfil virado para a DIREITA, pés em (0,0), altura ~280."""
    k = _pid(); o = _pg_defs(k)+f'<g transform="scale({s})">'
    ba, lid, pu, mo = PEXPR[expr]
    if talk is not None: mo = [0.2, 0.9, 1.3][int(talk) % 3]
    step = math.sin(t*10+ph)*walk; bob = 6*abs(step)+3*math.sin(t*5)
    o += '<ellipse cx="0" cy="0" rx="78" ry="11" fill="#000" opacity="0.18"/>'
    for i, dx in enumerate((-14, 16)):
        lift = max(0, (step if i else -step))*16
        o += (f'<g transform="translate({dx},{-lift:.0f})"><path d="M0 -46 L-2 -8" stroke="#D86A7A" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M-2 -8 L-24 0 M-2 -8 L20 2 M-2 -8 L4 6 M-2 -8 L-10 4" stroke="#D86A7A" stroke-width="6" stroke-linecap="round"/></g>')
    o += f'<g transform="translate(0,{-bob:.1f})">'
    if warrior:
        o += f'<path d="M20 -150 C-50 -170 -170 -120 -176 -14 L-70 -46Z" fill="#C8202A" stroke="{PL}" stroke-width="5"/>'
    # cauda com faixa escura
    o += f'<path d="M-74 -78 L-150 -58 L-146 -86 L-82 -102Z" fill="#7E86A0" stroke="{PL}" stroke-width="5" stroke-linejoin="round"/><path d="M-136 -60 L-142 -86" stroke="#2A2E40" stroke-width="12"/>'
    # corpo
    o += f'<path d="M-96 -76 C-100 -134 -40 -166 22 -156 C82 -146 98 -100 86 -66 C70 -30 -50 -26 -96 -76Z" fill="url(#{k}b)" stroke="{PL}" stroke-width="5"/>'
    o += f'<path d="M-30 -42 C10 -36 56 -42 80 -66" stroke="#C8CEDC" stroke-width="10" fill="none" opacity="0.55"/>'
    if warrior:
        o += f'<path d="M-76 -84 C-64 -132 14 -150 56 -132 C82 -106 76 -72 54 -58 C12 -44 -44 -48 -76 -84Z" fill="#C0C6D0" stroke="{PL}" stroke-width="5"/>'
        o += "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#E8C040" stroke="{PL}" stroke-width="1.5"/>' for x, y in ((-44, -100), (0, -122), (34, -90), (-10, -76)))
    # asa com camadas de penas e as duas faixas pretas
    o += f'<g transform="rotate({-40*wing:.1f} -6 -118)">'
    o += f'<path d="M-82 -96 C-70 -146 16 -152 52 -126 C30 -108 -6 -78 -82 -96Z" fill="#8890AA" stroke="{PL}" stroke-width="5"/>'
    for i in range(4):
        x = -70+i*22
        o += f'<path d="M{x} -92 q10 12 22 2" stroke="{PL}" stroke-width="3" fill="none"/>'
    o += f'<path d="M-58 -112 Q-14 -126 28 -122" stroke="#23283A" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-62 -100 Q-20 -110 18 -106" stroke="#23283A" stroke-width="8" stroke-linecap="round" fill="none"/>'
    o += "</g>"
    if warrior:
        o += f'<g transform="rotate({-35+12*math.sin(t*4):.0f} 46 -96)"><rect x="40" y="-224" width="14" height="124" rx="3" fill="#E8ECF4" stroke="{PL}" stroke-width="4"/><rect x="24" y="-104" width="46" height="13" fill="#E8C040" stroke="{PL}" stroke-width="4"/><rect x="42" y="-92" width="10" height="28" fill="#5A3A1A" stroke="{PL}" stroke-width="3"/></g>'
    # pescoço iridescente + cabeça
    hx, hy = 58+6*peck, -180-28*peck+4*math.sin(t*5)
    o += f'<path d="M18 -132 C30 -164 {hx-24} {hy+26} {hx} {hy} C{hx+34} {hy+14} 78 -114 60 -98 Z" fill="url(#{k}n)" stroke="{PL}" stroke-width="5"/>'
    g = f'<g transform="translate({hx},{hy}) rotate({-6*look[1]+42*peck:.1f})">'
    g += f'<ellipse cx="0" cy="0" rx="44" ry="40" fill="url(#{k}h)" stroke="{PL}" stroke-width="5"/>'
    bo = 16*mo
    g += f'<path d="M34 -6 L76 {4-bo*0.4:.1f} L36 8Z" fill="#3A3440" stroke="{PL}" stroke-width="4" stroke-linejoin="round"/>'
    if bo > 1: g += f'<path d="M36 10 L70 {12+bo:.1f} L34 18Z" fill="#3A3440" stroke="{PL}" stroke-width="4" stroke-linejoin="round"/><path d="M38 11 L60 {13+bo*0.7:.1f}" stroke="#D84A5A" stroke-width="4"/>'
    g += f'<path d="M30 -14 Q44 -20 48 -8 Q40 -4 32 -6Z" fill="#F0EEF6" stroke="{PL}" stroke-width="3"/>'   # cera branca
    g += pg_eye(8, -8, 15, expr, (look[0]*4, look[1]*3), blink)+pg_brow(8, -8, 15, expr, 1)
    if glasses:
        g += f'<path d="M-14 -24 L36 -24 L32 4 Q12 10 -10 4Z" fill="#111" stroke="#000" stroke-width="3"/><path d="M-2 -18 L14 -18" stroke="#6A7A9A" stroke-width="4"/><path d="M-14 -18 L-44 -10" stroke="#111" stroke-width="5"/>'
    if warrior:
        g += (f'<path d="M-48 -4 C-50 -58 50 -62 48 -10 L32 -16 C28 -40 -24 -44 -32 -6Z" fill="#C0C6D0" stroke="{PL}" stroke-width="5"/>'
              f'<path d="M-12 -54 C-34 -100 22 -112 34 -84 C12 -88 0 -76 -12 -54Z" fill="#C8202A" stroke="{PL}" stroke-width="4"/>'
              f'<path d="M-8 4 L22 4 M-6 12 L18 14" stroke="#C8202A" stroke-width="4"/>')
    g += "</g>"
    o += g
    if sign is not None:
        o += f'<path d="M{hx+70} {hy+4} L{hx+74} {hy-150}" stroke="#8A5A2A" stroke-width="8"/><g transform="translate({hx+74},{hy-250}) rotate({4*math.sin(t*3):.1f}) scale({-1 if sign_flip else 1},1)">{sign}</g>'
    return o+"</g></g>"

def pombo_frente(expr="normal", t=0.0, look=(0, 0), blink=False, glasses=False, warrior=False, wings=(0, 0), hold=None, talk=None, s=1.0, tilt=0.0, puff=0.0, sword=False, shield=False):
    """pombo de FRENTE (para closes), pés em (0,0), altura ~330. wings=(esq,dir) 0=fechada 1=aberta para cima."""
    k = _pid(); o = _pg_defs(k)+f'<g transform="scale({s})">'
    ba, lid, pu, mo = PEXPR[expr]
    if talk is not None: mo = [0.25, 0.9, 1.4][int(talk) % 3]
    br = 4*math.sin(t*5)
    o += '<ellipse cx="0" cy="0" rx="96" ry="14" fill="#000" opacity="0.18"/>'
    for dx in (-32, 32):
        o += f'<path d="M{dx} -50 L{dx} -10" stroke="#D86A7A" stroke-width="11" stroke-linecap="round"/><path d="M{dx} -10 L{dx-22} 2 M{dx} -10 L{dx} 6 M{dx} -10 L{dx+22} 2" stroke="#D86A7A" stroke-width="7" stroke-linecap="round"/>'
    if warrior:
        o += f'<path d="M-90 -230 C-160 -160 -150 -60 -120 -30 L120 -30 C150 -60 160 -160 90 -230Z" fill="#C8202A" stroke="{PL}" stroke-width="5"/>'
    # asas nas laterais (como braços)
    for side, wv in ((-1, wings[0]), (1, wings[1])):
        a = side*(-8-110*wv)
        if sword and side == 1:   # espada empunhada na ponta da asa direita
            o += (f'<g transform="rotate({a:.1f} 70 -170)"><g transform="translate(112,-52) rotate({-a-12:.1f})">'
                  f'<rect x="-9" y="-250" width="18" height="230" rx="4" fill="#E8ECF4" stroke="{PL}" stroke-width="5"/><path d="M-9 -250 L0 -280 L9 -250Z" fill="#E8ECF4" stroke="{PL}" stroke-width="5"/>'
                  f'<path d="M-3 -240 L-3 -40" stroke="#FFFFFF" stroke-width="4"/><rect x="-36" y="-24" width="72" height="16" rx="4" fill="#E8C040" stroke="{PL}" stroke-width="5"/>'
                  f'<rect x="-8" y="-8" width="16" height="40" rx="4" fill="#5A3A1A" stroke="{PL}" stroke-width="4"/><circle cx="0" cy="36" r="9" fill="#E8C040" stroke="{PL}" stroke-width="4"/></g></g>')
        if shield and side == -1:
            o += (f'<g transform="rotate({a:.1f} -70 -170)"><g transform="translate(-118,-70) rotate({-a:.1f})"><ellipse rx="58" ry="70" fill="#C8202A" stroke="{PL}" stroke-width="6"/>'
                  f'<ellipse rx="40" ry="50" fill="none" stroke="#E8C040" stroke-width="6"/><path d="M0 -24 L8 -6 L26 -6 L12 6 L18 24 L0 13 L-18 24 L-12 6 L-26 -6 L-8 -6Z" fill="#E8C040" stroke="{PL}" stroke-width="3"/></g></g>')
        o += (f'<g transform="rotate({a:.1f} {side*70} -170)"><path d="M{side*70} -176 C{side*130} -170 {side*136} -90 {side*112} -46 C{side*96} -60 {side*80} -100 {side*66} -126Z" fill="#8890AA" stroke="{PL}" stroke-width="5"/>'
              f'<path d="M{side*86} -150 Q{side*114} -130 {side*118} -96 M{side*82} -136 Q{side*104} -116 {side*106} -84" stroke="#23283A" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
    # corpo / peito estufado
    pw = 1+0.12*puff
    o += f'<g transform="translate(0,{-br:.1f})"><path d="M0 -236 C{78*pw:.0f} -236 {104*pw:.0f} -170 {98*pw:.0f} -110 C{92*pw:.0f} -60 {50*pw:.0f} -36 0 -36 C{-50*pw:.0f} -36 {-92*pw:.0f} -60 {-98*pw:.0f} -110 C{-104*pw:.0f} -170 {-78*pw:.0f} -236 0 -236Z" fill="url(#{k}c)" stroke="{PL}" stroke-width="5"/>'
    if warrior:
        o += f'<path d="M-76 -186 C-60 -224 60 -224 76 -186 L70 -80 C40 -56 -40 -56 -70 -80Z" fill="#C0C6D0" stroke="{PL}" stroke-width="5"/><path d="M-70 -140 L70 -110" stroke="#C8202A" stroke-width="12"/>'
        o += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#E8C040" stroke="{PL}" stroke-width="1.5"/>' for x, y in ((-50, -170), (50, -170), (-40, -96), (40, -96)))
    # colar iridescente
    o += f'<path d="M-70 -212 C-40 -186 40 -186 70 -212 C60 -244 -60 -244 -70 -212Z" fill="url(#{k}n)" stroke="{PL}" stroke-width="5"/>'
    # cabeça
    hy = -282
    g = f'<g transform="translate(0,{hy}) rotate({tilt:.1f})">'
    g += f'<ellipse cx="0" cy="0" rx="76" ry="64" fill="url(#{k}h)" stroke="{PL}" stroke-width="5"/>'
    g += f'<path d="M-40 -46 Q0 -60 40 -46" stroke="#B8C0D2" stroke-width="8" fill="none" opacity="0.6"/>'
    # olhos laterais (um de cada lado)
    for side in (-1, 1):
        cx = side*40
        g += pg_eye(cx, -6, 17, expr, (look[0]*4, look[1]*3), blink)+pg_brow(cx, -6, 17, expr, -side)
    if glasses:
        g += f'<path d="M-72 -26 L72 -26 L66 8 Q40 20 10 8 L0 0 L-10 8 Q-40 20 -66 8Z" fill="#111" stroke="#000" stroke-width="3"/><path d="M-56 -18 L-32 -18 M24 -18 L48 -18" stroke="#6A7A9A" stroke-width="4"/>'
    # bico de frente (com cera branca e boca)
    bo = 18*mo
    if bo > 1:
        g += f'<path d="M-16 20 Q0 {26+bo:.0f} 16 20 Q0 {30+bo*1.6:.0f} -16 20Z" fill="#7A1A2A" stroke="{PL}" stroke-width="3"/>'
    g += f'<path d="M-14 8 L0 {34+bo*0.3:.0f} L14 8 Q0 2 -14 8Z" fill="#3A3440" stroke="{PL}" stroke-width="4" stroke-linejoin="round"/>'
    g += f'<path d="M-12 6 Q0 -6 12 6 Q0 12 -12 6Z" fill="#F0EEF6" stroke="{PL}" stroke-width="3"/>'
    if warrior:
        g += (f'<path d="M-80 4 C-84 -84 84 -84 80 4 L62 -6 C56 -50 -56 -50 -62 -6Z" fill="#C0C6D0" stroke="{PL}" stroke-width="5"/>'
              f'<path d="M-6 -70 C-30 -130 40 -140 46 -100 C20 -108 8 -96 -6 -70Z" fill="#C8202A" stroke="{PL}" stroke-width="4"/>'
              f'<path d="M-60 18 L-30 22 M60 18 L30 22" stroke="#C8202A" stroke-width="5"/>')
    g += "</g>"
    o += g
    if hold is not None: o += f'<g transform="translate(0,-150)">{hold}</g>'
    return o+"</g></g>"

# ===================================================================== ARMADILHAS CRIATIVAS
def arm_luva_mola(t=0.0, fire=0.0):
    """sanduíche falso: quando o pombo bica, sai uma luva de boxe na mola."""
    ext = 220*fire
    o = '<rect x="-160" y="-20" width="320" height="30" rx="6" fill="#8A5A2A" stroke="#111" stroke-width="6"/>'
    o += f'<g transform="translate(0,-40) scale(0.9)">{sanduiche()}</g>'
    if fire > 0:
        o += f'<path d="M0 -60 ' + " ".join(f"L{(-1)**i*24} {-60-ext*(i+1)/10:.0f}" for i in range(10)) + '" stroke="#AAB0BA" stroke-width="7" fill="none"/>'
        o += f'<g transform="translate(0,{-80-ext:.0f})"><ellipse rx="70" ry="60" fill="#E8202A" stroke="#111" stroke-width="7"/><path d="M-40 10 Q-60 -40 -20 -50" stroke="#B0101A" stroke-width="8" fill="none"/><rect x="-40" y="44" width="80" height="30" rx="6" fill="#FFF" stroke="#111" stroke-width="5"/></g>'
    return o
def arm_rede(t=0.0, drop=0.0):
    """rede pendurada num galho, corda amarrada no banco."""
    y = -520+420*drop
    o = '<path d="M-260 -620 Q0 -660 260 -600" stroke="#6A4A2A" stroke-width="30" stroke-linecap="round" fill="none"/>'
    o += f'<path d="M140 -610 L140 {y-60:.0f} M140 {y-60:.0f} L300 -40" stroke="#C8A060" stroke-width="5"/>'
    o += f'<g transform="translate(0,{y:.0f})"><path d="M-170 0 Q0 {80+60*drop:.0f} 170 0Z" fill="none" stroke="#111" stroke-width="6"/>'
    for i in range(-160, 170, 40): o += f'<path d="M{i} 0 L{i*0.6:.0f} {60+50*drop:.0f}" stroke="#555" stroke-width="3"/>'
    for j in range(1, 4): o += f'<path d="M-170 {j*18} Q0 {j*18+(60+50*drop)*j/4:.0f} 170 {j*18}" stroke="#555" stroke-width="3" fill="none"/>'
    o += "</g>"
    o += '<g transform="translate(0,-10) scale(0.35)">'+'<ellipse rx="60" ry="14" fill="#F2C840"/>'+''.join(f'<circle cx="{-40+i*20}" cy="-6" r="7" fill="#F2D060" stroke="#7A5A00" stroke-width="2"/>' for i in range(5))+'</g>'
    return o
def arm_falcao_falso(t=0.0):
    """falcão de papelão num cabo de vassoura, balançando."""
    a = 8*math.sin(t*3)
    return (f'<rect x="-8" y="-420" width="16" height="420" fill="#C8A060" stroke="#111" stroke-width="5"/>'
            f'<g transform="translate(0,-430) rotate({a:.1f})"><path d="M-170 0 L-40 -40 L0 -110 L40 -40 L170 0 L40 20 L0 60 L-40 20Z" fill="#8A5A2A" stroke="#111" stroke-width="7"/>'
            f'<circle cx="-14" cy="-70" r="14" fill="#FFF" stroke="#111" stroke-width="4"/><circle cx="14" cy="-70" r="14" fill="#FFF" stroke="#111" stroke-width="4"/><circle cx="-14" cy="-68" r="6" fill="#111"/><circle cx="14" cy="-68" r="6" fill="#111"/>'
            f'<path d="M-10 -52 L10 -52 L0 -30Z" fill="#F2C030" stroke="#111" stroke-width="4"/><path d="M-120 0 L-60 -20 M120 0 L60 -20" stroke="#5A3A16" stroke-width="5"/>'
            f'<text x="0" y="50" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="#FFF">PAPELÃO</text></g>')
def arm_catapulta(t=0.0, fire=0.0):
    """colher de pau em catapulta, arremessando alface."""
    ang = -10-80*fire
    o = '<rect x="-140" y="-40" width="280" height="40" rx="8" fill="#8A5A2A" stroke="#111" stroke-width="6"/><circle cx="-100" cy="0" r="24" fill="#555" stroke="#111" stroke-width="5"/><circle cx="100" cy="0" r="24" fill="#555" stroke="#111" stroke-width="5"/>'
    o += '<path d="M-20 -40 L0 -120 L20 -40" fill="#A87A44" stroke="#111" stroke-width="6"/>'
    o += f'<g transform="translate(0,-110) rotate({ang:.1f})"><rect x="-220" y="-10" width="240" height="20" rx="8" fill="#D8A860" stroke="#111" stroke-width="5"/><ellipse cx="-230" cy="0" rx="46" ry="30" fill="#D8A860" stroke="#111" stroke-width="5"/>'
    if fire < 0.6: o += '<circle cx="-232" cy="-20" r="34" fill="#6AC24A" stroke="#1E4A10" stroke-width="5"/><path d="M-250 -30 Q-232 -10 -214 -30" stroke="#1E4A10" stroke-width="4" fill="none"/>'
    o += "</g>"
    if fire >= 0.6:
        u = (fire-0.6)/0.4
        o += f'<circle cx="{-120-300*u:.0f}" cy="{-300-200*math.sin(u*math.pi):.0f}" r="34" fill="#6AC24A" stroke="#1E4A10" stroke-width="5"/>'
    return o
def arm_balao_gato(t=0.0):
    """balão de festa com cara de gato bravo, amarrado num poste."""
    bob = 10*math.sin(t*2)
    return (f'<path d="M0 0 Q30 -200 0 {-380+bob:.0f}" stroke="#555" stroke-width="3" fill="none"/>'
            f'<g transform="translate(0,{-520+bob:.0f})"><ellipse rx="120" ry="140" fill="#F2A040" stroke="#111" stroke-width="7"/>'
            f'<path d="M-100 -80 L-110 -190 L-30 -130Z M100 -80 L110 -190 L30 -130Z" fill="#F2A040" stroke="#111" stroke-width="7"/>'
            f'<path d="M-70 -30 L-20 -10 M70 -30 L20 -10" stroke="#111" stroke-width="10" stroke-linecap="round"/><circle cx="-44" cy="6" r="14" fill="#111"/><circle cx="44" cy="6" r="14" fill="#111"/>'
            f'<path d="M-30 60 Q0 40 30 60" stroke="#111" stroke-width="7" fill="none"/><path d="M-20 56 L-14 76 L-8 58 M8 58 L14 76 L20 56" fill="#FFF" stroke="#111" stroke-width="3"/>'
            f'<path d="M-60 40 L-150 30 M-60 50 L-150 64 M60 40 L150 30 M60 50 L150 64" stroke="#111" stroke-width="4"/>'
            f'<path d="M-12 136 L12 136 L0 152Z" fill="#F2A040" stroke="#111" stroke-width="4"/></g>')
def arm_aspirador(t=0.0, on=0.0):
    """aspirador de pó com mangueira escondido num arbusto + placa 'MILHO AQUI'."""
    o = ('<rect x="-90" y="-150" width="180" height="150" rx="40" fill="#E8434A" stroke="#111" stroke-width="7"/><circle cx="-50" cy="0" r="22" fill="#333" stroke="#111" stroke-width="5"/><circle cx="50" cy="0" r="22" fill="#333" stroke="#111" stroke-width="5"/>'
         '<rect x="-40" y="-130" width="80" height="40" rx="10" fill="#FFF" stroke="#111" stroke-width="4"/><text x="0" y="-100" text-anchor="middle" font-family="Anton" font-size="26" fill="#E8434A">SUGA-POMBO 3000</text>'
         '<path d="M90 -80 C200 -80 220 -10 330 -20" stroke="#333" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M330 -40 L380 -60 L380 20 L330 0Z" fill="#555" stroke="#111" stroke-width="5"/>')
    if on > 0:
        for i in range(4):
            a = ((t*3+i/4) % 1)
            o += f'<path d="M{520-140*a:.0f} {-60+20*i-40*(1-a):.0f} q20 -10 40 0" stroke="#7AD0FF" stroke-width="5" fill="none" opacity="{1-a:.2f}"/>'
    o += '<path d="M440 0 L440 -120" stroke="#6A4A2A" stroke-width="8"/><rect x="380" y="-200" width="120" height="80" rx="8" fill="#FFF6D8" stroke="#111" stroke-width="5"/><text x="440" y="-150" text-anchor="middle" font-family="Anton" font-size="28" fill="#C8202A">MILHO AQUI →</text>'
    return o
def arm_cola(t=0.0):
    """tapete de cola com migalhas e placa 'NÃO PISE'... escrito errado."""
    o = '<path d="M-220 0 L-180 -60 L220 -60 L260 0Z" fill="#F2E070" stroke="#111" stroke-width="6"/>'
    for i in range(6): o += f'<ellipse cx="{-140+i*60}" cy="{-30+8*math.sin(i)}" rx="10" ry="6" fill="#D8A050" stroke="#7A5A20" stroke-width="2"/>'
    for i in range(4): o += f'<path d="M{-160+i*100} -10 q10 20 0 34" stroke="#E8D040" stroke-width="10" fill="none" stroke-linecap="round"/>'
    o += '<rect x="-150" y="-200" width="300" height="80" rx="8" fill="#FFF" stroke="#111" stroke-width="5"/><text x="0" y="-148" text-anchor="middle" font-family="Anton" font-size="38" fill="#2A1A0E">CHÃO GRUDENTO</text><path d="M0 -120 L0 -60" stroke="#6A4A2A" stroke-width="8"/>'
    return o
def arm_regador(t=0.0, on=1.0):
    """regador giratório disfarçado de pombo de plástico."""
    o = '<rect x="-10" y="-120" width="20" height="120" fill="#888" stroke="#111" stroke-width="4"/>'
    o += f'<g transform="translate(0,-150) scale(0.5)">{pombo2("malandro", t=t)}</g>'
    if on:
        for i in range(10):
            a = math.radians(i*36+t*200); r = 120+40*((t*3+i*0.3) % 1)
            o += f'<circle cx="{math.cos(a)*r:.0f}" cy="{-230+math.sin(a)*r*0.5:.0f}" r="7" fill="#7AD0FF" stroke="#3A8AC8" stroke-width="2"/>'
    return o
ARMADILHAS = [("caixa com isca", lambda t: armadilha_caixa()), ("ratoeira gigante", lambda t: ratoeira_gigante()),
              ("sanduíche com luva de boxe", lambda t: arm_luva_mola(t, 1.0)), ("rede no galho", lambda t: arm_rede(t, 0.0)),
              ("falcão de papelão", lambda t: arm_falcao_falso(t)), ("catapulta de alface", lambda t: arm_catapulta(t, 0.0)),
              ("balão de gato bravo", lambda t: arm_balao_gato(t)), ("Suga-Pombo 3000", lambda t: arm_aspirador(t, 1.0)),
              ("chão grudento", lambda t: arm_cola(t)), ("pombo-regador", lambda t: arm_regador(t)), ("espantalho de CDs", lambda t: espantalho_cd())]
