"""KENZO — personagem minimalista (paleta curta: preto, areia e branco), acabamento Mina V2.2."""
from pers_n import *
import olho_v22
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix, olho_v22

ZSK = ("#F0D2B6", "#A88068", "#DEBA9C")
def kenzo(expr="sorrindo", **kw):
    SK, SKL, SKS = ZSK
    GO, GOL, GOS = "#24262C", "#08090C", "#1A1C22"      # gola alta preta
    AR, ARL, ARS = "#D8C8AE", "#7A6A50", "#C4B294"      # calça areia
    k = uid()
    soft = (f'<defs><linearGradient id="{k}go" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1A1C22"/><stop offset="0.45" stop-color="#34363E"/><stop offset="1" stop-color="#16181D"/></linearGradient>'
            f'<linearGradient id="{k}ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4D6BE"/><stop offset="1" stop-color="{AR}"/></linearGradient></defs>')
    # cabelo curto liso, risca lateral, laterais curtas
    outer = "M302 230 C318 176 316 118 292 88 C266 56 234 46 200 46 C166 46 134 56 108 88 C84 118 82 176 98 230 "
    front = outer+"C102 206 108 186 118 170 C140 150 168 140 196 142 L188 128 C220 136 250 150 272 170 L268 152 C288 170 298 196 302 230Z"
    hair_lines = [clip(front, line("M130 150 Q170 116 222 106 Q256 100 286 122 M150 140 Q196 118 252 118 M206 136 Q240 140 268 160", "#3A4250", 1.4, 0.6))]
    shine = '<path d="M206 70 Q248 68 280 98 L272 108 Q244 84 210 82Z" fill="#8AA0C8" opacity="0.45"/>'
    def upper():
        o = soft+P(MTORSO, f"url(#{k}go)", GOL)
        o += P("M170 334 Q200 326 230 334 L232 372 Q200 380 168 372Z", "#2C2E36", GOL, 1.6)   # gola alta dobrada
        o += line("M170 352 Q200 360 230 352", "#40424C", 1.4, 0.8)+line("M176 340 L176 368 M188 338 L188 372 M200 338 L200 374 M212 338 L212 372 M224 340 L224 368", "#3A3C46", 1, 0.5)
        o += line("M150 400 Q200 412 250 400", "#3A3C46", 1.2, 0.45)
        return o
    def lower():
        CP = "M150 500 L250 500 C254 560 254 660 256 742 L204 742 C204 680 202 610 201 556 L199 556 C198 610 196 680 196 742 L144 742 C146 660 146 560 150 500Z"   # calça reta
        o = P(CP, f"url(#{k}ar)", ARL)+clip(CP, sh("M136 496 L170 496 L162 760 L136 760Z", ARS, 0.8)+line("M172 540 L170 740 M228 540 L230 740", ARS, 1.4, 0.9))
        o += P("M150 500 L250 500 L250 512 L150 512Z", "#C4B294", ARL, 1.2)
        return o
    def shoes():
        o = P("M164 736 L190 736 L190 764 L164 764Z", "#24262C", "#08090C", 1.1)+P(mirror("M164 736 L190 736 L190 764 L164 764Z"), "#24262C", "#08090C", 1.1)   # meia preta
        up = "M162 752 C158 762 152 772 152 782 C152 792 158 796 168 796 L190 796 C198 796 201 790 200 782 C199 772 197 760 194 752 Q178 748 162 752Z"
        o += pair(up, "#FFFFFF", "#8A8E9A", "#ECEEF2")   # tênis branco liso
        for f in (lambda d: d, mirror):
            o += P(f("M154 786 C154 796 160 800 168 800 L190 800 C198 800 202 796 201 786 C190 790 166 790 154 786Z"), "#FFFFFF", "#8A8E9A", 1.2)
            o += line(f("M170 760 L188 760 M170 766 L188 766"), "#C8CCD4", 1.4, 1)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#0A0C12", hairS="#2A303C", hairg=("#3A4050", "#1C2028", "#0A0C12"),
             irisg=("#1A1E26", "#6A7486", "#D0D8E4"), iris=("#10141A",), blush="#E8B0A0", browc="#14161C", brow_w=4.6,
             lash_t=0.4, flick=0.2, lashc="#14161C", eye_s=0.88, v22=True,
             front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(GO, GOL, GOS), cuff=("#2C2E36", GOL),
             hair_lines=hair_lines, shine=shine,
             mouth='<path d="M190 312 Q200 316 210 312" stroke="#8A4A3A" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
             body_s=(1.05, 1.02))
    C = apply_expr(C, expr, kw)
    C["v22"] = True
    C = masculino(C)
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_normal')
    return d, nariz_padrao(b)

FN["kenzo"] = kenzo
SLEEVES["kenzo"] = (("#24262C", "#08090C", "#1A1C22"), ("#2C2E36", "#08090C"), ZSK)
L.BODY_S["kenzo"] = (1.05, 1.02)
L.SITC["kenzo"] = (("#D8C8AE", "#7A6A50"), ("#D8C8AE", "#7A6A50"), ("#FFFFFF", "#8A8E9A"))
armfix.V22.add("#24262C")
armfix.DECOR["#24262C"] = {"l": ("", '<rect x="117" y="482" width="27" height="10" rx="3" fill="#C8CCD4" stroke="#6A707C" stroke-width="1.2"/><circle cx="130.5" cy="487" r="4.6" fill="#F4F6F8" stroke="#6A707C" stroke-width="1.2"/>'), "r": ("", "")}
