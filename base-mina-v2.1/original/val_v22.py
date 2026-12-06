import sys; sys.path.insert(0, "/home/claude/novos")
import pers_val, lshots as L
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#F2EAF2"); D = ImageDraw.Draw(S)
D.text((W//2, 30), "VALENTINA", font=FB(78), fill="#2A1E3A", anchor="ma")
D.text((W//2, 122), "24 anos · ilustradora · primeira no acabamento Mina V2.2", font=FR(32), fill="#6A5A80", anchor="ma")
L.DEFS.clear(); fig = svg_png(L.FIG("valentina", "sorrindo", 300, 870, 1.0, T=1, blink_ok=False), 600, 900, 1200)
body = fig.crop(fig.getbbox()); r = 1150/body.height; body = body.resize((int(body.width*r), 1150), Image.LANCZOS)
paste(S, body, (W//2-body.width//2, 180))
L.DEFS.clear(); big = svg_png(L.FIG("valentina", "sorrindo", 600, 1720, 2.0, T=1, blink_ok=False), 1200, 1800, 1200)
crops = [((440, 520, 760, 700), "Olhos V2.2"), ((290, 840, 470, 1210), "Pontas em degradê"), ((396, 1090, 520, 1250), "Mãos com dedos"), ((480, 1560, 720, 1730), "Tênis detalhado")]
for i, (bx, lab) in enumerate(crops):
    x0 = 20+i*262; D.rounded_rectangle((x0, 1360, x0+250, 1640), 24, fill="#FFFFFF")
    c = big.crop(bx); c.thumbnail((230, 220)); paste(S, c, (x0+125-c.width//2, 1372+(220-c.height)//2))
    D.text((x0+125, 1598), lab, font=FB(24), fill="#2A1E3A", anchor="ma")
D.rounded_rectangle((20, 1666, 1060, 1900), 26, fill="#FFFFFF")
itens = ["Íris com anel escuro, sombra do cílio, estrela e reflexo colorido", "Dobra da pálpebra e cílios inferiores", "Cabelo bicolor nas pontas, franja cortina com sombra na testa", "Dedos e polegar nas mãos · roupa com dobras, brilho e degradê"]
for i, t in enumerate(itens):
    y = 1690+i*52; D.ellipse((48, y+9, 62, y+23), fill="#4AB8B0"); D.text((76, y), t, font=FR(27), fill="#2A1E3A")
S.save("out/valentina_v22.png")
