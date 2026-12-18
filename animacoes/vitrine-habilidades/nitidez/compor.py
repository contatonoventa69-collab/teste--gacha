# @SuperNitidez: quadro pequeno e estragado (270x480, JPEG ruim) -> Real-ESRGAN 4x (modelo anime). Monta os 150 quadros.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
W, H = 1080, 1920
low = Image.open('baixa.png').convert('RGB'); px = low.resize((W, H), Image.NEAREST)
bic = Image.open('bicubico.png').convert('RGB'); esr = Image.open('esrgan.png').convert('RGB')
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
M = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', s)
def sm(a, b, x): u = max(0, min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u)
def zoomed(img, cx, cy, z):
    w, h = W / z, H / z; x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, cy - h / 2), H - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS if z < 1.5 else Image.BICUBIC)
def tag(d, xy, text, fill, fg='#111', size=40, anchor='la'):
    f = M(size); bb = d.textbbox(xy, text, font=f, anchor=anchor); pad = 14
    d.rounded_rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), 12, fill=fill); d.text(xy, text, font=f, fill=fg, anchor=anchor)
os.makedirs('../frames/s11', exist_ok=True)
for i in range(150):
    t = i / 30
    wipe = sm(0.9, 2.3, t); z = 1 + 2.4 * sm(2.4, 3.2, t) * (1 - sm(4.25, 4.85, t)); cx, cy = 700, 1560
    if z <= 1.001:
        a = px; b = esr; split = int(W * wipe)
        fr = a.copy(); fr.paste(b.crop((0, 0, split, H)), (0, 0)) if split > 0 else None
        d = ImageDraw.Draw(fr)
        if 0 < split < W:
            glow = Image.new('RGB', (40, H), (120, 220, 255)); fr.paste(glow.filter(ImageFilter.GaussianBlur(8)), (split - 20, 0), Image.new('L', (40, H), 110)); d.rectangle((split - 3, 0, split + 3, H), fill='#bff0ff')
        if t < 2.4 and wipe < 0.98: tag(d, (60, 150), 'ENTRADA  270×480 · JPEG', '#ffcf3f')
        if t > 4.6: tag(d, (60, 150), 'SAÍDA  1080×1920 · 4×', '#5fd1ff')
    else:
        A = zoomed(bic, cx, cy, z); B = zoomed(esr, cx, cy, z); fr = A.copy(); fr.paste(B.crop((W // 2, 0, W, H)), (W // 2, 0))
        d = ImageDraw.Draw(fr); d.rectangle((W // 2 - 3, 0, W // 2 + 3, H), fill='#ffffff')
        k = sm(2.6, 3.0, t) * (1 - sm(4.2, 4.4, t))
        if k > 0.5:
            tag(d, (W // 4, 1700), 'bicúbico', '#e8e8e8', size=38, anchor='mm'); tag(d, (3 * W // 4, 1700), 'Real-ESRGAN', '#5fd1ff', size=38, anchor='mm')
            tag(d, (W // 2, 150), f'zoom {z:.1f}×', '#ffffff', size=36, anchor='mm')
    fr.save(f'../frames/s11/f{i:04d}.png')
print('ok')
