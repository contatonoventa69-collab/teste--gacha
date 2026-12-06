import sys; sys.path.insert(0, "/home/claude/novos")
import pers_cav, lshots as L
from pers_cav import espada
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#E6E8EE"); D = ImageDraw.Draw(S)
D.text((W//2, 34), "SIR LORENZO · 3 capacetes", font=FB(62), fill="#1E2A3A", anchor="ma")
tipos = [("fechado", "Elmo fechado", ["viseira abaixada", "fenda e respiros", "penacho vermelho"], "determinado"),
         ("nasal", "Elmo nasal", ["gomos com faixas de bronze", "nasal alargado na ponta", "capuz de cota de malha"], "serio"),
         ("barbuta", "Barbuta", ["abertura em Y com borda dourada", "crista de crina vermelha", "mostra olhos e boca"], "sorriso")]
for i, (t, nome, itens, ex) in enumerate(tipos):
    y0 = 130+i*595
    D.rounded_rectangle((24, y0, 1056, y0+570), 30, fill="#FFFFFF")
    L.DEFS.clear()
    im = svg_png(L.FIG("lorenzo", ex, 300, 870, 1.0, T=1, blink_ok=False, elmo=t, ar=(30, -40), hr=L.HI(espada(), 1.0, rot=8)), 600, 900, 1100)
    bust = im.crop((170, 0, 930, 860)); bust = bust.resize((486, 550))
    paste(S, bust, (40, y0+10))
    D.text((620, y0+150), nome, font=FB(54), fill="#1E2A3A")
    for j, it in enumerate(itens):
        D.ellipse((626, y0+250+j*64, 642, y0+266+j*64), fill="#2A8A64"); D.text((656, y0+240+j*64), it, font=FR(30), fill="#3A4658")
S.save("out/lorenzo_capacetes.png")
