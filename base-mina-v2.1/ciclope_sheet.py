import sys, math, subprocess, io
R = sys.argv[1]
sys.path[:0] = [R, R + "/animacao"]
import ogshots as OG
from PIL import Image, ImageDraw
def svg_frame(d, o, fx):
    z = fx.get("zoom", 1.0); zx, zy = fx.get("zc", (540, 960)); sh = fx.get("shake", 0)
    dx = sh * math.sin(zx); dy = sh * math.cos(zy)
    body = "".join(x for x in o if isinstance(x, str))
    over = "".join(fx.get("over", []))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(d)}</defs>'
            f'<g transform="translate({zx+dx:.1f},{zy+dy:.1f}) scale({z:.4f}) translate({-zx},{-zy})">{body}</g>{over}</svg>')
Ts = [float(x) for x in sys.argv[2].split(",")]
ims = []
for T in Ts:
    for a, b, f in OG.SHOTS:
        if a <= T < b: break
    d, o, fx = f(T - a, T)
    s = svg_frame(d, o, fx)
    p = subprocess.run(["rsvg-convert", "-w", "360"], input=s.encode(), capture_output=True)
    ims.append(Image.open(io.BytesIO(p.stdout)).convert("RGB") if p.returncode == 0 else Image.new("RGB", (360, 640), "red"))
cols = 5; w, h = 360, 640
S = Image.new("RGB", (cols * w, ((len(ims) + cols - 1) // cols) * (h + 24)), "white"); D = ImageDraw.Draw(S)
for k, (T, im) in enumerate(zip(Ts, ims)):
    x, y = (k % cols) * w, (k // cols) * (h + 24); S.paste(im.resize((w, h)), (x, y + 24)); D.text((x + 6, y + 6), f"T={T}", fill=0)
S.save(sys.argv[3])
