"""Personagens animados (articulação por recorte), seres e efeitos de cena."""
import sys, math, random
sys.path.insert(0,"/home/claude/guardia"); sys.path.insert(0,"/home/claude/andar/estilo/v3"); sys.path.insert(0,"/home/claude/andar/estilo/v2")
from eng import C, uid
import seres
from personagens import menino, AGES, closed_eyes
from guardia import guardia, silhueta, mao, mao_punho
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def eout(t): t=max(0,min(1,t)); return 1-(1-t)**3
def ein(t): t=max(0,min(1,t)); return t**3
def lerp(a,b,t): return a+(b-a)*t
def seg(t,a,b): return max(0,min(1,(t-a)/(b-a))) if b>a else (1 if t>=b else 0)
# ---------- articulação por recorte
def articulate(b,kx,ky,walk=None,arm_swing=True,sit=None):
    ysplit=340+(566-340)*ky
    k=uid()
    hipL=(200-22*kx,340+(552-340)*ky); hipR=(200+22*kx,hipL[1])
    xa=200+(145-200)*kx; xb=200+(255-200)*kx; ya=340+(368-340)*ky
    shL=(200+(150-200)*kx,340+(384-340)*ky); shR=(400-shL[0],shL[1])
    if walk is None and sit is None: return b
    holes=f"M-500 -900 L900 -900 L900 1500 L-500 1500Z M-500 {ysplit} L900 {ysplit} L900 1500 L-500 1500Z"
    if walk is not None and arm_swing:
        holes+=f" M-500 {ya} L{xa} {ya} L{xa} {ysplit} L-500 {ysplit}Z M{xb} {ya} L900 {ya} L900 {ysplit} L{xb} {ysplit}Z"
    ov=14*ky
    o=f'<defs><clipPath id="{k}u"><path d="{holes}" clip-rule="evenodd"/></clipPath><clipPath id="{k}l"><rect x="-500" y="{ysplit-ov}" width="700" height="1500"/></clipPath><clipPath id="{k}r"><rect x="200" y="{ysplit-ov}" width="700" height="1500"/></clipPath>'
    o+=f'<clipPath id="{k}al"><rect x="-500" y="{ya}" width="{xa+500}" height="{ysplit-ya}"/></clipPath><clipPath id="{k}ar"><rect x="{xb}" y="{ya}" width="900" height="{ysplit-ya}"/></clipPath></defs>'
    if sit is not None:
        return o+sit+f'<g clip-path="url(#{k}u)">{b}</g>'
    ph=walk; a=12*math.sin(ph); bob=-7*abs(math.cos(ph)); arm=7*math.sin(ph)
    o+=f'<g transform="translate(0,{bob:.1f})">'
    o+=f'<g transform="rotate({a:.1f} {hipL[0]:.1f} {hipL[1]:.1f})"><g clip-path="url(#{k}l)">{b}</g></g>'
    o+=f'<g transform="rotate({-a:.1f} {hipR[0]:.1f} {hipR[1]:.1f})"><g clip-path="url(#{k}r)">{b}</g></g>'
    o+=f'<g clip-path="url(#{k}u)">{b}</g>'
    if arm_swing:
        o+=f'<g transform="rotate({-arm:.1f} {shL[0]:.1f} {shL[1]:.1f})"><g clip-path="url(#{k}al)">{b}</g></g>'
        o+=f'<g transform="rotate({-arm:.1f} {shR[0]:.1f} {shR[1]:.1f})"><g clip-path="url(#{k}ar)">{b}</g></g>'
    return o+'</g>'
def seated_legs(pants=("#8A8E9A","#3A3E48","#6E727E"),shoe=("#F4F4F6","#8E96B0")):
    """pernas sentadas vistas de frente: coxas em escorço (topo iluminado), joelhos, canelas na sombra"""
    c,l,s=pants
    o=""
    for x0,x1,kx in ((146,199,168),(201,254,232)):
        cx=(x0+x1)/2
        # canela (atrás, na sombra da coxa)
        o+=f'<path d="M{kx-20} 640 L{kx+20} 640 L{kx+17} 770 L{kx-17} 770Z" fill="{s}" stroke="{l}" stroke-width="2.2" stroke-linejoin="round"/>'
        o+=f'<path d="M{kx-20} 640 L{kx+20} 640 L{kx+19} 668 L{kx-19} 668Z" fill="#000" opacity="0.22"/>'
        o+=f'<path d="M{kx-17} 752 L{kx+17} 752 L{kx+17} 772 L{kx-17} 772Z" fill="{s}" stroke="{l}" stroke-width="1.6"/>'
        o+=f'<path d="M{kx-24} 768 Q{kx-28} 796 {kx} 798 Q{kx+28} 796 {kx+24} 768Z" fill="{shoe[0]}" stroke="{shoe[1]}" stroke-width="2.2"/>'
        # coxa em escorço: topo claro + frente
        o+=f'<path d="M{x0} 546 L{x1} 546 Q{x1+6} 600 {kx+28} 630 Q{kx} 650 {kx-28} 630 Q{x0-6} 600 {x0} 546Z" fill="{c}" stroke="{l}" stroke-width="2.4" stroke-linejoin="round"/>'
        o+=f'<path d="M{x0+6} 552 L{x1-6} 552 Q{x1-2} 590 {kx+18} 612 Q{kx} 620 {kx-18} 612 Q{x0+2} 590 {x0+6} 552Z" fill="#FFFFFF" opacity="0.16"/>'
        o+=f'<ellipse cx="{kx}" cy="628" rx="26" ry="16" fill="{c}" stroke="{l}" stroke-width="2.2"/><path d="M{kx-14} 624 Q{kx} 618 {kx+14} 624" stroke="#FFFFFF" stroke-width="3" opacity="0.35" fill="none"/>'
    return o
def boy(age, expr="neutro", prop=None, blink=False, gaze=(0,0), walk=None, sit=False, arm_swing=None):
    kw=dict(gaze=gaze)
    if blink: kw["closed"]=True
    d,b,top,feet,hm=menino(age,expr,prop,**kw)
    (kx,ky)=AGES[age][0]
    if arm_swing is None: arm_swing=(prop is None)
    sitsvg=None
    if sit:
        sitsvg=seated_legs(); feet_s=792
        hm=hm*(feet_s-46)/(feet-46); feet=feet_s
    body=articulate(b,kx,ky,walk,arm_swing,sitsvg)
    return d,body,46 if prop!="guarda-chuva" else -120,feet,hm
# ---------- colocação na cena (usa a câmera 3D)
def place(body,x,z,hm,top_u,feet_u,cx_u=200,lift=0.0,shadow=True,rot=0,sx=1.0,op=1.0):
    ppm=C.ppm(z); sc=ppm*hm/(feet_u-top_u); fx,fy=C.p(x,lift,z); gx,gy=C.p(x,0,z)
    o=""
    if shadow: o+=f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{0.28*ppm:.0f}" ry="{0.05*ppm:.0f}" fill="#1A1A2A" opacity="{0.22*op:.2f}"/>'
    o+=f'<g opacity="{op:.2f}" transform="translate({fx:.1f},{fy:.1f}) rotate({rot:.2f}) scale({sc*sx:.4f},{sc:.4f}) translate({-cx_u},{-feet_u})">{body}</g>'
    return o
def item(svg,x,y,z,size_m,box=200,rot=0,pivot=(100,200),op=1.0,sx=1.0,sy=1.0):
    ppm=C.ppm(z); s=ppm*size_m/box; a=C.p(x,y,z)
    return (f'<g opacity="{op:.2f}" transform="translate({a[0]:.1f},{a[1]:.1f}) scale({s*sx:.4f},{s*sy:.4f}) translate({-pivot[0]},{-pivot[1]}) rotate({rot:.2f} {pivot[0]} {pivot[1]})">{svg}</g>')
# ---------- seres animados
def gato_svg(scared=False): return seres.gato(scared)
def vaso_svg(t=0.0):
    """t=0 viva, t=1 morta (troca gradual + pétalas caindo)"""
    if t<=0: return seres.vaso(False)
    if t>=1: return seres.vaso(True)
    o=f'<g opacity="{1-t:.2f}">{seres.vaso(False)}</g><g opacity="{t:.2f}">{seres.vaso(True)}</g>'
    random.seed(4)
    for i in range(10):
        st=i/12; lt=max(0,t-st)*2
        if lt<=0: continue
        x=random.uniform(60,140)+math.sin(lt*5+i)*10; y=40+lt*150
        o+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="3.5" transform="rotate({lt*200+i*30:.0f} {x:.1f} {y:.1f})" fill="{"#F8A0C8" if lt<0.5 else "#B8A8A8"}" stroke="#7A4A5A" stroke-width="1" opacity="{max(0,1-lt*0.6):.2f}"/>'
    return o
def planta_svg(t=0.0):
    if t<=0: return seres.planta(False)
    if t>=1: return seres.planta(True)
    o=f'<g opacity="{1-t:.2f}">{seres.planta(False)}</g><g opacity="{t:.2f}">{seres.planta(True)}</g>'
    random.seed(7)
    for i in range(6):
        lt=max(0,t-i/8)*2
        if lt<=0: continue
        x=random.uniform(60,140)+math.sin(lt*4+i)*14; y=90+lt*120
        o+=f'<path d="M{x-10} {y} Q{x} {y-8} {x+10} {y} Q{x} {y+4} {x-10} {y}Z" transform="rotate({lt*180+i*40:.0f} {x:.1f} {y:.1f})" fill="{"#5ABA5A" if lt<0.4 else "#8A7040"}" stroke="#3A3A10" stroke-width="1.2"/>'
    return o
def passaro_svg(state="ok",t=0.0):
    """ok / arrepio / asas / caido"""
    if state=="caido": 
        s=seres.passaro(True); return s.replace('<path d="M0 172 L200 172" fill="none" stroke="#6A8A5A" stroke-width="3"','<path d="M0 172 L200 172" fill="none" stroke="none" stroke-width="0"')
    o=seres.passaro(False)
    o=o.replace('M10 150 Q100 140 190 132','M300 150 Q300 140 300 132')  # galho fica no cenário
    o=o.split('<path d="M70 120')[0].split('M150 136 Q164 112')[0]
    body=seres.passaro(False)
    i=body.index('<path d="M70 120'); bird=body[i:]
    g=""
    if state in ("asas",):
        g+='<path d="M90 110 Q60 60 30 80 Q60 96 90 116Z M110 104 Q150 50 176 70 Q146 92 112 112Z" fill="#7AB8F0" stroke="#1A3A6A" stroke-width="2"/>'
    sc=1.0+(0.12*math.sin(t*60) if state=="arrepio" else 0)
    fluff=""
    if state=="arrepio":
        for a in range(12):
            ang=a*math.pi/6; fluff+=f'<path d="M{100+38*math.cos(ang):.0f} {106+30*math.sin(ang):.0f} l{6*math.cos(ang):.0f} {6*math.sin(ang):.0f}" stroke="#1A3A6A" stroke-width="2"/>'
    return f'<g transform="translate(100,110) scale({sc:.3f}) translate(-100,-110)">{g}{bird}{fluff}</g>'
def pena_svg():
    return '<path d="M100 60 Q124 80 104 140 Q84 80 100 60Z" fill="#A8C8E8" stroke="#2A3A5A" stroke-width="2"/><path d="M100 64 L104 150" stroke="#2A3A5A" stroke-width="1.6"/>'
def borboleta_svg(t=0.0, fall=0.0):
    """t: perda de cor/fechar asas; fall: queda"""
    s=seres.borboleta(False)
    flower_end=s.index('<path d="M100 96 Q') if '<path d="M100 96 Q' in s else len(s)
    flower=s[:flower_end]; bfly=s[flower_end:]
    k=uid(); sat=1-t
    sxw=1-0.75*t
    f=f'<filter id="{k}"><feColorMatrix type="saturate" values="{sat:.2f}"/></filter>'
    wilt=f'<g transform="rotate({t*18:.1f} 100 180)">{flower}</g>'
    return f'<defs>{f}</defs>{wilt}<g transform="translate(0,{fall*95:.1f}) rotate({fall*70:.1f} 100 92)"><g filter="url(#{k})" transform="translate(100,92) scale({sxw:.3f},1) translate(-100,-92)">{bfly}</g></g>'
# ---------- linha escura progressiva (mesmo aspecto nas 4 proteções)
def linha(p0,p1,prog,seed=2,w=3.0):
    random.seed(seed); n=24; pts=[]
    x0,y0=p0; x1,y1=p1
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        nx,ny=-(y1-y0),(x1-x0); L=math.hypot(nx,ny) or 1; nx/=L; ny/=L
        a=math.sin(t*math.pi*3)*26*(1-t*0.3)+random.uniform(-4,4)
        pts.append((x+nx*a,y+ny*a))
    m=max(2,int(n*prog)+1); pts=pts[:m]
    d="M"+f"{pts[0][0]:.1f} {pts[0][1]:.1f}"+"".join(f" L{x:.1f} {y:.1f}" for x,y in pts[1:])
    o=f'<path d="{d}" stroke="#0A0410" stroke-width="{w+4}" fill="none" opacity="0.22" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="#14061A" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    hx,hy=pts[-1]
    o+=f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{w*1.8:.1f}" fill="#14061A" opacity="0.8"/>'
    for i in range(0,len(pts),3):
        x,y=pts[i]; o+=f'<circle cx="{x+random.uniform(-10,10):.1f}" cy="{y+random.uniform(-10,10):.1f}" r="{random.uniform(1,2.4):.1f}" fill="#14061A" opacity="0.6"/>'
    return o
def particulas(cx,cy,r,n,t,seed=1,col="#FFF6C8"):
    random.seed(seed); o=""
    for i in range(n):
        a=random.uniform(0,6.28); rr=random.uniform(0.2,1)*r; sp=random.uniform(0.3,1)
        x=cx+math.cos(a+t*sp*0.6)*rr; y=cy+math.sin(a)*rr*0.7-t*40*sp
        s=random.uniform(2,5); op=0.5+0.5*math.sin(t*4+i)
        o+=f'<path d="M{x:.1f} {y-s*2:.1f} L{x+s*0.5:.1f} {y-s*0.5:.1f} L{x+s*2:.1f} {y:.1f} L{x+s*0.5:.1f} {y+s*0.5:.1f} L{x:.1f} {y+s*2:.1f} L{x-s*0.5:.1f} {y+s*0.5:.1f} L{x-s*2:.1f} {y:.1f} L{x-s*0.5:.1f} {y-s*0.5:.1f}Z" fill="{col}" opacity="{op:.2f}"/>'
    return o
def distorcao(cx,cy,r,t):
    o=""
    for i in range(3):
        rr=r*(0.6+0.25*i+0.08*math.sin(t*12+i))
        o+=f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rr:.0f}" ry="{rr*1.1:.0f}" fill="none" stroke="#E6FAFF" stroke-width="2" opacity="{0.35-0.08*i:.2f}" stroke-dasharray="8 12" transform="rotate({t*40*(1 if i%2 else -1):.0f} {cx:.0f} {cy:.0f})"/>'
    return o
