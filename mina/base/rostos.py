import sys; sys.path.insert(0, "/home/claude/novos")
import pers_nina, pers_rock, pers_vovo, pers_caio, pers_lucia, pers_mina_n, pers_cav, pers_val, pers_kenzo, lshots as L
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
lista = [("helena", "Helena", "coração", "sorriso", {}), ("nina", "Nina", "redondo", "sorriso", {}), ("mina", "Mina", "oval", "sorrindo", {}),
         ("valentina", "Valentina", "oval fino", "sorrindo", {}), ("lucia", "Dra. Lúcia", "oval longo", "sorriso", {}),
         ("rafael", "Rafael", "retangular", "sorriso", {}), ("caio", "Caio", "diamante", "sorriso", {}), ("dante", "Dante", "longo", "sorriso", {}),
         ("kenzo", "Kenzo", "V anguloso", "sorrindo", {}), ("lorenzo", "Sir Lorenzo", "quadrado", "determinado", dict(elmo=None)), ("arlindo", "Seu Arlindo", "largo", "sorriso", {})]
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#F1EEF4"); D = ImageDraw.Draw(S)
D.text((W//2, 26), "Formatos de rosto", font=FB(60), fill="#2A2034", anchor="ma")
D.text((W//2, 100), "femininos em cima · masculinos com traços mais marcados embaixo", font=FR(28), fill="#6A5A7A", anchor="ma")
for i, (k, n, r, e, kw) in enumerate(lista):
    c, row = (i % 3, i//3) if i < 5 else ((i-5) % 3, 2+(i-5)//3)
    if i == 3: c, row = 0, 1
    if i == 4: c, row = 1, 1
    x0, y0 = 30+c*345, 160+row*440
    D.rounded_rectangle((x0, y0, x0+330, y0+420), 26, fill="#FFFFFF" if i < 5 else "#F7FAFE")
    L.DEFS.clear(); im = svg_png(L.CU(k, e, 200, 250, 1.0, T=1, blink_ok=False, **kw), 400, 440, 330)
    paste(S, im.crop((0, 0, 330, 340)), (x0, y0+4))
    D.text((x0+165, y0+342), n, font=FB(30), fill="#2A2034", anchor="ma"); D.text((x0+165, y0+380), r, font=FR(24), fill="#8A7A9A", anchor="ma")
S.save("out/rostos.png")
