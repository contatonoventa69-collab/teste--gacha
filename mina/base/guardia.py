import sys, math
sys.path.insert(0,"/home/claude/andar/estilo/v2")
from chars import P, clip, sh, mirror, uid, char, lock_curve
from tribos import FTORSO
BACK=("M80 150 C72 80 130 34 200 34 C270 34 328 80 320 150 C334 260 350 400 344 600 Q330 630 312 608 Q300 636 280 612 Q262 636 244 614 "
      "L156 614 Q138 636 120 612 Q100 636 88 608 Q70 630 56 600 C50 400 66 260 80 150Z")
PTS=[(100,236),(116,196),(132,220),(150,166),(170,202),(192,128),(208,128),(230,202),(250,166),(268,220),(284,196),(300,236)]
FRONT=("M322 340 C330 250 334 150 300 96 C270 50 230 38 200 38 C170 38 130 50 100 96 C66 150 70 250 78 340 L94 440 Q88 320 100 236 "
       +lock_curve(PTS)+"Q312 320 306 440 Z")
def wing(col,line,dark=False):
    # asa direita da imagem; espelhada para a esquerda
    base=(236,396)
    if not dark:
        d=("M236 392 C270 330 330 250 420 170 C430 200 428 230 414 252 C430 262 432 288 410 304 C426 316 424 344 398 356 "
           "C412 370 404 396 378 402 C388 418 374 440 350 438 C356 456 336 470 316 462 C312 488 290 500 272 486 C262 470 252 440 244 420Z")
        rows=["M262 380 Q330 300 410 196","M260 410 Q330 340 404 262","M262 436 Q320 390 392 320","M268 458 Q310 430 368 390"]
    else:
        d=("M236 392 C266 326 330 240 430 160 L414 236 L444 228 L404 300 L432 302 L384 352 L406 366 L350 404 L364 424 L318 440 L326 466 L284 470 L276 494 C262 470 252 440 244 420Z")
        rows=["M260 386 L404 200","M262 416 L394 276","M266 440 L372 340"]
    o=P(d,col,line,2.4)+"".join(f'<path d="{r}" stroke="{line}" stroke-width="1.6" fill="none" opacity="0.6"/>' for r in rows)
    return o+P(mirror(d),col,line,2.4)+"".join(f'<path d="{mirror(r)}" stroke="{line}" stroke-width="1.6" fill="none" opacity="0.6"/>' for r in rows)
def dress(main,line,shade,trim,trim_l):
    def upper():
        o=P(FTORSO,main,line)+clip(FTORSO,sh("M130 360 L166 360 L170 500 L130 500Z",shade))
        o+=P("M172 362 L200 404 L228 362","none",trim,3)
        o+=P("M152 466 Q200 478 248 466 L250 482 Q200 494 150 482Z",trim,trim_l,1.8)
        o+=f'<circle cx="200" cy="476" r="6" fill="{trim_l}"/><circle cx="200" cy="476" r="3" fill="#FFFFFF" opacity="0.8"/>'
        return o
    def lower():
        sk=("M152 480 L248 480 C268 560 290 660 304 770 Q286 786 266 776 Q248 792 228 780 Q210 794 200 782 Q190 794 172 780 Q152 792 134 776 Q114 786 96 770 C110 660 132 560 152 480Z")
        o=P(sk,main,line)+clip(sk,sh("M90 470 L160 470 L130 800 L90 800Z",shade)+f'<path d="M200 490 Q190 640 176 780 M220 490 Q236 640 252 780 M178 490 Q160 640 138 778" stroke="{line}" stroke-width="1.4" fill="none" opacity="0.5"/>')
        o+='<path d="M98 768 Q116 782 134 774 Q152 788 172 778 Q190 790 200 780 Q210 790 228 778 Q248 788 266 774 Q286 782 302 768" stroke="'+trim+'" stroke-width="4" fill="none"/>'
        return o
    return upper,lower
def guardia(forma="anja", expr="normal", wing_s=1.0, **kw):
    demon=(forma=="demonio")
    k=uid()
    if not demon:
        up,lo=dress("#FFFFFF","#A8A0C0","#E4E0F0","#E8C060","#A07A20")
        C=dict(sk="#FDEEE6",skL="#C8A0A0",skS="#EED6D4",hairL="#B89A5A",hairS="#E8D49A",hairg=("#FFFDF4","#E8C880","#FFF2D0"),
               irisg=("#6A4008","#E0A838","#FFF4C8"),iris=("#5A3404",),blush="#F4A8B8",browc="#B89A5A",lash_t=1.15,flick=0.9,lashc="#6A4A2A",
               mouth='<path d="M186 310 Q200 322 214 310" stroke="#C06070" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
               behind=[f'<radialGradient id="{k}a"><stop offset="0" stop-color="#FFF6D0" stop-opacity="0.9"/><stop offset="1" stop-color="#FFF6D0" stop-opacity="0"/></radialGradient><ellipse cx="200" cy="380" rx="300" ry="420" fill="url(#{k}a)"/>',wing("#FFFFFF","#A8B0D0")],
               top_extra=[f'<ellipse cx="200" cy="22" rx="70" ry="14" fill="none" stroke="#FFE070" stroke-width="7"/><ellipse cx="200" cy="22" rx="70" ry="14" fill="none" stroke="#FFFFFF" stroke-width="2"/>'],
               shine='<path d="M118 92 Q150 66 190 64 L186 76 Q154 80 126 100Z M210 64 Q250 66 282 92 L274 100 Q246 80 214 76Z" fill="#FFFFFF" opacity="0.8"/>')
        sleeve=("#FFFFFF","#A8A0C0","#E4E0F0"); cuff=("#E8C060","#A07A20")
    else:
        up,lo=dress("#1E1620","#060306","#0E0A10","#B8202E","#5A0A10")
        C=dict(sk="#E8D6DA",skL="#8A6A74",skS="#C8B0BA",hairL="#0A0408",hairS="#1A0E18",hairg=("#4A3A52","#140A16","#2A1A30"),
               irisg=("#3A0000","#FF2A2A","#FFD08A"),iris=("#2A0000",),sclera="#1A0A10",pup=0.55,pupc="#000000",blush="#A05070",browc="#1A0A12",lash_t=1.3,flick=1.2,lashc="#0A0206",
               brow_tilt=-3,
               mouth=('<path d="M176 304 Q200 334 224 304 Q200 318 176 304Z" fill="#3A0610" stroke="#1A0206" stroke-width="2.2"/>'
                      '<path d="M186 309 L190 320 L194 311 M206 311 L210 320 L214 309" fill="#FFFFFF" stroke="#8A8A96" stroke-width="1"/>'),
               behind=[f'<radialGradient id="{k}a"><stop offset="0" stop-color="#8A0A1A" stop-opacity="0.6"/><stop offset="1" stop-color="#8A0A1A" stop-opacity="0"/></radialGradient><ellipse cx="200" cy="380" rx="300" ry="420" fill="url(#{k}a)"/>',wing("#1A1420","#000000",True)],
               top_extra=['<path d="M142 62 Q126 30 136 6 Q148 36 162 52Z M258 62 Q274 30 264 6 Q252 36 238 52Z" fill="#1A1014" stroke="#000" stroke-width="2"/>',
                          '<path d="M134 24 Q160 8 196 10 M212 12 L232 14 M246 18 Q262 22 268 28" stroke="#5A0A10" stroke-width="6" fill="none"/>'],
               shine='<path d="M118 92 Q150 66 190 64 L186 76 Q154 80 126 100Z M210 64 Q250 66 282 92 L274 100 Q246 80 214 76Z" fill="#8A6AA0" opacity="0.45"/>')
        sleeve=("#1E1620","#060306","#0E0A10"); cuff=("#B8202E","#5A0A10")
    if expr=="terna" and not demon: C.update(lid=6,brow_tilt=-5,brow_dy=-3,mouth='<path d="M185 308 Q200 323 215 308" stroke="#C06070" stroke-width="2.6" fill="none" stroke-linecap="round"/>',blush="#F48AA8")
    if expr=="largo": C["mouth"]='<path d="M170 302 Q200 336 230 302 Q200 318 170 302Z" fill="#6A1A2A" stroke="#3A0610" stroke-width="2"/>'
    if expr=="distorcido": C.update(pup=0.35,iris_s=0.8,mouth='<path d="M166 300 Q200 340 234 300 Q200 318 166 300Z" fill="#4A0A1A" stroke="#2A0208" stroke-width="2"/>')
    C.update(back=BACK,back_bot=600,front=FRONT,legs="pants",shoes=lambda:"",upper=up,lower=lo,sleeve=sleeve,cuff=cuff)
    if wing_s!=1.0:
        C["behind"]=[C["behind"][0],f'<g transform="translate(200,400) scale({wing_s},{0.85+0.15*wing_s}) translate(-200,-400)">'+C["behind"][1]+'</g>']
    C.update(kw)
    return char(C)
def silhueta():
    d,b=guardia("anja")
    k=uid()
    f=(f'<filter id="{k}"><feColorMatrix type="matrix" values="0 0 0 0 0.85  0 0 0 0 0.95  0 0 0 0 1  0 0 0 0.35 0"/><feGaussianBlur stdDeviation="3"/></filter>')
    return d+f, f'<g filter="url(#{k})">{b}</g>'
def mao(scale=1.0):
    """mão feminina translúcida, aberta, dedos levemente curvos (coordenadas ~ 0..300)"""
    k=uid()
    hand=("M60 300 C70 250 80 220 96 196 C88 160 72 120 70 92 C68 78 86 74 92 88 C102 116 114 150 122 176 "
          "C122 130 118 80 120 46 C121 30 140 30 142 46 C146 84 146 132 148 170 "
          "C154 128 162 84 170 56 C174 42 192 46 190 62 C184 104 176 146 172 184 "
          "C184 150 198 116 212 96 C220 84 236 92 230 106 C216 140 204 180 196 214 "
          "C214 204 234 200 250 206 C262 212 258 226 246 228 C226 234 210 246 196 266 C180 290 168 320 150 340 C120 360 80 350 60 300Z")
    o=(f'<defs><radialGradient id="{k}g"><stop offset="0" stop-color="#CFF4FF" stop-opacity="0.9"/><stop offset="1" stop-color="#CFF4FF" stop-opacity="0"/></radialGradient>'
       f'<linearGradient id="{k}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#BFE8FF" stop-opacity="0.12"/></linearGradient>'
       f'<filter id="{k}b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter></defs>')
    o+=f'<g transform="scale({scale})">'
    o+=f'<ellipse cx="160" cy="190" rx="170" ry="190" fill="url(#{k}g)" opacity="0.5"/>'
    for r in (140,175,210): o+=f'<ellipse cx="160" cy="190" rx="{r}" ry="{r*1.1}" fill="none" stroke="#DFF6FF" stroke-width="1.4" opacity="0.25" stroke-dasharray="6 10"/>'
    o+=f'<path d="{hand}" fill="none" stroke="#9FE4FF" stroke-width="10" filter="url(#{k}b)" opacity="0.9"/>'
    o+=f'<path d="{hand}" fill="url(#{k}f)" stroke="#F2FCFF" stroke-width="2.6" stroke-linejoin="round"/>'
    o+='<path d="M128 280 Q150 250 170 246 M118 230 Q130 214 146 210" stroke="#F2FCFF" stroke-width="1.4" fill="none" opacity="0.6"/>'
    for (x,y) in ((80,94),(131,52),(181,64),(222,100)): o+=f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#FFFFFF" opacity="0.7"/>'
    import random; random.seed(3)
    for _ in range(16):
        x=random.uniform(30,300); y=random.uniform(20,360); r=random.uniform(1.5,3.5)
        o+=f'<path d="M{x} {y-r*2} L{x+r*0.5} {y-r*0.5} L{x+r*2} {y} L{x+r*0.5} {y+r*0.5} L{x} {y+r*2} L{x-r*0.5} {y+r*0.5} L{x-r*2} {y} L{x-r*0.5} {y-r*0.5}Z" fill="#FFFFFF" opacity="0.8"/>'
    o+='</g>'
    return o
def linha_escura(x0,y0,x1,y1,seed=2,w=2.2):
    import random; random.seed(seed); pts=[]
    n=14
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        nx,ny=-(y1-y0),(x1-x0); L=math.hypot(nx,ny); nx/=L; ny/=L
        a=math.sin(t*math.pi*3)*18*(1-t*0.3)+random.uniform(-4,4)
        pts.append((x+nx*a,y+ny*a))
    d="M"+" ".join(f"{x:.1f} {y:.1f}" for x,y in pts[:1])+"".join(f" Q{pts[i][0]:.1f} {pts[i][1]:.1f} {(pts[i][0]+pts[i+1][0])/2:.1f} {(pts[i][1]+pts[i+1][1])/2:.1f}" for i in range(1,n))
    o=f'<path d="{d}" stroke="#0A0410" stroke-width="{w+2}" fill="none" opacity="0.25" stroke-linecap="round"/><path d="{d}" stroke="#14061A" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    for i in range(10):
        t=random.random(); x=x0+(x1-x0)*t+random.uniform(-14,14); y=y0+(y1-y0)*t+random.uniform(-14,14)
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(1,2.4):.1f}" fill="#14061A" opacity="0.7"/>'
    return o

def _glowpath(d,k,w=2.6):
    return (f'<path d="{d}" fill="none" stroke="#9FE4FF" stroke-width="10" filter="url(#{k}b)" opacity="0.9"/>'
            f'<path d="{d}" fill="url(#{k}f)" stroke="#F2FCFF" stroke-width="{w}" stroke-linejoin="round"/>')
def _defs(k):
    return (f'<defs><radialGradient id="{k}g"><stop offset="0" stop-color="#CFF4FF" stop-opacity="0.9"/><stop offset="1" stop-color="#CFF4FF" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{k}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.5"/><stop offset="1" stop-color="#BFE8FF" stop-opacity="0.15"/></linearGradient>'
            f'<filter id="{k}b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter></defs>')
def mao_punho(tecido="#F08A2A", tecido_l="#6A2A08"):
    """mão translúcida fechada agarrando tecido (mochila/camiseta) — caixa 300x300"""
    k=uid(); o=_defs(k)
    o+=f'<ellipse cx="150" cy="150" rx="150" ry="150" fill="url(#{k}g)" opacity="0.45"/>'
    # tecido repuxado saindo do punho (dobras em V)
    o+=f'<path d="M40 300 L90 170 L210 170 L260 300Z" fill="{tecido}" stroke="{tecido_l}" stroke-width="3"/>'
    o+=f'<path d="M150 185 L110 300 M150 185 L190 300 M150 185 L150 300 M130 180 L80 290 M170 180 L220 290" stroke="{tecido_l}" stroke-width="2.4" opacity="0.6"/>'
    o+=f'<path d="M100 170 Q150 140 200 170 L196 182 Q150 160 104 182Z" fill="{tecido}" stroke="{tecido_l}" stroke-width="2.4"/>'
    # antebraço translúcido vindo de cima
    o+=_glowpath("M120 0 L180 0 L192 92 L112 96Z",k)
    # punho: dorso + 4 dedos dobrados + polegar
    o+=_glowpath("M96 96 C92 80 110 70 150 70 C190 70 208 80 204 98 L206 150 C206 176 186 188 150 188 C114 188 94 176 94 150Z",k)
    for i,x in enumerate((106,130,154,178)):
        o+=_glowpath(f"M{x} 140 C{x-2} 172 {x+22} 176 {x+24} 150 L{x+22} 130 C{x+16} 124 {x+4} 126 {x} 132Z",k,2)
    o+=_glowpath("M200 110 C222 116 224 140 204 150 C186 156 166 150 160 140 C176 136 190 128 200 110Z",k,2.2)
    for x,y in ((116,128),(140,126),(164,126),(188,128)): o+=f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3.5" fill="#FFFFFF" opacity="0.7"/>'
    import random; random.seed(5)
    for _ in range(10):
        x=random.uniform(30,280); y=random.uniform(20,280); r=random.uniform(1.5,3.2)
        o+=f'<path d="M{x} {y-r*2} L{x+r*0.5} {y-r*0.5} L{x+r*2} {y} L{x+r*0.5} {y+r*0.5} L{x} {y+r*2} L{x-r*0.5} {y+r*0.5} L{x-r*2} {y} L{x-r*0.5} {y-r*0.5}Z" fill="#FFFFFF" opacity="0.8"/>'
    return o
