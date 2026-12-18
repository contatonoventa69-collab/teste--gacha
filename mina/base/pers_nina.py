"""NINA — personagem nova no traço Mina v2: cabelo crespo volumoso com faixa, moletom lilás, short jeans e meia-calça."""
import math
from pers_n import *
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao

NSK = ("#A86C46", "#5E3620", "#8E5634")
def _cloud(cx, cy, rx, ry, n, bump, a0=0, a1=360, start=True):
    o = ""; pts = []
    for i in range(n+1):
        a = math.radians(a0+(a1-a0)*i/n); pts.append((cx+rx*math.cos(a), cy+ry*math.sin(a)))
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[i+1]
        mx, my = (x0+x1)/2, (y0+y1)/2; dx, dy = mx-cx, my-cy; L = math.hypot(dx, dy)
        q = (mx+dx/L*bump, my+dy/L*bump)
        o += (f"M{x0:.1f} {y0:.1f} " if (i == 0 and start) else "")+f"Q{q[0]:.1f} {q[1]:.1f} {x1:.1f} {y1:.1f} "
    return o
def nina(expr="sorriso", **kw):
    SK, SKL, SKS = NSK
    LV, LVL, LVS = "#B49AE0", "#5A3E96", "#957AC8"      # moletom lilás
    DN, DNL, DNS = "#6A96D2", "#24447E", "#5480BE"      # short jeans claro
    TI, TIL = "#3E2E52", "#1A1028"                      # meia-calça
    k = uid()
    back = _cloud(200, 150, 168, 150, 16, 16)+"Z"       # nuvem crespa atrás da cabeça
    outer = "M306 236 C324 180 320 112 292 80 C266 50 234 40 200 40 C166 40 134 50 108 80 C80 112 76 180 94 236 "
    fr = [(94, 236), (100, 196), (116, 168), (140, 150), (168, 144), (200, 142), (232, 144), (260, 150), (284, 168), (300, 196), (306, 236)]
    fringe = ""
    for i in range(len(fr)-1, 0, -1):
        (x0, y0), (x1, y1) = fr[i], fr[i-1]
        fringe += f"Q{(x0+x1)/2:.1f} {(y0+y1)/2+20:.1f} {x1} {y1} "
    front = outer.replace("M306 236 ", "M306 236 ")+"L306 236 "+fringe+"Z"
    front = "M94 236 "+outer[outer.index("C"):]  # contorno de cima
    front = "M306 236 C324 180 320 112 292 80 C266 50 234 40 200 40 C166 40 134 50 108 80 C80 112 76 180 94 236 "
    fr2 = fr  # franja de cachos: da esquerda para a direita
    for i in range(len(fr2)-1):
        (x0, y0), (x1, y1) = fr2[i], fr2[i+1]
        front += f"Q{(x0+x1)/2-4:.1f} {(y0+y1)/2+22:.1f} {x1} {y1} "
    front += "Z"
    curls = "".join(f'<path d="M{x-10} {y} q10 -12 20 0" stroke="#6A4632" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
                    for x, y in ((70, 120), (92, 70), (140, 30), (200, 16), (262, 30), (308, 70), (330, 120), (60, 190), (340, 190), (78, 250), (322, 250)))
    hair_lines = [line("M130 100 q10 -12 20 0 M180 80 q10 -12 20 0 M232 84 q10 -12 20 0 M276 110 q10 -12 20 0 M110 150 q8 -10 16 0 M280 160 q8 -10 16 0", "#120804", 1.8, 0.55)]
    faixa = ('<path d="M98 112 C140 60 260 60 302 112 L296 132 C254 86 146 86 104 132Z" fill="#F07A6A" stroke="#9A3428" stroke-width="2"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#FFFFFF" opacity="0.85"/>' for x, y in ((130, 98), (164, 84), (200, 80), (236, 84), (270, 98)))
             + '<path d="M296 112 Q326 96 334 112 Q322 122 302 124Z M300 124 Q328 132 326 150 Q312 146 298 130Z" fill="#F07A6A" stroke="#9A3428" stroke-width="2"/>')  # laço
    estrela = ('<g transform="translate(118,180) rotate(-14)"><path d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4Z" fill="#FFD84A" stroke="#B88A10" stroke-width="1.6"/></g>')
    shine = '<path d="M120 104 Q156 74 200 70 L196 80 Q160 86 130 112Z" fill="#B08A70" opacity="0.4"/>'
    brincos = "".join(f'<path transform="translate({x},284) scale(0.55)" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4Z" fill="#FFD84A" stroke="#B88A10" stroke-width="2"/>' for x in (106, 294))
    sardas = "".join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#6A3A20" opacity="0.5"/>' for x, y in ((150, 280), (160, 286), (142, 288), (250, 280), (240, 286), (258, 288)))
    def upper():
        o = grad(k+"lv", [(0, "#C8B2F0"), (1, LV)])
        T = "M160 364 Q200 356 240 364 C256 370 262 384 262 400 C262 430 260 460 262 492 Q200 506 138 492 C140 460 138 430 138 400 C138 384 144 370 160 364Z"
        o += P(T, f"url(#{k}lv)", LVL)+clip(T, sh("M120 360 L156 360 L156 510 L120 510Z", LVS, 0.75)+sh("M246 360 L280 360 L280 510 L246 510Z", LVS, 0.5))
        o += P("M150 360 Q200 330 250 360 Q236 384 200 386 Q164 384 150 360Z", "#C8B2F0", LVL, 1.6)   # capuz atrás do pescoço
        o += P("M172 364 Q200 352 228 364 L200 392Z", SK, SKL, 1.2)   # decote em V
        o += line("M184 380 L180 432 M216 380 L220 432", "#FFFFFF", 2.4, 1)+'<circle cx="180" cy="436" r="4" fill="#F07A6A" stroke="#9A3428" stroke-width="1"/><circle cx="220" cy="436" r="4" fill="#F07A6A" stroke="#9A3428" stroke-width="1"/>'   # cordões
        o += P("M160 448 L240 448 L252 484 L148 484Z", "#A88ED8", LVL, 1.4)+line("M164 452 L152 482 M236 452 L248 482", LVL, 1.2, 0.6)   # bolso canguru
        o += P("M138 484 Q200 498 262 484 L262 502 Q200 514 138 502Z", "#9A80CC", LVL, 1.4)+"".join(line(f"M{x} 488 L{x} 506", LVL, 1, 0.5) for x in range(144, 260, 6))
        o += '<circle cx="236" cy="406" r="9" fill="#FFFFFF" stroke="#5A3E96" stroke-width="1.6"/><path d="M231 404 a3 3 0 0 1 5 -2 a3 3 0 0 1 5 2 q0 4 -5 8 q-5 -4 -5 -8Z" fill="#F07A6A"/>'   # bóton coração
        o += '<circle cx="164" cy="412" r="8" fill="#FFD84A" stroke="#B88A10" stroke-width="1.4"/><path d="M160 412 L164 408 L168 412 L164 416Z" fill="#FFFFFF"/>'   # bóton
        return o
    def lower():
        TP = PANTS.replace("768", "742")
        o = P(TP, TI, TIL, 1.6)+clip(TP, sh("M140 500 L170 500 L166 780 L140 780Z", "#000000", 0.18))   # meia-calça
        sh_ = "M146 494 L254 494 L262 586 L208 592 L202 548 L198 548 L192 592 L138 586Z"
        o += grad(k+"dn", [(0, "#82AAE0"), (1, DN)])
        o += P(sh_, f"url(#{k}dn)", DNL)+clip(sh_, sh("M130 490 L160 490 L156 600 L130 600Z", DNS, 0.8))
        o += P("M138 574 L192 580 L192 596 L136 590Z", "#8AB0E4", DNL, 1.3)+P(mirror("M138 574 L192 580 L192 596 L136 590Z"), "#8AB0E4", DNL, 1.3)   # barra dobrada
        o += stitch("M164 500 Q170 524 190 522 M236 500 Q230 524 210 522 M200 500 L200 544", "#F2C85A", 1.1, 0.85)
        o += P("M146 494 L254 494 L254 506 L146 506Z", "#5A86C8", DNL, 1.2)+P("M194 492 L206 492 L206 508 L194 508Z", "#D8D8E0", "#5A5A66", 1)
        return o
    def shoes():
        snL = "M154 738 L196 738 L198 784 C200 798 196 805 180 806 C156 807 134 804 132 792 C130 778 142 768 154 762Z"
        o = pair(snL, "#FFFFFF", "#6A5A8A", "#E2DAF2")
        sole = "M131 788 C132 806 156 809 182 808 C198 807 201 800 200 788Z"
        o += P(sole, "#C8B2F0", "#5A3E96", 1.4)+P(mirror(sole), "#C8B2F0", "#5A3E96", 1.4)
        o += P("M154 738 L196 738 L196 750 L154 750Z", "#B49AE0", "#5A3E96", 1.2)+P(mirror("M154 738 L196 738 L196 750 L154 750Z"), "#B49AE0", "#5A3E96", 1.2)   # gola acolchoada
        o += line("M162 758 L190 762 M160 768 L190 771 M160 778 L188 780 M238 758 L210 762 M240 768 L210 771 M240 778 L212 780", "#F07A6A", 2.2, 1)   # cadarço coral
        o += "".join(f'<path transform="translate({x},770) scale(0.42)" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4Z" fill="#FFD84A" stroke="#B88A10" stroke-width="2.4"/>' for x in (150, 250))
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#120804", hairS="#3A2418", hairg=("#6A4632", "#3A2216", "#1A0C06"),
             irisg=("#3A1A06", "#B8742A", "#FFD490"), iris=("#200E04",), blush="#D8705A", browc="#1A0C06", brow_w=3.4,
             lash_t=1.2, flick=0.7, lashc="#1A0C06", eye_s=1.0,
             back=back, back_bot=310, front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(LV, LVL, LVS), cuff=("#9A80CC", "#5A3E96"),
             back_extra=[curls], hair_lines=hair_lines, shine=shine, face_extra=[brincos, sardas],
             mouth='<path d="M186 310 Q200 320 214 310 Q200 316 186 310Z" fill="#B8485A" stroke="#7A2A3A" stroke-width="1.6" stroke-linejoin="round"/>',
             top_extra=[faixa, estrela], body_s=(1.0, 0.98))
    C = apply_expr(C, expr, kw)
    for e in (faixa, estrela):
        if e not in C.get("top_extra", []): C["top_extra"] = list(C.get("top_extra", []))+[e]
    for e in (brincos, sardas):
        if e not in C["face_extra"]: C["face_extra"] = [e]+C["face_extra"]
    C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'redondo')
    return d, nariz_padrao(b, 2.2)

FN["nina"] = nina
SLEEVES["nina"] = (("#B49AE0", "#5A3E96", "#957AC8"), ("#9A80CC", "#5A3E96"), NSK)
L.BODY_S["nina"] = (1.0, 0.98)
L.SITC["nina"] = (("#6A96D2", "#24447E"), ("#3E2E52", "#1A1028"), ("#FFFFFF", "#6A5A8A"))
