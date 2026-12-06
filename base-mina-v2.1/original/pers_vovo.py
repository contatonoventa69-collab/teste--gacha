"""SEU ARLINDO — vovô simpático no traço Mina v2."""
from pers_n import *
import olho_v22
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao

ASK = ("#EEC4A2", "#9E6C4E", "#DCAA86")
def bengala():
    """bengala presa à mão (y=0 na palma), ponta no chão."""
    return ('<path d="M0 -6 Q0 -34 -22 -34 Q-40 -34 -40 -16" stroke="#3A1E0C" stroke-width="13" fill="none" stroke-linecap="round"/>'
            '<path d="M0 -6 Q0 -34 -22 -34 Q-40 -34 -40 -16" stroke="#8A5228" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M-3 -8 L-3 236 L3 236 L3 -8Z" fill="#8A5228" stroke="#3A1E0C" stroke-width="2.4"/><path d="M-1 0 L-1 230" stroke="#B87A44" stroke-width="1.4"/>'
            '<rect x="-5" y="232" width="10" height="10" rx="3" fill="#1A1A1A"/>')
def arlindo(expr="sorriso", **kw):
    SK, SKL, SKS = ASK
    CA, CAL, CAS = "#9A6A44", "#4A2A12", "#7E5434"      # cardigã marrom
    CL, CLL, CLS = "#C8B48A", "#6A5A3A", "#B09C74"      # calça cáqui
    k = uid()
    tufoL = "M106 152 C94 150 86 162 90 174 C80 182 80 198 88 206 C78 216 80 232 90 238 C86 252 96 264 108 258 C116 262 122 252 118 242 C114 222 116 196 124 172 C122 160 114 152 106 152Z"
    front = tufoL+" "+mirror(tufoL)
    back = "M96 160 C86 200 90 240 104 262 L296 262 C310 240 314 200 304 160 C290 196 110 196 96 160Z"
    hair_lines = [line("M100 176 Q96 196 100 214 M104 222 Q100 236 106 248 M300 176 Q304 196 300 214 M296 222 Q300 236 294 248", "#A8A8B0", 1.4, 0.8)]
    calva = ('<path d="M146 140 Q176 116 214 114 L210 125 Q180 128 154 148Z" fill="#FFFFFF" opacity="0.4"/>'
             '<path d="M168 160 Q200 152 232 160 M174 174 Q200 168 226 174" stroke="#C89070" stroke-width="1.6" fill="none" opacity="0.55" stroke-linecap="round"/>')   # brilho da careca + rugas da testa
    bigode = ('<g transform="translate(0,4)"><path d="M200 298 C188 292 172 294 164 306 C170 314 180 316 190 310 C194 308 198 306 200 304 C202 306 206 308 210 310 C220 316 230 314 236 306 C228 294 212 292 200 298Z" fill="#F2F2F4" stroke="#9A9AA4" stroke-width="1.6"/>'
              '<path d="M178 302 Q184 306 190 304 M222 302 Q216 306 210 304" stroke="#C8C8D0" stroke-width="1.2" fill="none"/></g>')
    oculos = ('<g fill="none" stroke="#6A4A2A" stroke-width="3.2"><circle cx="153" cy="252" r="30"/><circle cx="247" cy="252" r="30"/>'
              '<path d="M183 248 Q200 240 217 248"/><path d="M123 246 L104 240 M277 246 L296 240"/></g>'
              '<path d="M136 236 Q146 228 158 230 M230 236 Q240 228 252 230" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity="0.7" stroke-linecap="round"/>')
    def upper():
        o = P(MTORSO, "#DCE8F2", "#7A8A9A")   # camisa xadrez clarinha
        o += clip(MTORSO, "".join(f'<path d="M120 {y} L280 {y}" stroke="#8AA8C8" stroke-width="3" opacity="0.5"/>' for y in range(370, 510, 14))
                  + "".join(f'<path d="M{x} 350 L{x} 510" stroke="#8AA8C8" stroke-width="3" opacity="0.45"/>' for x in range(150, 260, 14)))
        o += P("M182 360 L200 384 L218 360 L210 356 L200 370 L190 356Z", "#EEF4FA", "#7A8A9A", 1.4)   # gola
        o += P("M194 382 L206 382 L208 420 L200 430 L192 420Z", "#8A2A2E", "#4A0E12", 1.4)   # gravatinha
        cL = "M166 360 C150 366 142 380 142 396 C142 430 142 470 144 504 L188 508 L186 450 L182 400 L190 362Z"
        o += grad(k+"ca", [(0, "#AE7C52"), (1, CA)])
        for cd in (cL, mirror(cL)):
            o += P(cd, f"url(#{k}ca)", CAL)+clip(cd, sh("M130 360 L160 360 L162 520 L130 520Z", CAS, 0.8)+"".join(line(f"M{x} 364 L{x+2} 506", CAS, 1.1, 0.5) for x in range(148, 260, 7)))
        o += "".join(f'<circle cx="186" cy="{y}" r="4" fill="#E8D8B0" stroke="#6A5A3A" stroke-width="1.2"/>' for y in (420, 450, 480))
        o += P("M150 430 L176 428 L176 452 L150 454Z", CAS, CAL, 1.3)+P(mirror("M150 430 L176 428 L176 452 L150 454Z"), CAS, CAL, 1.3)   # bolsos
        o += '<path d="M226 426 Q232 414 238 426" stroke="#C8A040" stroke-width="2" fill="none"/><rect x="230" y="424" width="4" height="12" fill="#2A2A30"/>'   # caneta no bolso
        o += P("M144 494 Q200 502 256 494 L256 510 Q200 518 144 510Z", "#7E5434", CAL, 1.3)
        return o
    def lower():
        o = grad(k+"cl", [(0, "#D6C49C"), (1, CL)])
        AP = PANTS.replace("768", "748")
        o += P(AP, f"url(#{k}cl)", CLL)+clip(AP, sh("M140 496 L176 496 L172 780 L140 780Z", CLS, 0.8))
        o += line("M180 520 L178 760 M220 520 L222 760", CLS, 1.6, 0.8)   # vinco
        o += P("M150 498 L250 498 L250 512 L150 512Z", "#4A2A12", "#1A0A04", 1.4)+P("M192 496 L208 496 L208 514 L192 514Z", "#C8A848", "#6A5410", 1.2)
        return o
    def shoes():
        sL = "M158 764 C144 768 136 782 138 792 C140 802 158 804 182 803 C196 802 199 796 198 786 C197 774 195 766 191 762Z"
        o = P("M163 742 L192 742 L192 770 L163 770Z", "#4A3A5A", "#1E1428", 1.2)+P(mirror("M163 742 L192 742 L192 770 L163 770Z"), "#4A3A5A", "#1E1428", 1.2)   # meias
        o += pair(sL, "#5A2E14", "#1E0C04", "#7A4424")
        o += line("M160 774 Q176 770 192 774 M240 774 Q224 770 208 774", "#2A1408", 1.6, 0.8)
        o += line("M146 786 Q158 780 170 784 M254 786 Q242 780 230 784", "#FFFFFF", 2, 0.4)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#9A9AA4", hairS="#C8C8D0", hairg=("#FFFFFF", "#E2E2E8", "#BABAC4"),
             irisg=("#1A2A1A", "#5A7A4A", "#B8D8A0"), iris=("#0E180E",), blush="#E89A8A", browc="#E8E8EE", brow_w=6.4,
             lash_t=0.3, flick=0.1, lashc="#3A2A20", eye_s=0.8, bags=True, wrinkle=True,
             back=back, back_bot=262, front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(CA, CAL, CAS), cuff=("#7E5434", "#4A2A12"),
             hair_lines=hair_lines, shine="", face_extra=[bigode, oculos], top_extra=[calva],
             mouth='<path d="M190 320 Q200 326 210 320" stroke="#9A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
             body_s=(1.1, 0.96))
    C = apply_expr(C, expr, kw)
    fe = [x for x in C["face_extra"] if x not in (bigode, oculos)]
    C["face_extra"] = fe+[bigode, oculos]
    if calva not in C.get("top_extra", []): C["top_extra"] = list(C.get("top_extra", []))+[calva]
    C = masculino(C); C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_medio')
    import re as _re   # nariz acima do bigode, um pouco maior (rosto de idoso)
    b = _re.sub(r'<path d="M202 292 Q205 296 201 298" stroke="([^"]+)" stroke-width="1.8"',
                r'<path d="M201 280 Q209 289 200 293" stroke="\1" stroke-width="2.4"', b)
    return d, b

FN["arlindo"] = arlindo
SLEEVES["arlindo"] = (("#9A6A44", "#4A2A12", "#7E5434"), ("#7E5434", "#4A2A12"), ASK)
L.BODY_S["arlindo"] = (1.1, 0.96)
L.SITC["arlindo"] = (("#C8B48A", "#6A5A3A"), ("#C8B48A", "#6A5A3A"), ("#5A2E14", "#1E0C04"))
