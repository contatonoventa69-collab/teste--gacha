"""SIR LORENZO — cavaleiro de armadura no traço Mina V2.1."""
from pers_n import *
import olho_v22
from pers_n import grad, stitch, line, aplicar_rosto, masculino, nariz_padrao
import armfix

KSK = ("#D9A47E", "#8E5E3E", "#C48C66")
GLV = ("#5A3A22", "#24140A", "#46301C")               # luva de couro (mão)
def espada():
    """espada na mão: punho em y=0 (palma), lâmina para cima."""
    return ('<g>'
            '<path d="M-6 -30 L6 -30 L6 22 L-6 22Z" fill="#4A2A14" stroke="#1A0A04" stroke-width="2"/>'   # empunhadura
            + "".join(f'<path d="M-6 {y} L6 {y+5}" stroke="#2A1608" stroke-width="1.6"/>' for y in range(-26, 20, 7)) +
            '<circle cy="30" r="9" fill="#E8C048" stroke="#7A5A10" stroke-width="2"/><circle cy="30" r="3.6" fill="#C8303A"/>'   # pomo com pedra
            '<path d="M-44 -38 Q-24 -30 0 -32 Q24 -30 44 -38 L46 -28 Q24 -22 0 -24 Q-24 -22 -46 -28Z" fill="#E8C048" stroke="#7A5A10" stroke-width="2"/>'   # guarda
            '<path d="M-11 -36 L11 -36 L9 -236 L0 -262 L-9 -236Z" fill="#DDE4EE" stroke="#4A5468" stroke-width="2.2"/>'   # lâmina
            '<path d="M0 -40 L0 -246" stroke="#9AA6BA" stroke-width="2.4"/><path d="M-6 -44 L-5 -230" stroke="#FFFFFF" stroke-width="2" opacity="0.8"/>'
            '<path d="M4 -120 l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3Z" fill="#FFFFFF" opacity="0.85"/></g>')

def lorenzo(expr="sorriso", elmo="classico", **kw):
    SK, SKL, SKS = KSK
    ST, STL, STS = "#B8C2D2", "#3E4858", "#97A2B6"      # aço
    TB, TBL, TBS = "#1E6A4E", "#0A2E20", "#165A40"      # sobreveste verde-esmeralda
    GD, GDL = "#E8C048", "#7A5A10"                      # dourado
    k = uid()
    capa = ('<path d="M140 372 C120 460 108 600 104 720 Q150 736 200 728 Q250 736 296 720 C292 600 280 460 260 372Z" fill="#8A1E2A" stroke="#3A060E" stroke-width="2.4"/>'
            '<path d="M120 520 C116 600 112 660 110 712 M280 520 C284 600 288 660 290 712" stroke="#5A0E18" stroke-width="2" opacity="0.6" fill="none"/>')   # capa atrás
    outer = "M300 232 C316 176 314 120 294 92 C268 56 234 44 200 44 C166 44 132 56 106 92 C86 120 84 176 100 232 "
    pts = [(100, 232), (110, 190), (128, 206), (140, 162), (162, 182), (180, 146), (206, 170), (228, 140), (248, 176), (266, 160), (282, 196), (300, 232)]
    front = outer+lock_curve(pts)+"Z"
    hair_lines = [line("M132 90 Q122 140 120 196 M168 66 Q156 110 150 160 M232 60 Q246 104 248 170 M268 84 Q284 130 284 192", "#3A1A08", 1.5, 0.6)]
    shine = '<path d="M122 106 Q158 76 198 72 L194 84 Q162 88 132 114Z M214 72 Q252 76 278 104 L270 112 Q246 88 218 84Z" fill="#F2C898" opacity="0.5"/>'
    elmo_svg = ('<defs><linearGradient id="ELg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F7FB"/><stop offset="0.5" stop-color="#C2CBDA"/><stop offset="1" stop-color="#7E8AA0"/></linearGradient></defs>'
        # penacho verde
        '<path d="M200 30 C214 -6 262 -18 300 6 C280 4 266 12 262 26 C286 18 308 26 318 44 C292 36 268 42 252 58 C238 44 216 38 200 46Z" fill="#2A8A64" stroke="#0A2E20" stroke-width="2"/>'
        '<path d="M214 24 Q250 4 290 8 M222 38 Q262 24 304 36" stroke="#4AB088" stroke-width="2" fill="none" opacity="0.8"/>'
        # calota
        '<path d="M86 178 C80 92 136 28 200 28 C264 28 320 92 314 178 Q200 152 86 178Z" fill="url(#ELg)" stroke="#3E4858" stroke-width="2.4"/>'
        '<path d="M200 30 L200 156" stroke="#6E7A90" stroke-width="2.4"/><path d="M204 32 L204 154" stroke="#FFFFFF" stroke-width="1.8" opacity="0.7"/>'   # crista
        '<path d="M118 84 Q150 50 192 44 L190 58 Q154 64 128 96Z" fill="#FFFFFF" opacity="0.55"/>'
        # viseira levantada
        '<path d="M112 136 Q200 104 288 136 L284 158 Q200 130 116 158Z" fill="#AEB8CA" stroke="#3E4858" stroke-width="2"/>'
        '<path d="M136 140 L170 128 M146 148 L178 138 M230 128 L264 140 M222 138 L254 148" stroke="#3E4858" stroke-width="2.4" stroke-linecap="round"/>'   # frestas
        '<path d="M88 176 Q200 150 312 176" stroke="#E8C048" stroke-width="4" fill="none"/>'   # aro dourado
        # proteções da bochecha
        '<path d="M86 172 Q108 166 116 180 C112 226 116 266 130 302 Q114 312 100 296 C88 262 84 220 86 172Z" fill="url(#ELg)" stroke="#3E4858" stroke-width="2.2"/>'
        '<path d="M314 172 Q292 166 284 180 C288 226 284 266 270 302 Q286 312 300 296 C312 262 316 220 314 172Z" fill="url(#ELg)" stroke="#3E4858" stroke-width="2.2"/>'
        '<path d="M96 190 C94 230 100 266 112 290 M304 190 C306 230 300 266 288 290" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.6"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#F2D27A" stroke="#7A5A10" stroke-width="1"/>' for x, y in ((112, 132), (288, 132), (104, 190), (296, 190), (112, 282), (288, 282), (150, 60), (250, 60))))
    cicatriz = '<path d="M262 244 L272 262" stroke="#B07050" stroke-width="2" opacity="0.6" stroke-linecap="round"/>'   # cicatriz pequena na bochecha
    def rebites(pts, r=2.6): return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2D27A" stroke="#7A5A10" stroke-width="1"/>' for x, y in pts)
    def upper():
        o = P(MTORSO, "#7A8496", "#2E3644")+clip(MTORSO, "".join(f'<path d="M120 {y} q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0" stroke="#4A5466" stroke-width="1.3" fill="none"/>' for y in range(360, 520, 6)))   # cota de malha
        bp = "M152 370 C172 360 228 360 248 370 C258 398 258 438 248 472 Q200 486 152 472 C142 438 142 398 152 370Z"
        o += grad(k+"st", [(0, "#F2F5FA"), (0.45, "#C2CBDA"), (1, "#7E8AA0")], 1, 1)
        o += P(bp, f"url(#{k}st)", STL, 2.2)
        o += clip(bp, '<path d="M200 366 L200 482" stroke="#6E7A90" stroke-width="2"/><path d="M203 366 L203 482" stroke="#FFFFFF" stroke-width="1.6" opacity="0.7"/>'   # quilha central
                  '<path d="M160 380 C150 410 152 440 162 466 L172 466 C162 440 160 410 170 382Z" fill="#FFFFFF" opacity="0.45"/>'   # reflexo
                  '<path d="M230 380 C246 410 246 440 236 470 L250 470 C258 440 256 404 244 376Z" fill="#4A5468" opacity="0.25"/>')   # sombra lateral
        o += f'<path d="{bp}" fill="none" stroke="{GD}" stroke-width="3" stroke-dasharray="0" opacity="0.9" transform="translate(200,420) scale(0.93) translate(-200,-420)"/>'   # filete dourado
        o += ('<path d="M200 398 l7 15 l16 2 l-12 10 l4 16 l-15 -8 l-15 8 l4 -16 l-12 -10 l16 -2Z" fill="#E8C048" stroke="#7A5A10" stroke-width="1.6"/>'
              '<path d="M200 404 l3 8" stroke="#FFF4C0" stroke-width="1.4"/>')   # estrela em relevo
        o += rebites([(160, 376), (240, 376), (156, 456), (244, 456)])
        # gorjal em 2 lâminas
        o += P("M164 352 Q200 342 236 352 L240 366 Q200 356 160 366Z", "#AEB8CA", STL, 1.8)+P("M160 364 Q200 354 240 364 L244 376 Q200 366 156 376Z", "#C8D0DE", STL, 1.8)
        o += line("M170 356 Q200 348 230 356", "#FFFFFF", 1.6, 0.7)
        # faldas (lâminas da barriga)
        for n, y in enumerate((468, 482, 496)):
            f = f"M{152-n*2} {y} Q200 {y+12} {248+n*2} {y} L{250+n*2} {y+16} Q200 {y+28} {150-n*2} {y+16}Z"
            o += P(f, "#B4BED0", STL, 1.8)+line(f"M{156-n*2} {y+4} Q200 {y+15} {244+n*2} {y+4}", "#FFFFFF", 1.4, 0.6)
            o += rebites([(160-n*2, y+9), (240+n*2, y+9)], 2.2)
        o += P("M152 508 Q200 518 248 508 L248 520 Q200 530 152 520Z", "#4A2A14", "#1A0A04", 1.4)+P("M192 510 L208 510 L208 528 L192 528Z", GD, GDL, 1.2)   # cinto
        return o
    def lower():
        AP = PANTS.replace("768", "746")
        o = P(AP, "#7A8496", "#2E3644")   # malha por baixo
        sk_ = "M168 516 L232 516 L238 600 Q200 610 162 600Z"
        o += grad(k+"tb", [(0, "#2A8A64"), (1, TB)])
        o += P(sk_, f"url(#{k}tb)", TBL, 1.6)+line("M164 592 Q200 602 236 592", GD, 2.6, 1)+P("M192 540 L200 532 L208 540 L200 548Z", GD, GDL, 1)   # pano verde à frente
        for sx in (-1, 1):   # coxotes, joelheiras, grevas
            m = (lambda d: d) if sx < 0 else mirror
            cu = "M152 560 L196 560 L194 626 L156 626Z"
            o += P(m(cu), f"url(#{k}st)", STL, 1.8)+line(m("M160 566 L160 620"), "#FFFFFF", 2, 0.6)
            gr = "M158 660 L194 660 L192 742 L162 742Z"
            o += P(m(gr), f"url(#{k}st)", STL, 1.8)+line(m("M177 664 L177 738"), "#6E7A90", 1.6, 0.8)+line(m("M166 668 L166 734"), "#FFFFFF", 2, 0.6)
            o += P(m("M154 622 Q176 612 198 622 Q200 646 176 662 Q152 646 154 622Z"), "#D6DCE8", STL, 2)   # joelheira
            o += P(m("M154 632 Q146 640 150 652 Q158 648 160 640Z"), "#C2CBDA", STL, 1.4)   # aba da joelheira
            o += f'<circle cx="{200+sx*24}" cy="640" r="4.4" fill="{GD}" stroke="{GDL}"/>'
            ts = "M150 520 L190 524 L186 566 L146 560Z"   # tasset (placa do quadril)
            o += P(m(ts), "#C8D0DE", STL, 1.8)+line(m("M150 534 L188 538 M148 548 L187 552"), STL, 1.4, 0.8)+rebites([(m("M156 526")[1:].split()[0] and (156 if sx < 0 else 244), 528)], 2.2)
        return o
    def shoes():
        sb = "M160 742 L194 742 L196 786 C198 798 194 804 180 805 C158 806 140 802 138 792 C136 780 148 770 160 764Z"
        o = pair(sb, "#AEB8CA", "#3E4858", "#C8D0DE")   # sapatões de aço
        o += line("M160 754 L194 754 M159 764 L194 765 M156 774 L195 776 M240 754 L206 754 M241 764 L206 765 M244 774 L205 776", "#3E4858", 1.6, 0.85)
        o += line("M150 784 Q156 776 166 776 M250 784 Q244 776 234 776", "#FFFFFF", 2.2, 0.6)
        o += line("M144 790 Q160 782 176 786 M256 790 Q240 782 224 786", "#FFFFFF", 2, 0.5)
        return o
    C = dict(sk=SK, skL=SKL, skS=SKS, hairL="#3A1A08", hairS="#7A4422", hairg=("#B87A48", "#7E4824", "#4A2410"),
             irisg=("#2A1406", "#7A4A22", "#E0A868"), iris=("#140802",), blush="#E0A088", browc="#4A2410", brow_w=5.0,
             lash_t=0.4, flick=0.2, lashc="#2A2030", eye_s=0.88,
             behind=[capa], front=front, legs="pants", shoes=shoes, lower=lower, upper=upper,
             sleeve=(ST, STL, STS), cuff=("#8A96AA", STL),
             hair_lines=hair_lines, shine=shine, face_extra=[cicatriz],
             mouth='<path d="M188 312 Q200 318 212 311" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
             body_s=(1.08, 1.02))
    C = apply_expr(C, expr, kw)
    if cicatriz not in C["face_extra"]: C["face_extra"] = [cicatriz]+C["face_extra"]
    if elmo: C["top_extra"] = list(C.get("top_extra", []))+[elmo_svg if elmo in (True, "classico") else ELMOS[elmo]]
    C = masculino(C); C["v22"] = True
    d, b = char(C)
    b = aplicar_rosto(b, 'maxilar_medio')
    return d, nariz_padrao(b)

_G = '<defs><linearGradient id="ELg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F7FB"/><stop offset="0.5" stop-color="#C2CBDA"/><stop offset="1" stop-color="#7E8AA0"/></linearGradient></defs>'
def _rv(pts): return "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#F2D27A" stroke="#7A5A10" stroke-width="1"/>' for x, y in pts)
ELMOS = {
  # 1) elmo fechado: viseira abaixada, fenda dos olhos e respiros
  "fechado": _G
    + '<path d="M200 22 C214 -14 270 -22 306 6 C284 4 270 14 266 28 C290 22 312 32 320 50 C294 42 270 46 254 62 C238 46 216 40 200 50Z" fill="#8A1E2A" stroke="#3A060E" stroke-width="2"/>'
    + '<path d="M86 196 C78 96 136 24 200 24 C264 24 322 96 314 196 C316 270 296 330 248 354 L152 354 C104 330 84 270 86 196Z" fill="url(#ELg2)" stroke="#3E4858" stroke-width="2.6"/>'
    + '<path d="M200 26 L200 352" stroke="#6E7A90" stroke-width="2.6"/><path d="M204 28 L204 350" stroke="#FFFFFF" stroke-width="1.8" opacity="0.6"/>'
    + '<path d="M104 180 Q200 150 296 180 L300 222 Q200 196 100 222Z" fill="#AEB8CA" stroke="#3E4858" stroke-width="2"/>'
    + '<path d="M112 230 Q200 206 288 230 L286 246 Q200 222 114 246Z" fill="#14181F"/>'   # fenda dos olhos
    + '<path d="M150 232 l6 4 M244 232 l6 4" stroke="#F2D27A" stroke-width="2" opacity="0.7"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#14181F"/>' for x in (226, 238, 250, 262) for y in (282, 296, 310))   # respiros
    + '<path d="M120 84 Q152 50 192 44 L190 58 Q156 64 130 96Z" fill="#FFFFFF" opacity="0.55"/><path d="M86 196 Q200 170 314 196" stroke="#E8C048" stroke-width="3.6" fill="none"/>'
    + _rv([(110, 196), (290, 196), (132, 330), (268, 330), (150, 64), (250, 64)]),
  # 2) elmo nasal segmentado (spangenhelm) + capuz de cota de malha
  "nasal": _G
    + '<defs><pattern id="malha" width="7" height="6" patternUnits="userSpaceOnUse"><rect width="7" height="6" fill="#98A2B6"/>'
      '<path d="M0 3.4 q1.75 -2.6 3.5 0 q1.75 -2.6 3.5 0" stroke="#4A5466" stroke-width="1.2" fill="none"/><circle cx="1.75" cy="2.2" r="0.6" fill="#E6EAF2"/></pattern>'
      '<radialGradient id="malhaS" cx="0.5" cy="0.42" r="0.62"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1A2030" stop-opacity="0.45"/></radialGradient></defs>'
    + '<path fill-rule="evenodd" d="M86 150 C70 230 78 330 120 372 Q160 398 200 400 Q240 398 280 372 C322 330 330 230 314 150 C300 120 100 120 86 150Z '
      'M122 176 C114 236 128 300 160 334 Q180 350 200 350 Q220 350 240 334 C272 300 286 236 278 176 Z" fill="url(#malha)" stroke="#3E4858" stroke-width="2.2"/>'
    + '<path fill-rule="evenodd" d="M86 150 C70 230 78 330 120 372 Q160 398 200 400 Q240 398 280 372 C322 330 330 230 314 150 C300 120 100 120 86 150Z '
      'M122 176 C114 236 128 300 160 334 Q180 350 200 350 Q220 350 240 334 C272 300 286 236 278 176 Z" fill="url(#malhaS)"/>'
    + '<path d="M122 176 C114 236 128 300 160 334 Q180 350 200 350 Q220 350 240 334 C272 300 286 236 278 176" stroke="#5A6478" stroke-width="3" fill="none"/>'   # borda de couro da abertura
    + '<path d="M120 372 Q160 398 200 400 Q240 398 280 372" stroke="#5A6478" stroke-width="3" fill="none"/>'
    + '<path d="M84 178 C80 102 138 18 200 0 C262 18 320 102 316 178 Q200 154 84 178Z" fill="url(#ELg2)" stroke="#3E4858" stroke-width="2.6"/>'
    + '<path d="M200 2 L200 160 M200 2 C168 40 140 100 132 166 M200 2 C232 40 260 100 268 166" stroke="#B88A30" stroke-width="7" fill="none"/>'   # faixas de bronze
    + '<path d="M200 2 L200 160 M200 2 C168 40 140 100 132 166 M200 2 C232 40 260 100 268 166" stroke="#E8C048" stroke-width="3" fill="none"/>'
    + _rv([(200, 40), (200, 90), (172, 60), (228, 60), (152, 110), (248, 110)])
    + '<path d="M110 120 Q132 60 170 30 L172 46 Q144 72 124 128Z" fill="#FFFFFF" opacity="0.55"/>'
    + '<path d="M246 40 Q286 90 300 150 L288 152 Q274 98 240 56Z" fill="#3E4858" opacity="0.18"/>'
    + '<path d="M82 164 Q200 140 318 164 L318 186 Q200 162 82 186Z" fill="#C8A040" stroke="#7A5A10" stroke-width="2"/>'
    + '<path d="M86 170 Q200 148 314 170" stroke="#FFF0B0" stroke-width="1.6" fill="none" opacity="0.7"/>'
    + '<path d="M194 168 L206 168 L206 254 L212 270 Q200 280 188 270 L194 254Z" fill="url(#ELg2)" stroke="#3E4858" stroke-width="2"/>'   # nasal alargado na ponta
    + '<path d="M197 172 L197 262" stroke="#FFFFFF" stroke-width="1.6" opacity="0.7"/>'
    + _rv([(110, 172), (140, 166), (170, 162), (230, 162), (260, 166), (290, 172), (200, 176)]),
  # 3) barbuta: abertura em Y com borda enrolada + crista de crina volumosa
  "barbuta": _G
    + '<path d="M176 40 C162 6 170 -30 200 -44 C230 -30 238 6 224 40Z" fill="#9A2232" stroke="#3A060E" stroke-width="2.2"/>'   # crista de crina (vista de frente)
    + '<path d="M188 36 C180 8 186 -20 200 -36 M212 36 C220 8 214 -20 200 -36 M200 36 L200 -36 M182 30 C174 4 180 -18 192 -30 M218 30 C226 4 220 -18 208 -30" stroke="#C8404E" stroke-width="1.8" fill="none" opacity="0.85"/>'
    + '<path d="M184 -10 C186 -24 192 -32 198 -36" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.4"/>'
    + '<path fill-rule="evenodd" d="M84 186 C78 94 136 26 200 26 C264 26 322 94 316 186 C318 266 298 334 252 360 L148 360 C102 334 82 266 84 186Z '
      'M118 196 Q200 182 282 196 Q288 238 270 282 Q240 288 230 304 L226 350 Q200 356 174 350 L170 304 Q160 288 130 282 Q112 238 118 196Z" fill="url(#ELg2)" stroke="#3E4858" stroke-width="2.6"/>'
    + '<path d="M118 196 Q200 182 282 196 Q288 238 270 282 Q240 288 230 304 L226 350 Q200 356 174 350 L170 304 Q160 288 130 282 Q112 238 118 196Z" fill="none" stroke="#E8C048" stroke-width="4"/>'   # borda enrolada dourada
    + '<path d="M120 200 Q200 186 280 200" stroke="#FFF0B0" stroke-width="1.6" fill="none" opacity="0.8"/>'
    + '<path d="M196 28 L196 186 L204 186 L204 28Z" fill="#AEB8CA" stroke="#3E4858" stroke-width="1.6"/>'   # quilha (porta-crista)
    + '<path d="M184 26 Q200 20 216 26 L214 40 Q200 34 186 40Z" fill="#E8C048" stroke="#7A5A10" stroke-width="1.6"/>'   # suporte da crista
    + '<path d="M118 92 Q150 54 190 46 L188 60 Q154 68 128 102Z" fill="#FFFFFF" opacity="0.6"/>'
    + '<path d="M100 220 C98 272 114 318 146 346 L156 346 C126 318 112 274 112 222Z" fill="#FFFFFF" opacity="0.4"/>'
    + '<path d="M300 220 C302 272 286 318 254 346 L246 346 C274 318 290 274 290 222Z" fill="#3E4858" opacity="0.18"/>'
    + _rv([(104, 210), (296, 210), (150, 346), (250, 346), (200, 40)]),
}

FN["lorenzo"] = lorenzo
SLEEVES["lorenzo"] = (("#B8C2D2", "#3E4858", "#97A2B6"), ("#8A96AA", "#3E4858"), GLV)
L.BODY_S["lorenzo"] = (1.08, 1.02)
L.SITC["lorenzo"] = (("#B8C2D2", "#3E4858"), ("#B8C2D2", "#3E4858"), ("#AEB8CA", "#3E4858"))
# ombreira e cotoveleira presas ao braço
_omb = ('<path d="M116 392 C112 370 130 356 152 360 C162 364 164 378 160 396 C148 408 126 408 116 392Z" fill="#D6DCE8" stroke="#3E4858" stroke-width="2"/>'
        '<path d="M118 400 C120 410 150 414 160 404 L158 416 C146 424 124 422 118 412Z" fill="#C2CBDA" stroke="#3E4858" stroke-width="1.8"/>'
        '<path d="M120 414 C124 424 150 426 158 418 L156 428 C146 434 126 432 120 424Z" fill="#AEB8CA" stroke="#3E4858" stroke-width="1.6"/>'
        '<path d="M124 380 Q136 366 152 368" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity="0.7"/>'
        '<path d="M118 394 Q138 400 160 394" stroke="#E8C048" stroke-width="2.4" fill="none"/>'
        '<circle cx="128" cy="388" r="2.6" fill="#F2D27A" stroke="#7A5A10"/><circle cx="150" cy="388" r="2.6" fill="#F2D27A" stroke="#7A5A10"/>')
_cot = ('<path d="M118 446 Q131 432 144 446 Q144 460 131 466 Q118 460 118 446Z" fill="#D6DCE8" stroke="#3E4858" stroke-width="2"/>'
        '<path d="M144 444 Q156 448 154 462 Q146 460 142 454Z" fill="#C2CBDA" stroke="#3E4858" stroke-width="1.6"/>'
        '<circle cx="131" cy="451" r="4" fill="#E8C048" stroke="#7A5A10"/>'
        '<path d="M122 470 L141 470 M121 482 L141 482" stroke="#3E4858" stroke-width="1.6"/><path d="M124 474 L124 492" stroke="#FFFFFF" stroke-width="1.8" opacity="0.6"/>')
armfix.DECOR["#B8C2D2"] = {s: (_omb, _cot) for s in ("l", "r")}
