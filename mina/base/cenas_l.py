"""A Última Ligação — cenários (1080×1920). Presente em tons frios, memórias em tons quentes."""
import math, random
W, H = 1080, 1920
OL = "#141824"

def lg(k, stops, vert=True):
    a = 'x1="0" y1="0" x2="0" y2="1"' if vert else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{k}" {a}>'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)+'</linearGradient>'
def rg(k, stops):
    return f'<radialGradient id="{k}">'+"".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{op}"/>' for o, c, op in stops)+'</radialGradient>'

def clock(x, y, r, h, m, face="#F4F6FA", rim="#2A3346"):
    ah, am = math.radians((h % 12)*30+m*0.5-90), math.radians(m*6-90)
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="{r*0.16:.0f}"/>'
    for i in range(12):
        a = math.radians(i*30); o += f'<path d="M{x+math.cos(a)*r*0.78:.1f} {y+math.sin(a)*r*0.78:.1f} L{x+math.cos(a)*r*0.9:.1f} {y+math.sin(a)*r*0.9:.1f}" stroke="{OL}" stroke-width="{r*0.05:.1f}"/>'
    o += f'<path d="M{x} {y} L{x+math.cos(ah)*r*0.5:.1f} {y+math.sin(ah)*r*0.5:.1f}" stroke="{OL}" stroke-width="{r*0.09:.1f}" stroke-linecap="round"/>'
    o += f'<path d="M{x} {y} L{x+math.cos(am)*r*0.76:.1f} {y+math.sin(am)*r*0.76:.1f}" stroke="{OL}" stroke-width="{r*0.06:.1f}" stroke-linecap="round"/>'
    return o+f'<circle cx="{x}" cy="{y}" r="{r*0.08:.1f}" fill="#E8303A"/>'

def plant(x, y, s, pot="#C8704A", leaf="#3A8A6A", leaf2="#2A6A50"):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})">'
    for a, c in ((-40, leaf2), (-14, leaf), (12, leaf2), (36, leaf), (-60, leaf), (58, leaf2)):
        o += f'<path d="M0 -60 Q{a*2.4:.0f} -180 {a*3.2:.0f} -250 Q{a*1.2:.0f} -170 0 -60Z" fill="{c}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
    o += f'<path d="M-62 -70 L62 -70 L48 0 L-48 0Z" fill="{pot}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><rect x="-70" y="-84" width="140" height="22" rx="6" fill="{pot}" stroke="{OL}" stroke-width="6"/>'
    return o+"</g>"

# ================================================================ ESCRITÓRIO (presente, frio)
def city(k, x0, y0, w, h, late, T, seed=3):
    """skyline visto pela janela; late 0=tarde azul, 1=noite."""
    sky_a = ("#7AA6D8", "#B8D4F0") if late < 0.5 else ("#141C3A", "#3A3A6A")
    d = lg(k+"sk", [(0, sky_a[0]), (1, sky_a[1])])
    o = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#{k}sk)"/>'
    if late >= 0.5: o += f'<circle cx="{x0+w*0.75:.0f}" cy="{y0+90}" r="34" fill="#F4F0D0" opacity="0.9"/>'
    random.seed(seed)
    bx = x0-20
    while bx < x0+w:
        bw = random.randint(70, 130); bh = random.randint(int(h*0.35), int(h*0.8))
        c = "#4A6A9A" if late < 0.5 else "#1A2240"
        o += f'<rect x="{bx}" y="{y0+h-bh}" width="{bw}" height="{bh}" fill="{c}" stroke="{OL}" stroke-width="3"/>'
        for wy in range(y0+h-bh+18, y0+h-10, 34):
            for wx in range(bx+12, bx+bw-16, 26):
                lit = random.random() < (0.25 if late < 0.5 else 0.55)
                o += f'<rect x="{wx}" y="{wy}" width="12" height="16" fill="{"#FFE08A" if lit and late >= 0.5 else ("#9AC0E8" if late < 0.5 else "#2A3456")}"/>'
        bx += bw+random.randint(4, 18)
    return d, o

def escritorio(T, k="es", cam=0.0, late=0.0, hour=(15, 20)):
    """parede, janela com a cidade, relógio, estante e cadeira. Devolve (defs, svg)."""
    d = lg(k+"w", [(0, "#5E7296"), (1, "#41506E")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}w)"/>'
    p = -cam*0.35
    o += f'<g transform="translate({p:.0f},0)">'
    # janela
    d2, c = city(k, 60, 300, 420, 560, late, T); d += d2
    o += c+f'<rect x="60" y="300" width="420" height="560" fill="none" stroke="#DDE4F0" stroke-width="22"/><path d="M270 300 L270 860 M60 580 L480 580" stroke="#DDE4F0" stroke-width="12"/>'
    o += f'<rect x="38" y="860" width="464" height="28" rx="6" fill="#C8D0E0" stroke="{OL}" stroke-width="5"/>'
    for i in range(7): o += f'<path d="M{70+i*60} 312 L{70+i*60} 330" stroke="#B8C4D8" stroke-width="6"/>'
    # persiana entreaberta
    o += f'<rect x="60" y="300" width="420" height="80" fill="#C8D0E0" stroke="{OL}" stroke-width="4"/>'
    for y in range(312, 380, 14): o += f'<path d="M64 {y} L476 {y}" stroke="#A8B2C6" stroke-width="3"/>'
    # relógio de parede
    o += clock(860, 330, 92, hour[0], hour[1])
    # quadro de avisos com post-its
    o += f'<rect x="640" y="520" width="380" height="300" rx="8" fill="#B88A5A" stroke="{OL}" stroke-width="7"/><rect x="656" y="536" width="348" height="268" fill="#D8B07A"/>'
    for i, (x, y, c, r) in enumerate(((690, 560, "#FFE84A", -6), (800, 580, "#8AE0FF", 5), (900, 556, "#FF9ABF", -3), (720, 680, "#9AF08A", 4), (850, 690, "#FFE84A", -5))):
        o += f'<g transform="translate({x},{y}) rotate({r})"><rect width="80" height="80" fill="{c}" stroke="{OL}" stroke-width="3"/><path d="M12 24 L66 24 M12 42 L60 42 M12 60 L52 60" stroke="#555" stroke-width="3"/></g>'
    o += f'<text x="830" y="790" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="#6A3A1A">PRAZO: HOJE!</text>'
    # estante baixa à direita
    o += f'<rect x="700" y="900" width="340" height="360" fill="#3A4660" stroke="{OL}" stroke-width="7"/><path d="M700 1020 L1040 1020 M700 1140 L1040 1140" stroke="{OL}" stroke-width="6"/>'
    for i, c in enumerate(("#E8434A", "#F2C840", "#3AA8E8", "#7ADA6A", "#B07AF0", "#E8434A", "#F2A040")):
        o += f'<rect x="{716+i*28}" y="{930+(i % 2)*10}" width="24" height="{86-(i % 2)*10}" fill="{c}" stroke="{OL}" stroke-width="3"/>'
    o += f'<rect x="900" y="1050" width="110" height="80" fill="#DDE4F0" stroke="{OL}" stroke-width="4"/><rect x="740" y="1060" width="120" height="70" rx="6" fill="#2A3346" stroke="{OL}" stroke-width="4"/>'
    o += plant(150, 1250, 1.1, "#5A6E8E", "#3A8A6A", "#2A6A50")
    o += "</g>"
    # cadeira (encosto) atrás do personagem
    cx = 540-cam*0.8
    o += f'<path d="M{cx-190:.0f} 1260 L{cx-210:.0f} 900 Q{cx:.0f} 840 {cx+210:.0f} 900 L{cx+190:.0f} 1260Z" fill="#232A3C" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
    o += f'<path d="M{cx-150:.0f} 940 Q{cx:.0f} 900 {cx+150:.0f} 940" stroke="#3A445E" stroke-width="10" fill="none"/>'
    if late > 0:   # luz noturna: escurece a parede
        o += f'<rect width="{W}" height="{H}" fill="#0A1030" opacity="{0.35*late:.2f}"/>'
    return d, o

def mesa_escritorio(cam=0.0, glow=1.0, papers_lift=0.0, T=0.0, late=0.0):
    """tampo + frente da mesa, monitor (de lado, tela voltada pro rapaz), teclado, papéis, caneca."""
    c = -cam*0.8
    o = f'<g transform="translate({c:.0f},0)">'
    # monitor à esquerda, tela iluminando
    o += f'<path d="M180 1270 L240 1270 L232 1160 L188 1160Z" fill="#2A3040" stroke="{OL}" stroke-width="6"/><rect x="130" y="1262" width="160" height="22" rx="8" fill="#2A3040" stroke="{OL}" stroke-width="6"/>'
    o += f'<path d="M60 880 L360 930 L360 1180 L60 1210Z" fill="#1E2432" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
    o += f'<path d="M360 930 L384 936 L384 1176 L360 1180Z" fill="#8AD0FF" stroke="{OL}" stroke-width="5" opacity="{0.6+0.4*glow:.2f}"/>'
    o += f'<path d="M384 936 L700 880 L700 1260 L384 1176Z" fill="#8AD0FF" opacity="{0.10*glow:.2f}"/>'
    # tampo
    o += f'<path d="M-40 1268 L1120 1268 L1120 1330 L-40 1330Z" fill="#5A6A86" stroke="{OL}" stroke-width="8"/>'
    o += f'<path d="M-40 1268 L1120 1268" stroke="#8A9AB6" stroke-width="6"/>'
    # teclado
    o += f'<path d="M420 1248 L700 1248 L716 1282 L404 1282Z" fill="#DDE4F0" stroke="{OL}" stroke-width="5"/>'
    for i in range(9): o += f'<path d="M{430+i*30} 1258 L{430+i*30+18} 1258 M{426+i*31} 1270 L{426+i*31+20} 1270" stroke="#8A94A8" stroke-width="5"/>'
    # papéis
    for i in range(4): o += f'<path d="M{790+i*3} {1262-i*8} L{960+i*3} {1262-i*8-papers_lift*0} L{972+i*3} {1276-i*8} L{780+i*3} {1276-i*8}Z" fill="#F4F6FA" stroke="{OL}" stroke-width="4"/>'
    # caneca
    o += f'<rect x="990" y="1200" width="70" height="78" rx="10" fill="#E8434A" stroke="{OL}" stroke-width="6"/><path d="M1060 1220 Q1092 1236 1060 1260" stroke="{OL}" stroke-width="10" fill="none"/>'
    if late < 0.5: o += "".join(f'<path d="M{1010+i*16} 1190 Q{1000+i*16+8*math.sin(T*3+i)} 1160 {1014+i*16} 1130" stroke="#FFF" stroke-width="4" fill="none" opacity="0.5"/>' for i in range(2))
    # frente da mesa
    o += f'<rect x="-40" y="1330" width="1160" height="620" fill="#46536E" stroke="{OL}" stroke-width="8"/>'
    o += f'<rect x="40" y="1380" width="380" height="200" rx="10" fill="#3E4A64" stroke="{OL}" stroke-width="5"/><rect x="200" y="1466" width="60" height="16" rx="8" fill="#9AA6BE" stroke="{OL}" stroke-width="3"/>'
    o += f'<rect x="660" y="1380" width="380" height="200" rx="10" fill="#3E4A64" stroke="{OL}" stroke-width="5"/><rect x="820" y="1466" width="60" height="16" rx="8" fill="#9AA6BE" stroke="{OL}" stroke-width="3"/>'
    o += "</g>"
    return o

# ================================================================ SALA DA MÃE (casa dela, tons mornos suaves)
def sala_mae(T, k="sm", cam=0.0, warm=0.0):
    d = lg(k+"w", [(0, "#E8CFA8"), (1, "#D6B48C")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}w)"/>'
    p = -cam*0.3
    o += f'<g transform="translate({p:.0f},0)">'
    for x in range(-40, W+80, 90):   # papel de parede com florzinhas
        o += f'<path d="M{x} 0 L{x} 1360" stroke="#DDBF96" stroke-width="18"/>'
        for y in range(80, 1300, 180): o += f'<circle cx="{x+45}" cy="{y+(x//90 % 2)*90}" r="7" fill="#C8907A" opacity="0.6"/>'
    # janela com cortinas
    d += lg(k+"sky", [(0, "#9ACCF0"), (1, "#E4F4FF")])
    o += f'<rect x="640" y="280" width="360" height="520" fill="url(#{k}sky)" stroke="#F8F0E4" stroke-width="20"/>'
    o += f'<path d="M640 720 Q720 640 820 700 Q900 650 1000 700 L1000 800 L640 800Z" fill="#7AB86A"/><path d="M820 540 L820 800 M640 540 L1000 540" stroke="#F8F0E4" stroke-width="10"/>'
    sw = 8*math.sin(T*1.2)
    o += f'<path d="M600 250 L700 250 Q690 560 {720+sw:.0f} 880 L600 880Z" fill="#C86A6A" stroke="{OL}" stroke-width="6"/><path d="M1040 250 L940 250 Q950 560 {920-sw:.0f} 880 L1040 880Z" fill="#C86A6A" stroke="{OL}" stroke-width="6"/>'
    o += f'<rect x="580" y="236" width="480" height="24" rx="10" fill="#8A5A3A" stroke="{OL}" stroke-width="5"/>'
    # quadros de família na parede
    for x, y, w, h, c in ((90, 330, 170, 210, "#BDE6FF"), (300, 380, 130, 160, "#FFE0B0"), (130, 600, 130, 120, "#D0F0C0")):
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8A5A3A" stroke="{OL}" stroke-width="6"/><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" fill="{c}"/>'
        o += f'<circle cx="{x+w/2:.0f}" cy="{y+h*0.42:.0f}" r="{w*0.14:.0f}" fill="#F4D0B6" stroke="{OL}" stroke-width="3"/><path d="M{x+w*0.3:.0f} {y+h-14} Q{x+w/2:.0f} {y+h*0.55:.0f} {x+w*0.7:.0f} {y+h-14}Z" fill="#F2A0B8" stroke="{OL}" stroke-width="3"/>'
    # rodapé e chão de madeira
    o += f'<rect x="-100" y="1360" width="{W+200}" height="40" fill="#F4E6CC" stroke="{OL}" stroke-width="5"/>'
    o += f'<rect x="-100" y="1400" width="{W+200}" height="{H}" fill="#A8764A"/>'
    for i in range(8): o += f'<path d="M-100 {1430+i*70} L{W+100} {1430+i*70}" stroke="#8A5A34" stroke-width="5"/>'
    # tapete
    o += f'<ellipse cx="540" cy="1780" rx="520" ry="110" fill="#B85A5A" stroke="{OL}" stroke-width="6"/><ellipse cx="540" cy="1780" rx="440" ry="80" fill="none" stroke="#F2C890" stroke-width="8"/>'
    o += "</g>"
    if warm > 0: o += f'<rect width="{W}" height="{H}" fill="#FFB050" opacity="{0.18*warm:.2f}"/>'
    return d, o

def sofa_back(x, seat, floor, w=820):
    """encosto, braços e base do sofá. seat = y do topo do assento; floor = y do chão."""
    hw = w/2
    o = f'<rect x="{x-hw+40:.0f}" y="{seat-330:.0f}" width="{w-80:.0f}" height="360" rx="60" fill="#5A8A8A" stroke="{OL}" stroke-width="8"/>'
    o += f'<path d="M{x:.0f} {seat-300:.0f} L{x:.0f} {seat-20:.0f}" stroke="#3E6A6A" stroke-width="6"/>'
    for sx in (-1, 1):   # almofadas do encosto
        o += f'<rect x="{x+sx*hw*0.48-hw*0.44:.0f}" y="{seat-290:.0f}" width="{hw*0.88:.0f}" height="250" rx="44" fill="#6A9A9A" stroke="{OL}" stroke-width="6"/>'
    o += f'<rect x="{x-hw+60:.0f}" y="{seat-30:.0f}" width="{w-120:.0f}" height="80" rx="26" fill="#7AAAAA" stroke="{OL}" stroke-width="7"/>'   # assento
    o += f'<rect x="{x-hw+50:.0f}" y="{seat+40:.0f}" width="{w-100:.0f}" height="{floor-seat-60:.0f}" rx="16" fill="#4A7A7A" stroke="{OL}" stroke-width="7"/>'   # base
    for sx in (-1, 1):   # braços
        ax = x+sx*(hw-50)
        o += f'<rect x="{ax-60:.0f}" y="{seat-130:.0f}" width="120" height="{floor-seat+110:.0f}" rx="44" fill="#5A8A8A" stroke="{OL}" stroke-width="8"/>'
        o += f'<ellipse cx="{ax:.0f}" cy="{seat-118:.0f}" rx="58" ry="26" fill="#7AAAAA" stroke="{OL}" stroke-width="6"/>'
    for sx in (-1, 1): o += f'<rect x="{x+sx*(hw-60)-12:.0f}" y="{floor-24:.0f}" width="24" height="30" fill="#5A3A20" stroke="{OL}" stroke-width="4"/>'
    o += f'<rect x="{x-hw*0.36:.0f}" y="{seat-200:.0f}" width="150" height="130" rx="30" fill="#E8B87A" stroke="{OL}" stroke-width="6" transform="rotate(-10 {x-hw*0.36+75:.0f} {seat-135:.0f})"/>'   # almofada decorativa
    return o

def mesinha(x, floor, s=1.0, photo="", lamp=True, lamp_on=True):
    """mesinha lateral com abajur; photo = svg do porta-retrato já posicionado em (0,0)."""
    o = f'<g transform="translate({x:.0f},{floor:.0f}) scale({s:.2f})">'
    o += f'<rect x="-110" y="-380" width="220" height="30" rx="8" fill="#8A5A3A" stroke="{OL}" stroke-width="6"/><path d="M-90 -350 L-80 0 M90 -350 L80 0" stroke="#6A4028" stroke-width="18" stroke-linecap="round"/>'
    o += f'<rect x="-86" y="-300" width="172" height="80" fill="#7A4A2E" stroke="{OL}" stroke-width="5"/><circle cx="0" cy="-260" r="8" fill="#E8C070"/>'
    if lamp:
        if lamp_on: o += '<path d="M-60 -560 L60 -560 L200 -200 L-200 -200Z" fill="#FFE8A0" opacity="0.13"/>'
        o += f'<path d="M-14 -380 L-10 -480 L10 -480 L14 -380Z" fill="#C8A060" stroke="{OL}" stroke-width="4"/><path d="M-70 -480 L70 -480 L46 -580 L-46 -580Z" fill="#FFF0C8" stroke="{OL}" stroke-width="6"/>'
        o += f'<ellipse cx="-40" cy="-390" rx="34" ry="12" fill="#C8A060" stroke="{OL}" stroke-width="4"/>'
    o += f'<g transform="translate(55,-450)">{photo}</g>'
    return o+"</g>"

# ================================================================ RUA À NOITE (corrida)
def rua_noite(T, k="rn", cam=0.0, rain=1.0):
    d = lg(k+"s", [(0, "#0A1028"), (0.7, "#24305A"), (1, "#3A3A6A")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}s)"/>'
    random.seed(11)
    for i in range(40): o += f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(0, 600):.0f}" r="{random.uniform(1, 2.6):.1f}" fill="#FFF" opacity="{random.uniform(0.3, 0.8):.2f}"/>'
    def layer(par, base, hmin, hmax, col, wcol, seed):
        random.seed(seed); s = ""
        off = (-cam*par) % 1400
        for rep in (-1400, 0, 1400):
            bx = -200
            while bx < 1300:
                bw = random.randint(120, 220); bh = random.randint(hmin, hmax)
                X = bx+off+rep
                if -300 < X < W+100:
                    s += f'<rect x="{X:.0f}" y="{base-bh}" width="{bw}" height="{bh}" fill="{col}" stroke="{OL}" stroke-width="4"/>'
                    for wy in range(base-bh+24, base-30, 50):
                        for wx in range(14, bw-30, 40):
                            if random.random() < 0.45: s += f'<rect x="{X+wx:.0f}" y="{wy}" width="20" height="28" fill="{wcol}"/>'
                bx += bw+random.randint(6, 30)
        return s
    o += layer(0.25, 1180, 380, 760, "#1A2244", "#F2D07A", 5)
    o += layer(0.55, 1380, 300, 620, "#28305A", "#FFE08A", 9)
    # calçada e rua
    o += f'<rect x="0" y="1380" width="{W}" height="120" fill="#5A6280" stroke="{OL}" stroke-width="5"/>'
    for i in range(-1, 12): o += f'<path d="M{(i*140-cam) % 1540-140:.0f} 1380 L{(i*140-cam) % 1540-180:.0f} 1500" stroke="#46506E" stroke-width="5"/>'
    o += f'<rect x="0" y="1500" width="{W}" height="22" fill="#9AA0B8" stroke="{OL}" stroke-width="4"/>'
    o += f'<rect x="0" y="1522" width="{W}" height="{H}" fill="#1E2236"/>'
    for i in range(-1, 6): o += f'<rect x="{(i*360-cam*1.0) % 1800-360:.0f}" y="1700" width="180" height="18" fill="#E8D86A" opacity="0.8"/>'
    # postes com halo
    for i in range(-1, 4):
        px = (i*600-cam*1.0) % 1800-300
        o += f'<path d="M{px:.0f} 1390 L{px:.0f} 760 Q{px:.0f} 720 {px+60:.0f} 720 L{px+100:.0f} 720" stroke="#2A2E44" stroke-width="18" fill="none"/>'
        o += f'<path d="M{px+70:.0f} 724 L{px+130:.0f} 724 L{px+120:.0f} 744 L{px+80:.0f} 744Z" fill="#FFF4C0" stroke="{OL}" stroke-width="4"/>'
        o += f'<path d="M{px+80:.0f} 744 L{px-90:.0f} 1390 L{px+290:.0f} 1390 L{px+120:.0f} 744Z" fill="#FFF0B0" opacity="0.10"/>'
        o += f'<ellipse cx="{px+100:.0f}" cy="1395" rx="190" ry="22" fill="#FFF0B0" opacity="0.12"/>'
        o += f'<path d="M{px+100:.0f} 1540 L{px+100:.0f} 1900" stroke="#FFF0B0" stroke-width="40" opacity="0.06"/>'
    return d, o
def chuva(T, n=70, op=0.35, ang=8):
    random.seed(21); o = ""
    for i in range(n):
        x0, y0, sp = random.uniform(-100, W+100), random.uniform(0, H), random.uniform(1800, 2600)
        y = (y0+T*sp) % (H+200)-100; x = x0-y*math.tan(math.radians(ang))*0.2
        o += f'<path d="M{x:.0f} {y:.0f} l{-6:.0f} 46" stroke="#C8D8FF" stroke-width="3" opacity="{op}"/>'
    return o

# ================================================================ HOSPITAL (frio, dessaturado)
def corredor(T, k="hc", push=0.0):
    """corredor em perspectiva; push 0..1 = câmera avançando."""
    vx, vy = 540, 860
    d = lg(k+"f", [(0, "#9AAEB4"), (1, "#D8E4E6")])
    o = f'<rect width="{W}" height="{H}" fill="#C8DADA"/>'
    sc = 1+0.25*push
    o += f'<g transform="translate({vx},{vy}) scale({sc:.3f}) translate({-vx},{-vy})">'
    o += f'<path d="M0 1920 L{vx-200} {vy+180} L{vx+200} {vy+180} L1080 1920Z" fill="url(#{k}f)" stroke="{OL}" stroke-width="5"/>'   # chão
    o += f'<path d="M0 0 L{vx-200} {vy-260} L{vx+200} {vy-260} L1080 0Z" fill="#E8F0F0" stroke="{OL}" stroke-width="5"/>'   # teto
    o += f'<path d="M0 0 L{vx-200} {vy-260} L{vx-200} {vy+180} L0 1920Z" fill="#B8D2D0" stroke="{OL}" stroke-width="5"/>'
    o += f'<path d="M1080 0 L{vx+200} {vy-260} L{vx+200} {vy+180} L1080 1920Z" fill="#A8C6C4" stroke="{OL}" stroke-width="5"/>'
    o += f'<rect x="{vx-200}" y="{vy-260}" width="400" height="440" fill="#D8E8E6" stroke="{OL}" stroke-width="5"/>'
    # porta dupla ao fundo com placa
    o += f'<rect x="{vx-120}" y="{vy-130}" width="240" height="310" fill="#7AA8B8" stroke="{OL}" stroke-width="5"/><path d="M{vx} {vy-130} L{vx} {vy+180}" stroke="{OL}" stroke-width="5"/>'
    o += f'<rect x="{vx-100}" y="{vy-100}" width="70" height="60" fill="#E8F4FF" stroke="{OL}" stroke-width="3"/><rect x="{vx+30}" y="{vy-100}" width="70" height="60" fill="#E8F4FF" stroke="{OL}" stroke-width="3"/>'
    o += f'<rect x="{vx-130}" y="{vy-220}" width="260" height="60" rx="8" fill="#C83A3A" stroke="{OL}" stroke-width="4"/><text x="{vx}" y="{vy-178}" text-anchor="middle" font-family="Archivo Black" font-size="30" fill="#FFF">EMERGÊNCIA</text>'
    # luminárias no teto (perspectiva)
    for i, f in enumerate((0.15, 0.4, 0.62, 0.8)):
        y = lerp_(0, vy-260, f); w = lerp_(540, 200, f)*0.6; hh = lerp_(60, 10, f)
        fl = 0.9 if not (i == 1 and int(T*7) % 9 == 0) else 0.5
        o += f'<rect x="{vx-w/2:.0f}" y="{y+20:.0f}" width="{w:.0f}" height="{hh:.0f}" fill="#FFFFF0" opacity="{fl}" stroke="{OL}" stroke-width="3"/>'
        o += f'<path d="M{vx-w/2:.0f} {lerp_(1920, vy+180, f):.0f} L{vx+w/2:.0f} {lerp_(1920, vy+180, f):.0f}" stroke="#FFFFFF" stroke-width="{hh*0.6:.0f}" opacity="0.25"/>'
    # faixas e corrimão nas paredes
    for side in (-1, 1):
        x0 = 0 if side < 0 else 1080; xv = vx+side*200
        o += f'<path d="M{x0} 1180 L{xv} {vy+40}" stroke="#5A8A8A" stroke-width="16"/><path d="M{x0} 1260 L{xv} {vy+64}" stroke="#7AAAAA" stroke-width="10"/>'
        for f in (0.25, 0.6):   # portas laterais
            xa, xb = lerp_(x0, xv, f), lerp_(x0, xv, f+0.14)
            ya, yb = lerp_(0, vy-260, f), lerp_(0, vy-260, f+0.14)
            fa, fb = lerp_(1920, vy+180, f), lerp_(1920, vy+180, f+0.14)
            o += f'<path d="M{xa:.0f} {ya+(fa-ya)*0.3:.0f} L{xb:.0f} {yb+(fb-yb)*0.3:.0f} L{xb:.0f} {fb:.0f} L{xa:.0f} {fa:.0f}Z" fill="#8AB4BE" stroke="{OL}" stroke-width="4"/>'
    o += "</g>"
    return d, o

def sala_espera(T, k="he", cam=0.0, night=1.0):
    d = lg(k+"w", [(0, "#BFD6D4"), (1, "#9EBAB8")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}w)"/>'
    p = -cam*0.3
    o += f'<g transform="translate({p:.0f},0)">'
    # janela noturna
    o += f'<rect x="80" y="300" width="400" height="460" fill="#141C3A" stroke="#E8F0F0" stroke-width="20"/><path d="M280 300 L280 760" stroke="#E8F0F0" stroke-width="10"/>'
    random.seed(4)
    for i in range(30): o += f'<circle cx="{random.uniform(90, 470):.0f}" cy="{random.uniform(310, 750):.0f}" r="2" fill="#FFF" opacity="0.6"/>'
    o += f'<circle cx="400" cy="390" r="36" fill="#F4F0D0" opacity="0.85"/>'
    o += clock(820, 360, 80, 23, 40)
    o += f'<rect x="640" y="520" width="360" height="90" rx="10" fill="#E8F4F4" stroke="{OL}" stroke-width="5"/><text x="820" y="580" text-anchor="middle" font-family="Archivo Black" font-size="40" fill="#3A7A7A">SILÊNCIO</text>'
    o += f'<path d="M-100 1120 L{W+100} 1120" stroke="#6A9A9A" stroke-width="24"/>'
    o += f'<rect x="-100" y="1360" width="{W+200}" height="{H}" fill="#8AA2A4"/>'
    for i in range(6): o += f'<path d="M-100 {1400+i*90} L{W+100} {1400+i*90}" stroke="#7A9294" stroke-width="4"/>'
    for x in range(-100, W+200, 180): o += f'<path d="M{x} 1360 L{x-120} 1920" stroke="#7A9294" stroke-width="4"/>'
    # bebedouro e planta
    o += f'<rect x="930" y="900" width="110" height="460" rx="10" fill="#DDE8EC" stroke="{OL}" stroke-width="6"/><rect x="945" y="760" width="80" height="150" rx="20" fill="#9AD0F0" stroke="{OL}" stroke-width="6" opacity="0.85"/>'
    o += plant(80, 1380, 1.0, "#8AA2A4", "#4A8A6A", "#2A6A50")
    o += "</g>"
    if night: o += f'<rect width="{W}" height="{H}" fill="#0A1A30" opacity="{0.22*night:.2f}"/>'
    return d, o

def cadeiras(x, seat, floor, n=4, gap=230, hi=None, sc=1.0):
    """fileira de cadeiras plásticas azuis presas numa barra. hi = índice onde alguém senta (só encosto atrás)."""
    o = f'<rect x="{x-n*gap/2-20:.0f}" y="{seat+50:.0f}" width="{n*gap+40:.0f}" height="22" fill="#5A6A7A" stroke="{OL}" stroke-width="5"/>'
    for sx in (x-n*gap/2+20, x+n*gap/2-20): o += f'<path d="M{sx:.0f} {seat+70:.0f} L{sx:.0f} {floor:.0f}" stroke="#5A6A7A" stroke-width="16"/>'
    for i in range(n):
        cx = x-n*gap/2+gap*(i+0.5)
        w = 100*sc
        o += f'<path d="M{cx-w*0.92:.0f} {seat-10:.0f} L{cx-w*0.96:.0f} {seat-230*sc:.0f} Q{cx:.0f} {seat-260*sc:.0f} {cx+w*0.96:.0f} {seat-230*sc:.0f} L{cx+w*0.92:.0f} {seat-10:.0f}Z" fill="#3A7AC8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
        o += f'<rect x="{cx-w*1.2:.0f}" y="{seat-16:.0f}" width="{w*2.4:.0f}" height="{56*sc:.0f}" rx="18" fill="#4A8AD8" stroke="{OL}" stroke-width="6"/>'
    return o

def lerp_(a, b, t): return a+(b-a)*t
