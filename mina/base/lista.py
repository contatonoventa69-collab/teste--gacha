import sys; sys.path.insert(0, "/home/claude/novos")
import pers_nina, pers_rock, pers_vovo, pers_caio, pers_lucia, pers_mina_n, pers_cav, pers_val, pers_kenzo, pers_trio, lshots as L
from pers_vovo import bengala
from pers_cav import espada
from sheet_n import svg_png, paste, FB, FR
from PIL import Image, ImageDraw
lst = [("helena", "Helena", "25 · ruiva", "sorriso", {}), ("nina", "Nina", "22 · artista", "sorriso", {}), ("mina", "Mina", "estudante", "sorrindo", {}),
       ("valentina", "Valentina", "24 · ilustradora", "sorrindo", {}), ("lucia", "Dra. Lúcia", "42 · médica", "sorriso", {}),
       ("rafael", "Rafael", "rapaz urbano", "sorrindo", {}), ("caio", "Caio", "19 · universitário", "sorrindo", {}), ("dante", "Dante", "27 · roqueiro 90", "sorrindo", {}),
       ("kenzo", "Kenzo", "28 · minimalista", "sorrindo", {}), ("bruno", "Bruno", "30 · personal", "sorrindo", {}), ("diego", "Diego", "26 · barista", "sorrindo", {}),
       ("leo", "Léo", "22 · gamer", "sorrindo", {}), ("arlindo", "Seu Arlindo", "68 · vovô", "sorriso", dict(al=(8, -6), hl=L.HI(bengala(), 1.0, dx=12, dy=30))),
       ("lorenzo", "Sir Lorenzo", "cavaleiro", "determinado", dict(ar=(30, -40), hr=L.HI(espada(), 1.0, rot=8)))]
W, H = 1080, 1920
S = Image.new("RGB", (W, H), "#F1EEF4"); D = ImageDraw.Draw(S)
D.text((W//2, 22), "ELENCO · Mina V2.1", font=FB(60), fill="#2A2034", anchor="ma")
D.text((W//2, 96), "14 personagens · 5 femininas · 9 masculinos", font=FR(28), fill="#6A5A7A", anchor="ma")
for i, (k, n, sub, e, kw) in enumerate(lst):
    c, r = i % 4, i//4; x0, y0 = 16+c*264, 150+r*442
    D.rounded_rectangle((x0, y0, x0+256, y0+430), 22, fill="#FFFFFF" if i < 5 else "#F6F8FC")
    L.DEFS.clear(); fig = svg_png(L.FIG(k, e, 300, 870, 1.0, T=1, blink_ok=False, **kw), 600, 900, 520)
    body = fig.crop((60, 20, 470, 790)); body = body.resize((int(410*0.44), int(770*0.44)), Image.LANCZOS)
    paste(S, body, (x0+128-body.width//2, y0+6))
    D.text((x0+128, y0+352), n, font=FB(28), fill="#2A2034", anchor="ma"); D.text((x0+128, y0+390), sub, font=FR(21), fill="#7A6A8A", anchor="ma")
S.save("out/elenco_lista.png")
