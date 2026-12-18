"""Olho Mina V2.2: o olho V2.1 + anel escuro na íris, sombra do cílio, brilho em estrela,
reflexo inferior colorido, dobra da pálpebra e cílios inferiores. Liga com C['v22']=True."""
import personagens_r
_chars = personagens_r.char.__globals__
_eye0 = _chars["eye"]; uid = _chars["uid"]

def eye(cx, side, C, k):
    base = _eye0(cx, side, C, k)
    if not C.get("v22"): return base
    cy = 250+C.get("eye_dy", 0); sc = C.get("eye_s", 1.0); h = sc
    ex, ix = cx+31*side*sc, cx-28*side*sc
    hy = C.get("eye_hy", 1)
    scl = (f"M{ix} {cy-14*h} C{ix+8*side*sc} {cy-34*h} {ex-14*side*sc} {cy-38*h} {ex} {cy-22*h} "
           f"C{ex+2*side*sc} {cy+8*h} {ex-6*side*sc} {cy+34*h*hy} {cx} {cy+36*h*hy} C{ix+4*side*sc} {cy+34*h*hy} {ix-3*side*sc} {cy+10*h} {ix} {cy-14*h}Z")
    c = uid(); g = uid()
    icx = cx+2*side*sc; gx, gy = C.get("gaze", (0, 0)); lid = C.get("lid", 0)
    rx, ry = 22*sc*C.get("iris_s", 1), 30*sc*C.get("iris_s", 1)
    hi = C["irisg"][2]
    o = [f'<defs><radialGradient id="{g}" cx="0.5" cy="0.45" r="0.55"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.45"/></radialGradient></defs>',
         f'<clipPath id="{c}"><path d="{scl}"/></clipPath><g clip-path="url(#{c})"><g transform="translate({gx},{gy})">',
         f'<ellipse cx="{icx}" cy="{cy+4*h}" rx="{rx}" ry="{ry}" fill="url(#{g})"/>',                                   # anel escuro
         f'<ellipse cx="{icx}" cy="{cy-18*h}" rx="{rx*1.1}" ry="{ry*0.42}" fill="#0A0A18" opacity="0.32"/>',             # sombra do cílio
         f'<path d="M{icx-13*sc} {cy+18*h} Q{icx} {cy+29*h} {icx+13*sc} {cy+18*h} Q{icx} {cy+23*h} {icx-13*sc} {cy+18*h}Z" fill="{hi}" opacity="0.85"/>',   # reflexo colorido
         f'<path transform="translate({icx+11*side*sc},{cy-6*h}) scale({sc})" d="M0 -6 L1.6 -1.6 L6 0 L1.6 1.6 L0 6 L-1.6 1.6 L-6 0 L-1.6 -1.6Z" fill="#FFFFFF"/>',   # brilho em estrela
         f'<ellipse cx="{icx-8*side*sc}" cy="{cy-9*h}" rx="{8.5*sc}" ry="{10*sc}" fill="#FFFFFF"/><circle cx="{icx+9*side*sc}" cy="{cy+15*h}" r="{3.6*sc}" fill="#FFFFFF"/>',   # brilhos principais por cima da sombra
         f'<circle cx="{icx-2*side*sc}" cy="{cy+2*h}" r="{1.6*sc}" fill="#FFFFFF" opacity="0.9"/>',
         '</g>']
    if lid: o.append(f'<path d="M{cx-40} {cy-50} L{cx+40} {cy-50} L{cx+40} {cy-14*h+lid} Q{cx} {cy-2*h+lid} {cx-40} {cy-14*h+lid}Z" fill="{C["sk"]}"/>')
    o.append('</g>')
    ly = lid*0.85
    if not C.get("masc"): o.append(f'<path d="M{ix+4*side*sc} {cy-40*h+ly} Q{cx} {cy-50*h+ly} {ex-2*side*sc} {cy-36*h+ly}" stroke="{C["skL"]}" stroke-width="1.4" fill="none" opacity="0.55" stroke-linecap="round"/>')   # dobra da pálpebra
    if not C.get("masc"): o.append(f'<path d="M{ex-3*side*sc} {cy+14*h*hy} l{4*side} {3*h} M{ex-8*side*sc} {cy+22*h*hy} l{3*side} {4*h}" stroke="{C.get("lashc", "#2B1630")}" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/>')   # cílios inferiores
    return base+"".join(o)

_chars["eye"] = eye
