"""Insertos da fala do ciclope: a árvore, a pedra, a montanha, a beleza da vida e o olho refletindo tudo. Traço Mina (linha fina colorida, degradês)."""
import math, random
W, H = 1080, 1920
def lg(k, stops, x2=0, y2=1):
    return f'<linearGradient id="{k}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)+'</linearGradient>'
def rg(k, stops, cx=0.5, cy=0.5, r=0.5):
    return f'<radialGradient id="{k}" cx="{cx}" cy="{cy}" r="{r}">'+"".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)+'</radialGradient>'
def sky(k, top, mid, bot):
    return lg(k, [(0, top), (0.6, mid), (1, bot)]), f'<rect width="{W}" height="{H}" fill="url(#{k})"/>'
def sun_glow(k, x, y, r, col):
    return rg(k, [(0, "#FFFFFF", 1), (0.25, col, 0.9), (1, col, 0)]), f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{k})"/>'
def blade(x, y, h, sway, c="#4A9A3A", w=6):
    return f'<path d="M{x-w/2:.0f} {y} Q{x+sway*0.4:.0f} {y-h*0.55:.0f} {x+sway:.0f} {y-h:.0f} Q{x+sway*0.3+w/2:.0f} {y-h*0.5:.0f} {x+w/2:.0f} {y}Z" fill="{c}"/>'
def grass_field(y0, T, n, seed, cols=("#4A9A3A", "#6AB84A", "#3A8030"), hmin=40, hmax=110):
    random.seed(seed); o = ""
    for i in range(n):
        x = random.uniform(-20, W+20); h = random.uniform(hmin, hmax); sw = 14*math.sin(T*1.6+x*0.02)+random.uniform(-10, 10)
        o += blade(x, y0+random.uniform(0, 30), h, sw, random.choice(cols), random.uniform(5, 9))
    return o
def flower(x, y, s, petal="#FF9AC0", line="#C85A88", center="#FFD84A", T=0.0, n=5):
    sw = 4*math.sin(T*1.8+x*0.01)
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><path d="M0 0 Q{sw*0.5:.1f} -50 {sw:.1f} -100" stroke="#3A8A3A" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M0 -46 Q24 -64 34 -44 Q16 -36 0 -46Z" fill="#5AB04A" stroke="#2A6A2A" stroke-width="1.6"/><path d="M0 -30 Q-22 -46 -30 -28 Q-14 -20 0 -30Z" fill="#4A9A3A" stroke="#2A6A2A" stroke-width="1.6"/>'
    o += f'<g transform="translate({sw:.1f},-100)">'
    for i in range(n):
        a = i*360/n+T*6
        o += f'<ellipse cx="0" cy="-17" rx="11" ry="18" transform="rotate({a:.0f})" fill="{petal}" stroke="{line}" stroke-width="1.6"/>'
    o += f'<circle r="10" fill="{center}" stroke="#C89020" stroke-width="1.6"/><circle cx="-3" cy="-3" r="3" fill="#FFF6C0"/></g></g>'
    return o
def butterfly(x, y, s, T, c1="#FFB040", c2="#E8603A"):
    f = abs(math.sin(T*9))
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})">'
    for sx in (-1, 1):
        o += f'<g transform="scale({sx*(0.35+0.65*f):.2f},1)"><path d="M0 0 C20 -50 70 -50 64 -10 C60 10 30 14 0 4Z" fill="{c1}" stroke="{c2}" stroke-width="2.4"/><path d="M0 4 C26 14 50 30 34 50 C20 60 6 34 0 10Z" fill="{c2}" stroke="#A83A1A" stroke-width="2"/><circle cx="40" cy="-20" r="7" fill="#FFF4D0"/></g>'
    return o+'<ellipse rx="5" ry="22" fill="#3A2A1A"/><path d="M0 -20 Q-8 -40 -14 -44 M0 -20 Q8 -40 14 -44" stroke="#3A2A1A" stroke-width="2.4" fill="none"/></g>'
def sparkles(T, n, seed, col="#FFF4C0", area=(0, 0, W, H)):
    random.seed(seed); o = ""
    for i in range(n):
        x, y = random.uniform(area[0], area[2]), random.uniform(area[1], area[3]); y = (y-T*20*random.uniform(0.5, 1.5)) % H
        r = random.uniform(2, 6)*(0.5+0.5*abs(math.sin(T*2+i)))
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" opacity="0.8"/>'
    return o

# ------------------------------------------------------------------ A ÁRVORE
def arvore(T=0.0, k="arv"):
    d, o = sky(k+"s", "#7AB8F0", "#FFD8A0", "#FFB878")
    d2, g = sun_glow(k+"g", 820, 420, 420, "#FFE8A0"); d += d2; o += g
    d += lg(k+"t", [(0, "#8A5A32"), (0.5, "#A8723E"), (1, "#6A4022")], 1, 0)
    d += rg(k+"c", [(0, "#9AD86A", 1), (0.6, "#5AA84A", 1), (1, "#3A8040", 1)], 0.4, 0.35, 0.65)
    o += f'<path d="M0 1700 Q540 1620 1080 1700 L1080 1920 L0 1920Z" fill="#6AB04A" stroke="#3A7A30" stroke-width="3"/>'
    trunk = "M440 1720 C460 1560 470 1300 480 1000 C470 900 420 860 380 820 L410 800 C450 830 480 860 500 880 C510 820 500 760 470 700 L500 690 C530 760 545 820 545 880 C570 840 620 800 680 780 L692 806 C640 830 600 870 580 930 C590 1250 600 1550 640 1720Z"
    o += f'<path d="{trunk}" fill="url(#{k}t)" stroke="#4A2A12" stroke-width="3"/>'
    for y in range(1050, 1700, 80): o += f'<path d="M{500+(y % 160)//8} {y} q24 14 46 0" stroke="#5A3418" stroke-width="3" fill="none" opacity="0.7"/>'
    o += f'<path d="M455 1720 Q420 1740 380 1736 M625 1720 Q660 1744 710 1738" stroke="#6A4022" stroke-width="16" stroke-linecap="round" fill="none"/>'
    blobs = [(540, 560, 300), (330, 700, 210), (760, 690, 230), (440, 380, 220), (660, 400, 230), (540, 240, 200), (260, 520, 170), (840, 520, 170)]
    for i, (x, y, r) in enumerate(blobs):
        y2 = y+8*math.sin(T*1.2+i)
        o += f'<circle cx="{x}" cy="{y2:.0f}" r="{r}" fill="url(#{k}c)" stroke="#2E6A34" stroke-width="3"/>'
    for i, (x, y, r) in enumerate(blobs):   # luz do sol na copa
        o += f'<path d="M{x-r*0.5:.0f} {y-r*0.55:.0f} Q{x:.0f} {y-r*0.85:.0f} {x+r*0.45:.0f} {y-r*0.6:.0f}" stroke="#D8F8A0" stroke-width="10" fill="none" opacity="0.55" stroke-linecap="round"/>'
    random.seed(3)
    for i in range(26):
        x, y = random.uniform(200, 880), random.uniform(160, 860)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(6, 14):.0f}" fill="#FFF2B0" opacity="{0.4+0.4*abs(math.sin(T*2+i)):.2f}"/>'
    o += grass_field(1700, T, 70, 2)+flower(220, 1800, 0.9, T=T)+flower(900, 1780, 0.8, "#FFE070", "#C89A20", T=T)
    o += sparkles(T, 20, 5, "#FFF4C0", (100, 100, 980, 1600))
    return d, o

# ------------------------------------------------------------------ A PEDRA (com musgo e florzinha)
def pedra(T=0.0, k="ped"):
    d, o = sky(k+"s", "#FFE0B0", "#F8C890", "#E8A878")
    d += lg(k+"r", [(0, "#B8B8C8"), (0.6, "#8A8A9E"), (1, "#6A6A80")])
    d += lg(k+"m", [(0, "#8AD060"), (1, "#4A9A3A")])
    d += rg(k+"b", [(0, "#FFFFFF", 0.0), (1, "#000000", 0.35)], 0.5, 0.5, 0.7)
    o += '<circle cx="820" cy="420" r="120" fill="#FFF4D0" opacity="0.8"/><path d="M-40 800 Q260 640 520 720 Q780 620 1120 760 L1120 900 L-40 900Z" fill="#C8A0B8" opacity="0.8"/><path d="M-40 860 Q300 760 600 800 Q860 740 1120 820 L1120 900 L-40 900Z" fill="#9AB890"/>'
    o += f'<rect y="840" width="{W}" height="1200" fill="#7AB858"/>'
    o += f'<rect y="760" width="{W}" height="1160" fill="url(#{k}b)" opacity="0.3"/>'
    o += grass_field(900, T, 60, 7, ("#5AA848", "#7AC058"), 30, 70)
    o += '<g transform="translate(540,1560) scale(1.22) translate(-510,-1560)">'
    rock = "M120 1560 C90 1400 140 1240 270 1170 C380 1110 520 1090 640 1130 C780 1170 880 1270 900 1400 C914 1490 900 1540 880 1560Z"
    o += f'<ellipse cx="510" cy="1570" rx="420" ry="40" fill="#2A4A20" opacity="0.3"/>'
    o += f'<path d="{rock}" fill="url(#{k}r)" stroke="#4A4A5E" stroke-width="3"/>'
    o += '<path d="M300 1250 L340 1320 L320 1400 M640 1200 L620 1260 L660 1300" stroke="#5A5A70" stroke-width="3" fill="none" opacity="0.7"/>'
    o += '<path d="M220 1260 Q380 1160 560 1150" stroke="#E0E0EA" stroke-width="14" fill="none" opacity="0.5" stroke-linecap="round"/>'
    moss = "M150 1330 C170 1230 280 1150 420 1130 C560 1110 700 1150 790 1230 C740 1220 700 1240 660 1226 C620 1250 560 1236 520 1250 C470 1236 430 1262 380 1250 C330 1270 290 1258 250 1290 C210 1290 180 1320 150 1330Z"
    o += f'<path d="{moss}" fill="url(#{k}m)" stroke="#2E6A2A" stroke-width="2.4"/>'
    random.seed(4)
    for i in range(40):
        x, y = random.uniform(200, 760), random.uniform(1150, 1250)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(3, 8):.0f}" fill="{random.choice(["#A8E070", "#6AB848", "#C8F090"])}" opacity="0.8"/>'
    o += '</g>'
    o += flower(860, 1600, 1.5, "#FF9AC0", "#C85A88", T=T)+flower(970, 1640, 0.9, "#FFFFFF", "#B8B8C8", "#FFD84A", T=T)
    o += grass_field(1560, T, 50, 9, ("#4A9A3A", "#6AB84A"), 60, 140)
    o += butterfly(300+60*math.sin(T*0.8), 1000+40*math.sin(T*1.3), 1.3, T)
    o += sparkles(T, 16, 8, "#FFF8D0")
    return d, o

# ------------------------------------------------------------------ A MONTANHA (céu laranja e violeta)
def montanha(T=0.0, k="mon"):
    d, o = sky(k+"s", "#4A3A9A", "#C87AB0", "#FFB070")
    d2, g = sun_glow(k+"g", 540, 1180, 520, "#FFC878"); d += d2; o += g
    d += lg(k+"m1", [(0, "#F2C8D8"), (0.35, "#B880B8"), (1, "#6A4A8A")])
    d += lg(k+"m2", [(0, "#8A6AA8"), (1, "#4A3A6A")])
    random.seed(1)
    for i in range(30): o += f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(0, 500):.0f}" r="{random.uniform(1.5, 3):.1f}" fill="#FFF" opacity="{0.3+0.5*abs(math.sin(T+i)):.2f}"/>'
    for i in range(4):
        cx = (i*360+T*10) % 1500-200; cy = 520+i*90
        o += f'<path d="M{cx:.0f} {cy} q90 -44 200 -12 q70 -34 160 0 q36 22 -12 30 l-340 4Z" fill="#FFD8C8" opacity="0.6"/>'
    peak = "M-60 1300 L180 1000 L300 1080 L540 560 L700 860 L800 780 L1140 1300Z"
    o += f'<path d="{peak}" fill="url(#{k}m1)" stroke="#5A3A7A" stroke-width="3"/>'
    o += '<path d="M540 560 L470 700 L510 690 L540 740 L570 680 L620 720 L580 640Z" fill="#FFFFFF" stroke="#C8B8E0" stroke-width="2"/>'
    o += '<path d="M180 1000 L150 1050 L180 1046 L200 1070 L220 1030Z M800 780 L770 840 L800 830 L820 850 L840 820Z" fill="#FFFFFF" opacity="0.9"/>'
    o += '<path d="M540 560 L560 900 L520 1100 M700 860 L680 1000" stroke="#F8E0F0" stroke-width="5" fill="none" opacity="0.5"/>'
    o += f'<path d="M-60 1380 Q200 1160 420 1260 Q640 1140 860 1240 Q1000 1180 1140 1260 L1140 1500 L-60 1500Z" fill="url(#{k}m2)" stroke="#3A2A5A" stroke-width="3"/>'
    o += f'<path d="M-60 1460 Q540 1380 1140 1460 L1140 1920 L-60 1920Z" fill="#4A7A4A" stroke="#2A4A2A" stroke-width="3"/>'
    def pine(x, y, s):
        p = f'<g transform="translate({x},{y}) scale({s})"><rect x="-10" y="-40" width="20" height="50" fill="#5A3A20"/>'
        for i, (w, yy) in enumerate(((110, -40), (90, -120), (64, -190), (38, -250))):
            p += f'<path d="M{-w} {yy} L0 {yy-120} L{w} {yy}Z" fill="{"#2E5A40" if i % 2 else "#3A6A4A"}" stroke="#1E3A28" stroke-width="2"/>'
        return p+"</g>"
    for x, y, s in ((80, 1520, 1.1), (200, 1500, 0.8), (900, 1510, 1.0), (1020, 1530, 1.2)): o += pine(x, y, s)
    o += grass_field(1600, T, 40, 3, ("#3A6A3A", "#4A7A4A"), 40, 90)
    for i in range(3):   # pássaros distantes
        bx = (300+i*90+T*40) % 1200-60; by = 700+i*30+10*math.sin(T*3+i)
        o += f'<path d="M{bx:.0f} {by:.0f} q12 -12 24 0 q12 -12 24 0" stroke="#3A2A4A" stroke-width="3" fill="none"/>'
    return d, o

# ------------------------------------------------------------------ A BELEZA DA VIDA (campo florido ao pôr do sol)
def beleza(T=0.0, k="bel"):
    d, o = sky(k+"s", "#FFB890", "#FFD8A0", "#FFF0C8")
    d2, g = sun_glow(k+"g", 540, 900, 600, "#FFE8B0"); d += d2; o += g
    for i in range(9):   # raios de sol
        a = math.radians(200+i*16+2*math.sin(T*0.5+i))
        o += f'<path d="M540 900 L{540+math.cos(a-0.035)*2400:.0f} {900+math.sin(a-0.035)*2400:.0f} L{540+math.cos(a+0.035)*2400:.0f} {900+math.sin(a+0.035)*2400:.0f}Z" fill="#FFF8D8" opacity="0.25"/>'
    o += f'<path d="M-40 1100 Q300 1020 540 1060 Q800 1000 1120 1080 L1120 1920 L-40 1920Z" fill="#8AC86A" stroke="#4A8A3A" stroke-width="3"/>'
    o += f'<path d="M-40 1300 Q540 1220 1120 1300 L1120 1920 L-40 1920Z" fill="#6AB050"/>'
    random.seed(11)
    cols = [("#FF9AC0", "#C85A88"), ("#FFE070", "#C89A20"), ("#FFFFFF", "#B8B8C8"), ("#B88AF0", "#7A4AC0"), ("#FF8A6A", "#C84A2A")]
    items = []
    for i in range(46):
        x = random.uniform(-20, W+20); y = random.uniform(1150, 1900); items.append((y, x, random.choice(cols)))
    for y, x, (p, l) in sorted(items):
        s = 0.35+0.9*(y-1150)/750
        o += flower(x, y, s, p, l, T=T+x*0.001)
    o += grass_field(1900, T, 60, 13, ("#4A9A3A", "#5AA848"), 80, 160)
    o += butterfly(380+120*math.sin(T*0.7), 960+60*math.sin(T*1.1), 1.2, T)+butterfly(760+90*math.sin(T*0.9+1), 820+50*math.sin(T*1.4), 0.9, T+0.3, "#9AD0FF", "#3A7AC8")
    o += sparkles(T, 40, 3, "#FFF8D8")
    return d, o

# ------------------------------------------------------------------ O OLHO refletindo a paisagem
def olho(T=0.0, k="olh", smile=1.0):
    d = lg(k+"sk", [(0, "#EECAA2"), (1, "#E2B88E")])
    d += rg(k+"ir", [(0, "#E0B070", 1), (0.55, "#7A4620", 1), (1, "#2A1406", 1)], 0.5, 0.6, 0.55)
    d += lg(k+"rs", [(0, "#4A3A9A"), (0.5, "#C87AB0"), (1, "#FFB070")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}sk)"/>'
    o += f'<ellipse cx="540" cy="1500" rx="300" ry="90" fill="#E07A6A" opacity="0.18"/>'
    o += '<path d="M120 520 Q540 330 960 520 L960 580 Q540 400 120 580Z" fill="#4A3020" stroke="#2A1A0A" stroke-width="3"/>'
    o += '<clipPath id="eyc"><path d="M100 960 C100 620 980 620 980 960 C980 1280 100 1280 100 960Z"/></clipPath>'
    o += '<path d="M100 960 C100 620 980 620 980 960 C980 1280 100 1280 100 960Z" fill="#FFFFFF" stroke="#8A5A3A" stroke-width="3"/>'
    o += '<g clip-path="url(#eyc)"><ellipse cx="540" cy="680" rx="460" ry="120" fill="#D8C8E0" opacity="0.6"/>'
    o += '<clipPath id="irc"><circle cx="540" cy="980" r="300"/></clipPath><circle cx="540" cy="980" r="300" fill="url(#olhir)"/>'
    o += f'<g clip-path="url(#irc)" opacity="0.75"><rect x="240" y="680" width="600" height="600" fill="url(#{k}rs)" opacity="0.55"/>'
    o += '<path d="M260 1060 L380 900 L440 950 L540 780 L640 920 L700 880 L820 1060Z" fill="#8A6AA8" opacity="0.8"/><path d="M540 780 L515 830 L540 825 L560 845 L575 815Z" fill="#FFF" opacity="0.9"/>'
    o += '<path d="M240 1080 Q540 1040 840 1080 L840 1280 L240 1280Z" fill="#4A7A4A" opacity="0.8"/>'
    o += '<path d="M330 1080 L350 1010 L370 1080Z M720 1080 L740 1000 L760 1080Z" fill="#2E5A40" opacity="0.9"/><circle cx="640" cy="860" r="34" fill="#FFE8A0" opacity="0.9"/></g>'
    o += '<circle cx="540" cy="980" r="300" fill="none" stroke="#2A1406" stroke-width="5"/>'
    pr = 110+6*math.sin(T*2)
    o += f'<ellipse cx="540" cy="1000" rx="{pr*0.82:.0f}" ry="{pr:.0f}" fill="#120804" opacity="0.92"/>'
    o += '<path d="M360 1100 Q540 1220 720 1100 Q540 1160 360 1100Z" fill="#FFFFFF" opacity="0.45"/>'
    o += f'<ellipse cx="440" cy="860" rx="70" ry="84" fill="#FFFFFF"/><circle cx="660" cy="1110" r="30" fill="#FFFFFF"/>'
    o += sparkles(T, 10, 2, "#FFFFFF", (260, 720, 820, 1240))
    o += '</g>'
    o += '<path d="M90 960 C110 600 970 600 990 960 L1040 900 L1000 1000 C960 690 120 690 90 1000Z" fill="#2A1A0A"/>'
    o += '<path d="M420 1330 Q540 1352 660 1330" stroke="#A07050" stroke-width="6" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M400 1640 Q540 {1640+50*smile:.0f} 680 1640" stroke="#6A3020" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return d.replace(f'id="{k}ir"', 'id="olhir"'), o
