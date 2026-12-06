"""Trio masculino para comparar maxilares: Bruno (definido), Diego (médio), Léo (normal)."""
from pers_n import *
from pers_n import grad, stitch, line, nariz_padrao, aplicar_rosto, masculino
import armfix, olho_v22

def _tenis(cor, sola, faixa, k):
    up = "M162 752 C158 762 152 772 152 782 C152 792 158 796 168 796 L190 796 C198 796 201 790 200 782 C199 772 197 760 194 752 Q178 748 162 752Z"
    o = pair(up, cor, "#5A5E6A", "#E4E6EC")
    for f in (lambda d: d, mirror):
        o += P(f("M154 786 C154 796 160 800 168 800 L190 800 C198 800 202 796 201 786 C190 790 166 790 154 786Z"), sola, "#5A5E6A", 1.2)
        o += line(f("M170 758 L188 762 M188 758 L170 762 M170 764 L188 768 M188 764 L170 768"), "#5A5E6A", 1.3, 0.9)
        o += line(f("M156 778 Q166 768 178 772"), faixa, 2.6, 1)
    return o
def _meia(cor):
    t = "M164 736 L190 736 L190 764 L164 764Z"
    return P(t, cor, "#3A3A44", 1.1)+P(mirror(t), cor, "#3A3A44", 1.1)

# ---------------- BRUNO — maxilar definido (personal trainer)
BSK = ("#C98A5E", "#7A4A2A", "#B27448")
def bruno(expr="sorriso", **kw):
    SK, SKL, SKS = BSK
    k = uid()
    outer = "M300 214 C316 166 310 118 290 96 C264 66 234 58 200 58 C166 58 136 66 110 96 C90 118 84 166 100 214 "
    front = outer+"C104 190 110 170 120 156 Q160 140 200 142 Q240 140 280 156 C290 170 296 190 300 214Z"   # cabelo raspado curto
    hair_lines = [clip(front, "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="#2A0E06" opacity="0.5"/>' for x in range(110, 292, 9) for y in range(70, 160, 9)))]
    barba = '<path d="M118 280 C124 318 156 344 200 348 C244 344 276 318 282 280 C272 312 242 334 200 336 C158 334 128 312 118 280Z" fill="#5A2A14" opacity="0.18"/>'
    def upper():
        T = MTORSO
        o = grad(k+"ts", [(0, "#3E8A9A"), (1, "#28626E")])
        o += P(T, f"url(#{k}ts)", "#0E3038")+clip(T, sh("M130 360 L164 360 L166 510 L130 510Z", "#1E5260", 0.8)+line("M160 420 Q200 440 240 420", "#1E5260", 1.6, 0.6))   # camiseta justa (peitoral)
        o += P("M178 360 Q200 378 222 360 L218 356 Q200 370 182 356Z", "#1E5260", "#0E3038", 1.2)
        o += '<path d="M190 400 L200 386 L210 400 L200 414Z" fill="#F2C040" stroke="#8A6A10" stroke-width="1.2"/>'
        return o
    def lower():
        JP = PANTS.replace("768", "742")
        o = P(JP, "#26282E", "#08090C")+clip(JP, sh("M140 496 L172 496 L168 760 L140 760Z", "#1A1C22", 0.8)+line("M150 520 L156 740 M250 520 L244 740", "#F2C040", 2.2, 0.9))
        o += P("M148 498 L252 498 L252 512 L148 512Z", "#1A1C22", "#08090C", 1.2)+P("M158 720 L194 720 L193 742 L160 742Z", "#1A1C22", "#08090C", 1.1)+P(mirror("M158 720 L194 720 L193 742 L160 742Z"), "#1A1C22", "#08090C", 1.1)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#1A0804", hairS="#4A2210", hairg=("#6A3A22", "#4A2410", "#2A1206"),
             irisg=("#0E2A16", "#3A8A4A", "#B8E8B0"), iris=("#08180C",), blush=SK, browc="#2A1206", brow_w=6.2, eye_s=0.84,
             lash_t=0.2, flick=0, lashc="#1A0804", v22=True, front=front, legs="pants",
             shoes=lambda: _meia("#F4F4F6")+_tenis("#FFFFFF", "#F2C040", "#26282E", k), lower=lower, upper=upper,
             sleeve=(SK, SKL, SKS), cuff=(SK, SKL), hair_lines=hair_lines, shine="", face_extra=[barba],
             mouth='<path d="M188 314 Q200 319 212 313" stroke="#7A3A28" stroke-width="2.6" fill="none" stroke-linecap="round"/>', body_s=(1.1, 1.03))
    C = apply_expr(C, expr, kw); C = masculino(C)
    C["face_extra"] = C["face_extra"]+['<path d="M150 324 Q172 336 200 338 Q228 336 250 324" stroke="#7A4A2A" stroke-width="1.2" fill="none" opacity="0.12"/>']
    d, b = char(C)
    b = aplicar_rosto(b, "maxilar_medio")
    return d, nariz_padrao(b, 2.4)

# ---------------- DIEGO — maxilar médio (barista)
DSK2 = ("#E2B48C", "#946A48", "#CE9C74")
def diego(expr="sorriso", **kw):
    SK, SKL, SKS = DSK2
    k = uid()
    outer = "M306 236 C326 180 320 110 292 80 C266 50 234 40 200 40 C166 40 134 50 108 80 C80 110 74 180 94 236 "
    pts = [(94, 236), (100, 196), (116, 214), (124, 168), (146, 188), (160, 150), (186, 176), (204, 140), (226, 172), (248, 150), (264, 184), (282, 166), (296, 204), (306, 236)]
    front = outer+lock_curve(pts)+"Z"   # ondulado médio
    back = "M84 190 C78 110 132 44 200 44 C268 44 322 110 316 190 C320 240 312 276 300 296 L100 296 C88 276 80 240 84 190Z"
    hair_lines = [line("M134 86 Q118 140 120 200 M176 56 Q162 110 166 160 M232 56 Q248 110 246 160 M270 90 Q290 140 288 200", "#000", 1.5, 0.45)]
    def upper():
        o = P(MTORSO, "#F6F4F0", "#8A8680")+clip(MTORSO, sh("M130 360 L164 360 L166 510 L130 510Z", "#E2DED6", 0.9))   # camisa branca
        o += P("M178 360 L200 384 L222 360 L214 356 L200 372 L186 356Z", "#FFFFFF", "#8A8680", 1.3)
        av = "M156 400 L244 400 L250 520 L150 520Z"
        o += grad(k+"av", [(0, "#8A5A34"), (1, "#6A4022")])
        o += P(av, f"url(#{k}av)", "#2A1608", 1.6)+P("M176 400 L170 364 M224 400 L230 364", "none", "#6A4022", 4)   # avental
        o += P("M174 440 L226 440 L226 470 L174 470Z", "#7A4E2C", "#2A1608", 1.3)+line("M200 440 L200 470", "#2A1608", 1.2)   # bolso
        o += stitch("M160 408 L240 408 M156 512 L244 512", "#E8C890", 1.1, 0.8)
        o += '<g transform="translate(212,432)"><path d="M-6 -10 L6 -10 L5 2 Q0 6 -5 2Z" fill="#F6F4F0" stroke="#2A1608" stroke-width="1"/><path d="M6 -6 q5 0 5 4 q0 4 -5 4" stroke="#2A1608" stroke-width="1" fill="none"/></g>'   # logo xícara
        return o
    def lower():
        JP = PANTS.replace("768", "742")
        o = P(JP, "#2E3A5A", "#0E1426")+clip(JP, sh("M140 496 L172 496 L168 760 L140 760Z", "#24304E", 0.8))
        o += stitch("M166 506 Q172 532 192 530 M234 506 Q228 532 208 530", "#C8A060", 1.1, 0.8)
        o += P("M156 722 L194 722 L193 742 L158 742Z", "#3A4A6E", "#0E1426", 1.1)+P(mirror("M156 722 L194 722 L193 742 L158 742Z"), "#3A4A6E", "#0E1426", 1.1)
        return o
    def shoes():
        bt = "M158 740 L196 740 L198 786 C200 800 194 806 178 806 C156 807 136 804 134 792 C132 778 146 770 158 764Z"
        o = pair(bt, "#8A5A30", "#3A1E0A", "#A06A3C")   # bota marrom
        sole = "M133 790 C134 806 156 809 180 808 C196 807 200 800 200 790Z"
        o += P(sole, "#3A2414", "#1A0A04", 1.3)+P(mirror(sole), "#3A2414", "#1A0A04", 1.3)
        o += line("M162 752 L190 756 M160 762 L190 765 M238 752 L210 756 M240 762 L210 765", "#E8C890", 1.6, 1)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#000000", hairS="#2A2430", hairg=("#3A3440", "#1E1A24", "#0A080E"),
             irisg=("#1A0A04", "#5A3418", "#C89058"), iris=("#0E0602",), blush=SK, browc="#0E0A12", brow_w=5.6, eye_s=0.86,
             lash_t=0.2, flick=0, lashc="#0E0A12", v22=True, back=back, back_bot=296, front=front, legs="pants",
             shoes=shoes, lower=lower, upper=upper,
             sleeve=("#F6F4F0", "#8A8680", "#E2DED6"), cuff=("#FFFFFF", "#8A8680"), hair_lines=hair_lines,
             mouth='<path d="M188 313 Q200 319 212 312" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>', body_s=(1.06, 1.02))
    C = apply_expr(C, expr, kw); C = masculino(C)
    C["face_extra"] = C["face_extra"]+['<path d="M150 324 Q172 336 200 338 Q228 336 250 324" stroke="#946A48" stroke-width="1.2" fill="none" opacity="0.12"/>']
    d, b = char(C)
    b = aplicar_rosto(b, "maxilar_medio")
    return d, nariz_padrao(b, 2.3)

# ---------------- LÉO — maxilar normal (gamer)
LSK2 = ("#FAE0CC", "#B88A72", "#EECAB2")
def leo(expr="sorriso", **kw):
    SK, SKL, SKS = LSK2
    k = uid()
    outer = "M304 236 C324 178 320 108 290 78 C264 48 234 38 200 38 C166 38 134 48 108 78 C80 108 76 178 96 236 "
    pts = [(96, 236), (102, 190), (120, 220), (130, 164), (152, 200), (168, 150), (190, 186), (206, 146), (226, 186), (246, 152), (262, 198), (280, 166), (294, 210), (304, 236)]
    front = outer+lock_curve(pts)+"Z"
    tufo = '<path d="M180 46 C170 20 186 4 204 8 C196 16 196 28 204 40 C214 22 232 18 244 26 C230 30 222 40 222 52Z" fill="HAIR" stroke="#4A3010" stroke-width="2"/>'
    hair_lines = [line("M134 80 Q120 140 124 196 M176 52 Q164 104 170 150 M234 52 Q248 104 242 150 M268 84 Q286 140 282 200", "#6A4A20", 1.5, 0.55)]
    def upper():
        o = grad(k+"mo", [(0, "#F49A3A"), (1, "#D8761E")])
        o += P(MTORSO, f"url(#{k}mo)", "#6A3006")+clip(MTORSO, sh("M130 360 L164 360 L166 510 L130 510Z", "#C8681A", 0.85))   # moletom laranja
        o += P("M150 362 Q200 334 250 362 Q238 386 200 388 Q162 386 150 362Z", "#E8862A", "#6A3006", 1.6)   # capuz
        o += line("M186 382 L184 426 M214 382 L216 426", "#FFFFFF", 2.2, 1)
        o += P("M160 452 L240 452 L250 488 L150 488Z", "#E07E24", "#6A3006", 1.4)
        o += '<g transform="translate(200,420)"><rect x="-16" y="-10" width="32" height="20" rx="8" fill="#2A2A36"/><circle cx="-8" cy="0" r="3" fill="#F49A3A"/><path d="M6 -3 h6 M9 -6 v6" stroke="#F49A3A" stroke-width="2"/></g>'   # estampa controle
        o += P("M138 488 Q200 500 262 488 L262 504 Q200 516 138 504Z", "#C8681A", "#6A3006", 1.3)
        return o
    def lower():
        JP = PANTS.replace("768", "742")
        o = P(JP, "#9AA0AC", "#4A505C")+clip(JP, sh("M140 496 L172 496 L168 760 L140 760Z", "#868C98", 0.8)+line("M172 540 L170 720 M228 540 L230 720", "#868C98", 1.2, 0.6))   # moletom cinza
        o += P("M156 718 L194 718 L193 742 L158 742Z", "#868C98", "#4A505C", 1.1)+P(mirror("M156 718 L194 718 L193 742 L158 742Z"), "#868C98", "#4A505C", 1.1)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#4A3010", hairS="#8A6A3A", hairg=("#C8A068", "#9A7440", "#6A4A20"),
             irisg=("#2A2A0A", "#7A8A3A", "#D8E0A0"), iris=("#1A1A06",), blush=SK, browc="#5A3A14", brow_w=5.0, eye_s=0.88,
             lash_t=0.2, flick=0, lashc="#3A2410", v22=True, front=front, legs="pants",
             shoes=lambda: _meia("#2A2A36")+_tenis("#2A2A36", "#F49A3A", "#F49A3A", k), lower=lower, upper=upper,
             sleeve=("#F49A3A", "#6A3006", "#D8761E"), cuff=("#C8681A", "#6A3006"), hair_lines=hair_lines, back_extra=[tufo],
             mouth='<path d="M189 312 Q200 318 211 312" stroke="#9A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>', body_s=(1.02, 1.0))
    C = apply_expr(C, expr, kw); C = masculino(C)
    d, b = char(C)
    b = aplicar_rosto(b, "maxilar_normal")
    return d, nariz_padrao(b, 2.2)

for n, f, sk, sl in (("bruno", bruno, BSK, ((BSK[0], BSK[1], BSK[2]), (BSK[0], BSK[1]))), ("diego", diego, DSK2, (("#F6F4F0", "#8A8680", "#E2DED6"), ("#FFFFFF", "#8A8680"))),
                     ("leo", leo, LSK2, (("#F49A3A", "#6A3006", "#D8761E"), ("#C8681A", "#6A3006")))):
    FN[n] = f; SLEEVES[n] = (sl[0], sl[1], sk)
L.BODY_S.update({"bruno": (1.1, 1.03), "diego": (1.06, 1.02), "leo": (1.02, 1.0)})
L.SITC.update({"bruno": (("#26282E", "#08090C"),)*2+(("#FFFFFF", "#5A5E6A"),), "diego": (("#2E3A5A", "#0E1426"),)*2+(("#8A5A30", "#3A1E0A"),),
               "leo": (("#9AA0AC", "#4A505C"),)*2+(("#2A2A36", "#5A5E6A"),)})
# manga curta da camiseta do Bruno (presa ao braço) + manga dobrada do Diego
armfix.DECOR[BSK[0]] = {s: ('<path d="M122 378 C120 368 134 362 148 366 C156 370 158 384 154 410 L124 412Z" fill="#3E8A9A" stroke="#0E3038" stroke-width="1.8"/><path d="M124 404 L154 402" stroke="#1E5260" stroke-width="2"/>', "") for s in ("l", "r")}
armfix.DECOR["#F6F4F0"] = {s: ("", '<path d="M118 462 L144 462 L144 478 L118 478Z" fill="#FFFFFF" stroke="#8A8680" stroke-width="1.4"/><path d="M118 470 L144 470" stroke="#8A8680" stroke-width="1"/>') for s in ("l", "r")}
armfix.V22.update({BSK[0], "#F6F4F0", "#F49A3A"})
