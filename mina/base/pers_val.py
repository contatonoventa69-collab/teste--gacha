"""VALENTINA — ilustradora, primeira personagem no acabamento Mina V2.2."""
from pers_n import *
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix, olho_v22

VSK = ("#EEC8A6", "#A87A58", "#DCB08C")
def valentina(expr="sorrindo", **kw):
    SK, SKL, SKS = VSK
    BZ, BZL, BZS = "#D88C98", "#7A3A46", "#C0727E"      # blazer rosa-antigo
    CL, CLL, CLS = "#26242E", "#08080C", "#1C1A24"      # calça pantalona preta
    k = uid()
    soft = (f'<defs><filter id="{k}bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>'
            f'<linearGradient id="{k}tip" x1="0" y1="0" x2="0" y2="1"><stop offset="0.38" stop-color="#4AB8B0" stop-opacity="0"/><stop offset="0.95" stop-color="#2E9A9A" stop-opacity="0.85"/></linearGradient>'
            f'<linearGradient id="{k}bz" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ECA8B2"/><stop offset="0.6" stop-color="{BZ}"/><stop offset="1" stop-color="#B86A78"/></linearGradient>'
            f'<linearGradient id="{k}cl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3846"/><stop offset="1" stop-color="{CL}"/></linearGradient></defs>')
    back = ("M80 162 C70 86 132 34 200 34 C268 34 330 86 320 162 C330 236 318 300 334 362 C346 420 324 470 340 524 "
            "C326 546 312 532 298 548 C288 530 272 546 260 536 L140 536 C128 546 112 530 102 548 C88 532 74 546 60 524 "
            "C76 470 54 420 66 362 C82 300 70 236 80 162Z")
    # franja cortina (dividida no meio) + mechas laterais onduladas
    pts = [(96, 232), (104, 198), (118, 228), (128, 186), (144, 210), (158, 168), (178, 194), (196, 148), (204, 148), (222, 194), (242, 168), (256, 210), (272, 186), (282, 228), (296, 198), (304, 232)]
    outer = "M304 232 C332 188 330 116 300 84 C270 50 234 38 200 38 C166 38 130 50 100 84 C70 116 68 188 96 232 "
    front = outer+lock_curve(pts)+"Z"
    lockL = "M98 196 C80 244 96 300 82 352 C72 392 90 430 86 470 C100 482 114 466 112 446 C110 410 124 380 118 340 C114 300 124 250 120 206Z"
    tips = soft+clip(back, f'<rect x="40" y="200" width="320" height="360" fill="url(#{k}tip)"/>')
    tipsL = clip(lockL, f'<rect x="60" y="200" width="80" height="300" fill="url(#{k}tip)"/>')+clip(mirror(lockL), f'<rect x="260" y="200" width="80" height="300" fill="url(#{k}tip)"/>')
    hair_lines = [line("M200 44 L200 120 M150 56 Q130 110 128 170 M250 56 Q270 110 272 170 M176 48 Q166 96 166 138 M224 48 Q234 96 234 138", "#8A6AA8", 1.5, 0.55),
                  line("M72 300 Q88 360 72 420 Q66 470 80 512 M328 300 Q312 360 328 420 Q334 470 320 512", "#6A5088", 1.6, 0.5),
                  line("M92 230 Q100 300 90 360 M308 230 Q300 300 310 360", "#FFFFFF", 2, 0.35)]   # fios de luz
    shine = ('<path d="M118 100 Q156 64 196 60 L192 74 Q158 80 128 110Z M212 60 Q252 64 284 100 L274 110 Q246 80 216 74Z" fill="#FFFFFF" opacity="0.55"/>'
             '<path d="M150 72 l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3Z" fill="#FFFFFF" opacity="0.8"/>')
    franja_sombra = f'<path d="M110 222 L120 236 L130 196 L146 220 L160 178 L178 204 L198 160 L202 160 L222 204 L240 178 L254 220 L270 196 L280 236 L290 222 L290 190 L110 190Z" fill="#D8A088" opacity="0.28" filter="url(#{k}bl)"/>'
    grampo = '<g transform="translate(118,176) rotate(-30)"><rect x="-16" y="-4" width="32" height="8" rx="4" fill="#F2D27A" stroke="#9A7A20" stroke-width="1.4"/><rect x="-16" y="5" width="28" height="5" rx="2.5" fill="#E8607A" stroke="#8A2036" stroke-width="1.2"/></g>'
    brincos = "".join(f'<path transform="translate({x},284)" d="M0 -6 L5 0 L0 6 L-5 0Z" fill="#4AB8B0" stroke="#1E6A66" stroke-width="1.2"/><circle cx="{x}" cy="276" r="2" fill="#F2D27A"/>' for x in (106, 294))
    sombra_pesc = f'<path d="M168 330 Q200 350 232 330 L232 346 Q200 362 168 346Z" fill="{SKS}" opacity="0.0"/>'
    def upper():
        o = grad(k+"tee", [(0, "#FFFFFF"), (1, "#E8E6EE")])
        o += P(FTORSO, f"url(#{k}tee)", "#9A98A8")+clip(FTORSO, sh("M130 360 L164 360 L166 510 L130 510Z", "#DCDAE4", 0.9))
        o += P("M182 360 Q200 376 218 360", "none", "#9A98A8", 2)   # gola da camiseta
        o += ('<g transform="translate(200,440)"><circle r="17" fill="#4AB8B0" opacity="0.9"/><path d="M-9 4 Q0 -14 9 4" stroke="#FFFFFF" stroke-width="2.4" fill="none"/>'
              '<path d="M-6 10 l12 0" stroke="#FFFFFF" stroke-width="2"/></g>')   # estampa (pincel/sol)
        o += clip(FTORSO, f'<path d="M150 372 Q200 388 250 372 L250 392 Q200 404 150 392Z" fill="#8A88A0" opacity="0.25" filter="url(#{k}bl)"/>')
        bL = "M166 358 C150 364 140 378 140 396 C140 432 138 476 136 522 L182 528 L184 470 L180 404 L186 362Z"
        for bd in (bL, mirror(bL)):
            o += P(bd, f"url(#{k}bz)", BZL)+clip(bd, sh("M124 360 L156 360 L156 540 L124 540Z", BZS, 0.75)
                                                    + line("M146 430 Q160 440 176 434 M144 486 Q158 494 176 488", BZL, 1.3, 0.5))   # dobras
        lap = "M166 358 L186 362 L184 420 L170 398 L156 378Z"
        o += P(lap, "#E4A0AA", BZL, 1.5)+P(mirror(lap), "#E4A0AA", BZL, 1.5)+line("M168 364 L182 412 M232 364 L218 412", "#FFFFFF", 1.4, 0.45)   # lapelas
        o += P("M146 476 L172 474 L172 482 L146 484Z", BZS, BZL, 1.2)+P(mirror("M146 476 L172 474 L172 482 L146 484Z"), BZS, BZL, 1.2)   # bolsos
        o += '<circle cx="184" cy="470" r="4" fill="#F2D27A" stroke="#9A7A20" stroke-width="1.2"/>'
        o += P("M226 408 L246 406 L246 414 L226 416Z", BZS, BZL, 1.1)+'<path d="M230 408 L228 396 L234 400 L238 392 L240 406Z" fill="#4AB8B0" stroke="#1E6A66" stroke-width="1"/>'   # lencinho
        # fone de ouvido no pescoço
        o += ('<path d="M156 366 Q200 400 244 366" stroke="#2E9A9A" stroke-width="6" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="156" cy="370" rx="12" ry="15" fill="#4AB8B0" stroke="#1E6A66" stroke-width="2"/><ellipse cx="244" cy="370" rx="12" ry="15" fill="#4AB8B0" stroke="#1E6A66" stroke-width="2"/>'
              '<ellipse cx="153" cy="366" rx="4" ry="6" fill="#FFFFFF" opacity="0.5"/><ellipse cx="241" cy="366" rx="4" ry="6" fill="#FFFFFF" opacity="0.5"/>')
        return o
    def lower():
        CP = "M148 500 L252 500 C256 560 258 660 262 744 L206 744 C206 680 204 610 202 556 L198 556 C196 610 194 680 194 744 L138 744 C142 660 144 560 148 500Z"   # pantalona
        o = P(CP, f"url(#{k}cl)", CLL)+clip(CP, sh("M130 496 L170 496 L160 760 L130 760Z", CLS, 0.8)+line("M172 540 L168 740 M228 540 L232 740", "#4A4858", 1.6, 0.7)
                                             + line("M160 600 Q170 640 162 700 M240 600 Q230 640 238 700", "#4A4858", 1.2, 0.45))
        o += P("M148 500 L252 500 L252 512 L148 512Z", "#3A3846", CLL, 1.2)
        return o
    def shoes():
        tor = "M164 736 L190 736 L191 764 L163 764Z"
        o = P(tor, SK, SKL, 1.2)+P(mirror(tor), SK, SKL, 1.2)
        up = "M162 752 C160 760 154 770 152 780 C150 790 156 796 166 796 L190 796 C198 796 201 790 200 782 C199 772 197 760 194 752 Q178 748 162 752Z"
        o += pair(up, "#FFFFFF", "#7A7488", "#E8E4EE")
        for f in (lambda d: d, mirror):
            o += P(f("M154 784 C153 794 158 800 166 800 L190 800 C198 800 202 794 201 784 C190 788 166 788 154 784Z"), "#F6EEF0", "#7A7488", 1.3)
            o += line(f("M156 795 L199 795"), "#D8C8CC", 1.1, 0.9)
            o += P(f("M170 752 Q179 747 188 752 L188 762 L170 762Z"), "#F4F0F6", "#7A7488", 1.1)
            o += line(f("M168 758 L188 764 M188 758 L168 764 M168 764 L188 770 M188 764 L168 770"), "#D88C98", 1.6, 1)
            o += line(f("M155 778 Q164 768 176 772"), "#4AB8B0", 2.6, 1)
            o += line(f("M158 788 Q168 782 178 784"), "#FFFFFF", 1.6, 0.5)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#5A3E7A", hairS="#9A7AC0", hairg=("#E8D8F6", "#C8B0E6", "#9A7AC8"),
             irisg=("#3A2004", "#C88A1E", "#FFE6A0"), iris=("#2A1402",), blush="#F0A0A0", browc="#6A4A8A", brow_w=3.0,
             lash_t=1.1, flick=0.8, lashc="#2A1830", eye_s=1.0, v22=True,
             back=back, back_bot=540, front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(BZ, BZL, BZS), cuff=("#FFFFFF", "#9A98A8"),
             back_extra=[tips, P(lockL, "HAIR", "#5A3E7A"), P(mirror(lockL), "HAIR", "#5A3E7A"), tipsL],
             hair_lines=hair_lines, shine=shine, face_extra=[franja_sombra, brincos],
             mouth='<path d="M187 311 Q200 320 213 311 Q200 316 187 311Z" fill="#C8586A" stroke="#9A3A4A" stroke-width="1.6" stroke-linejoin="round"/>',
             top_extra=[grampo], body_s=(1.0, 1.0))
    C = apply_expr(C, expr, kw)
    C["v22"] = True
    for e in (franja_sombra, brincos):
        if e not in C["face_extra"]: C["face_extra"] = [e]+C["face_extra"]
    if grampo not in C.get("top_extra", []): C["top_extra"] = list(C.get("top_extra", []))+[grampo]
    d, b = char(C)
    b = aplicar_rosto(b, 'oval_fino')
    return d, nariz_padrao(b, 2.1)

FN["valentina"] = valentina
SLEEVES["valentina"] = (("#D88C98", "#7A3A46", "#C0727E"), ("#FFFFFF", "#9A98A8"), VSK)
L.BODY_S["valentina"] = (1.0, 1.0)
L.SITC["valentina"] = (("#26242E", "#08080C"), ("#26242E", "#08080C"), ("#FFFFFF", "#7A7488"))
armfix.V22.add("#D88C98")
armfix.DECOR["#D88C98"] = {s: ('<path d="M124 380 Q138 372 150 378" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.35"/>',
                               '<path d="M118 486 L145 488" stroke="#7A3A46" stroke-width="1.4" opacity="0.7"/>') for s in ("l", "r")}
