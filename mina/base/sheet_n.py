import sys, subprocess, io
sys.path.insert(0, "/home/claude/novos")
import pers_n, lshots as L
from PIL import Image, ImageDraw, ImageFont
FB = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
FR = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", n)
def svg_png(body, w, h, outw=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{L.BLR}{"".join(L.DEFS)}</defs>{body}</svg>'
    p = subprocess.run(["rsvg-convert", "-w", str(outw or w)], input=s.encode(), capture_output=True, check=True)
    L.DEFS.clear(); return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
def panel(D, box, title=None):
    D.rounded_rectangle(box, 30, fill="#FFFFFF")
    if title: D.text((box[0]+28, box[1]+18), title, font=FB(32), fill="#3A2A1A")
def paste(S, im, xy): S.paste(im, xy, im)
def fig(kind, expr, **kw):
    L.DEFS.clear(); return L.FIG(kind, expr, 300, 860, 1.0, T=1, blink_ok=False, **kw)

SMILE_OPEN = '<path d="M184 308 Q200 314 216 308 Q212 326 200 326 Q188 326 184 308Z" fill="#9A3A4A" stroke="#7A2A3A" stroke-width="1.6"/><path d="M190 320 Q200 316 210 320 Q206 325 200 325 Q194 325 190 320Z" fill="#F08A9A"/>'
# celular visto por trás (na orelha não se vê a tela) + pontas dos dedos segurando pelas bordas
PHONE_BACK = ('<rect x="-62" y="-122" width="124" height="244" rx="22" fill="#2E3E6A" stroke="#121A34" stroke-width="5"/>'
              '<rect x="-46" y="-104" width="44" height="60" rx="14" fill="#1E2848" stroke="#121A34" stroke-width="3"/>'
              '<circle cx="-30" cy="-88" r="11" fill="#0A0E1A" stroke="#8A96B8" stroke-width="3"/><circle cx="-30" cy="-58" r="11" fill="#0A0E1A" stroke="#8A96B8" stroke-width="3"/>'
              '<path d="M-40 -110 Q-50 -60 -46 0" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.25"/>'
              + "".join(f'<ellipse cx="66" cy="{y}" rx="14" ry="20" fill="#E8B48E" stroke="#A06A48" stroke-width="3"/>' for y in (-30, 14, 56))
              + '<ellipse cx="-62" cy="30" rx="15" ry="26" fill="#E8B48E" stroke="#A06A48" stroke-width="3"/>')
def sheet(kind, nome, sub, bgc, info, cores, poses, exprs, detalhes, out):
    S = Image.new("RGB", (1400, 2140), bgc); D = ImageDraw.Draw(S)
    D.text((700, 34), nome, font=FB(66), fill="#3A2A1A", anchor="ma"); D.text((700, 118), sub, font=FR(30), fill="#7A6A5A", anchor="ma")
    panel(D, (30, 170, 680, 1100)); panel(D, (720, 170, 1370, 1100))
    im = svg_png(fig(kind, "sorriso"), 600, 900, 600); paste(S, im, (55, 185)); D.text((355, 1045), "Frente", font=FB(32), fill="#3A2A1A", anchor="ma")
    (pe, pkw, plab) = poses
    im = svg_png(fig(kind, pe, **pkw), 600, 900, 600); paste(S, im, (745, 185)); D.text((1045, 1045), plab, font=FB(32), fill="#3A2A1A", anchor="ma")
    panel(D, (30, 1130, 1370, 1500), "Expressões")
    for i, (e, lab) in enumerate(exprs):
        L.DEFS.clear(); im = svg_png(L.CU(kind, e, 200, 236, 0.8, T=1, blink_ok=False), 400, 420, 210)
        paste(S, im, (50+i*220, 1170)); D.text((155+i*220, 1455), lab, font=FR(26), fill="#5A4A3A", anchor="ma")
    panel(D, (30, 1530, 900, 2110), "Detalhes")
    L.DEFS.clear(); big = svg_png(L.FIG(kind, "sorriso", 600, 1720, 2.0, T=1, blink_ok=False), 1200, 1800, 1200)
    for i, ((x0, y0, x1, y1), lab) in enumerate(detalhes):
        cr = big.crop((x0, y0, x1, y1)).resize((196, 300)); bx = 50+i*212
        S.paste(Image.new("RGB", (196, 300), "#F6F0E8"), (bx, 1600)); paste(S, cr, (bx, 1600))
        for j, ln in enumerate(lab.split("|")): D.text((bx+98, 1918+j*30), ln, font=FR(21), fill="#5A4A3A", anchor="ma")
    panel(D, (930, 1530, 1370, 2110))
    for i, (k, v) in enumerate(info):
        D.text((955, 1560+i*54), k, font=FB(26), fill="#3A2A1A"); D.text((1085, 1560+i*54), v, font=FR(26), fill="#3A2A1A")
    for i, c in enumerate(cores):
        D.rounded_rectangle((955+(i % 6)*66, 1990, 1011+(i % 6)*66, 2046), 12, fill=c, outline="#5A4A3A", width=2)
    S.save(out)

sheet("helena", "HELENA", "Character sheet · traço Mina v2 · personagem nova", "#F6E6DC",
      [("Nome:", "Helena"), ("Idade:", "25 anos"), ("Altura:", "1,62 m"), ("Jeito:", "doce, observadora"), ("Marca:", "flor no cabelo"), ("Cabelo:", "ruivo acobreado"), ("Olhos:", "verdes"), ("Usa:", "cardigã de tricô")],
      ["#D8784A", "#2A9A5A", "#E8B04A", "#FFFDF8", "#2E8A8A", "#8A4A24"],
      ("sorriso", dict(ar=(140, -18+0), front_arm="r", mouth=SMILE_OPEN), "Acenando"),
      [("sorriso", "Sorrindo"), ("rindo", "Rindo"), ("surpreso", "Surpresa"), ("triste", "Triste"), ("bravo", "Brava"), ("pensativo", "Pensativa")],
      [((382, 150, 818, 820), "Cabelo, flor|e brincos"), ((440, 760, 760, 1250), "Cardigã, colar|e blusa"), ((380, 920, 640, 1320), "Bolsa de|couro"), ((457, 1300, 743, 1740), "Saia plissada|e botas")],
      "out/ficha_helena.png")
sheet("rafael", "RAFAEL", "Character sheet · traço Mina v2 · personagem novo", "#E2E8DA",
      [("Nome:", "Rafael"), ("Idade:", "27 anos"), ("Altura:", "1,78 m"), ("Jeito:", "tranquilo, brincalhão"), ("Marca:", "topete e jaqueta"), ("Cabelo:", "castanho-escuro"), ("Olhos:", "âmbar"), ("Usa:", "relógio no pulso")],
      ["#2E1E12", "#8A5424", "#6E7E4A", "#2A2A32", "#2E3E6A", "#E8603A"],
      ("sorriso", dict(ar=(120, 62), hr=L.HI(PHONE_BACK, 0.34, rot=-8, dx=6, dy=2, behind=True)), "No celular"),
      [("sorriso", "Sorrindo"), ("rindo", "Rindo"), ("surpreso", "Surpreso"), ("triste", "Triste"), ("bravo", "Bravo"), ("sly", "Maroto")],
      [((382, 100, 818, 770), "Topete e|barba rala"), ((450, 800, 750, 1260), "Bomber com|gola canelada"), ((360, 880, 620, 1280), "Patch e|relógio"), ((460, 1320, 740, 1740), "Jeans dobrado|e tênis")],
      "out/ficha_rafael.png")
