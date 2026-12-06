import sys; sys.path.insert(0, "/home/claude/novos")
import pers_rock, pers_vovo, pers_caio, pers_cav, pers_kenzo, pers_trio, lshots as L
from pers_vovo import bengala
from pers_cav import espada
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
lst = [("rafael", "Rafael", "médio", "sorrindo", {}), ("dante", "Dante", "médio", "sorrindo", {}), ("lorenzo", "Sir Lorenzo", "médio", "determinado", dict(ar=(30, -40), hr=L.HI(espada(), 1.0, rot=8))),
       ("arlindo", "Seu Arlindo", "médio", "sorrindo", dict(al=(8, -6), hl=L.HI(bengala(), 1.0, dx=12, dy=30))), ("bruno", "Bruno", "médio", "sorrindo", {}), ("diego", "Diego", "médio", "sorrindo", {}),
       ("caio", "Caio", "normal", "sorrindo", {}), ("kenzo", "Kenzo", "normal", "sorrindo", {}), ("leo", "Léo", "normal", "sorrindo", {})]
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#EEF0F4"); D = ImageDraw.Draw(S)
D.text((W//2, 26), "Masculinos · maxilar médio e normal", font=FB(50), fill="#1E2A3A", anchor="ma")
for i, (k, n, mx, e, kw) in enumerate(lst):
    c, r = i % 3, i//3; x0, y0 = 20+c*350, 100+r*600
    D.rounded_rectangle((x0, y0, x0+340, y0+585), 26, fill="#FFFFFF" if mx == "médio" else "#F4FAF6")
    L.DEFS.clear(); fig = svg_png(L.FIG(k, e, 300, 870, 1.0, T=1, blink_ok=False, **kw), 600, 900, 560)
    body = fig.crop((60, 20, 500, 840)); body = body.resize((int(440*0.62), int(820*0.62)), Image.LANCZOS)
    paste(S, body, (x0+170-body.width//2, y0+8))
    D.text((x0+170, y0+516), n, font=FB(32), fill="#1E2A3A", anchor="ma"); D.text((x0+170, y0+552), "maxilar "+mx, font=FR(22), fill="#2A8A64", anchor="ma")
S.save("out/masculinos.png")
