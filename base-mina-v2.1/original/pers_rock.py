"""DANTE — roqueiro anos 90 (grunge) no traço Mina v2."""
import math
from pers_n import *
import olho_v22
from pers_n import grad, stitch, line, aplicar_rosto, masculino
import armfix

DSK = ("#F2CDB0", "#B07E60", "#E2B494")
def guitarra():
    """guitarra no corpo (coordenadas do corpo): corpo no quadril direito da tela, braço subindo para a esquerda."""
    o = '<g transform="rotate(28 236 520)">'
    o += '<rect x="58" y="510" width="150" height="18" rx="4" fill="#5A3A20" stroke="#2A1608" stroke-width="2"/>'   # braço
    o += "".join(f'<path d="M{x} 511 L{x} 527" stroke="#C8C8D0" stroke-width="1.4"/>' for x in range(74, 206, 14))
    o += "".join(f'<circle cx="{x}" cy="519" r="2" fill="#F2E8D0"/>' for x in (95, 123, 151, 179))
    o += '<path d="M30 506 L64 508 L64 530 L30 534 Q22 520 30 506Z" fill="#1A1A22" stroke="#000" stroke-width="2"/>'   # mão da guitarra
    o += "".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#D8D8E0" stroke="#5A5A66"/>' for x, y in ((36, 504), (48, 505), (60, 506), (36, 536), (48, 535), (60, 533)))
    body = "M200 492 C214 470 246 474 254 488 C266 476 294 478 296 500 C298 516 286 520 290 536 C298 556 284 574 258 572 C240 570 228 562 214 568 C192 576 176 560 182 540 C186 526 196 520 194 508 Z"
    o += P(body, "#1E8A7A", "#0A3A34", 2.4)+clip(body, '<path d="M180 548 Q240 560 300 540 L300 580 L180 580Z" fill="#0E5A50" opacity="0.6"/>')
    o += P("M210 500 C230 494 252 500 256 516 C262 532 246 548 226 548 C210 548 204 534 214 522Z", "#F4F0E6", "#9A9488", 1.6)   # escudo
    o += '<rect x="226" y="506" width="8" height="26" rx="2" fill="#1A1A22"/><rect x="242" y="508" width="8" height="26" rx="2" fill="#1A1A22"/>'   # captadores
    o += "".join(f'<circle cx="{x}" cy="{y}" r="4.4" fill="#E8C040" stroke="#7A5A10"/>' for x, y in ((270, 548), (280, 534), (262, 560)))
    o += '<path d="M64 513 L270 513 M64 517 L270 517 M64 521 L270 521 M64 525 L270 525" stroke="#E8E8F0" stroke-width="0.8" opacity="0.9"/></g>'
    o += '<path d="M262 494 Q270 430 244 366" stroke="#1A1A20" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M262 494 Q270 430 244 366" stroke="#5A5A66" stroke-width="1.4" fill="none" stroke-dasharray="4 4"/>'   # correia
    return o

def dante(expr="sorriso", guitar=False, **kw):
    SK, SKL, SKS = DSK
    FL, FLL, FLS = "#B8323A", "#4A0E14", "#8E2028"      # camisa xadrez flanela
    JE, JEL, JES = "#8AB0D8", "#3A5A86", "#6E96C2"      # jeans lavado claro
    k = uid()
    back = ("M84 170 C74 90 132 38 200 38 C268 38 326 90 316 170 C324 240 320 300 334 360 C322 372 314 362 302 380 C292 366 282 378 272 370 "
            "L128 370 C118 378 108 366 98 380 C86 362 78 372 66 360 C80 300 76 240 84 170Z")
    outer = "M306 240 C326 186 322 112 292 80 C266 50 234 40 200 40 C166 40 134 50 108 80 C78 112 74 186 94 240 "
    pts = [(94, 240), (104, 196), (120, 214), (134, 168), (156, 150), (190, 130), (200, 110), (210, 130), (244, 150), (266, 168), (280, 214), (296, 196), (306, 240)]
    front = outer+lock_curve(pts)+"Z"
    mechaL = "M96 200 C82 250 92 300 84 352 C96 362 108 350 110 330 C116 290 112 250 118 214Z"
    hair_lines = [line("M128 76 Q116 140 112 210 M170 56 Q160 100 158 150 M236 56 Q252 100 252 150 M276 80 Q296 140 292 210 M200 44 L200 108", "#7A5A22", 1.6, 0.6),
                  line("M76 260 Q90 310 74 356 M324 260 Q310 310 326 356 M88 300 Q98 330 92 362 M312 300 Q302 330 308 362", "#6A4A1A", 1.6, 0.55)]
    _m = [("M184 90 C176 140 162 190 160 234 C172 196 184 160 200 126 L204 92Z", "M184 90 C176 140 162 190 160 234 C172 196 184 160 200 126", "#C8A04C"),
          ("M206 92 C224 130 244 168 258 212 C248 180 234 150 214 128 L198 96Z", "M206 92 C224 130 244 168 258 212 C248 180 234 150 214 128", "#D6AE58"),
          ("M152 108 C144 150 136 196 138 230 C144 204 152 178 164 156 L166 112Z", "M152 108 C144 150 136 196 138 230 C144 204 152 178 164 156", "#BC9446")]
    mechas = ""
    for n, (f, o, c) in enumerate(_m):   # raiz se dissolve no cabelo (degradê de opacidade), só a ponta tem contorno firme
        g = f"{k}m{n}"
        mechas += (f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="0" y1="104" x2="0" y2="146"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset="1" stop-color="{c}"/></linearGradient>'
                   f'<linearGradient id="{g}s" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="150"><stop offset="0" stop-color="#5A3E14" stop-opacity="0"/><stop offset="1" stop-color="#5A3E14"/></linearGradient></defs>'
                   f'<path d="{f}" fill="url(#{g})"/><path d="{o}" stroke="url(#{g}s)" stroke-width="1.5" fill="none" stroke-linejoin="round"/>')   # mechas soltas presas na raiz
    raiz = '<path d="M150 56 Q200 34 250 56 L240 70 Q200 52 160 70Z" fill="#6A4A1A" opacity="0.45"/>'   # raiz escura (descolorido)
    shine = '<path d="M118 102 Q152 72 190 66 L186 78 Q156 86 128 110Z M214 66 Q250 72 282 102 L274 110 Q246 86 218 78Z" fill="#FFF0C0" opacity="0.45"/>'
    barba = '<path d="M116 266 C122 312 152 342 200 348 C248 342 278 312 284 266 C274 302 244 326 200 330 C156 326 126 302 116 266Z" fill="#8A6A3A" opacity="0.32"/>'
    bigode = '<path d="M180 304 Q190 297 200 300 Q210 297 220 304 Q210 304 200 305 Q190 304 180 304Z" fill="#8A6A3A" opacity="0.34" stroke="none"/><path d="M191.6 303.3 l-0.0 1.6 M201.4 302.1 l0.5 1.6 M195.8 302.3 l0.5 1.6 M203.3 301.4 l0.4 1.6 M204.0 301.6 l0.5 1.6 M186.1 305.1 l-0.5 1.6 M184.4 303.9 l-0.3 1.6 M210.8 304.2 l-0.1 1.6 M192.3 302.6 l-0.2 1.6 M191.5 302.5 l-0.1 1.6 M215.9 304.6 l0.1 1.6 M199.0 301.7 l0.5 1.6 M210.8 303.5 l0.5 1.6 M199.2 302.4 l0.6 1.6 M204.5 302.2 l-0.4 1.6 M188.8 304.1 l0.6 1.6 M204.3 302.7 l0.1 1.6 M211.8 303.9 l-0.3 1.6 M200.7 302.3 l0.1 1.6 M207.7 301.8 l-0.5 1.6 M205.5 302.8 l0.6 1.6 M186.0 303.2 l0.4 1.6 M208.3 302.2 l-0.4 1.6 M202.9 301.1 l0.3 1.6 M193.6 302.9 l-0.5 1.6 M185.0 304.9 l-0.5 1.6 " stroke="#5A3E1A" stroke-width="0.9" opacity="0.55" stroke-linecap="round"/>'   # bigode por fazer (pontilhado)
    piercing = '<circle cx="232" cy="200" r="3" fill="#D8D8E0" stroke="#6A6A76" stroke-width="1"/><circle cx="238" cy="196" r="2.4" fill="#D8D8E0" stroke="#6A6A76" stroke-width="1"/>'   # na sobrancelha
    def upper():
        o = P(MTORSO, "#222228", "#08080C")   # camiseta da banda
        o += clip(MTORSO, '<path d="M150 470 L250 470 L250 500 L150 500Z" fill="#33333A"/>')
        o += '<text x="200" y="424" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="13" fill="#E8E0D0" letter-spacing="0.5">RUÍDO</text>'
        o += '<path d="M196 430 L188 448 L198 448 L192 466 L210 442 L200 442 L206 430Z" fill="#F2C840" stroke="#8A6A10" stroke-width="1"/>'
        o += line("M170 410 L176 404 M224 404 L230 410 M172 460 L178 456", "#E8E0D0", 1.2, 0.5)   # estampa gasta
        o += P("M176 362 Q200 352 224 362 L218 372 Q200 366 182 372Z", "#222228", "#08080C", 1.4)
        o += '<path d="M178 362 Q200 380 222 362" stroke="#141418" stroke-width="5" fill="none"/><path d="M196 377 L200 388 L204 377Z" fill="#E8E0D0" stroke="#5A5A66" stroke-width="1"/>'   # gargantilha com palheta
        fL = "M166 362 C150 368 142 380 142 396 C142 430 140 470 140 504 L176 508 L180 450 L176 400 L184 364Z"
        for fd in (fL, mirror(fL)):
            o += P(fd, FL, FLL)+clip(fd, sh("M130 360 L156 360 L156 520 L130 520Z", FLS, 0.8)
                                    + "".join(f'<path d="M120 {y} L290 {y}" stroke="#2A0A10" stroke-width="5" opacity="0.45"/>' for y in range(376, 520, 22))
                                    + "".join(f'<path d="M{x} 350 L{x} 520" stroke="#2A0A10" stroke-width="5" opacity="0.4"/>' for x in (150, 172, 228, 250))
                                    + "".join(f'<path d="M120 {y} L290 {y}" stroke="#F2D8C0" stroke-width="1" opacity="0.5"/>' for y in range(384, 520, 22)))
        o += P("M166 362 L184 364 L178 390 L164 378Z", "#9A2830", FLL, 1.2)+P(mirror("M166 362 L184 364 L178 390 L164 378Z"), "#9A2830", FLL, 1.2)   # gola
        o += P("M146 410 L168 408 L168 428 L146 430Z", FLS, FLL, 1.2)+P(mirror("M146 410 L168 408 L168 428 L146 430Z"), FLS, FLL, 1.2)   # bolsos
        o += "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#F2E8D8"/>' for x, y in ((174, 420), (172, 452), (171, 484)))
        if guitar: o += guitarra()
        return o
    def lower():
        o = grad(k+"je", [(0, "#A2C2E4"), (1, JE)])
        DP = PANTS.replace("768", "746")
        o += P(DP, f"url(#{k}je)", JEL)+clip(DP, sh("M140 496 L176 496 L172 780 L140 780Z", JES, 0.75))
        for x in (176, 224):   # rasgos no joelho
            o += f'<path d="M{x-14} 636 Q{x} 628 {x+14} 636 Q{x} 652 {x-14} 640Z" fill="{SK}" stroke="#F4F4F8" stroke-width="2"/>'
            o += line(f"M{x-12} 634 L{x+12} 634 M{x-10} 644 L{x+10} 644", "#F4F4F8", 1.6, 1)
        o += line("M182 560 L188 572 M214 700 L220 712", "#F4F4F8", 1.6, 0.9)   # desfiados
        o += stitch("M166 506 Q172 532 192 530 M234 506 Q228 532 208 530 M200 502 L200 548", "#E8B84A", 1.1, 0.8)
        o += P("M150 500 L250 500 L250 514 L150 514Z", "#1A1A20", "#000000", 1.4)+"".join(f'<circle cx="{x}" cy="507" r="2.4" fill="#D8D8E0"/>' for x in range(158, 250, 12))   # cinto de rebite
        o += '<path d="M242 512 Q262 560 236 580" stroke="#C8C8D0" stroke-width="3" fill="none" stroke-dasharray="5 2"/>'   # corrente da carteira
        return o
    def shoes():
        bL = "M158 740 L196 740 L198 786 C200 800 194 806 178 806 C156 807 136 804 134 792 C132 778 146 770 158 764Z"
        o = pair(bL, "#26262C", "#000000", "#3A3A42")
        sole = "M133 790 C134 806 156 809 180 808 C196 807 200 800 200 790Z"
        o += P(sole, "#111114", "#000000", 1.4)+P(mirror(sole), "#111114", "#000000", 1.4)
        o += line("M162 752 L190 756 M160 762 L190 765 M160 772 L188 774 M238 752 L210 756 M240 762 L210 765 M240 772 L212 774", "#C8C8D0", 1.8, 1)
        o += line("M140 796 L198 798 M260 796 L202 798", "#E8E8F0", 1.2, 0.5)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#5A3E14", hairS="#8A6A2A", hairg=("#E8C878", "#C8A050", "#8A6A2A"),
             irisg=("#1A3A5A", "#4A8AC0", "#C0E0F8"), iris=("#0A1A2A",), blush="#F0C8B8", browc="#4A3010", brow_w=5.4,
             lash_t=0.3, flick=0.1, lashc="#2A1A0A", eye_s=0.86,
             back=back, back_bot=380, front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(FL, FLL, FLS), cuff=("#2A0A10", "#14040A"),
             back_extra=[P(mechaL, "HAIR", "#5A3E14"), P(mirror(mechaL), "HAIR", "#5A3E14")],
             hair_lines=hair_lines, shine=shine, face_extra=[barba, bigode, piercing],
             mouth='<path d="M186 312 Q198 316 214 306" stroke="#9A4A3A" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
             top_extra=[raiz, mechas], body_s=(1.05, 1.0))
    C = apply_expr(C, expr, kw)
    for e in (barba, bigode, piercing):
        if e not in C["face_extra"]: C["face_extra"] = [e]+C["face_extra"]
    for e in (raiz, mechas):
        if e not in C.get("top_extra", []): C["top_extra"] = list(C.get("top_extra", []))+[e]
    C = masculino(C); C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_medio')
    # nariz um pouco mais alto e maior que o padrão
    import re as _re
    b = _re.sub(r'<path d="M202 292 Q205 296 201 298" stroke="([^"]+)" stroke-width="1.8"',
                r'<path d="M201 279 Q207.5 287 200 291" stroke="\1" stroke-width="2.3"', b)
    return d, b

FN["dante"] = dante
SLEEVES["dante"] = (("#B8323A", "#4A0E14", "#8E2028"), ("#2A0A10", "#14040A"), DSK)
L.BODY_S["dante"] = (1.05, 1.0)
L.SITC["dante"] = (("#8AB0D8", "#3A5A86"), ("#8AB0D8", "#3A5A86"), ("#26262C", "#000000"))
# xadrez nas mangas + munhequeira de rebites no braço esquerdo
_xad = "".join(f'<path d="M124 {y} L152 {y}" stroke="#2A0A10" stroke-width="4" opacity="0.4"/>' for y in (404, 426, 448)) + '<path d="M138 380 L134 452" stroke="#2A0A10" stroke-width="4" opacity="0.35"/>'
_xad2 = "".join(f'<path d="M118 {y} L144 {y}" stroke="#2A0A10" stroke-width="4" opacity="0.4"/>' for y in (468, 488)) + '<path d="M131 452 L130 500" stroke="#2A0A10" stroke-width="4" opacity="0.35"/>'
_band = '<rect x="115" y="494" width="31" height="16" rx="4" fill="#141418" stroke="#000" stroke-width="1.4"/>' + "".join(f'<circle cx="{x}" cy="502" r="2.4" fill="#D8D8E0"/>' for x in (121, 130.5, 140))
armfix.DECOR["#B8323A"] = {"l": (_xad, _xad2+_band), "r": (_xad, _xad2)}
