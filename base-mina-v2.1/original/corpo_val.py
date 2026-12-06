import sys; sys.path.insert(0, "/home/claude/novos")
import pers_val, lshots as L
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#F2EAF2"); D = ImageDraw.Draw(S)
for r in range(700, 0, -20): D.ellipse((540-r, 1000-r, 540+r, 1000+r), fill=(242+int((700-r)/700*10), 234+int((700-r)/700*14), 242+int((700-r)/700*10)))
L.DEFS.clear()
fig = L.FIG("valentina", "sorrindo", 300, 870, 1.0, T=1, blink_ok=False)
im = svg_png(fig, 600, 900, 1020).crop((0, 120, 1020, 1530))
paste(S, im, (30, 360))
D.text((W//2, 110), "VALENTINA", font=FB(84), fill="#1E2A44", anchor="ma")
D.text((W//2, 214), "24 anos · ilustradora · Mina V2.2", font=FR(38), fill="#5A6680", anchor="ma")
S.save("out/corpo_valentina.png")
