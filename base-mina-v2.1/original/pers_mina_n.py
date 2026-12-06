"""MINA no padrão novo (traço Mina v2 + detalhes do elenco)."""
from pers_n import *
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix

MSK = ("#FCE6DA", "#C8907A", "#F0CDBE")
def mina(expr="sorriso", **kw):
    SK, SKL, SKS = MSK
    NV, NVL, NVS = "#2E3E7E", "#121A44", "#22306A"      # azul-marinho
    BR, BRL, BRS = "#FFFFFF", "#9AA2B8", "#E2E6F0"      # blusa branca
    k = uid()
    back = ("M80 160 C72 84 132 34 200 34 C268 34 328 84 320 160 C328 250 322 340 334 420 C340 470 330 500 334 520 "
            "C320 536 306 524 294 538 C282 524 268 538 256 528 L144 528 C132 538 118 524 106 538 C94 524 80 536 66 520 "
            "C70 500 60 470 66 420 C78 340 72 250 80 160Z")
    pts = [(98, 230), (106, 176), (122, 208), (136, 158), (154, 198), (172, 150), (190, 194), (206, 146), (224, 192), (244, 152), (260, 198), (276, 164), (290, 210), (302, 232)]
    outer = "M302 232 C330 186 330 116 300 84 C270 50 234 38 200 38 C166 38 130 50 100 84 C70 116 72 180 98 230 "
    front = outer+lock_curve(pts)+"Z"
    lockL = "M98 200 C84 260 92 340 82 420 C82 450 94 466 106 458 C114 446 108 430 114 414 C120 340 116 270 120 210Z"
    ahoge = ('<path d="M196 42 C188 14 206 -4 228 2 C214 6 206 16 210 40Z" fill="#F6A6C6" stroke="#A8406E" stroke-width="2"/>')
    hair_lines = [line("M200 40 L200 92 M150 52 Q132 110 128 170 M250 52 Q268 110 272 170 M176 44 Q166 90 164 140 M224 44 Q234 90 236 140", "#C8608E", 1.6, 0.55),
                  line("M76 300 Q90 380 74 470 M86 430 Q98 480 88 520 M324 300 Q310 380 326 470 M314 430 Q302 480 312 520", "#B84C80", 1.6, 0.5)]
    shine = ('<path d="M118 100 Q156 66 196 62 L192 76 Q158 82 128 110Z M212 62 Q252 66 284 100 L274 110 Q246 82 216 76Z" fill="#FFFFFF" opacity="0.55"/>'
             '<path d="M150 74 l4 -10 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4Z" fill="#FFFFFF" opacity="0.8"/>')
    flor = ('<g transform="translate(274,96) rotate(20)">'
            + "".join(f'<ellipse cx="0" cy="-13" rx="8" ry="14" transform="rotate({a})" fill="#FFD84A" stroke="#B8860E" stroke-width="1.6"/>' for a in (0, 120, 240))
            + '<circle r="5.5" fill="#F29A2E" stroke="#A8600E" stroke-width="1.2"/></g>')
    soft = (f'<defs><filter id="{k}bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>'
            f'<linearGradient id="{k}hs" x1="0" y1="0" x2="0" y2="1"><stop offset="0.35" stop-color="#C04A80" stop-opacity="0"/><stop offset="1" stop-color="#B03C74" stop-opacity="0.45"/></linearGradient>'
            f'<linearGradient id="{k}lg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.10"/><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.06"/></linearGradient></defs>')
    hair_shade = soft+clip(back, f'<rect x="40" y="200" width="320" height="360" fill="url(#{k}hs)"/>')   # pontas do cabelo mais escuras
    franja_sombra = (f'<path d="M112 214 L124 230 L136 192 L154 222 L172 186 L190 218 L206 182 L224 216 L244 188 L260 220 L276 198 L290 226 L292 206 L110 206Z" '
                     f'fill="#E0A090" opacity="0.22" filter="url(#{k}bl)"/>')   # sombra suave da franja na testa
    def upper():
        o = grad(k+"br", [(0, "#FFFFFF"), (1, "#E8EBF4")])
        o += P(FTORSO, f"url(#{k}br)", BRL)+clip(FTORSO, sh("M130 360 L160 360 L162 510 L130 510Z", BRS, 0.9)+sh("M140 470 L260 470 L260 500 L140 500Z", "#E2E6F0", 0.8))
        o += clip(FTORSO, f'<path d="M140 400 Q200 418 260 400 L260 420 Q200 438 140 420Z" fill="#8A90B0" opacity="0.28" filter="url(#{k}bl)"/>'   # sombra da gola na blusa
                  + f'<rect x="130" y="350" width="140" height="160" fill="url(#{k}lg)"/>')
        gola = "M150 368 Q200 352 250 368 L262 404 Q232 400 214 410 L200 438 L186 410 Q168 400 138 404Z"
        o += grad(k+"nv", [(0, "#3E50A0"), (1, NV)])
        o += P(gola, f"url(#{k}nv)", NVL, 1.8)+line("M146 398 Q170 394 188 404 L200 428 L212 404 Q230 394 254 398", "#FFFFFF", 2.2, 0.95)   # gola marinheiro com listra
        o += P("M182 362 L200 392 L218 362 Q200 356 182 362Z", SK, SKL, 1.2)   # decote
        laco = ("M200 418 C186 404 168 406 168 420 C168 434 186 436 200 424 C214 436 232 434 232 420 C232 406 214 404 200 418Z")
        o += P(laco, "#E03A54", "#8A1428", 1.6)+P("M194 418 L206 418 L208 432 L192 432Z", "#C82A44", "#8A1428", 1.2)
        o += P("M196 430 L188 466 L198 458 L204 468 L208 430Z", "#E03A54", "#8A1428", 1.4)+'<path d="M176 414 Q182 410 188 414" stroke="#FFFFFF" stroke-width="1.6" fill="none" opacity="0.7"/>'
        o += line("M160 452 Q200 460 240 452", "#C8CCDA", 1.4, 0.8)
        o += f'<path d="M156 372 Q200 360 244 372" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.35"/>'   # brilho da gola
        return o
    def lower():
        legL = "M164 566 C160 610 165 640 168 664 C163 700 170 740 177 768 L190 768 C191 740 195 700 193 664 C194 640 197 610 197 566Z"
        o = clip(legL, f'<ellipse cx="200" cy="606" rx="78" ry="12" fill="#B07868" opacity="0.32" filter="url(#{k}bl)"/>')+clip(mirror(legL), f'<ellipse cx="200" cy="606" rx="78" ry="12" fill="#B07868" opacity="0.32" filter="url(#{k}bl)"/>')   # sombra da saia nas pernas
        o += grad(k+"sa", [(0, "#4658A8"), (0.55, "#33448A"), (1, "#24326E")])
        sa = "M150 488 L250 488 C262 520 274 560 284 600 Q266 610 250 602 Q234 612 216 604 Q200 612 184 604 Q166 612 150 602 Q134 610 116 600 C126 560 138 520 150 488Z"
        o += P(sa, f"url(#{k}sa)", NVL)+clip(sa, sh("M110 480 L156 480 L132 620 L110 620Z", NVS, 0.8)+sh("M110 586 L290 586 L290 620 L110 620Z", "#FFFFFF", 0.12))
        o += "".join(line(f"M{x0} 494 L{x1} 602", NVL, 1.4, 0.6) for x0, x1 in ((166, 140), (184, 168), (200, 200), (216, 232), (234, 260)))
        o += clip(sa, "".join(f'<path d="M{x0+3} 496 L{x1+4} 600" stroke="#5A6CC0" stroke-width="3" opacity="0.25"/>' for x0, x1 in ((166, 140), (184, 168), (200, 200), (216, 232), (234, 260))))   # luz nas pregas
        o += P("M148 484 L252 484 L252 496 L148 496Z", NV, NVL, 1.2)
        return o
    def shoes():
        lf = "M164 754 C152 760 146 776 148 788 C150 798 160 802 174 802 L188 802 C196 802 200 796 199 786 C198 772 196 762 192 754Z"
        o = pair(lf, "#2A2230", "#0A060E", "#3E3448")   # mocassim
        o += f'<defs><linearGradient id="{k}sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.18"/><stop offset="0.6" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>'
        o += P(lf, f"url(#{k}sh)", "none", 0)+P(mirror(lf), f"url(#{k}sh)", "none", 0)
        for f in (lambda d: d, mirror):
            o += P(f("M150 790 C150 800 160 804 174 804 L188 804 C196 804 200 800 200 790 C188 794 164 794 150 790Z"), "#14101A", "#000000", 1.2)
            o += line(f("M162 772 Q178 766 194 772"), "#4A4256", 3, 1)+line(f("M158 782 Q166 776 174 780"), "#FFFFFF", 1.8, 0.45)   # alça + brilho
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#A8406E", hairS="#E07AA6", hairg=("#FCD0E2", "#F4A8C8", "#E07AA6"),
             irisg=("#0E2A6A", "#3A7AD8", "#B8E0FF"), iris=("#081A44",), blush="#F4A0B4", browc="#A8406E", brow_w=3.0,
             lash_t=1.1, flick=0.8, lashc="#2A1424", eye_s=1.0,
             back=back, back_bot=530, front=front, legs="skin", socks=("#FBFBFE", "#9AA2B8", "#E0E4EE"),
             shoes=shoes, lower=lower, upper=upper,
             sleeve=(BR, BRL, BRS), cuff=(NV, NVL),
             back_extra=[hair_shade, P(lockL, "HAIR", "#A8406E"), P(mirror(lockL), "HAIR", "#A8406E"), ahoge.replace('fill="#F6A6C6"', 'fill="HAIR"')],
             hair_lines=hair_lines, shine=shine,
             mouth='<path d="M188 310 Q200 318 212 310" stroke="#A8304A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
             face_extra=[franja_sombra], top_extra=[flor], body_s=(1.0, 1.0))
    C = apply_expr(C, expr, kw)
    if franja_sombra not in C["face_extra"]: C["face_extra"] = [franja_sombra]+C["face_extra"]
    if flor not in C.get("top_extra", []): C["top_extra"] = [flor]+list(C.get("top_extra", []))
    C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'oval')
    return d, nariz_padrao(b, 2.0)

FN["mina"] = mina
SLEEVES["mina"] = (("#FFFFFF", "#9AA2B8", "#E2E6F0"), ("#2E3E7E", "#121A44"), MSK)
L.BODY_S["mina"] = (1.0, 1.0)
L.SITC["mina"] = (("#2E3E7E", "#121A44"), ("#FCE6DA", "#C8907A"), ("#2A2230", "#0A060E"))
armfix.DECOR["#FFFFFF"] = {s: ("", '<path d="M117 486 L145 488" stroke="#FFFFFF" stroke-width="1.6"/>') for s in ("l", "r")}
