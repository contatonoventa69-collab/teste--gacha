import sys; sys.path.insert(0, "/home/claude/novos")
import pers_nina, pers_rock, pers_vovo, pers_caio, pers_lucia, pers_mina_n, pers_cav, pers_val, pers_kenzo, lshots as L
from pers_cav import espada
from pers_vovo import bengala
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
chars = [("helena", "Helena", {}), ("rafael", "Rafael", {}), ("nina", "Nina", {}), ("caio", "Caio", {}),
         ("dante", "Dante", {}), ("lucia", "Dra. Lúcia", {}), ("arlindo", "Seu Arlindo", dict(al=(8, -6), hl=L.HI(bengala(), 1.0, dx=12, dy=30))),
         ("mina", "Mina", {}), ("valentina", "Valentina", {}), ("kenzo", "Kenzo", {}), ("lorenzo", "Sir Lorenzo", dict(ar=(30, -40), hr=L.HI(espada(), 1.0, rot=8)))]
W, H = 3300, 1180
S = Image.new("RGB", (W, H), "#EFEAF2"); D = ImageDraw.Draw(S)
D.text((W//2, 30), "ELENCO · padrão Mina V2.1", font=FB(60), fill="#2A2034", anchor="ma")
for i, (k, n, kw) in enumerate(chars):
    L.DEFS.clear(); im = svg_png(L.FIG(k, "sorrindo" if k in ("mina", "valentina", "kenzo") else ("determinado" if k == "lorenzo" else "sorriso"), 300, 870, 1.0, T=1, blink_ok=False, **kw), 600, 900, 600).crop((150, 0, 450, 900))
    paste(S, im, (i*300, 190)); D.text((i*300+150, 1110), n, font=FB(34), fill="#2A2034", anchor="ma")
S.save("out/elenco.png")
