"""Motor 3D simples para cenários no traço Mina v2 (medidas em metros)."""
import math
W,H=1080,1920
class Cam:
    def __init__(s,f=1100,hy=940,ch=1.2,cx=540): s.f,s.hy,s.ch,s.cx=f,hy,ch,cx; s.camx=0.0; s.camz=0.0
    def zz(s,z): return max(0.25,z-s.camz)
    def p(s,x,y,z): zz=s.zz(z); return (s.cx+s.f*(x-s.camx)/zz, s.hy-s.f*(y-s.ch)/zz)
    def lw(s,z,base=3.4): return max(1.3, min(6.0, base*(s.f/s.zz(z))/450))
    def ppm(s,z): return s.f/s.zz(z)
    def reset(s): s.f,s.hy,s.ch,s.cx,s.camx,s.camz=1100,940,1.2,540,0.0,0.0
C=Cam()
_n=[0]
def uid(): _n[0]+=1; return f"e{_n[0]}"
def path(pts): return "M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+"Z"
def P(d,f,l,w=3,extra=""): return f'<path d="{d}" fill="{f}" stroke="{l}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def face(pts3,f,l,w=None,extra=""):
    z=sum(p[2] for p in pts3)/len(pts3)
    return P(path([C.p(*p) for p in pts3]),f,l,w if w is not None else C.lw(z),extra)
def line3(a,b,col,w=None,extra=""):
    pa,pb=C.p(*a),C.p(*b); z=(a[2]+b[2])/2
    return f'<path d="M{pa[0]:.1f} {pa[1]:.1f} L{pb[0]:.1f} {pb[1]:.1f}" stroke="{col}" stroke-width="{(w if w else C.lw(z)*0.6):.2f}" stroke-linecap="round" {extra}/>'
def box(x0,x1,y0,y1,z0,z1,top,front,side,line,bottom=None,back_front=False):
    o=[]
    if y1<C.ch: o.append(face([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],top,line))
    elif bottom and y0>C.ch: o.append(face([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],bottom,line))
    if x1<C.camx: o.append(face([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],side,line))
    if x0>C.camx: o.append(face([(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)],side,line))
    o.append(face([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],front,line))
    if HL and (x1-x0)>0.1 and (y1-y0)>0.025:
        e=min(0.02,(y1-y0)*0.25); w=C.lw(z0)*0.75
        if y1<C.ch: o.append(line3((x0+e,y1-e*0.6,z0),(x1-e,y1-e*0.6,z0),"#FFFFFF",w,'opacity="0.55"'))
        if x0>C.camx: o.append(line3((x0,y1-e,z0+0.01),(x0,y0+e,z0+0.01),"#FFFFFF",w,'opacity="0.35"'))
        if x1<C.camx: o.append(line3((x1,y1-e,z0+0.01),(x1,y0+e,z0+0.01),"#FFFFFF",w,'opacity="0.35"'))
        if y0<0.02 and (y1-y0)>0.15:
            k=uid(); pa=[C.p(x0,y0,z0),C.p(x1,y0,z0),C.p(x1,y0+min(0.12,(y1-y0)*0.3),z0),C.p(x0,y0+min(0.12,(y1-y0)*0.3),z0)]
            o.append(f'<linearGradient id="{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient><path d="{path(pa)}" fill="url(#{k})"/>')
    return "".join(o)
HL=True
def panel_front(x0,x1,y0,y1,z,fill,line,knob=None):
    """painel em relevo numa face virada para a câmera (plano z)"""
    o=face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],fill,line,C.lw(z)*0.7)
    o+=line3((x0,y1,z),(x1,y1,z),"#000",C.lw(z)*0.9,'opacity="0.25"')+line3((x0,y0,z),(x0,y1,z),"#000",C.lw(z)*0.9,'opacity="0.25"')
    o+=line3((x0,y0,z),(x1,y0,z),"#FFFFFF",C.lw(z)*0.8,'opacity="0.45"')+line3((x1,y0,z),(x1,y1,z),"#FFFFFF",C.lw(z)*0.8,'opacity="0.45"')
    if knob:
        kx,ky,col=knob; a=C.p(kx,ky,z); r=C.ppm(z)*0.018
        o+=f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r:.1f}" fill="{col}" stroke="#3A2A10" stroke-width="1.2"/><circle cx="{a[0]-r*0.3:.1f}" cy="{a[1]-r*0.3:.1f}" r="{r*0.35:.1f}" fill="#FFF" opacity="0.8"/>'
    return o
def panel_side(x,y0,y1,z0,z1,fill,line,knob=None):
    o=face([(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)],fill,line,C.lw(z0)*0.7)
    o+=line3((x,y1,z0),(x,y1,z1),"#000",C.lw(z0)*0.9,'opacity="0.25"')+line3((x,y0,z0),(x,y0,z1),"#FFFFFF",C.lw(z0)*0.8,'opacity="0.45"')
    if knob:
        ky,kz,col=knob; a=C.p(x,ky,kz); r=C.ppm(kz)*0.018
        o+=f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r:.1f}" fill="{col}" stroke="#3A2A10" stroke-width="1.2"/><circle cx="{a[0]-r*0.3:.1f}" cy="{a[1]-r*0.3:.1f}" r="{r*0.35:.1f}" fill="#FFF" opacity="0.8"/>'
    return o
def grain_front(x0,x1,y0,y1,z,col,n=5,seed=1):
    import random; random.seed(seed); o=""
    for i in range(n):
        y=y0+(y1-y0)*(i+0.5)/n; pts=[]
        for j in range(9):
            x=x0+(x1-x0)*j/8; pts.append(C.p(x,y+0.008*math.sin(j*1.3+random.random()*3),z))
        o+='<path d="M'+" L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+f'" stroke="{col}" stroke-width="{C.lw(z)*0.4:.2f}" fill="none" opacity="0.35"/>'
    return o
def grain_side(x,y0,y1,z0,z1,col,n=5,seed=1):
    import random; random.seed(seed); o=""
    for i in range(n):
        y=y0+(y1-y0)*(i+0.5)/n; pts=[]
        for j in range(9):
            z=z0+(z1-z0)*j/8; pts.append(C.p(x,y+0.008*math.sin(j*1.3+random.random()*3),z))
        o+='<path d="M'+" L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+f'" stroke="{col}" stroke-width="{C.lw(z0)*0.4:.2f}" fill="none" opacity="0.35"/>'
    return o
def blob(cx,cy,z,rx,ry,fill,line,wob=0.12,n=18,seed=1,ang=0):
    """forma orgânica (travesseiro, pelúcia, pedra) no plano z"""
    import random; random.seed(seed); pts=[]
    for i in range(n):
        t=i*2*math.pi/n; r=1+random.uniform(-wob,wob)
        pts.append(C.p(cx+rx*r*math.cos(t),cy+ry*r*math.sin(t),z))
    d="M"+f"{(pts[0][0]+pts[1][0])/2:.1f} {(pts[0][1]+pts[1][1])/2:.1f}"
    for i in range(1,n+1):
        a=pts[i%n]; b=pts[(i+1)%n]; d+=f" Q{a[0]:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}"
    return P(d+"Z",fill,line,C.lw(z))
def shadow(x0,x1,z0,z1,op=0.35,blur=None,col="#000"):
    k=uid(); zc=(z0+z1)/2; b=blur if blur else max(2,C.ppm(zc)*0.06)
    pts=[C.p(x0,0,z0),C.p(x1,0,z0),C.p(x1,0,z1),C.p(x0,0,z1)]
    return f'<filter id="{k}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{b:.1f}"/></filter><path d="{path(pts)}" fill="{col}" opacity="{op}" filter="url(#{k})"/>'
def lg(i,stops,v=True):
    a='x1="0" y1="0" x2="0" y2="1"' if v else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{i}" {a}>'+"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
def rg(i,c,op=0.8,mid=None):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/>'+(f'<stop offset="0.4" stop-color="{c}" stop-opacity="{mid}"/>' if mid else "")+f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
def glow(x,y,z,r,gid): 
    sx,sy=C.p(x,y,z); R=C.ppm(z)*r; return f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R:.1f}" fill="url(#{gid})"/>'
def room(hw,depth,hgt,cols,line):
    """paredes de uma sala: hw = meia largura, depth = z da parede do fundo"""
    zn=0.5
    o=[]
    o.append(face([(-hw,hgt,zn),(hw,hgt,zn),(hw,hgt,depth),(-hw,hgt,depth)],cols["ceil"],line))
    o.append(face([(-hw,0,zn),(hw,0,zn),(hw,0,depth),(-hw,0,depth)],cols["floor"],line))
    o.append(face([(-hw,0,zn),(-hw,hgt,zn),(-hw,hgt,depth),(-hw,0,depth)],cols["left"],line))
    o.append(face([(hw,0,zn),(hw,hgt,zn),(hw,hgt,depth),(hw,0,depth)],cols["right"],line))
    o.append(face([(-hw,0,depth),(hw,0,depth),(hw,hgt,depth),(-hw,hgt,depth)],cols["back"],line))
    return "".join(o)
def ao_corner(hw,depth,hgt,op=0.3):
    """escurecimento suave nos cantos parede/chão"""
    k=uid(); o=f'<filter id="{k}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter><g filter="url(#{k})" opacity="{op}">'
    for a,b in (((-hw,0,0.5),(-hw,0,depth)),((hw,0,0.5),(hw,0,depth)),((-hw,0,depth),(hw,0,depth))):
        pa,pb=C.p(*a),C.p(*b); o+=f'<path d="M{pa[0]:.0f} {pa[1]:.0f} L{pb[0]:.0f} {pb[1]:.0f}" stroke="#000" stroke-width="40"/>'
    return o+'</g>'
def cyl(x,z,r,y0,y1,fill,line,shade=None):
    a=C.p(x-r,y0,z); b=C.p(x+r,y0,z); c=C.p(x+r,y1,z); d=C.p(x-r,y1,z)
    rr=(b[0]-a[0])/2; ry=rr*0.25
    o=P(f"M{a[0]:.1f} {a[1]:.1f} L{d[0]:.1f} {d[1]:.1f} L{c[0]:.1f} {c[1]:.1f} L{b[0]:.1f} {b[1]:.1f} A{rr:.1f} {ry:.1f} 0 0 1 {a[0]:.1f} {a[1]:.1f}Z",fill,line,C.lw(z))
    if shade: o+=f'<path d="M{a[0]+rr*1.3:.1f} {a[1]:.1f} L{d[0]+rr*1.3:.1f} {d[1]:.1f} L{c[0]:.1f} {c[1]:.1f} L{b[0]:.1f} {b[1]:.1f}Z" fill="{shade}" opacity="0.55"/>'
    return o
def fin(defs,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>'
