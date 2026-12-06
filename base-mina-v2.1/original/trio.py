import sys; sys.path.insert(0, "/home/claude/novos")
import pers_trio, lshots as L
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#EEF0F4"); D = ImageDraw.Draw(S)
D.text((W//2, 28), "Maxilares masculinos", font=FB(62), fill="#1E2A3A", anchor="ma")
D.text((W//2, 104), "definido · médio · normal", font=FR(32), fill="#5A6680", anchor="ma")
tr = [("bruno", "Bruno", "maxilar definido", "30 · personal"), ("diego", "Diego", "maxilar médio", "26 · barista"), ("leo", "Léo", "maxilar normal", "22 · gamer")]
for i, (k, n, mx, sub) in enumerate(tr):
    x0 = 20+i*350
    D.rounded_rectangle((x0, 160, x0+340, 640), 28, fill="#FFFFFF")
    L.DEFS.clear(); im = svg_png(L.CU(k, "sorriso", 200, 250, 1.0, T=1, blink_ok=False), 400, 440, 400)
    paste(S, im.crop((20, 30, 380, 420)).resize((330, 357)), (x0+5, 170))
    D.text((x0+170, 534), n, font=FB(40), fill="#1E2A3A", anchor="ma"); D.text((x0+170, 586), mx, font=FR(28), fill="#2A8A64", anchor="ma")
    L.DEFS.clear(); fig = svg_png(L.FIG(k, "sorriso", 300, 870, 1.0, T=1, blink_ok=False), 600, 900, 700)
    body = fig.crop((0, 0, 700, 1040)); r = 1110/1040; body = body.resize((int(700*r), 1110), Image.LANCZOS).crop((170, 0, 577, 1110))
    paste(S, body, (x0+170-body.width//2, 660))
    D.text((x0+170, 1786), sub, font=FR(28), fill="#5A6680", anchor="ma")
S.save("out/maxilares.png")
