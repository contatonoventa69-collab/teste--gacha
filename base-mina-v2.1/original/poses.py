"""Poses de braço com objeto: camadas palma -> objeto -> dedos (regra da pesquisa)."""
import math, sys
sys.path.insert(0,"/home/claude/andar/estilo/v2")
from chars import P, mirror
def limb(p0,p1,w,fill,line,lw=2.2):
    d=f"M{p0[0]:.1f} {p0[1]:.1f} L{p1[0]:.1f} {p1[1]:.1f}"
    return (f'<path d="{d}" stroke="{line}" stroke-width="{w+2*lw:.1f}" stroke-linecap="round" fill="none"/>'
            f'<path d="{d}" stroke="{fill}" stroke-width="{w:.1f}" stroke-linecap="round" fill="none"/>')
def cuff(p0,p1,w,fill,line,L=14):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; n=math.hypot(dx,dy); ux,uy=dx/n,dy/n
    a=(p1[0]-ux*L,p1[1]-uy*L); b=(p1[0]-ux*2,p1[1]-uy*2)
    return limb(a,b,w+3,fill,line)
def default_arm(C,side):
    """braço solto ao lado do corpo (igual ao padrão), side -1 = esquerda da imagem"""
    armL="M150 372 C136 376 128 392 126 410 C122 440 120 470 120 500 L142 502 C142 472 146 444 150 420Z"
    cuffL="M119 496 L143 498 L143 512 L118 510Z"
    handL="M121 510 C116 522 115 536 118 548 C120 556 124 561 129 561 C134 561 137 556 138 550 C140 540 141 528 142 512Z"
    f=(lambda d:d) if side<0 else mirror
    a,al,ash=C["sleeve"]; cu,cul=C["cuff"]
    o=P(f(armL),a,al)+P(f(cuffL),cu,cul)+P(f(handL),C["sk"],C["skL"])
    o+=f'<path d="{f("M138 516 C131 522 130 532 134 540")}" stroke="{C["skL"]}" stroke-width="1.8" fill="none"/>'
    return o
def fist(cx,cy,C,s=1.0,front_only=False,ang=0):
    """punho fechado em volta de um cabo vertical. front_only=True desenha só os dedos (vão por cima do cabo)"""
    SK,SKL,SKS=C["sk"],C["skL"],C["skS"]
    g=f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({ang}) scale({s})">'
    if not front_only:
        g+=P("M-16 -14 C-20 -2 -18 12 -10 16 L12 16 C18 10 18 -8 12 -16 C4 -20 -10 -20 -16 -14Z",SKS,SKL,2)
    else:
        for i,yy in enumerate((-12,-4,4,12)):
            g+=P(f"M-15 {yy-4} Q-17 {yy} -15 {yy+4} L4 {yy+4} Q8 {yy} 4 {yy-4}Z",SK,SKL,1.8)
        g+=P("M-2 -16 Q10 -20 16 -12 Q16 -4 8 -2 Q2 -8 -2 -16Z",SK,SKL,1.8)
    return g+'</g>'
def umbrella_pose(umb_col=("#3A8AE0","#14306A","#2A6AC0")):
    sh_=(248,384); el=(288,446); wr=(294,398); hand=(295,384)
    def back(C): return default_arm(C,-1)
    def front(C):
        a,al,ash=C["sleeve"]; cu,cul=C["cuff"]
        o=limb(sh_,el,22,a,al)+limb(el,wr,20,a,al)+cuff(el,wr,20,cu,cul)
        o+=fist(hand[0],hand[1],C,1.0,False)
        return o
    def mid(C):
        kx,ky=C.get("body_s",(1,1))
        T=lambda p:(200+(p[0]-200)*kx,340+(p[1]-340)*ky)
        h=T(hand); top=(236,-120)
        o=f'<path d="M{h[0]:.1f} {h[1]+22:.1f} L{top[0]} {top[1]}" stroke="#2A1A10" stroke-width="8" stroke-linecap="round"/><path d="M{h[0]:.1f} {h[1]+22:.1f} L{top[0]} {top[1]}" stroke="#7A5232" stroke-width="5" stroke-linecap="round"/>'
        o+=f'<path d="M{h[0]+1:.1f} {h[1]+20:.1f} Q{h[0]+2:.1f} {h[1]+44:.1f} {h[0]-14:.1f} {h[1]+42:.1f}" stroke="#2A1A10" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M{h[0]+1:.1f} {h[1]+20:.1f} Q{h[0]+2:.1f} {h[1]+44:.1f} {h[0]-14:.1f} {h[1]+42:.1f}" stroke="#7A5232" stroke-width="5" fill="none" stroke-linecap="round"/>'
        o+=fist(h[0],h[1],C,kx,True)
        return o
    def canopy():
        c,l,s=umb_col; cx,by=228,26; W2=196; Ht=140
        d=(f"M{cx-W2} {by} Q{cx-W2+10} {by-Ht} {cx} {by-Ht-6} Q{cx+W2-10} {by-Ht} {cx+W2} {by} "
           f"Q{cx+W2*0.75} {by-22} {cx+W2/2} {by} Q{cx+W2/4} {by-22} {cx} {by} Q{cx-W2/4} {by-22} {cx-W2/2} {by} Q{cx-W2*0.75} {by-22} {cx-W2} {by}Z")
        o=P(d,c,l,2.6)
        o+=f'<path d="M{cx} {by-Ht-6} Q{cx-60} {by-80} {cx-W2/2} {by} M{cx} {by-Ht-6} Q{cx+60} {by-80} {cx+W2/2} {by} M{cx} {by-Ht-6} L{cx} {by}" stroke="{l}" stroke-width="1.8" fill="none" opacity="0.8"/>'
        o+=f'<path d="M{cx-W2+30} {by-40} Q{cx-W2+50} {by-Ht+20} {cx-60} {by-Ht+4}" stroke="#E8F4FF" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>'
        o+=f'<path d="M{cx} {by-Ht-6} L{cx} {by-Ht-22}" stroke="{l}" stroke-width="4"/>'
        for x in (cx-W2,cx-W2/2,cx,cx+W2/2,cx+W2): o+=f'<circle cx="{x}" cy="{by}" r="3" fill="{l}"/>'
        return o
    return dict(back=back,front=front,mid=mid,canopy=canopy)
def books_pose():
    shL,elL=(152,384),(138,450); shR,elR=(248,384),(262,452)
    def back(C):
        a,al,ash=C["sleeve"]
        return limb(shL,elL,22,a,al)+limb(shR,elR,22,a,al)
    def front(C):
        a,al,ash=C["sleeve"]; cu,cul=C["cuff"]; SK,SKL=C["sk"],C["skL"]
        o=""
        # mão esquerda espalmada por baixo da pilha
        o+=limb(elL,(176,488),19,a,al)+cuff(elL,(176,488),19,cu,cul)
        o+=P("M168 478 C182 482 206 486 220 490 C226 492 226 500 218 500 C200 500 178 498 166 494 C160 490 162 480 168 478Z",SK,SKL,2)
        # pilha de livros (contra o peito)
        bk=[("#E0474C","#6A0A14",404,426,-3),("#3A9AD8","#14365A",426,448,1),("#F0C040","#6A4A08",448,470,-2),("#3ACC8A","#145A30",470,490,1)]
        o+='<g transform="rotate(-4 200 450)">'
        for c,l,y0,y1,dx in bk:
            o+=P(f"M{150+dx} {y0} L{252+dx} {y0} L{252+dx} {y1} L{150+dx} {y1}Z",c,l,2)
            o+=f'<path d="M{156+dx} {y0+5} L{246+dx} {y0+5}" stroke="#FFF8EC" stroke-width="1.6" opacity="0.6"/><path d="M{246+dx} {y0} L{246+dx} {y1}" stroke="{l}" stroke-width="1.4" opacity="0.6"/>'
        o+='</g>'
        # antebraço direito cruzando a frente da pilha + dedos abraçando a lateral esquerda
        o+=limb(elR,(170,466),19,a,al)+cuff(elR,(170,466),19,cu,cul)
        o+=P("M172 456 C162 452 148 454 146 462 C144 470 150 478 160 478 C168 478 176 474 176 466Z",SK,SKL,2)
        for yy in (456,463,470):
            o+=P(f"M150 {yy} Q142 {yy+3} 146 {yy+7} L152 {yy+7}Z",SK,SKL,1.6)
        # pontas dos dedos da mão de baixo aparecendo na frente
        for xx in (196,206,215):
            o+=P(f"M{xx} 486 Q{xx+4} 480 {xx+8} 486 L{xx+8} 492 L{xx} 492Z",SK,SKL,1.6)
        return o
    return dict(back=back,front=front)
def ball_pose(col=("#F04A4A","#6A0A10")):
    shL,elL=(152,384),(136,448); shR,elR=(248,384),(264,448)
    def back(C):
        a,al,ash=C["sleeve"]
        return limb(shL,elL,22,a,al)+limb(shR,elR,22,a,al)
    def front(C):
        a,al,ash=C["sleeve"]; cu,cul=C["cuff"]; SK,SKL=C["sk"],C["skL"]
        o=limb(elL,(166,470),19,a,al)+limb(elR,(234,470),19,a,al)+cuff(elL,(166,470),19,cu,cul)+cuff(elR,(234,470),19,cu,cul)
        o+=P("M156 470 C152 486 160 500 170 500 C176 500 178 490 176 478 C176 470 166 464 156 470Z",C["skS"],SKL,2)
        o+=P("M244 470 C248 486 240 500 230 500 C224 500 222 490 224 478 C224 470 234 464 244 470Z",C["skS"],SKL,2)
        c,l=col
        o+=f'<circle cx="200" cy="482" r="36" fill="{c}" stroke="{l}" stroke-width="2.6"/><path d="M164 482 Q200 462 236 482 M200 446 Q186 482 200 518" stroke="#FFF8EC" stroke-width="7" fill="none"/><path d="M178 458 Q188 450 200 450" stroke="#FFF8EC" stroke-width="4" fill="none" opacity="0.6"/>'
        for xx,sd in ((172,1),(228,-1)):
            for yy in (470,480,490):
                o+=P(f"M{xx} {yy} Q{xx+sd*10} {yy+2} {xx+sd*12} {yy+6} L{xx} {yy+7}Z",SK,SKL,1.6)
        return o
    return dict(back=back,front=front)
