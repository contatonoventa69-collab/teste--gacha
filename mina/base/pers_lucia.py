"""DRA. LÚCIA — médica, coque alto e jaleco, no traço Mina v2."""
from pers_n import *
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix, re as _re

LSK = ("#F6D8BE", "#B0846A", "#E8C0A2")
def lucia(expr="sorriso", **kw):
    SK, SKL, SKS = LSK
    JA, JAL, JAS = "#FFFFFF", "#8A96A8", "#E2E8F0"      # jaleco
    SC, SCL = "#3AA8A0", "#0E5A56"                      # pijama cirúrgico verde-água
    CA, CAL, CAS = "#5A6272", "#22262E", "#4A5262"      # calça grafite
    k = uid()
    back = "M90 170 C82 96 136 44 200 44 C264 44 318 96 310 170 C312 200 306 226 298 244 L102 244 C94 226 88 200 90 170Z"
    coque = ('<ellipse cx="200" cy="34" rx="44" ry="34" fill="HAIR" stroke="#0A0A10" stroke-width="2.2"/>'
             '<path d="M172 22 Q200 8 228 22 M166 38 Q200 26 234 38" stroke="#2A2A36" stroke-width="1.6" fill="none" opacity="0.7"/>'
             '<path d="M164 58 Q200 70 236 58 L232 66 Q200 78 168 66Z" fill="#E8607A" stroke="#8A2036" stroke-width="1.6"/>')   # coque com elástico rosa
    outer = "M306 236 C322 180 318 116 292 84 C266 54 234 46 200 46 C166 46 134 54 108 84 C82 116 78 180 94 236 "
    pts = [(94, 236), (100, 190), (114, 160), (138, 150), (176, 152), (214, 138), (244, 120), (266, 132), (282, 160), (296, 196), (306, 236)]
    front = outer+lock_curve(pts)+"Z"   # franja lateral
    hair_lines = [line("M128 80 Q170 64 220 72 M110 120 Q150 100 196 104 M236 70 Q278 90 292 140", "#2A2A36", 1.6, 0.55),
                  line("M220 120 Q250 112 270 130", "#3A3A48", 1.4, 0.6)]
    shine = '<path d="M122 96 Q160 66 206 64 L202 76 Q164 80 132 104Z" fill="#8A90B0" opacity="0.4"/>'
    brincos = "".join(f'<circle cx="{x}" cy="280" r="4" fill="#F4F0FF" stroke="#9A9AB8" stroke-width="1.2"/><circle cx="{x-1}" cy="279" r="1.2" fill="#FFFFFF"/>' for x in (106, 294))   # pérolas
    def upper():
        o = P(MTORSO, SC, SCL)+clip(MTORSO, sh("M130 360 L166 360 L170 510 L130 510Z", "#2E8A84", 0.8))   # blusa cirúrgica
        o += P("M182 360 L200 392 L218 360Z", SK, SKL, 1.2)+line("M182 360 L200 392 L218 360", "#2E8A84", 3, 1)   # decote V
        jL = "M166 358 C150 364 142 378 142 394 C142 430 140 480 138 540 L180 544 L182 470 L180 400 L184 360Z"
        o += grad(k+"ja", [(0, "#FFFFFF"), (1, "#EEF2F8")])
        for jd in (jL, mirror(jL)):
            o += P(jd, f"url(#{k}ja)", JAL)+clip(jd, sh("M126 360 L156 360 L156 560 L126 560Z", JAS, 0.9))
        lap = "M166 358 L184 360 L182 404 L168 386 L158 372Z"
        o += P(lap, "#F6F8FC", JAL, 1.3)+P(mirror(lap), "#F6F8FC", JAL, 1.3)   # lapelas
        o += P("M146 470 L174 468 L174 500 L146 502Z", "#F4F6FA", JAL, 1.2)+P(mirror("M146 470 L174 468 L174 500 L146 502Z"), "#F4F6FA", JAL, 1.2)   # bolsos
        o += P("M226 410 L252 408 L252 430 L226 432Z", "#F4F6FA", JAL, 1.2)   # bolso do peito
        o += '<rect x="230" y="398" width="4" height="18" rx="1.5" fill="#2A5AB8"/><rect x="238" y="400" width="4" height="16" rx="1.5" fill="#E8607A"/>'   # canetas
        o += P("M150 418 L176 416 L176 450 L150 452Z", "#FFFFFF", "#5A6A8A", 1.2)+'<rect x="154" y="422" width="10" height="12" fill="#B8C8E0"/>'+line("M166 424 L174 424 M166 430 L174 430 M154 440 L172 440", "#5A6A8A", 1.2, 0.9)   # crachá
        o += line("M163 418 L170 364", "#3A6AC8", 2, 1)
        # estetoscópio no pescoço
        o += '<path d="M172 362 Q160 392 168 430 Q174 452 196 456 Q218 452 222 430 L224 404" stroke="#2A2E38" stroke-width="4.4" fill="none" stroke-linecap="round"/>'
        o += '<path d="M228 362 Q238 380 224 404" stroke="#2A2E38" stroke-width="4.4" fill="none" stroke-linecap="round"/>'
        o += '<circle cx="196" cy="462" r="9" fill="#C8CED8" stroke="#4A505E" stroke-width="2"/><circle cx="196" cy="462" r="4" fill="#8A92A2"/>'
        return o
    def lower():
        CP = PANTS.replace("768", "744")
        o = P(CP, CA, CAL)+clip(CP, sh("M140 496 L176 496 L172 780 L140 780Z", CAS, 0.8))
        o += line("M180 560 L178 740 M220 560 L222 740", CAS, 1.4, 0.8)
        o += P("M138 530 Q160 540 182 544 L180 560 Q158 556 138 546Z", "#F2F5FA", JAL, 1.2)+P(mirror("M138 530 Q160 540 182 544 L180 560 Q158 556 138 546Z"), "#F2F5FA", JAL, 1.2)   # barra do jaleco
        return o
    def shoes():
        cl = "M162 750 C152 760 148 776 150 788 C152 798 160 802 172 802 L188 802 C196 802 200 796 199 786 C198 772 196 760 192 750 Q177 744 162 750Z"
        tor = "M164 736 L190 736 L191 766 L163 766Z"   # tornozelo/peito do pé ligando a calça ao calçado
        o = P(tor, SK, SKL, 1.2)+P(mirror(tor), SK, SKL, 1.2)+clip(tor, sh("M160 736 L190 736 L190 744 L160 744Z", SKS))+clip(mirror(tor), sh("M210 736 L240 736 L240 744 L210 744Z", SKS))
        o += pair(cl, "#FFFFFF", "#7A8498", "#E6EAF2")   # babuche branco
        for f in (lambda d: d, mirror):
            o += P(f("M150 790 C150 800 158 804 170 804 L188 804 C196 804 200 800 200 790 C186 794 164 794 150 790Z"), "#DDE2EC", "#7A8498", 1.2)
            o += "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#C8D0DE"/>' for x, y in ([(168, 772), (178, 770), (188, 772), (173, 780), (183, 780)] if f is not mirror else [(232, 772), (222, 770), (212, 772), (227, 780), (217, 780)]))
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#0A0A10", hairS="#2A2A36", hairg=("#3A3A4A", "#1A1A24", "#0A0A12"),
             irisg=("#1A0E06", "#5A3418", "#B88A5A"), iris=("#120802",), blush="#F0A0A0", browc="#1A1A24", brow_w=3.2,
             lash_t=1.0, flick=0.6, lashc="#0A0A10", eye_s=0.92,
             back=back, back_bot=244, front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(JA, JAL, JAS), cuff=("#F2F5FA", "#8A96A8"),
             back_extra=[coque], hair_lines=hair_lines, shine=shine, face_extra=[brincos],
             mouth='<path d="M187 312 Q200 320 213 312 Q200 317 187 312Z" fill="#D0606E" stroke="#A03A4A" stroke-width="1.6" stroke-linejoin="round"/>',
             body_s=(1.0, 1.0))
    C = apply_expr(C, expr, kw)
    if brincos not in C["face_extra"]: C["face_extra"] = [brincos]+C["face_extra"]
    C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'oval_longo')
    b = nariz_padrao(b, 2.2)
    return d, b

FN["lucia"] = lucia
SLEEVES["lucia"] = (("#FFFFFF", "#8A96A8", "#E2E8F0"), ("#F2F5FA", "#8A96A8"), LSK)
L.BODY_S["lucia"] = (1.0, 1.0)
L.SITC["lucia"] = (("#5A6272", "#22262E"), ("#5A6272", "#22262E"), ("#FFFFFF", "#7A8498"))
