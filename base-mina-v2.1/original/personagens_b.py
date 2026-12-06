"""Quem descobriu o Brasil — personagens no estilo aprovado (Mina v2 / Guardiã)."""
import sys, math
sys.path.insert(0, "/home/claude/andar/estilo/v2"); sys.path.insert(0, "/home/claude/guardia"); sys.path.insert(0, "/home/claude/andar2")
from chars import P, clip, sh, mirror, uid, char, lock_curve
from tribos import MTORSO, FTORSO, PANTS, pair
import personagens as PG
from personagens_a import apply_expr, EXPR
EXPR.update(
  determinado=dict(lid=5, brow_tilt=6, brow_dy=2, mouth='<path d="M190 314 Q200 316 210 313" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  admirado=dict(pup=1.12, brow_dy=-8, mouth='<ellipse cx="200" cy="316" rx="8" ry="10" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="2"/>'),
  sereno=dict(lid=8, mouth='<path d="M188 311 Q200 319 212 311" stroke="#8A4A3A" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
  sorrindo=dict(brow_dy=-3, mouth='<path d="M184 306 Q200 326 216 306 Q200 313 184 306Z" fill="#7A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M192 316 Q200 321 208 316" fill="#E07A7A"/>'),
  gritando=dict(pup=0.9, brow_dy=-10, marks=["excl"], mouth='<path d="M182 304 Q200 300 218 304 Q220 330 200 332 Q180 330 182 304Z" fill="#5A1A1A" stroke="#3A0A0A" stroke-width="2"/>'),
)

LEG_SHOE = "M160 762 C146 766 138 780 140 792 C142 802 158 804 180 803 C194 802 198 796 197 786 C196 774 194 766 190 762Z"
def boots(c="#3A2414", l="#140A04", top=700):
    def f():
        b = f"M162 {top} L194 {top} L196 786 C197 798 192 803 178 803 C156 804 140 800 140 792 C140 780 152 772 162 764Z"
        return pair(b, c, l) + f'<path d="M160 {top+8} L196 {top+8} M240 {top+8} L204 {top+8}" stroke="#6A4A2A" stroke-width="3"/>'
    return f
def barefoot(SK, SKL):
    def f():
        F = "M164 764 C150 768 142 780 144 790 C146 800 160 802 180 801 C194 800 198 794 196 786 C195 776 192 768 188 764Z"
        return pair(F, SK, SKL) + f'<path d="M150 792 L150 796 M158 794 L158 798 M250 792 L250 796 M242 794 L242 798" stroke="{SKL}" stroke-width="1.4"/>'
    return f
def trunks(col, line, shade):
    """calções bufantes do século XVI"""
    def f():
        T = "M140 494 L260 494 C276 520 278 548 266 572 Q234 586 204 574 L200 566 L196 574 Q166 586 134 572 C122 548 124 520 140 494Z"
        o = P(T, col, line) + clip(T, sh("M120 490 L160 490 L150 590 L120 590Z", shade, 0.6))
        o += f'<path d="M160 500 Q154 540 160 576 M184 500 Q180 540 184 578 M216 500 Q220 540 216 578 M240 500 Q246 540 240 576" stroke="{line}" stroke-width="1.6" fill="none" opacity="0.7"/>'
        return o
    return f
def doublet(col, line, shade, extra=""):
    def f():
        o = P(MTORSO, col, line) + clip(MTORSO, sh("M130 360 L166 360 L170 510 L130 510Z", shade, 0.7))
        o += PG.yoke(col, line, shade, 348)
        o += f'<path d="M200 356 L200 496" stroke="{line}" stroke-width="2"/>' + "".join(f'<circle cx="200" cy="{y}" r="3.2" fill="#D4A93A" stroke="#7A5A10" stroke-width="1"/>' for y in (390, 420, 450, 480))
        o += P("M178 348 Q200 362 222 348 L224 340 Q200 352 176 340Z", "#F4F0E4", "#8A8478", 1.6)
        return o + extra
    return f
def beard(col, line, full=True):
    if full:
        return (P("M112 262 C118 312 150 344 200 350 C250 344 282 312 288 262 C276 296 246 318 200 322 C154 318 124 296 112 262Z", col, line, 2)
                + P("M176 300 Q188 292 200 298 Q212 292 224 300 Q216 310 200 306 Q184 310 176 300Z", col, line, 1.6)
                + '<path d="M188 318 Q200 324 212 318" stroke="#5A2A1A" stroke-width="2.2" fill="none"/>')
    return P("M150 318 C164 340 236 340 250 318 C236 330 164 330 150 318Z", col, line, 1.6) + P("M178 302 Q200 294 222 302 Q210 308 200 304 Q190 308 178 302Z", col, line, 1.4)
def short_front(pts=None):
    outer = "M300 230 C314 176 312 130 294 100 C268 62 232 50 200 50 C168 50 132 62 106 100 C88 130 86 176 100 230 "
    pts = pts or [(100, 226), (120, 190), (146, 204), (170, 180), (200, 196), (230, 180), (254, 204), (280, 190), (300, 226)]
    return outer + "Q100 214 " + f"{pts[0][0]} {pts[0][1]} " + lock_curve(pts) + "Q300 214 300 230Z"
BASE = dict(lash_t=0.5, flick=0.3, lashc="#2A1A14", eye_s=0.84, ears=True, brow_w=3.6)

def _build(C, expr, kw):
    C = apply_expr(C, expr, kw)
    return char(C)

# ------------------------------------------------------------ PEDRO ÁLVARES CABRAL
def cabral(expr="determinado", **kw):
    SK, SKL, SKS = "#F2CCB0", "#B08066", "#E0B094"
    hat = (P("M96 120 C96 70 150 44 200 44 C250 44 304 70 304 120 Q200 100 96 120Z", "#1A1A22", "#000000")
           + P("M80 120 Q200 92 320 120 Q326 136 306 140 Q200 118 94 140 Q74 136 80 120Z", "#24242E", "#000000")
           + P("M270 98 C300 60 332 40 352 30 C340 56 318 86 286 110Z", "#F4F4F4", "#9A9AA6", 1.8)
           + '<circle cx="268" cy="104" r="9" fill="#D4A93A" stroke="#7A5A10" stroke-width="1.6"/>')
    cape = P("M138 380 C120 470 116 560 128 650 L272 650 C284 560 280 470 262 380 Q200 360 138 380Z", "#A82A2A", "#4A0A0A")
    sword = '<path d="M262 500 L300 690" stroke="#C8CCD4" stroke-width="7" stroke-linecap="round"/><path d="M252 506 L274 494" stroke="#D4A93A" stroke-width="8" stroke-linecap="round"/>'
    cross = '<path d="M200 404 L200 444 M184 418 L216 418" stroke="#C82A2A" stroke-width="7"/>'
    C = dict(BASE, sk=SK, skL=SKL, skS=SKS, hairL="#1A1008", hairS="#2A1A10", hairg=("#3A2414", "#24160C", "#140A04"),
             irisg=("#2A1608", "#6A4020", "#C8946A"), iris=("#1A0E04",), blush="#E8A088", browc="#1A1008",
             front=short_front(), legs=("#2A2A34", "#0A0A10"), legS="#1A1A22", shoes=boots(), lower=trunks("#2A2A34", "#0A0A10", "#14141C"),
             upper=doublet("#24242E", "#0A0A10", "#14141C", cross + sword), sleeve=("#2A2A34", "#0A0A10", "#14141C"), cuff=("#F4F0E4", "#8A8478"),
             behind=[cape], face_extra=[beard("#2A1A10", "#0E0804")], top_extra=[hat], mouth="")
    return _build(C, expr, kw)

# ------------------------------------------------------------ PERO VAZ DE CAMINHA
def caminha(expr="sereno", **kw):
    SK, SKL, SKS = "#F0C8A8", "#A87858", "#DCAE8C"
    cap = P("M110 110 C110 60 150 40 200 40 C250 40 290 60 290 110 Q200 92 110 110Z", "#2A1E18", "#0A0604")
    robe = "M150 366 Q200 356 250 366 C272 372 282 400 286 460 C292 560 300 680 306 770 L94 770 C100 680 108 560 114 460 C118 400 128 372 150 366Z"
    def upper():
        o = P(robe, "#4A3428", "#1A100A") + clip(robe, sh("M80 360 L150 360 L140 780 L80 780Z", "#2E2018", 0.7))
        o += PG.yoke("#4A3428", "#1A100A", "#2E2018", 348)
        o += P("M176 348 Q200 368 224 348 L226 362 Q200 380 174 362Z", "#F4F0E4", "#8A8478", 1.6)
        o += '<path d="M150 470 Q200 486 250 470" stroke="#1A100A" stroke-width="5" fill="none"/>'
        return o
    C = dict(BASE, sk=SK, skL=SKL, skS=SKS, hairL="#6A6A72", hairS="#8A8A92", hairg=("#B8B8C0", "#9A9AA2", "#6A6A72"),
             irisg=("#1A2A3A", "#4A6A8A", "#A8C8E8"), iris=("#0A1420",), blush="#E09A80", browc="#8A8A92",
             front=short_front([(100, 220), (130, 200), (160, 210), (200, 198), (240, 210), (270, 200), (300, 220)]), legs="pants",
             shoes=boots("#2A1A10", "#0A0604", 760), lower=lambda: "", upper=upper, sleeve=("#4A3428", "#1A100A", "#2E2018"), cuff=("#F4F0E4", "#8A8478"),
             wrinkle=True, bags=True, eye_s=0.78, face_extra=[beard("#C8C8D0", "#7A7A86")], top_extra=[cap], mouth="")
    return _build(C, expr, kw)

# ------------------------------------------------------------ FREI HENRIQUE DE COIMBRA
def frei(expr="sereno", **kw):
    SK, SKL, SKS = "#F2CCB0", "#B08066", "#E0B094"
    robe = "M150 366 Q200 356 250 366 C272 372 282 400 286 460 C292 560 300 680 306 776 L94 776 C100 680 108 560 114 460 C118 400 128 372 150 366Z"
    def upper():
        o = P(robe, "#7A5A3A", "#2E1E10") + clip(robe, sh("M80 360 L150 360 L140 780 L80 780Z", "#5A4028", 0.7))
        o += P("M140 372 C150 340 250 340 260 372 C246 396 154 396 140 372Z", "#6A4A2E", "#2E1E10")
        o += '<path d="M120 480 Q200 496 280 480" stroke="#E8DCC0" stroke-width="6" fill="none"/><path d="M230 488 L236 600" stroke="#E8DCC0" stroke-width="5"/>'
        o += '<path d="M200 400 L200 440 M188 412 L212 412" stroke="#5A3A1A" stroke-width="5"/>'
        return o
    tonsure = (P("M92 200 C88 130 130 70 200 66 C270 70 312 130 308 200 C300 170 290 150 276 140 C250 120 150 120 124 140 C110 150 100 170 92 200Z", "url(#FRH)", "#3A2A1A")
               + '<defs><linearGradient id="FRH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A4A30"/><stop offset="1" stop-color="#3A2818"/></linearGradient></defs>')
    C = dict(BASE, sk=SK, skL=SKL, skS=SKS, hairL="#3A2A1A", hairS="#5A3A20", hairg=("#6A4A30", "#4A3420", "#2A1A10"),
             irisg=("#1A2A14", "#4A7A3A", "#B8E0A0"), iris=("#0A1408",), blush="#E8A088", browc="#3A2A1A",
             front="M0 0Z", legs="pants", shoes=barefoot(SK, SKL), lower=lambda: "", upper=upper, sleeve=("#7A5A3A", "#2E1E10", "#5A4028"),
             cuff=("#6A4A2E", "#2E1E10"), face_extra=[tonsure], mouth='<path d="M188 312 Q200 319 212 312" stroke="#8A4A3A" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    return _build(C, expr, kw)

# ------------------------------------------------------------ MARUJO (gajeiro)
def marujo(expr="gritando", **kw):
    SK, SKL, SKS = "#E8B890", "#A07050", "#D4A07A"
    capr = P("M100 120 C100 60 150 40 210 44 C260 48 300 80 300 120 Q200 104 100 120Z", "#C82A2A", "#5A0A0A") + P("M280 70 C320 80 340 110 330 150 C318 130 300 110 280 100Z", "#C82A2A", "#5A0A0A")
    def upper():
        o = P(MTORSO, "#F0EADA", "#8A8070") + clip(MTORSO, sh("M130 360 L166 360 L170 510 L130 510Z", "#D8D0BC", 0.8))
        o += PG.yoke("#F0EADA", "#8A8070", "#D8D0BC", 348)
        o += P("M180 350 L200 392 L220 350 Q200 360 180 350Z", SK, SKL, 1.8)
        o += '<path d="M146 496 L254 496" stroke="#5A3A1A" stroke-width="8"/>'
        return o
    def lower():
        Pp = "M146 496 L254 496 C256 540 252 600 246 640 L206 640 L200 560 L194 640 L154 640 C148 600 144 540 146 496Z"
        return P(Pp, "#6A4A2A", "#2A1A0A") + clip(Pp, sh("M140 496 L176 496 L172 650 L140 650Z", "#4A3018", 0.6))
    C = dict(BASE, sk=SK, skL=SKL, skS=SKS, hairL="#1A1008", hairS="#2A1A10", hairg=("#4A3020", "#2A1A10", "#140A04"),
             irisg=("#2A1608", "#6A4020", "#C8946A"), iris=("#1A0E04",), blush="#E8907A", browc="#1A1008",
             front=short_front(), legs=(SK, SKL), legS=SKS, shoes=barefoot(SK, SKL), lower=lower, upper=upper,
             sleeve=("#F0EADA", "#8A8070", "#D8D0BC"), cuff=("#F0EADA", "#8A8070"), top_extra=[capr],
             face_extra=['<path d="M140 316 Q150 330 160 320 M240 316 Q250 330 260 320" stroke="#5A3A20" stroke-width="2" fill="none" opacity="0.5"/>'])
    return _build(C, expr, kw)

# ------------------------------------------------------------ VICENTE YÁÑEZ PINZÓN
def pinzon(expr="determinado", **kw):
    SK, SKL, SKS = "#F0C4A4", "#A87858", "#DCA888"
    hat = (P("M90 118 C90 64 146 40 200 40 C254 40 310 64 310 118 Q200 98 90 118Z", "#7A1A2A", "#3A0410")
           + P("M70 118 Q200 88 330 118 Q336 136 314 140 Q200 116 86 140 Q64 136 70 118Z", "#8A2A3A", "#3A0410")
           + P("M118 96 C90 50 70 34 50 26 C64 54 86 84 110 106Z", "#F4D040", "#8A6A10", 1.8))
    sash = '<path d="M146 470 Q200 480 254 470 L254 488 Q200 498 146 488Z" fill="#C82A2A" stroke="#5A0A0A" stroke-width="2"/>'
    C = dict(BASE, sk=SK, skL=SKL, skS=SKS, hairL="#2A1A10", hairS="#3A2414", hairg=("#5A3A22", "#3A2414", "#1A100A"),
             irisg=("#1A1A08", "#5A5A20", "#C8C888"), iris=("#0A0A04",), blush="#E8A088", browc="#2A1A10",
             front=short_front(), legs=("#7A1A2A", "#3A0410"), legS="#5A0E1C", shoes=boots("#4A2A14", "#1A0A04"),
             lower=trunks("#D8A830", "#6A4A08", "#B88A20"), upper=doublet("#E0B040", "#6A4A08", "#C0902A", sash),
             sleeve=("#E0B040", "#6A4A08", "#C0902A"), cuff=("#F4F0E4", "#8A8478"), face_extra=[beard("#3A2414", "#140A04", False)], top_extra=[hat])
    return _build(C, expr, kw)

# ------------------------------------------------------------ TUPINIQUIM
TSK, TSKL, TSKS = "#C88A5E", "#7A4A2A", "#B07448"
def bowl_front():
    outer = "M302 236 C318 178 314 128 294 98 C268 60 232 46 200 46 C168 46 132 60 106 98 C86 128 82 178 98 236 "
    return outer + "L98 212 L302 212Z"
def paint_torso(sym=True):
    """pintura de urucum (vermelho) e jenipapo (preto)"""
    o = '<path d="M160 400 L176 420 L160 440 L176 460 M240 400 L224 420 L240 440 L224 460" stroke="#1A1410" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    o += '<path d="M150 380 L250 380" stroke="#B8241E" stroke-width="10" opacity="0.85"/>'
    return o
def feather_band(cols=("#D8241E", "#F4C020", "#1A5AB8")):
    o = ""
    for i, ang in enumerate(range(-60, 61, 15)):
        c = cols[i % len(cols)]; a = math.radians(ang)
        x0, y0 = 200 + 112*math.sin(a), 112 - 40*math.cos(a)
        x1, y1 = 200 + 150*math.sin(a), 112 - 118*math.cos(a)
        o += f'<path d="M{x0:.0f} {y0:.0f} Q{(x0+x1)/2+8:.0f} {(y0+y1)/2:.0f} {x1:.0f} {y1:.0f} Q{(x0+x1)/2-8:.0f} {(y0+y1)/2:.0f} {x0:.0f} {y0:.0f}Z" fill="{c}" stroke="#3A1A0A" stroke-width="1.6"/>'
    o += '<path d="M100 132 Q200 92 300 132" stroke="#8A5A2A" stroke-width="12" fill="none"/><path d="M100 132 Q200 92 300 132" stroke="#F4E0A0" stroke-width="3" fill="none" stroke-dasharray="6 8"/>'
    return o
def fiber_skirt(y0=492, y1=600, col="#C8A050", line="#6A4A18"):
    def f():
        S_ = f"M146 {y0} L254 {y0} C262 {y0+40} 268 {y1-30} 272 {y1} L128 {y1} C132 {y1-30} 138 {y0+40} 146 {y0}Z"
        o = P(S_, col, line) + "".join(f'<path d="M{x} {y0+8} L{x + (x-200)*0.12:.0f} {y1-2}" stroke="{line}" stroke-width="1.6" opacity="0.7"/>' for x in range(152, 252, 10))
        o += f'<path d="M144 {y0} L256 {y0}" stroke="#8A3A1A" stroke-width="8"/>'
        return o
    return f
def tupi_upper(woman=False):
    def f():
        T = FTORSO if woman else MTORSO
        o = P(T, TSK, TSKL) + clip(T, sh("M130 360 L166 360 L170 510 L130 510Z", TSKS, 0.6))
        o += PG.yoke(TSK, TSKL, TSKS, 350)
        o += paint_torso()
        # colar de sementes
        o += "".join(f'<circle cx="{200 + 46*math.sin(math.radians(a)):.0f}" cy="{360 + 34*math.cos(math.radians(a))*0.9:.0f}" r="5" fill="{["#F4E0C0", "#C82A1E", "#1A1410"][i % 3]}" stroke="#3A1A0A" stroke-width="1"/>' for i, a in enumerate(range(-80, 81, 16)))
        if woman:
            o += P("M152 386 Q200 400 248 386 L250 430 Q200 444 150 430Z", "#B8241E", "#5A0A08", 2)
            o += '<path d="M156 400 L244 400 M156 416 L244 416" stroke="#1A1410" stroke-width="3" stroke-dasharray="8 6"/>'
        return o
    return f
def tupi_man(expr="sereno", bow=True, **kw):
    bowsvg = ('<path d="M318 260 Q380 470 318 690" stroke="#6A3A14" stroke-width="9" fill="none" stroke-linecap="round"/>'
              '<path d="M318 260 L318 690" stroke="#E8DCC0" stroke-width="2"/>') if bow else ""
    C = dict(BASE, sk=TSK, skL=TSKL, skS=TSKS, hairL="#08080C", hairS="#14141C", hairg=("#2A2A34", "#14141C", "#06060A"),
             irisg=("#140A04", "#3A2010", "#7A5030"), iris=("#0A0402",), blush="#C86A4A", browc="#0A0A10",
             front=bowl_front(), back="M90 160 C84 90 136 44 200 44 C264 44 316 90 310 160 L306 262 L94 262Z", back_bot=262,
             legs=(TSK, TSKL), legS=TSKS, shoes=barefoot(TSK, TSKL), lower=fiber_skirt(), upper=tupi_upper(),
             sleeve=(TSK, TSKL, TSKS), cuff=("#B8241E", "#5A0A08"), behind=[bowsvg],
             face_extra=['<path d="M118 282 L140 276 M282 282 L260 276" stroke="#B8241E" stroke-width="6" stroke-linecap="round"/>',
                         '<ellipse cx="200" cy="330" rx="6" ry="4" fill="#E8DCC0" stroke="#7A6A50" stroke-width="1.4"/>'],
             top_extra=[feather_band()], eye_s=0.86)
    return _build(C, expr, kw)
def tupi_woman(expr="sereno", **kw):
    back = "M84 160 C76 84 132 36 200 36 C268 36 324 84 316 160 C322 300 326 420 330 520 Q300 540 270 530 L130 530 Q100 540 70 520 C74 420 78 300 84 160Z"
    C = dict(BASE, sk=TSK, skL=TSKL, skS=TSKS, hairL="#08080C", hairS="#14141C", hairg=("#2A2A34", "#14141C", "#06060A"),
             irisg=("#140A04", "#3A2010", "#7A5030"), iris=("#0A0402",), blush="#C86A4A", browc="#0A0A10",
             front=bowl_front(), back=back, back_bot=530, legs=(TSK, TSKL), legS=TSKS, shoes=barefoot(TSK, TSKL),
             lower=fiber_skirt(486, 620), upper=tupi_upper(True), sleeve=(TSK, TSKL, TSKS), cuff=("#1A1410", "#000"),
             lash_t=1.0, flick=0.8, lashc="#08080C", brow_w=2.6,
             face_extra=['<path d="M120 286 L136 300 M152 286 L136 300 M280 286 L264 300 M248 286 L264 300" stroke="#1A1410" stroke-width="3"/>'],
             top_extra=['<path d="M110 120 Q200 84 290 120" stroke="#F4C020" stroke-width="9" fill="none"/><path d="M110 120 Q200 84 290 120" stroke="#D8241E" stroke-width="3" fill="none" stroke-dasharray="10 10"/>'])
    return _build(C, expr, kw)
def tupi_child(expr="admirado", **kw):
    d, b = tupi_man(expr, bow=False, eye_s=1.0, **kw)
    return d, b
