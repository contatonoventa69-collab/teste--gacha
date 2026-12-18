import sys, subprocess, io, math
sys.path.insert(0, "/home/claude/novos")
import pers_n, lshots as L
from cenas_l import cadeiras
from sheet_n import PHONE_BACK, SMILE_OPEN
from PIL import Image, ImageDraw, ImageFont
FB = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
FR = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", n)
LIVRO = ('<g transform="rotate(-8)"><path d="M-70 -50 L0 -40 L0 50 L-70 40Z" fill="#E8604A" stroke="#7A2010" stroke-width="4"/><path d="M70 -50 L0 -40 L0 50 L70 40Z" fill="#E8604A" stroke="#7A2010" stroke-width="4"/>'
         '<path d="M-60 -40 L-4 -32 L-4 44 L-60 34Z M60 -40 L4 -32 L4 44 L60 34Z" fill="#FFF8EC" stroke="#B8A890" stroke-width="2"/>'
         '<path d="M-50 -20 L-14 -16 M-50 -4 L-14 0 M-50 12 L-14 16 M14 -16 L50 -20 M14 0 L50 -4 M14 16 L50 12" stroke="#B8A890" stroke-width="3"/></g>')
CANECA = ('<g><path d="M-34 -50 L34 -50 L28 40 Q0 50 -28 40Z" fill="#FFFFFF" stroke="#7C8296" stroke-width="4"/><path d="M34 -30 Q64 -26 60 0 Q56 20 30 18" stroke="#7C8296" stroke-width="9" fill="none"/>'
          '<ellipse cx="0" cy="-50" rx="34" ry="9" fill="#6A3A1A" stroke="#7C8296" stroke-width="3"/><path d="M-10 -66 Q-18 -86 -8 -100 M10 -66 Q2 -86 12 -100" stroke="#C8C8D0" stroke-width="4" fill="none" opacity="0.8"/>'
          '<path d="M-20 -10 L20 -10" stroke="#E8603A" stroke-width="6"/></g>')
def phone_show(sk, ln):
    # tela virada para quem assiste; mão por trás, só polegar e pontas dos dedos aparecem nas bordas
    return ('<rect x="-62" y="-122" width="124" height="244" rx="22" fill="#1E2236" stroke="#0A0E1A" stroke-width="5"/>'
            '<rect x="-52" y="-108" width="104" height="216" rx="14" fill="#8FD3F0"/>'
            '<rect x="-52" y="-108" width="104" height="120" rx="14" fill="#FFD27A"/><circle cx="18" cy="-70" r="18" fill="#FFF3B0"/>'
            '<path d="M-52 12 L-20 -30 L6 0 L26 -20 L52 12Z" fill="#5BBF7A"/>'
            '<rect x="-40" y="30" width="80" height="12" rx="6" fill="#FFFFFF"/><rect x="-40" y="52" width="56" height="10" rx="5" fill="#FFFFFF" opacity="0.8"/>'
            '<path d="M-28 82 a10 10 0 0 1 20 0 a10 10 0 0 1 20 0 q0 14 -20 26 q-20 -12 -20 -26Z" fill="#FF5A7A"/>'
            '<rect x="-14" y="-116" width="28" height="6" rx="3" fill="#0A0E1A"/>'
            '<path d="M-44 -100 L-30 -100 L-50 40" stroke="#FFFFFF" stroke-width="5" opacity="0.25" fill="none"/>'
            + "".join(f'<ellipse cx="64" cy="{y}" rx="9" ry="17" fill="{sk}" stroke="{ln}" stroke-width="3"/>' for y in (-24, 12, 48))
            + f'<path d="M-72 60 Q-80 20 -64 0 Q-50 6 -52 30 L-56 64Z" fill="{sk}" stroke="{ln}" stroke-width="3"/>')
def pensamento(x, y, txt="?"):
    c = "#FFFFFF"; st = 'stroke="#5A4A6A" stroke-width="4"'
    blobs = [(0,0,46),(-40,8,32),(40,8,34),(-20,-26,32),(22,-28,32),(0,22,32)]
    o = f'<g transform="translate({x},{y})">'
    o += "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{c}" {st}/>' for a,b,r in blobs)
    o += "".join(f'<circle cx="{a}" cy="{b}" r="{r-4}" fill="{c}"/>' for a,b,r in blobs)
    o += f'<circle cx="-44" cy="62" r="13" fill="{c}" {st}/><circle cx="-66" cy="90" r="8" fill="{c}" {st}/>'
    o += ''.join(f'<circle cx="{dx}" cy="2" r="7" fill="#7A6A8A"/>' for dx in (-24,0,24)) + '</g>'
    return o
def png(body, w=500, h=900, outw=380):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{L.BLR}{"".join(L.DEFS)}</defs>{body}</svg>'
    p = subprocess.run(["rsvg-convert", "-w", str(outw)], input=s.encode(), capture_output=True, check=True); L.DEFS.clear()
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
def F(kind, expr, **kw):
    return lambda: _F(kind, expr, **kw)
def _F(kind, expr, **kw):
    L.RAMP[0] = kw.pop('ramp', 1.0)
    kw.setdefault("T", 1.0); kw.setdefault("blink_ok", False)
    x, y, s = kw.pop("x", 250), kw.pop("y", 860), kw.pop("s", 1.0)
    pre = kw.pop("pre", ""); post = kw.pop("post", "")
    return pre+L.FIG(kind, expr, x, y, s, **kw)+post
def poses(kind):
    sk = "#FBE3D2" if kind == "helena" else "#E8B48E"
    seat = 860-280*1.0; floor = 860-98+8
    P = [
        ("Acenando", F(kind, "sorriso", ar=(140, -18), front_arm="r", mouth=SMILE_OPEN)),
        ("Apontando", F(kind, "determinado", ar=(104, 11))),
        ("Mãos na cintura", F(kind, "sly" if kind == "rafael" else "decidida", ar=(32, -62), al=(32, -62))),
        ("Pensando", F(kind, "pensativo", ar=(-40, -125), gaze=(10, -10), post=pensamento(392, 128))),
        ("No celular", F(kind, "sorriso", ar=(120, 62), hr=L.HI(PHONE_BACK, 0.34, rot=-8, dx=6, dy=2, behind=True))),
        ("Mostrando o celular", F(kind, "sorriso", ar=(55, 95), hr=L.HI(phone_show(sk, "#C98E74" if kind=="helena" else "#A06A48"), 0.36, dx=0, dy=-8, behind=True))),
        (("Lendo" if kind == "helena" else "Café na mão"), F(kind, "sorriso" if kind == "helena" else "contente", ar=(-10, -100), al=(-10, -100) if kind == "helena" else (5, 0),
                                                               hr=L.HI(LIVRO if kind == "helena" else CANECA, 0.62 if kind == "helena" else 0.5, dx=-40 if kind == "helena" else 0), gaze=(0, 14) if kind == "helena" else (0, 0))),
        ("Andando", F(kind, "sorriso", **(dict(runf=1.3, ramp=0.55) if kind == "helena" else dict(walkph=1.2)), ar=(10, -20), al=(4, 12))),
        ("Correndo", F(kind, "determinado", **(dict(runf=1.3) if kind == "helena" else dict(walkph=1.25, rot=4)), ar=(22, -112), al=(12, -12))),
        ("Pulando de alegria", F(kind, "rindo", y=760, ar=(140, -18), al=(140, -18), front_arm="both", post=f'<ellipse cx="250" cy="856" rx="80" ry="10" fill="#000" opacity="0.15"/>', shadow=False)),
        ("Sentado(a)", F(kind, "tranquila" if kind == "helena" else "sereno", sit=True, shadow=False, ar=(-6, -60), al=(-6, -60), pre=cadeiras(250, seat, floor, 1, 230, sc=1.0))),
        ("Envergonhado(a)", F(kind, "sem_jeito", ar=(120, 62), al=(5, 0))),
        ("Triste", F(kind, "triste", ar=(-4, -28), al=(-4, -28), sq=0.97)),
        ("Bravo(a)", F(kind, "bravo", ar=(32, -62), al=(32, -62))),
        ("Surpreso(a)", F(kind, "surpreso", ar=(50, 100), al=(50, 100), front_arm="both")),
    ]
    return P
for kind, nome, bgc in (("helena", "HELENA · POSES", "#F6E6DC"), ("rafael", "RAFAEL · POSES", "#E2E8DA")):
    ps = poses(kind); cols = 5; w, h = 380, 684
    S = Image.new("RGB", (40+cols*(w+20), 170+3*(h+80)), bgc); D = ImageDraw.Draw(S)
    D.text((S.width//2, 40), nome, font=FB(64), fill="#3A2A1A", anchor="ma"); D.text((S.width//2, 120), "traço Mina v2 · braços articulados · objetos sempre na mão", font=FR(30), fill="#7A6A5A", anchor="ma")
    for i, (lab, body) in enumerate(ps):
        x, y = 30+(i % cols)*(w+20), 170+(i//cols)*(h+80)
        D.rounded_rectangle((x, y, x+w, y+h+64), 26, fill="#FFFFFF")
        im = png(body(), 500, 900, w); S.paste(im, (x, y+6), im)
        D.text((x+w//2, y+h+14), lab, font=FB(30), fill="#3A2A1A", anchor="ma")
    S.save(f"out/poses_{kind}.png")
