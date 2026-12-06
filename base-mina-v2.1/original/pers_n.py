"""Dois personagens novos no traço Mina v2, com mais detalhes: HELENA e RAFAEL."""
import sys
sys.path.insert(0, "/home/claude/ciclope")
import pers_c                                   # liga o traço Mina (sem contorno preto) e o rig
import lshots as L
import armfix; armfix.install()        # braços em cápsula, sem quebras tortas
from personagens_r import P, clip, sh, mirror, uid, char, apply_expr, lock_curve, short_front, MTORSO, FTORSO, PANTS, pair, EXPR
from pers_mina import FN, SLEEVES

def grad(k, stops, x2=0, y2=1):
    return f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)+'</linearGradient></defs>'
def stitch(d, col, w=1.2, op=0.7): return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-dasharray="3 3" opacity="{op}"/>'
def line(d, col, w=1.4, op=0.7): return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op}"/>'

# =====================================================================================  HELENA
HSK = ("#FBE3D2", "#C98E74", "#EDC2AA")
def helena(expr="sorriso", **kw):
    SK, SKL, SKS = HSK
    MU, MUL, MUS = "#E8B04A", "#8A5A14", "#C8902E"      # cardigã mostarda
    TE, TEL, TES = "#2E8A8A", "#0E4A4E", "#22706E"      # saia petróleo
    k = uid()
    back = ("M78 160 C70 84 130 36 200 36 C270 36 330 84 322 160 C330 240 316 300 332 360 C344 420 324 470 338 528 "
            "C326 552 312 540 300 556 C290 536 274 552 262 544 L138 544 C126 552 110 536 100 556 C88 540 74 552 62 528 "
            "C76 470 56 420 68 360 C84 300 70 240 78 160Z")
    pts = [(98, 222), (110, 182), (130, 200), (146, 160), (170, 178), (198, 146), (230, 166), (258, 172), (284, 196), (304, 232)]
    outer = "M304 232 C330 190 330 120 300 88 C270 52 232 40 200 40 C168 40 130 52 100 88 C70 120 72 180 98 222 "
    front = outer+lock_curve(pts)+"Z"
    lockL = "M98 196 C80 250 92 320 80 392 C78 420 90 436 104 430 C112 420 106 404 114 390 C122 330 116 260 120 204Z"
    hair_lines = [line("M128 70 Q110 140 104 214 M170 52 Q150 120 146 162 M232 56 Q262 110 264 172 M276 76 Q302 140 300 212", "#7A2C12", 1.6, 0.55),
                  line("M74 300 Q86 380 70 460 M84 420 Q96 470 84 520 M326 300 Q314 380 330 460 M316 420 Q304 470 318 520", "#5A1E0C", 1.6, 0.5),
                  line("M90 230 Q96 300 88 380 M310 230 Q304 300 312 380", "#E89060", 2.2, 0.45)]
    shine = '<path d="M116 96 Q154 64 200 62 L194 76 Q156 80 126 106Z M210 62 Q250 64 284 94 L276 104 Q246 80 216 76Z" fill="#FFD8B8" opacity="0.6"/>'
    clip_flor = (f'<g transform="translate(276,112) rotate(18)">'
                 + "".join(f'<ellipse cx="0" cy="-12" rx="8" ry="13" transform="rotate({a})" fill="#FFB8C8" stroke="#C85A7A" stroke-width="1.4"/>' for a in (0, 72, 144, 216, 288))
                 + '<circle r="6" fill="#FFE070" stroke="#C89A20" stroke-width="1.2"/><path d="M-16 14 Q-26 20 -30 30 Q-18 28 -12 18Z" fill="#6AB04A" stroke="#2E6A2A" stroke-width="1.2"/></g>')
    brincos = ""   # sem orelha: argola presa rente à lateral do rosto, na altura do maxilar
    for x in (108, 292):
        brincos += (f'<circle cx="{x}" cy="278" r="3.2" fill="#E8B83A" stroke="#9A7010" stroke-width="1"/>'
                    f'<ellipse cx="{x}" cy="292" rx="7" ry="10" fill="none" stroke="#E8B83A" stroke-width="3"/><path d="M{x-4} 286 Q{x-6} 292 {x-4} 298" stroke="#FFF4C0" stroke-width="1.4" fill="none"/>')
    def upper():
        o = grad(k+"mu", [(0, "#F2C25A"), (1, MU)])
        T = FTORSO
        o += P(T, "#FFFDF8", "#B8A890")   # blusa
        o += P("M176 380 L224 380 L222 470 L178 470Z", "#FFFDF8", "#B8A890", 1.2)+line("M200 392 L200 466", "#D8CCB8", 1.2, 0.8)
        for y in (402, 426, 450): o += f'<circle cx="200" cy="{y}" r="2.4" fill="#F4ECE0" stroke="#B8A890" stroke-width="1"/>'
        cardL = "M168 366 C154 370 146 380 146 396 C148 420 154 446 154 466 C150 474 148 482 148 490 L184 494 L182 440 L180 390 L184 368Z"
        for cd in (cardL, mirror(cardL)):
            o += P(cd, f"url(#{k}mu)", MUL)+clip(cd, sh("M130 360 L162 360 L164 500 L130 500Z", MUS, 0.7))
            o += clip(cd, "".join(line(f"M{x} 372 L{x+2} 496", MUS, 1.1, 0.55) for x in range(150, 260, 7)))   # tricô
        o += P("M148 480 Q166 486 184 488 L184 496 L148 492Z M252 480 Q234 486 216 488 L216 496 L252 492Z", "#D8A040", MUL, 1.4)   # barra canelada
        for y in (408, 436, 464): o += f'<circle cx="187" cy="{y}" r="3.4" fill="#8A5A2A" stroke="#4A2A10" stroke-width="1"/><circle cx="186" cy="{y-1}" r="1" fill="#C8905A"/>'
        o += P("M222 446 L244 444 L246 466 L224 468Z", "#D8A040", MUL, 1.3)+stitch("M224 450 L244 448", MUL)   # bolso
        o += P("M174 362 Q164 374 170 386 Q186 388 196 374Z", "#FFFDF8", "#B8A890", 1.4)+P(mirror("M174 362 Q164 374 170 386 Q186 388 196 374Z"), "#FFFDF8", "#B8A890", 1.4)
        o += line("M172 368 Q178 378 190 376 M228 368 Q222 378 210 376", "#E0D4C0", 1.2, 0.9)   # babado da gola
        o += line("M184 366 Q200 400 216 366", "#E8B83A", 1.6, 1)+'<path d="M200 398 L194 408 L200 416 L206 408Z" fill="#7AE0D8" stroke="#2E8A8A" stroke-width="1.2"/>'   # colar
        o += line("M244 372 L162 500", "#8A4A2A", 4, 1)+line("M244 372 L162 500", "#B87A4A", 1.6, 1)   # alça da bolsa
        o += P("M136 492 L182 488 C188 506 186 526 180 534 L140 538 C132 524 132 506 136 492Z", "#B8703A", "#5A2A10", 1.6)
        o += P("M136 492 L182 488 L180 508 Q158 516 136 510Z", "#C8804A", "#5A2A10", 1.4)+'<circle cx="158" cy="510" r="3.6" fill="#E8C040" stroke="#7A5A10" stroke-width="1"/>'
        o += stitch("M140 528 L178 524", "#5A2A10", 1)
        return o
    def lower():
        o = grad(k+"te", [(0, "#3AA0A0"), (1, TE)])
        sk_ = "M150 486 L250 486 C266 540 280 610 292 680 Q272 690 252 684 Q234 694 216 686 Q200 694 184 686 Q166 694 148 684 Q128 690 108 680 C120 610 134 540 150 486Z"
        o += P(sk_, f"url(#{k}te)", TEL)+clip(sk_, sh("M100 480 L156 480 L126 700 L100 700Z", TES, 0.8)+sh("M100 664 L300 664 L300 700 L100 700Z", "#FFFFFF", 0.18))
        o += "".join(line(f"M{x0} 492 L{x1} 684", TEL, 1.4, 0.6) for x0, x1 in ((166, 136), (184, 168), (200, 200), (216, 232), (234, 264)))
        o += line("M112 672 Q200 686 288 672", "#E8D8A0", 2.4, 0.8)
        o += P("M148 484 L252 484 L252 498 L148 498Z", "#6A3A1A", "#2A1406", 1.4)+P("M192 482 L208 482 L208 500 L192 500Z", "#E8C040", "#7A5A10", 1.2)
        return o
    def shoes():
        bL = "M166 720 L194 720 L196 780 C197 794 192 802 178 803 C160 804 148 800 148 792 C148 780 158 772 166 760Z"
        o = pair(bL, "#8A4A24", "#3A1A08", "#5A2A10")
        o += line("M168 734 L192 738 M168 748 L192 752 M232 734 L208 738 M232 748 L208 752", "#E8C890", 1.6, 1)
        o += line("M152 790 Q162 782 172 784 M248 790 Q238 782 228 784", "#FFFFFF", 2, 0.45)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#4A1608", hairS="#7A2C12", hairg=("#D8784A", "#A2441E", "#6A260E"),
             irisg=("#0E3A22", "#2A9A5A", "#A8F0C0"), iris=("#082A18",), blush="#F2A0A0", browc="#6A2A12", brow_w=3.0,
             lash_t=1.1, flick=0.6, lashc="#2A120A", eye_s=0.98,
             back=back, back_bot=548, front=front, legs="skin", shoes=shoes, lower=lower, upper=upper,
             sleeve=(MU, MUL, MUS), cuff=("#F4E6C8", "#B8A070"),
             back_extra=[P(lockL, "HAIR", "#4A1608"), P(mirror(lockL), "HAIR", "#4A1608")],
             hair_lines=hair_lines, shine=shine, face_extra=[brincos],
             mouth='<path d="M186 310 Q200 320 214 310 Q200 316 186 310Z" fill="#D45A6A" stroke="#A83A4A" stroke-width="1.6" stroke-linejoin="round"/>',
             top_extra=[clip_flor], body_s=(1.0, 1.0))
    C = apply_expr(C, expr, kw)
    C["top_extra"] = [clip_flor]+[x for x in C.get("top_extra", []) if x != clip_flor]
    if brincos not in C["face_extra"]: C["face_extra"] = [brincos]+C["face_extra"]
    C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'coracao')
    return d, nariz_padrao(b, 2.2)

# =====================================================================================  RAFAEL
RSK = ("#E8B48E", "#A06A48", "#D09A74")
def rafael(expr="sorriso", **kw):
    SK, SKL, SKS = RSK
    OL_, OLL, OLS = "#6E7E4A", "#2E3A18", "#56663A"      # jaqueta bomber oliva
    JE, JEL, JES = "#2E3E6A", "#121A34", "#24325A"      # jeans escuro
    k = uid()
    outer = "M302 232 C316 176 314 126 296 96 C270 58 234 44 200 44 C166 44 128 58 104 96 C86 126 84 176 98 232 "
    pts = [(98, 228), (112, 188), (132, 204), (150, 166), (176, 186), (204, 160), (232, 180), (258, 168), (280, 196), (302, 228)]
    front = outer+lock_curve(pts)+"Z"
    topete = ('<path d="M150 70 C150 30 210 14 250 36 C230 34 214 44 210 60 C232 46 266 52 278 74 C250 64 228 70 216 90 C200 70 170 64 150 70Z" fill="HAIR" stroke="#140A04" stroke-width="2"/>'
              '<path d="M176 46 Q206 30 238 38" stroke="#8A6A50" stroke-width="3" fill="none" opacity="0.6" stroke-linecap="round"/>')
    hair_lines = [line("M130 92 Q120 140 118 196 M166 70 Q156 120 150 166 M214 64 Q224 110 230 178 M260 84 Q276 130 280 194", "#140A04", 1.6, 0.55)]
    shine = '<path d="M124 104 Q158 80 196 78 L190 90 Q160 94 132 112Z M212 80 Q248 82 272 104 L264 112 Q242 94 216 90Z" fill="#C8A88A" opacity="0.45"/>'
    barba = ('<path d="M112 262 C118 310 150 342 200 348 C250 342 282 310 288 262 C278 300 246 324 200 328 C154 324 122 300 112 262Z" fill="#5A3A2A" opacity="0.16"/>'
             '<path d="M178 300 Q200 292 222 300 Q210 304 200 302 Q190 304 178 300Z" fill="#5A3A2A" opacity="0.2"/>')
    def upper():
        o = grad(k+"ol", [(0, "#7E8E58"), (1, OL_)])
        o += P(MTORSO, "#2A2A32", "#0E0E14")   # camiseta escura por baixo
        o += '<circle cx="200" cy="430" r="16" fill="#F2A03A" opacity="0.9"/><path d="M180 446 L220 446" stroke="#F2A03A" stroke-width="3"/>' + line("M184 452 L216 452", "#F2A03A", 2, 0.8)
        jL = "M164 366 C148 370 142 382 142 398 C142 430 144 460 146 498 L186 502 L188 440 L184 396 L178 366Z"
        for jd in (jL, mirror(jL)):
            o += P(jd, f"url(#{k}ol)", OLL)+clip(jd, sh("M130 360 L160 360 L162 510 L130 510Z", OLS, 0.75))
        o += line("M150 420 Q160 430 172 426 M250 420 Q240 430 228 426 M152 470 Q166 478 180 472", OLL, 1.3, 0.55)   # dobras
        o += line("M186 402 L187 500", "#C8C8D0", 3, 1)+line("M186 402 L187 500", "#8A8A96", 1, 1)   # zíper
        o += P("M180 396 L192 396 L192 410 L180 410Z", "#D8D8E0", "#6A6A76", 1)
        o += P("M162 362 Q200 352 238 362 L232 376 Q200 368 168 376Z", "#3E4A26", "#1E2610", 1.4)   # gola canelada
        o += "".join(line(f"M{x} 362 L{x+1} 375", "#2A3416", 1, 0.7) for x in range(170, 232, 6))
        o += P("M144 488 Q200 496 256 488 L256 506 Q200 514 144 506Z", "#3E4A26", "#1E2610", 1.4)   # barra canelada
        o += "".join(line(f"M{x} 490 L{x} 508", "#2A3416", 1, 0.7) for x in range(150, 254, 6))
        o += P("M214 410 L240 408 L240 418 L214 420Z", "#56663A", OLL, 1.2)+line("M216 414 L238 412", "#C8C8D0", 1.6, 1)   # bolso com zíper
        return o
    def lower():
        o = grad(k+"je", [(0, "#3A4E86"), (1, JE)])
        RP = PANTS.replace("768", "746")
        o += P(RP, f"url(#{k}je)", JEL)+clip(RP, sh("M140 496 L178 496 L174 780 L140 780Z", JES, 0.75)+sh("M196 540 L204 540 L210 780 L190 780Z", JES))
        o += stitch("M166 506 Q172 532 192 530 M234 506 Q228 532 208 530 M200 502 L200 548", "#E8B84A", 1.1, 0.8)
        o += line("M170 600 Q180 606 190 602 M230 600 Q220 606 210 602 M164 690 Q176 696 188 692 M236 690 Q224 696 212 692", JEL, 1.3, 0.6)   # vincos
        o += P("M156 724 L194 724 L193 746 L157 746Z", "#4A5E96", JEL, 1.2)+P(mirror("M156 724 L194 724 L193 746 L157 746Z"), "#4A5E96", JEL, 1.2)   # barra dobrada
        o += P("M150 500 L250 500 L250 514 L150 514Z", "#5A3A22", "#2A1406", 1.4)+P("M192 498 L208 498 L208 516 L192 516Z", "#C8C8D0", "#5A5A66", 1.2)
        return o
    def shoes():
        snL = "M158 762 C146 766 136 780 138 792 C140 802 156 804 180 803 C196 802 200 796 199 786 C198 774 196 766 192 762Z"
        o = P("M162 740 L192 740 L192 768 L162 768Z", "#3A3A44", "#14141A", 1.2)+P(mirror("M162 740 L192 740 L192 768 L162 768Z"), "#3A3A44", "#14141A", 1.2)   # meias
        o += pair(snL, "#FFFFFF", "#7C8296", "#D8DCE6")
        sole = "M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z"
        o += P(sole, "#E8603A", "#7A2A10", 1.4)+P(mirror(sole), "#E8603A", "#7A2A10", 1.4)
        o += line("M162 770 L184 774 M160 778 L184 780 M238 770 L216 774 M240 778 L216 780", "#7C8296", 1.6, 1)
        o += line("M146 786 Q160 776 176 784 M254 786 Q240 776 224 784", "#2E3E6A", 2.2, 0.9)   # faixa lateral
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#140A04", hairS="#2A1A10", hairg=("#5A4030", "#2E1E12", "#1A0E06"),
             irisg=("#2A1608", "#8A5424", "#E0B070"), iris=("#1A0E04",), blush="#E09A80", browc="#1A0E06", brow_w=4.8,
             lash_t=0.5, flick=0.25, lashc="#1A0E06", eye_s=0.9,
             front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(OL_, OLL, OLS), cuff=("#3E4A26", "#1E2610"),
             back_extra=[topete], hair_lines=hair_lines, shine=shine, face_extra=[barba],
             mouth='<path d="M188 312 Q200 318 212 311" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
             body_s=(1.06, 1.0))
    C = apply_expr(C, expr, kw)
    if barba not in C["face_extra"]: C["face_extra"] = [barba]+C["face_extra"]
    C["top_extra"] = [topete.replace("HAIR", "url(#tpg)")]+list(C.get("top_extra", []))
    C = masculino(C); C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_medio')
    b = nariz_padrao(b)
    return d+'<defs><linearGradient id="tpg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A4030"/><stop offset="1" stop-color="#2E1E12"/></linearGradient></defs>', b

FN["helena"] = helena; FN["rafael"] = rafael
SLEEVES["helena"] = (("#E8B04A", "#8A5A14", "#C8902E"), ("#F4E6C8", "#B8A070"), HSK)
SLEEVES["rafael"] = (("#6E7E4A", "#2E3A18", "#56663A"), ("#3E4A26", "#1E2610"), RSK)
L.BODY_S["helena"] = (1.0, 1.0); L.BODY_S["rafael"] = (1.06, 1.0)
L.SITC["helena"] = (("#2E8A8A", "#0E4A4E"), ("#FBE3D2", "#C98E74"), ("#8A4A24", "#3A1A08"))
L.SITC["rafael"] = (("#2E3E6A", "#121A34"), ("#2E3E6A", "#121A34"), ("#FFFFFF", "#7C8296"))

# patch e relógio presos ao braço esquerdo do Rafael (acompanham o movimento)
armfix.DECOR[SLEEVES["rafael"][0][0]] = {"l": (
    P("M126 420 L142 418 L142 436 L126 438Z", "#E8603A", "#7A2A10", 1.2),
    '<rect x="117" y="482" width="27" height="12" rx="3" fill="#2A2A32"/><circle cx="130.5" cy="488" r="6" fill="#D8D8E0" stroke="#4A4A56" stroke-width="1.6"/><path d="M130.5 484 L130.5 488 L133.5 489" stroke="#2A2A32" stroke-width="1.2"/>')}

# ---- padrão do projeto: nariz um pouco mais alto e maior que o do traço base (use em todo personagem novo)
import re as _re_n
def nariz_padrao(b, w=2.3):
    out, n = _re_n.subn(r'<path d="M202 292 Q205 296 201 298" stroke="([^"]+)" stroke-width="1.8"',
                        lambda m: f'<path d="M201 280 Q207.5 288 200 292" stroke="{m.group(1)}" stroke-width="{w}"', b)
    assert n == 1, "nariz não encontrado — personagem sairia sem nariz"
    return out

# ---- padrão do projeto: cada personagem tem seu formato de rosto; masculinos com traços mais masculinos
FACE_BASE = "M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 C280 306 308 262 308 200 C308 128 262 92 200 92 C138 92 92 128 92 200Z"
_TOPO = "C308 128 262 92 200 92 C138 92 92 128 92 200Z"
ROSTOS = {
    "oval":        FACE_BASE,
    "coracao":     "M92 200 C92 256 122 298 162 322 C180 333 192 342 200 342 C208 342 220 333 238 322 C278 298 308 256 308 200 "+_TOPO,
    "redondo":     "M88 200 C88 272 126 318 168 330 C182 334 192 336 200 336 C208 336 218 334 232 330 C274 318 312 272 312 200 C312 126 264 90 200 90 C136 90 88 126 88 200Z",
    "oval_fino":   "M94 200 C94 264 120 310 160 330 C176 337 190 340 200 340 C210 340 224 337 240 330 C280 310 306 264 306 200 C306 130 262 94 200 94 C138 94 94 130 94 200Z",
    "oval_longo":  "M94 200 C94 268 116 314 156 336 C174 345 190 348 200 348 C210 348 226 345 244 336 C284 314 306 268 306 200 C306 130 262 94 200 94 C138 94 94 130 94 200Z",
    # masculinos
    "quadrado":    "M91 200 C91 266 116 308 156 326 C174 334 188 337 200 337 C212 337 226 334 244 326 C284 308 309 266 309 200 "+_TOPO,
    "retangular":  "M92 200 C92 268 116 310 158 330 C176 337 189 339 200 339 C211 339 224 337 242 330 C284 310 308 268 308 200 "+_TOPO,
    "diamante":    "M92 200 C93 260 118 304 158 326 C176 336 190 338 200 338 C210 338 224 336 242 326 C282 304 307 260 308 200 "+_TOPO,
    "longo":       "M93 200 C93 266 116 312 156 332 C174 341 189 343 200 343 C211 343 226 341 244 332 C284 312 307 266 307 200 "+_TOPO,
    "v_anguloso":  "M93 200 C93 262 118 306 158 328 C176 337 190 340 200 340 C210 340 224 337 242 328 C282 306 307 262 307 200 "+_TOPO,
    "largo":       "M89 200 C89 266 116 310 160 328 C178 335 191 337 200 337 C209 337 222 335 240 328 C284 310 311 266 311 200 C311 126 264 90 200 90 C136 90 89 126 89 200Z",
}
ROSTOS["maxilar_normal"] = FACE_BASE.replace("M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 C280 306 308 262 308 200", "M92 200 C92 264 120 308 160 326 C176 333 190 336 200 336 C210 336 224 333 240 326 C280 308 308 264 308 200")
ROSTOS["maxilar_medio"] = "M93 200 C93 260 118 306 158 328 C176 338 190 341 200 341 C210 341 224 338 242 328 C282 306 307 260 307 200 "+_TOPO   # queixo firme, sem alargar a bochecha
ROSTOS["maxilar_definido"] = "M91 200 C91 246 97 276 110 296 Q122 312 148 326 C170 338 187 342 200 342 C213 342 230 338 252 326 Q278 312 290 296 C303 276 309 246 309 200 "+_TOPO
def aplicar_rosto(b, nome):
    if nome in (None, "oval"): return b
    assert FACE_BASE in b, "rosto base não encontrado"
    return b.replace(FACE_BASE, ROSTOS[nome])
def masculino(C):
    """olhos mais estreitos e menores, sem cílio feminino, sobrancelha grossa e reta, blush quase nenhum, maxilar marcado."""
    C = dict(C)
    C["eye_s"] = min(C.get("eye_s", 1.0), 0.86); C["eye_hy"] = 0.8
    C["lash_t"] = 0.15; C["flick"] = 0.0
    C["brow_w"] = max(C.get("brow_w", 3), 5.6)
    C["blush"] = C["sk"]
    C["masc"] = True
    C["face_extra"] = list(C.get("face_extra", []))+['<path d="M150 320 Q174 336 200 338 Q226 336 250 320" stroke="#000" stroke-width="2" fill="none" opacity="0.06"/>']
    return C

import olho_v22   # olhos V2.2 disponíveis para todos
armfix.V22_ALL = True   # mãos detalhadas em todos os personagens
