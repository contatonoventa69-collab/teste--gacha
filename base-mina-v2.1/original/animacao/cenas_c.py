"""Clareira na montanha ao entardecer — 4 climas (pôr do sol, fogo, etéreo, crepúsculo) + insertos."""
import math, random
W, H = 1080, 1920
OL = "#4A3A5A"
MOODS = {   # céu topo, céu meio, horizonte, montanhas longe, montanhas perto, luz
    "por_do_sol": ("#5A6AC8", "#F2A060", "#FFD890", "#B07AA0", "#7A5A8A", "#FFE0A0"),
    "fogo": ("#2A0A0A", "#C8301A", "#FF8A2A", "#6A1A1A", "#3A0A0A", "#FF6A2A"),
    "etereo": ("#8A7AD8", "#FFB0A0", "#FFF0C0", "#C8A0C8", "#9A7AAA", "#FFF4C8"),
    "crepusculo": ("#1A1A4A", "#5A4A9A", "#C88AB0", "#4A3A7A", "#2E2A5A", "#B8A8E8"),
}
def lg(k, stops, vert=True):
    a = 'x1="0" y1="0" x2="0" y2="1"' if vert else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{k}" {a}>'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)+'</linearGradient>'
def pine(x, y, s, c1="#2A5A3A", c2="#1E4A2E", op=1.0):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" opacity="{op}"><rect x="-14" y="-60" width="28" height="70" fill="#5A3A20" stroke="{OL}" stroke-width="2.0"/>'
    for i, (w, yy) in enumerate(((150, -60), (120, -170), (90, -270), (56, -360))):
        o += f'<path d="M{-w} {yy} L0 {yy-150} L{w} {yy}Z" fill="{c1 if i % 2 == 0 else c2}" stroke="{OL}" stroke-width="2.0" stroke-linejoin="round"/>'
    return o+"</g>"
def rock(x, y, s, moss=True, c="#8A8A9A"):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><path d="M-150 0 Q-170 -80 -100 -130 Q-30 -180 50 -150 Q140 -120 160 -40 Q170 0 150 0Z" fill="{c}" stroke="{OL}" stroke-width="2.0"/>'
    o += '<path d="M-90 -110 Q-20 -150 40 -130" stroke="#C8C8D8" stroke-width="10" fill="none" opacity="0.6" stroke-linecap="round"/>'
    if moss: o += f'<path d="M-140 -60 Q-110 -140 -20 -160 Q40 -170 90 -140 Q40 -130 -10 -120 Q-80 -100 -140 -60Z" fill="#5AA04A" stroke="{OL}" stroke-width="2.0"/>'
    return o+"</g>"
def flower(x, y, s=1.0, c="#FF8AB0"):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><path d="M0 0 Q4 -40 0 -80" stroke="#3A8A3A" stroke-width="6" fill="none"/><path d="M0 -40 Q20 -50 26 -36 Q12 -30 0 -40Z" fill="#5AB04A" stroke="{OL}" stroke-width="2.0"/>'
    for i in range(5):
        a = i*2*math.pi/5; o += f'<ellipse cx="{math.cos(a)*14:.1f}" cy="{-80+math.sin(a)*14:.1f}" rx="11" ry="8" transform="rotate({math.degrees(a):.0f} {math.cos(a)*14:.1f} {-80+math.sin(a)*14:.1f})" fill="{c}" stroke="{OL}" stroke-width="2.0"/>'
    return o+f'<circle cx="0" cy="-80" r="8" fill="#FFD84A" stroke="{OL}" stroke-width="2.0"/></g>'
def grass_blades(y0, T, n=40, seed=3, c="#4A8A3A", h=60, wind=1.0, cam=0.0):
    random.seed(seed); o = ""
    for i in range(n):
        x = (random.uniform(-100, W+100)-cam) % (W+200)-100; hh = h*random.uniform(0.6, 1.3); sw = wind*12*math.sin(T*2+i)
        o += f'<path d="M{x:.0f} {y0} Q{x+sw*0.5:.0f} {y0-hh*0.5:.0f} {x+sw:.0f} {y0-hh:.0f}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return o
def clareira(T, k="cl", cam=0.0, mood="por_do_sol", ground=1500):
    st, sm, hz, mf, mn, lt = MOODS[mood]
    d = lg(k+"s", [(0, st), (0.55, sm), (1, hz)])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}s)"/>'
    o += f'<circle cx="{760-cam*0.05:.0f}" cy="{ground-560}" r="120" fill="{lt}" opacity="0.9"/><circle cx="{760-cam*0.05:.0f}" cy="{ground-560}" r="220" fill="{lt}" opacity="0.18"/>'
    random.seed(1)
    for i in range(4):   # nuvens alongadas
        cx = (i*330+T*8-cam*0.08) % 1500-200; cy = 300+i*120
        o += f'<path d="M{cx:.0f} {cy} q80 -40 180 -10 q60 -30 140 0 q30 20 -10 26 l-300 4Z" fill="{lt}" opacity="0.55"/>'
    p = -cam*0.15   # picos distantes
    o += f'<path d="M{-200+p:.0f} {ground-300} L{60+p:.0f} {ground-760} L{240+p:.0f} {ground-560} L{460+p:.0f} {ground-900} L{700+p:.0f} {ground-600} L{900+p:.0f} {ground-820} L{1300+p:.0f} {ground-300}Z" fill="{mf}" stroke="{OL}" stroke-width="2.0"/>'
    o += f'<path d="M{460+p:.0f} {ground-900} L{410+p:.0f} {ground-800} L{450+p:.0f} {ground-820} L{480+p:.0f} {ground-780} L{520+p:.0f} {ground-830}Z" fill="#FFFFFF" opacity="0.85"/>'
    o += f'<path d="M{60+p:.0f} {ground-760} L{30+p:.0f} {ground-700} L{70+p:.0f} {ground-710} L{100+p:.0f} {ground-690}Z" fill="#FFFFFF" opacity="0.8"/>'
    p = -cam*0.3
    o += f'<path d="M{-200+p:.0f} {ground-150} Q{200+p:.0f} {ground-460} {500+p:.0f} {ground-330} Q{800+p:.0f} {ground-480} {1300+p:.0f} {ground-200} L{1300+p:.0f} {ground} L{-200+p:.0f} {ground}Z" fill="{mn}" stroke="{OL}" stroke-width="2.0"/>'
    p = -cam*0.5   # pinheiros de fundo
    for i, (x, s) in enumerate(((-40, 0.9), (120, 1.1), (300, 0.8), (820, 1.0), (980, 1.25), (1120, 0.9))):
        o += pine(x+p, ground-40, s*0.8, "#2A5A3A" if mood != "fogo" else "#2A1A1A", "#1E4A2E" if mood != "fogo" else "#1A0A0A")
    # chão
    gc = {"por_do_sol": ("#6AA04A", "#4A8A3A"), "fogo": ("#4A2A1A", "#3A1A10"), "etereo": ("#8AC06A", "#6AA850"), "crepusculo": ("#3A5A5A", "#2A4A4A")}[mood]
    o += f'<path d="M-100 {ground-40} Q300 {ground-80} 600 {ground-50} Q900 {ground-20} 1200 {ground-60} L1200 {H} L-100 {H}Z" fill="{gc[0]}" stroke="{OL}" stroke-width="2.0"/>'
    random.seed(4)
    for i in range(30):
        x = (random.uniform(0, 1300)-cam) % 1300-100; y = random.uniform(ground, H)
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(20, 60):.0f}" ry="8" fill="{gc[1]}" opacity="0.7"/>'
    p = -cam*0.9
    o += rock(120+p, ground+40, 1.0, mood != "fogo")
    o += grass_blades(ground+60, T, 26, 5, gc[1], 70, 1.0, cam)
    o += f'<rect width="{W}" height="{H}" fill="{lt}" opacity="0.08"/>'
    return d, o
def folhas(T, n=10, col="#E8A040", seed=7):
    random.seed(seed); o = ""
    for i in range(n):
        x0, y0, sp = random.uniform(0, W), random.uniform(0, H), random.uniform(40, 90)
        y = (y0+T*sp) % (H+100)-50; x = x0+60*math.sin(T*0.8+i); r = (T*90+i*40) % 360
        o += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r:.0f})"><path d="M0 -14 Q12 0 0 14 Q-12 0 0 -14Z" fill="{col}" stroke="{OL}" stroke-width="2.0"/></g>'
    return o
def chamas(T, ground=1500, op=0.9):
    o = ""
    for i in range(12):
        x = i*100-40; h = 300+120*math.sin(T*6+i*1.3)+60*math.sin(T*11+i)
        o += f'<path d="M{x-80} {ground+60} Q{x-60} {ground-h*0.5:.0f} {x+10*math.sin(T*5+i):.0f} {ground-h:.0f} Q{x+60} {ground-h*0.5:.0f} {x+80} {ground+60}Z" fill="{"#FF6A1A" if i % 2 else "#FFB02A"}" opacity="{op*0.8:.2f}"/>'
    return o
def god_rays(T, cx=760, cy=760, col="#FFF4C8", op=0.18):
    o = ""
    for i in range(9):
        a = math.radians(70+i*8+3*math.sin(T*0.5+i)); L_ = 2600
        o += f'<path d="M{cx} {cy} L{cx-math.cos(a-0.03)*L_:.0f} {cy+math.sin(a-0.03)*L_:.0f} L{cx-math.cos(a+0.03)*L_:.0f} {cy+math.sin(a+0.03)*L_:.0f}Z" fill="{col}" opacity="{op}"/>'
    return o
def polen(T, n=40, col="#FFE89A", seed=9):
    random.seed(seed); o = ""
    for i in range(n):
        x0, y0 = random.uniform(0, W), random.uniform(0, H)
        x = (x0+T*20+30*math.sin(T+i)) % W; y = (y0-T*25) % H
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(2, 6):.1f}" fill="{col}" opacity="{0.4+0.5*abs(math.sin(T*2+i)):.2f}"/>'
    return o
# ---------------------------------------------------------------- insertos da montagem
def arvore_vertical(T, k="av"):
    d = lg(k, [(0, "#FFD890"), (1, "#F2A060")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k})"/>'
    o += f'<path d="M420 1920 Q440 1200 460 600 L620 600 Q640 1200 660 1920Z" fill="#7A4E2A" stroke="{OL}" stroke-width="3.0"/>'
    for y in range(700, 1900, 90): o += f'<path d="M{470+(y % 3)*20} {y} q30 20 60 0" stroke="#5A3418" stroke-width="5" fill="none"/>'
    for i, (x, y, r) in enumerate(((540, 380, 300), (330, 520, 200), (760, 500, 220), (540, 160, 220), (400, 260, 180), (700, 260, 170))):
        o += f'<circle cx="{x}" cy="{y+6*math.sin(T*1.5+i)}" r="{r}" fill="{"#5AA04A" if i % 2 else "#4A8A3A"}" stroke="{OL}" stroke-width="2.0"/>'
    for i in range(14):
        o += f'<circle cx="{300+(i*61) % 500}" cy="{120+(i*97) % 520}" r="{14+i % 3*6}" fill="#FFE8A0" opacity="0.55"/>'
    return d, o
def pedra_flor(T, k="pf"):
    d = lg(k, [(0, "#F2C890"), (1, "#C8A070")])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k})"/><rect y="1300" width="{W}" height="620" fill="#6AA04A"/>'
    o += rock(480, 1500, 2.6)+flower(860, 1520, 2.4+0.04*math.sin(T*2))+grass_blades(1560, T, 30, 2, "#4A8A3A", 120)
    return d, o

# ================================================================ CLAREIRA v2 (traço Mina, degradês, profundidade)
MOOD2 = {   # céu (topo, meio, horizonte), sol, montanhas longe (claro, escuro), montanhas perto, floresta, prado (claro, escuro), névoa
    "por_do_sol": (("#6A7AD0", "#F0A8A0", "#FFD8A0"), "#FFF0B0", ("#D8A8C8", "#9A78A8"), ("#8A6A98", "#5A4A78"), ("#3A6A50", "#24483A"), ("#8AC860", "#5A9A48"), "#FFD8B8"),
    "fogo": (("#2A0808", "#9A2010", "#FF8A30"), "#FFD060", ("#8A3020", "#5A1810"), ("#5A1A12", "#3A0A08"), ("#2A1410", "#180A08"), ("#6A4A2A", "#4A2A18"), "#FF7A30"),
    "etereo": (("#9A8AE0", "#FFC0C8", "#FFF4D0"), "#FFFFFF", ("#E8C8E0", "#B898C8"), ("#A888B8", "#806898"), ("#4A7A60", "#2E5A48"), ("#A8D878", "#78B858"), "#FFF0E0"),
    "crepusculo": (("#141838", "#46408A", "#B87AA8"), "#E8C8F0", ("#6A5A9A", "#4A3A7A"), ("#3A3466", "#262250"), ("#1E3A40", "#142A30"), ("#3A6A5A", "#264A44"), "#8A7AB8"),
}
def _pine2(x, y, s, c1, c2, k):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><rect x="-9" y="-40" width="18" height="46" fill="#5A3A22" stroke="#3A2414" stroke-width="1.5"/>'
    for i, (w, yy) in enumerate(((110, -36), (90, -112), (68, -182), (44, -244))):
        o += f'<path d="M{-w} {yy} Q{-w*0.4} {yy-40} 0 {yy-118} Q{w*0.4} {yy-40} {w} {yy} Q0 {yy+12} {-w} {yy}Z" fill="url(#{k})" stroke="{c2}" stroke-width="2"/>'
    return o+"</g>"
def _rock2(x, y, s, k, moss=True):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><ellipse cx="0" cy="4" rx="170" ry="20" fill="#000" opacity="0.15"/>'
    o += f'<path d="M-160 0 C-180 -70 -120 -140 -30 -150 C60 -160 150 -110 165 -40 C172 -10 165 0 160 0Z" fill="url(#{k}r)" stroke="#4A4A5E" stroke-width="2"/>'
    o += '<path d="M-110 -110 Q-40 -150 40 -138" stroke="#E8E8F0" stroke-width="10" fill="none" opacity="0.45" stroke-linecap="round"/><path d="M-40 -60 L-20 -20 M60 -100 L80 -60" stroke="#5A5A70" stroke-width="2" opacity="0.6"/>'
    if moss: o += f'<path d="M-150 -60 C-120 -140 -20 -165 70 -150 C110 -140 140 -120 150 -96 C110 -110 80 -100 50 -112 C10 -96 -30 -110 -70 -96 C-100 -90 -130 -70 -150 -60Z" fill="url(#{k}m)" stroke="#2E6A2A" stroke-width="1.6"/>'
    return o+"</g>"
def _house(x, y, s, T):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><rect x="-30" y="-40" width="60" height="40" fill="#E8D0B0" stroke="#7A5A3A" stroke-width="2"/><path d="M-38 -38 L0 -70 L38 -38Z" fill="#B84A3A" stroke="#6A2A1A" stroke-width="2"/><rect x="-8" y="-22" width="14" height="22" fill="#6A4A2A"/><rect x="12" y="-30" width="10" height="10" fill="#FFE08A"/>'
    for i in range(3):
        u = (T*0.4+i/3) % 1
        o += f'<circle cx="{20+8*math.sin(u*6):.1f}" cy="{-70-u*60:.1f}" r="{5+u*8:.1f}" fill="#E8E0E0" opacity="{0.6*(1-u):.2f}"/>'
    return o+'<rect x="16" y="-66" width="8" height="20" fill="#7A5A3A"/></g>'
def clareira2(T, k="c2", cam=0.0, mood="por_do_sol", hz=1180, vila=False, zoomout=1.0, wind=1.0):
    sky, sun, mf, mn, fo, gr, fog = MOOD2[mood]
    d = lg(k+"s", [(0, sky[0]), (0.6, sky[1]), (1, sky[2])])
    d += f'<radialGradient id="{k}g"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.95"/><stop offset="0.2" stop-color="{sun}" stop-opacity="0.85"/><stop offset="1" stop-color="{sun}" stop-opacity="0"/></radialGradient>'
    d += lg(k+"mf", [(0, mf[0]), (1, mf[1])]) + lg(k+"mn", [(0, mn[0]), (1, mn[1])]) + lg(k+"fo", [(0, fo[0]), (1, fo[1])]) + lg(k+"gr", [(0, gr[0]), (1, gr[1])])
    d += lg(k+"fg", [(0, fog), (1, fog)]) + f'<linearGradient id="{k}hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{fog}" stop-opacity="0"/><stop offset="1" stop-color="{fog}" stop-opacity="0.7"/></linearGradient>'
    d += lg(k+"r", [(0, "#C0C0CE"), (1, "#7A7A90")]) + lg(k+"m", [(0, "#9AD870"), (1, "#4A9A3A")])
    d += lg(k+"cl", [(0, "#FFFFFF"), (1, fog)])
    o = f'<rect width="{W}" height="{H}" fill="url(#{k}s)"/>'
    if mood == "crepusculo":
        random.seed(2)
        for i in range(60): o += f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(0, 900):.0f}" r="{random.uniform(1, 3):.1f}" fill="#FFF" opacity="{0.3+0.6*abs(math.sin(T*1.5+i)):.2f}"/>'
    sx = 760-cam*0.04
    o += f'<circle cx="{sx:.0f}" cy="{hz-420}" r="380" fill="url(#{k}g)"/><circle cx="{sx:.0f}" cy="{hz-420}" r="70" fill="{sun}" opacity="0.95"/>'
    for i in range(5):   # nuvens fofas com degradê
        cx = (i*300+T*10*wind-cam*0.06) % 1600-260; cy = 240+i*110
        o += f'<g transform="translate({cx:.0f},{cy}) scale({0.8+0.2*(i % 3):.2f})" opacity="0.85"><path d="M-120 30 Q-130 -10 -80 -16 Q-70 -60 -20 -52 Q10 -86 60 -60 Q110 -70 120 -24 Q160 -16 150 30Z" fill="url(#{k}cl)" stroke="{fog}" stroke-width="1.5"/></g>'
    p = -cam*0.12   # cordilheira distante
    o += f'<path d="M{-260+p:.0f} {hz} L{-60+p:.0f} {hz-420} L{120+p:.0f} {hz-300} L{360+p:.0f} {hz-640} L{560+p:.0f} {hz-380} L{700+p:.0f} {hz-460} L{900+p:.0f} {hz-700} L{1120+p:.0f} {hz-380} L{1360+p:.0f} {hz}Z" fill="url(#{k}mf)" stroke="{mf[1]}" stroke-width="2"/>'
    for (px, py) in ((360, hz-640), (900, hz-700), (-60, hz-420)):
        X = px+p
        o += f'<path d="M{X:.0f} {py} L{X-56:.0f} {py+90} L{X-24:.0f} {py+80} L{X:.0f} {py+110} L{X+26:.0f} {py+78} L{X+58:.0f} {py+92}Z" fill="#FFFFFF" opacity="0.92"/>'
    o += f'<rect y="{hz-300}" width="{W}" height="300" fill="url(#{k}hz)"/>'
    p = -cam*0.22
    o += f'<path d="M{-300+p:.0f} {hz} Q{0+p:.0f} {hz-330} {300+p:.0f} {hz-200} Q{600+p:.0f} {hz-380} {900+p:.0f} {hz-220} Q{1200+p:.0f} {hz-320} {1400+p:.0f} {hz} Z" fill="url(#{k}mn)" stroke="{mn[1]}" stroke-width="2"/>'
    if vila:
        for i, (vx, s_) in enumerate(((150, 0.9), (210, 0.75), (260, 1.0))): o += _house(vx+p, hz-140+i*4, s_, T+i)
    o += f'<rect y="{hz-140}" width="{W}" height="140" fill="url(#{k}hz)" opacity="0.8"/>'
    p = -cam*0.4   # faixa de floresta
    random.seed(5)
    for i in range(16):
        x = (i*90+random.uniform(-20, 20)+p) % 1500-200; s_ = random.uniform(0.45, 0.75)
        o += _pine2(x, hz+10, s_, fo[0], fo[1], k+"fo")
    o += f'<path d="M-100 {hz+10} Q300 {hz-30} 600 {hz} Q900 {hz-24} 1200 {hz+6} L1200 {H} L-100 {H}Z" fill="url(#{k}gr)" stroke="{gr[1]}" stroke-width="2"/>'
    p = -cam*0.7   # pinheiros grandes nas laterais + pedras
    for x, s_ in ((-70, 1.5), (60, 1.15), (1010, 1.35), (1120, 1.7)): o += _pine2(x+p, hz+170, s_, fo[0], fo[1], k+"fo")
    o += _rock2(150+p, hz+330, 1.0, k, mood != "fogo")+_rock2(930+p*1.1, hz+250, 0.6, k, mood != "fogo")
    random.seed(9)   # tufos e flores no prado
    for i in range(28):
        x = (random.uniform(-50, 1150)-cam*0.85) % 1250-60; y = random.uniform(hz+60, H-40); s_ = 0.4+0.8*(y-hz)/(H-hz)
        if mood != "fogo" and i % 3 == 0:
            c = random.choice(("#FF9AC0", "#FFE070", "#FFFFFF", "#C8A0F0"))
            sw = 3*math.sin(T*2+i)*wind
            o += f'<g transform="translate({x:.0f},{y:.0f}) scale({s_:.2f})"><path d="M0 0 Q{sw} -20 {sw*2} -40" stroke="#3A8A3A" stroke-width="4" fill="none"/>'+"".join(f'<circle cx="{sw*2+math.cos(a)*8:.1f}" cy="{-40+math.sin(a)*8:.1f}" r="6" fill="{c}"/>' for a in (0, 1.26, 2.51, 3.77, 5.03))+f'<circle cx="{sw*2}" cy="-40" r="4" fill="#FFC83A"/></g>'
        else:
            sw = 8*math.sin(T*2.2+i)*wind
            o += f'<path d="M{x-10*s_:.0f} {y} Q{x+sw*s_:.0f} {y-40*s_:.0f} {x+sw*s_*1.6:.0f} {y-70*s_:.0f} M{x:.0f} {y} Q{x+sw*s_*0.8:.0f} {y-50*s_:.0f} {x+sw*s_*1.3+14*s_:.0f} {y-86*s_:.0f} M{x+10*s_:.0f} {y} Q{x+sw*s_:.0f} {y-34*s_:.0f} {x+sw*s_*1.5+24*s_:.0f} {y-60*s_:.0f}" stroke="{gr[1]}" stroke-width="{4*s_+1:.1f}" fill="none" stroke-linecap="round"/>'
    o += f'<rect width="{W}" height="{H}" fill="{fog}" opacity="0.06"/>'
    return d, o
def fg_grass(T, mood="por_do_sol", wind=1.0, cam=0.0, y0=H+20, op=1.0):
    """grama de primeiro plano (desfocada pela profundidade)."""
    gr = MOOD2[mood][5]; random.seed(17); o = f'<g opacity="{op}" filter="url(#blr2)">'
    for i in range(22):
        x = (random.uniform(-60, 1140)-cam*1.2) % 1260-80; h = random.uniform(120, 260); sw = 30*math.sin(T*2+i)*wind
        o += f'<path d="M{x-14:.0f} {y0} Q{x+sw*0.4:.0f} {y0-h*0.6:.0f} {x+sw:.0f} {y0-h:.0f} Q{x+sw*0.3+10:.0f} {y0-h*0.5:.0f} {x+14:.0f} {y0}Z" fill="{gr[1] if i % 2 else gr[0]}"/>'
    return o+"</g>"
def embers(T, n=40, seed=4):
    random.seed(seed); o = ""
    for i in range(n):
        x0, y0, sp = random.uniform(0, W), random.uniform(0, H), random.uniform(120, 320)
        y = (y0-T*sp) % H; x = x0+30*math.sin(T*2+i)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(2, 6):.1f}" fill="{random.choice(("#FFD040", "#FF8A20", "#FFF0A0"))}" opacity="{0.5+0.5*abs(math.sin(T*5+i)):.2f}"/>'
    return o
def fireflies(T, n=24, seed=6):
    random.seed(seed); o = ""
    for i in range(n):
        x = random.uniform(0, W)+40*math.sin(T*0.7+i); y = random.uniform(900, 1800)+30*math.sin(T*0.9+i*2)
        a = 0.3+0.7*abs(math.sin(T*1.7+i))
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#FFF8B0" opacity="{0.15*a:.2f}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="#FFFFD0" opacity="{a:.2f}"/>'
    return o
