import sys; sys.path.insert(0, "/home/claude/novos")
import pers_mina_n, lshots as L
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#F3EEF6"); D = ImageDraw.Draw(S)
D.text((W//2, 30), "Mina V2 → V2.1", font=FB(64), fill="#3A2A44", anchor="ma")
for box in ((20, 120, 530, 1160), (550, 120, 1060, 1160)): D.rounded_rectangle(box, 30, fill="#FFFFFF")
def fit(im, h=950, wmax=480):
    bb = im.getbbox(); im = im.crop(bb); r = min(h/im.height, wmax/im.width)
    return im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
a0 = Image.open("/home/claude/novo/mina3.png").convert("RGBA")
px = a0.load()
for yy in range(a0.height):        # fundo branco -> transparente, para recortar justo
    for xx in range(a0.width):
        r, g, b_, a = px[xx, yy]
        if r > 250 and g > 250 and b_ > 250: px[xx, yy] = (255, 255, 255, 0)
antes = fit(a0); paste(S, antes, (275-antes.width//2, 1090-antes.height))
L.DEFS.clear()
dep = fit(svg_png(L.FIG("mina", "sorrindo", 300, 870, 1.0, T=1, blink_ok=False), 600, 900, 1100))
paste(S, dep, (805-dep.width//2, 1090-dep.height))
D.text((275, 1110), "Mina V2 (padrão)", font=FB(32), fill="#8A7A96", anchor="ma")
D.text((805, 1110), "Mina V2.1", font=FB(32), fill="#C8406E", anchor="ma")
ex = [("sorrindo", "Feliz"), ("admirado", "Surpresa"), ("triste", "Triste"), ("bravo", "Brava")]
for i, (e, lab) in enumerate(ex):
    x0 = 20+i*262; D.rounded_rectangle((x0, 1190, x0+250, 1490), 24, fill="#FFFFFF")
    L.DEFS.clear(); im = svg_png(L.CU("mina", e, 200, 250, 1.0, T=1, blink_ok=False), 400, 440, 250).crop((0, 30, 250, 260))
    paste(S, im, (x0, 1196)); D.text((x0+125, 1446), lab, font=FB(30), fill="#3A2A44", anchor="ma")
D.rounded_rectangle((20, 1520, 1060, 1900), 30, fill="#FFFFFF")
D.text((50, 1544), "O que mudou na V2.1", font=FB(34), fill="#C8406E")
itens = ["Braços em cápsula girando no ombro, punho listrado",
         "Nariz no lugar padrão: mais alto e um pouco maior",
         "Cabelo com mechas que saem da massa + brilho em estrela",
         "Gola de marinheiro com listra, laço com brilho e saia plissada",
         "Meias até o joelho e mocassim com alça, pés apoiados no chão"]
for i, t in enumerate(itens):
    y = 1610+i*56; D.ellipse((54, y+8, 70, y+24), fill="#F29AC0"); D.text((86, y), t, font=FR(28), fill="#3A2A44")
S.save("out/mina_antes_depois.png")
