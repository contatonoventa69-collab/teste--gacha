"""CAIO — jovem universitário, boné para trás e jaqueta college, no traço Mina v2."""
from pers_n import *
import olho_v22
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix

CSK = ("#C88E62", "#7A4A2A", "#B07850")
def caio(expr="sorriso", **kw):
    SK, SKL, SKS = CSK
    VC, VCL, VCS = "#F2EAD8", "#8A7A5A", "#DCD0B4"      # corpo da jaqueta (creme)
    MG, MGL, MGS = "#8A1E2E", "#3A0610", "#6E1422"      # mangas vinho
    JG, JGL, JGS = "#2E2E36", "#0E0E14", "#24242C"      # calça jogger
    k = uid()
    # cabelo: laterais em degradê rentes à cabeça + cachinhos aparecendo sob a borda do boné
    side = "M97 240 C88 206 90 176 100 150 L124 148 C114 176 112 206 114 240 C108 246 101 246 97 240Z"
    fringe = "M118 158 C130 146 150 140 170 138 L230 138 C250 140 270 146 282 158 C272 170 260 166 254 160 C246 172 232 170 226 160 C216 172 202 170 198 160 C190 172 176 170 172 160 C164 172 150 170 146 160 C138 170 124 170 118 158Z"
    front = side+" "+mirror(side)+" "+fringe
    fade = ('<path d="M100 232 C95 206 97 182 105 160 L112 160 C106 182 104 206 106 232Z" fill="#8A6A50" opacity="0.35"/>'
            '<path d="M300 232 C305 206 303 182 295 160 L288 160 C294 182 296 206 294 232Z" fill="#8A6A50" opacity="0.35"/>')
    cachos = "".join(f'<path d="M{x-6} {y} q6 -7 12 0" stroke="#5A3E2A" stroke-width="1.6" fill="none" opacity="0.8"/>' for x, y in ((150, 156), (176, 154), (202, 154), (228, 154), (252, 156)))
    capd = "M96 164 C90 96 138 50 200 50 C262 50 310 96 304 164 Q200 134 96 164Z"
    bone = (f'<path d="{capd}" fill="#1E3A6A" stroke="#0A1630" stroke-width="2.4" stroke-linejoin="round"/>'
            '<path d="M200 54 L200 140" stroke="#0A1630" stroke-width="1.4" opacity="0.55"/><path d="M150 60 Q128 100 126 150 M250 60 Q272 100 274 150" stroke="#0A1630" stroke-width="1.3" fill="none" opacity="0.45"/>'
            '<circle cx="200" cy="55" r="5.5" fill="#2A4A80" stroke="#0A1630" stroke-width="1.6"/>'
            '<path d="M168 141 Q168 118 200 116 Q232 118 232 141 Q200 135 168 141Z" fill="#3A2618" stroke="#0A1630" stroke-width="1.6"/>'   # abertura de trás: cabelo aparecendo
            '<path d="M172 132 q5 -6 10 0 M190 128 q5 -6 10 0 M208 130 q5 -6 10 0" stroke="#5A3E2A" stroke-width="1.4" fill="none"/>'
            '<path d="M164 142 Q200 134 236 142 L236 148 Q200 140 164 148Z" fill="#C8D2E6" stroke="#0A1630" stroke-width="1.2"/>'   # tira de ajuste
            '<path d="M178 144 L222 144" stroke="#5A6A8A" stroke-width="2.2" stroke-dasharray="4 3"/>'
            '<path d="M126 92 Q160 66 196 64 L194 74 Q162 78 134 100Z" fill="#FFFFFF" opacity="0.22"/>')
    aba = ""
    piercing = ""
    def upper():
        o = P(MTORSO, "#9A9AA6", "#4A4A56")   # moletom cinza por baixo
        o += line("M192 386 L190 418 M208 386 L210 418", "#FFFFFF", 2, 0.9)   # cordões do capuz
        jL = "M166 360 C150 366 142 380 142 396 C142 430 142 470 144 498 L188 502 L188 440 L184 396 L184 362Z"
        o += grad(k+"vc", [(0, "#FFF8EA"), (1, VC)])
        for jd in (jL, mirror(jL)):
            o += P(jd, f"url(#{k}vc)", VCL)+clip(jd, sh("M130 360 L158 360 L160 520 L130 520Z", VCS, 0.8))
        gola = "M168 354 Q200 376 232 354 L242 366 Q200 394 158 366Z"
        o += P(gola, MG, MGL, 1.4)+line("M164 362 Q200 388 236 362", "#F2EAD8", 1.8, 0.95)   # gola canelada em volta do pescoço
        o += "".join(line(f"M{x} {y1} L{x+0.5} {y1+8}", "#5A0E1A", 1, 0.6) for x, y1 in ((172, 366), (182, 372), (192, 376), (208, 376), (218, 372), (228, 366)))
        o += P("M144 488 Q200 496 256 488 L256 506 Q200 514 144 506Z", MG, MGL, 1.4)+line("M146 496 Q200 504 254 496", "#F2EAD8", 2.4, 1)   # barra listrada
        o += "".join(f'<circle cx="186" cy="{y}" r="3.6" fill="#E8E0CC" stroke="#6A5A3A" stroke-width="1.2"/>' for y in (404, 436, 468))
        o += f'<text x="232" y="438" text-anchor="middle" font-family="DejaVu Serif" font-weight="bold" font-size="40" fill="{MG}" stroke="#F2EAD8" stroke-width="1">C</text>'   # letra da jaqueta
        o += P("M150 452 L172 450 L172 474 L150 476Z", VCS, VCL, 1.2)
        o += line("M246 364 L262 500", "#2E2E36", 6, 1)+line("M246 364 L262 500", "#5A5A66", 1.4, 1)   # alça da mochila
        return o
    def lower():
        o = grad(k+"jg", [(0, "#3E3E48"), (1, JG)])
        JP = PANTS.replace("768", "740")
        o += P(JP, f"url(#{k}jg)", JGL)+clip(JP, sh("M140 496 L176 496 L172 780 L140 780Z", JGS, 0.8))
        o += P("M150 600 L186 598 L186 640 L152 642Z", "#3A3A44", JGL, 1.3)+P(mirror("M150 600 L186 598 L186 640 L152 642Z"), "#3A3A44", JGL, 1.3)   # bolsos cargo
        o += line("M152 610 L186 608 M248 610 L214 608", JGL, 1.2, 0.8)
        o += P("M158 720 L194 720 L193 744 L160 744Z", "#24242C", JGL, 1.2)+P(mirror("M158 720 L194 720 L193 744 L160 744Z"), "#24242C", JGL, 1.2)   # punho do jogger
        o += "".join(line(f"M{x} 723 L{x} 742", "#3A3A44", 1, 0.8) for x in list(range(164, 192, 5))+list(range(210, 238, 5)))
        o += P("M150 500 L250 500 L250 512 L150 512Z", "#3A3A44", JGL, 1.2)+line("M196 506 Q190 524 186 530 M204 506 Q210 524 214 530", "#FFFFFF", 1.6, 0.9)
        return o
    def shoes():
        o = P("M164 738 L190 738 L190 762 L164 762Z", "#F4F4F6", "#9A9AA6", 1.2)+P(mirror("M164 738 L190 738 L190 762 L164 762Z"), "#F4F4F6", "#9A9AA6", 1.2)   # meias
        o += line("M164 746 L190 746 M210 746 L236 746", "#8A1E2E", 2, 0.9)
        up = "M164 754 C162 762 156 772 154 782 C152 792 158 796 168 796 L190 796 C198 796 200 790 199 782 C198 772 196 762 194 754 Q179 750 164 754Z"
        o += pair(up, "#FFFFFF", "#6E7486", "#E6E9F0")
        for f in (lambda d: d, mirror):
            o += P(f("M156 784 C155 794 160 800 168 800 L190 800 C198 800 201 794 200 784 C190 788 166 788 156 784Z"), "#F4F1EA", "#6E7486", 1.3)   # solado
            o += line(f("M158 795 L198 795"), "#B8B2A6", 1.1, 0.9)
            o += P(f("M157 782 C160 774 166 770 172 770 L186 770 C192 770 197 774 198 782 C186 786 168 786 157 782Z"), "#F2F3F7", "#9AA0B0", 1.1)   # biqueira
            o += P(f("M170 746 L188 746 L189 760 L169 760Z"), "#FFFFFF", "#6E7486", 1.1)   # lingueta
            o += line(f("M170 758 L188 764 M188 758 L170 764 M170 764 L188 770 M188 764 L170 770"), "#8A1E2E", 1.5, 1)   # cadarço
            o += "".join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#6E7486"/>' for x, y in ([(169, 758), (189, 758), (169, 764), (189, 764)] if f is not mirror else [(231, 758), (211, 758), (231, 764), (211, 764)]))
            o += line(f("M157 778 Q166 768 178 772"), "#8A1E2E", 2.6, 1)   # faixa lateral vinho
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#1A0E08", hairS="#3A2418", hairg=("#4A3222", "#2A1A10", "#140A04"),
             irisg=("#2A1606", "#7A4A1E", "#D8A464"), iris=("#140A02",), blush="#D88A6A", browc="#1A0E08", brow_w=5.2,
             lash_t=0.4, flick=0.2, lashc="#1A0E08", eye_s=0.88,
             front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(MG, MGL, MGS), cuff=("#F2EAD8", "#8A7A5A"),
             hair_lines=[], shine="", face_extra=[fade], top_extra=[cachos, bone],
             mouth='<path d="M188 312 Q200 318 212 311" stroke="#7A3A2A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
             body_s=(1.06, 1.02))
    C = apply_expr(C, expr, kw)
    for e in (cachos, bone):
        if e not in C.get("top_extra", []): C["top_extra"] = list(C.get("top_extra", []))+[e]
    if fade not in C["face_extra"]: C["face_extra"] = [fade]+C["face_extra"]
    C = masculino(C); C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_normal')
    import re as _re   # nariz no padrão novo: um pouco mais alto e maior
    b = nariz_padrao(b, 2.3)
    return d, b

FN["caio"] = caio
SLEEVES["caio"] = (("#8A1E2E", "#3A0610", "#6E1422"), ("#F2EAD8", "#8A7A5A"), CSK)
L.BODY_S["caio"] = (1.06, 1.02)
L.SITC["caio"] = (("#2E2E36", "#0E0E14"), ("#2E2E36", "#0E0E14"), ("#FFFFFF", "#7C8296"))
# listras brancas no punho das mangas (acompanham o braço)
armfix.DECOR["#8A1E2E"] = {s: ("", '<path d="M118 488 L144 490" stroke="#F2EAD8" stroke-width="3"/>') for s in ("l", "r")}
