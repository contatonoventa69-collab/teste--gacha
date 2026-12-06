import math, random
def P(d,f,l,w=2.4,extra=""): return f'<path d="{d}" fill="{f}" stroke="{l}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def gato(assustado=False):
    o=[]
    tail=("M150 170 Q196 160 190 120 Q186 96 166 104" if not assustado else "M148 160 Q170 120 164 70 Q160 50 150 60")
    o.append(P(tail,"none","#7A3A10",16 if assustado else 12)+P(tail,"none","#F0A040",11 if assustado else 8))
    body="M60 178 C46 150 52 108 80 96 L120 96 C148 108 154 150 140 178 Q100 190 60 178Z"
    if assustado: body="M58 178 C40 140 52 90 84 82 L116 82 C148 90 160 140 142 178 Q100 190 58 178Z"
    o.append(P(body,"#F0A040","#7A3A10"))
    if assustado:
        for x,y in ((56,120),(52,140),(148,120),(152,140),(70,92),(130,92)):
            o.append(P(f"M{x} {y} l{-6 if x<100 else 6} -4 l{4 if x<100 else -4} 6","#F0A040","#7A3A10",2))
    o.append(P("M78 178 Q78 160 86 150 M122 178 Q122 160 114 150","none","#7A3A10",2))
    o.append('<path d="M70 130 Q80 126 86 132 M114 132 Q120 126 130 130 M72 150 Q80 146 86 152 M114 152 Q120 146 128 150" stroke="#B86A20" stroke-width="3" fill="none"/>')
    o.append(P("M86 150 Q100 160 114 150 L112 178 L88 178Z","#FFF4E4","none",0))
    # cabeça
    hy=72 if not assustado else 64
    if not assustado:
        ears="M58 60 L62 18 L90 44Z M142 60 L138 18 L110 44Z"; inner="M64 50 L66 28 L82 44Z M136 50 L134 28 L118 44Z"
    else:
        ears="M54 62 L30 40 L72 46Z M146 62 L170 40 L128 46Z"; inner="M56 56 L40 44 L68 48Z M144 56 L160 44 L132 48Z"
    o.append(P(ears,"#F0A040","#7A3A10")+P(inner,"#F8B8C8","none",0))
    o.append(P(f"M54 {hy} C54 {hy-40} 146 {hy-40} 146 {hy} C146 {hy+34} 120 {hy+44} 100 {hy+44} C80 {hy+44} 54 {hy+34} 54 {hy}Z","#F0A040","#7A3A10"))
    o.append(f'<path d="M86 {hy-34} L90 {hy-18} M100 {hy-36} L100 {hy-18} M114 {hy-34} L110 {hy-18}" stroke="#B86A20" stroke-width="3"/>')
    o.append(P(f"M80 {hy+22} Q100 {hy+40} 120 {hy+22} Q100 {hy+30} 80 {hy+22}Z","#FFF4E4","none",0))
    for ex in (80,120):
        ry=12 if not assustado else 14
        o.append(f'<ellipse cx="{ex}" cy="{hy+4}" rx="11" ry="{ry}" fill="#8AD860" stroke="#2A5A14" stroke-width="2"/>')
        o.append(f'<ellipse cx="{ex}" cy="{hy+5}" rx="{5 if not assustado else 1.6}" ry="{9 if not assustado else 11}" fill="#0A0A0A"/>')
        o.append(f'<circle cx="{ex-4}" cy="{hy-2}" r="3" fill="#FFF"/>')
    o.append(f'<path d="M96 {hy+18} L104 {hy+18} L100 {hy+23}Z" fill="#E07A90"/><path d="M100 {hy+23} Q94 {hy+30} 88 {hy+26} M100 {hy+23} Q106 {hy+30} 112 {hy+26}" stroke="#7A3A10" stroke-width="2" fill="none"/>')
    o.append(f'<path d="M70 {hy+20} L40 {hy+16} M70 {hy+24} L42 {hy+26} M130 {hy+20} L160 {hy+16} M130 {hy+24} L158 {hy+26}" stroke="#7A3A10" stroke-width="1.4"/>')
    if assustado:
        o.append(f'<path d="M66 {hy-20} l-8 -10 M134 {hy-20} l8 -10 M100 {hy-30} l0 -12" stroke="#5A6A8A" stroke-width="3" stroke-linecap="round"/>')
    return "".join(o)
def vaso(morta=False):
    o=[]
    if not morta:
        for (x0,y0,x1,y1) in ((100,120,70,40),(100,120,100,30),(100,120,132,46)):
            o.append(P(f"M{x0} {y0} Q{(x0+x1)/2+6} {(y0+y1)/2} {x1} {y1}","none","#2A7A2A",4))
        o.append(P("M100 110 Q80 96 70 104 Q84 116 100 110Z","#5ABA5A","#1A5A1A",2)+P("M100 104 Q120 88 132 96 Q118 110 100 104Z","#5ABA5A","#1A5A1A",2))
        for (cx,cy) in ((70,40),(100,30),(132,46)):
            for a in range(8):
                t=a*math.pi/4; o.append(f'<ellipse cx="{cx+12*math.cos(t):.1f}" cy="{cy+12*math.sin(t):.1f}" rx="8" ry="4.5" transform="rotate({a*45} {cx+12*math.cos(t):.1f} {cy+12*math.sin(t):.1f})" fill="#F8A0C8" stroke="#9A2A60" stroke-width="1.4"/>')
            o.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#F8D040" stroke="#8A6A08" stroke-width="1.6"/>')
    else:
        for (x0,y0,x1,y1) in ((100,120,64,80),(100,120,104,70),(100,120,140,92)):
            o.append(P(f"M{x0} {y0} Q{(x0+x1)/2} {y1-30} {x1} {y1}","none","#6A5A30",4))
            o.append(f'<circle cx="{x1}" cy="{y1}" r="6" fill="#6A5A30" stroke="#3A2A10" stroke-width="1.4"/>')
            o.append(f'<ellipse cx="{x1+4}" cy="{y1+8}" rx="5" ry="3" fill="#B8A898" stroke="#5A4A40" stroke-width="1"/>')
        o.append(P("M100 110 Q84 112 74 124 Q90 120 100 114Z","#8A7A40","#4A3A10",2))
        for (x,y,r) in ((60,150,20),(146,156,-30),(124,170,60),(80,172,10)):
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="4" transform="rotate({r} {x} {y})" fill="#B8A8A8" stroke="#5A4A4A" stroke-width="1.2"/>')
        o.append('<path d="M100 120 Q104 100 98 84 Q94 74 102 70" stroke="#14061A" stroke-width="2.6" fill="none"/>')
    o.append(P("M64 118 L136 118 L128 182 Q100 190 72 182Z","#D8784A","#6A2A10"))
    o.append(P("M58 112 L142 112 L142 124 L58 124Z","#E88A5A","#6A2A10"))
    o.append('<path d="M74 132 L80 176" stroke="#FFFFFF" stroke-width="4" opacity="0.35"/>')
    return "".join(o)
def passaro(morto=False):
    o=[]
    if not morto:
        o.append(P("M10 150 Q100 140 190 132","none","#5A3A20",9)+P("M150 136 Q164 112 186 116 Q172 134 150 136Z","#5ABA5A","#1A5A1A",2)+P("M40 148 Q36 126 50 114 Q58 132 40 148Z","#5ABA5A","#1A5A1A",2))
        o.append(P("M70 120 Q60 86 92 78 Q118 72 130 96 Q136 120 112 134 Q86 140 70 120Z","#5AA8E8","#1A3A6A"))
        o.append(P("M84 112 Q96 96 118 106 Q108 124 84 112Z","#3A7AC8","#1A3A6A",2))
        o.append(P("M70 116 L44 124 L52 110Z","#3A7AC8","#1A3A6A",2))
        o.append(P("M100 120 Q108 132 120 126 Q112 116 100 120Z","#F8E0C0","none",0))
        o.append(P("M128 88 L146 92 L128 98Z","#F0A030","#8A5008",1.6))
        o.append('<circle cx="118" cy="88" r="5" fill="#0A0A10"/><circle cx="116" cy="86" r="1.8" fill="#FFF"/>')
        o.append('<path d="M96 134 L94 146 M108 134 L110 146" stroke="#8A5008" stroke-width="3"/>')
    else:
        o.append(P("M0 172 L200 172","none","#6A8A5A",3))
        o.append(P("M60 160 Q56 140 84 134 Q116 128 132 144 Q140 162 112 168 Q80 172 60 160Z","#7A98B8","#2A3A5A"))
        o.append(P("M74 150 Q90 138 112 146 Q100 160 74 150Z","#5A7898","#2A3A5A",2))
        o.append(P("M132 146 L148 152 L132 156Z","#C8A070","#6A5008",1.6))
        o.append('<path d="M118 144 Q122 148 126 144" stroke="#0A0A10" stroke-width="2.2" fill="none"/>')
        o.append('<path d="M96 168 L92 174 M106 168 L108 174" stroke="#8A6A40" stroke-width="2.4"/>')
        o.append(P("M150 70 Q166 58 172 70 Q162 80 150 70Z","#A8C8E8","#2A3A5A",1.4)+'<path d="M150 70 L176 64" stroke="#2A3A5A" stroke-width="1.2"/>')
        o.append('<path d="M160 90 Q150 110 160 126" stroke="#2A3A5A" stroke-width="1" stroke-dasharray="3 5" fill="none"/>')
    return "".join(o)
def planta(seca=False):
    o=[P("M70 140 L130 140 L124 186 Q100 192 76 186Z","#E0E4EC","#5A5E6A"),P("M66 134 L134 134 L134 144 L66 144Z","#F0F2F6","#5A5E6A")]
    if not seca:
        for (a,l,c) in ((-50,60,"#5ABA5A"),(-20,74,"#6ACC6A"),(10,70,"#4AA84A"),(40,58,"#5ABA5A"),(-80,40,"#4AA84A"),(70,44,"#6ACC6A")):
            t=math.radians(a-90); x=100+l*math.cos(t); y=134+l*math.sin(t)
            mx=100+l*0.5*math.cos(t+0.3); my=134+l*0.5*math.sin(t+0.3); nx=100+l*0.5*math.cos(t-0.3); ny=134+l*0.5*math.sin(t-0.3)
            o.append(P(f"M100 134 Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f} Q{nx:.0f} {ny:.0f} 100 134Z",c,"#1A5A1A",2))
    else:
        for (a,l) in ((-30,40),(10,36),(40,28)):
            t=math.radians(a-90); x=100+l*math.cos(t); y=134+l*math.sin(t)
            o.append(P(f"M100 134 Q{x+10:.0f} {y-6:.0f} {x:.0f} {y+12:.0f}","none","#6A5A30",4))
        for (x,y,r) in ((52,184,30),(150,182,-40),(40,170,70),(160,166,10)):
            o.append(f'<path d="M{x-12} {y} Q{x} {y-10} {x+12} {y} Q{x} {y+4} {x-12} {y}Z" transform="rotate({r} {x} {y})" fill="#8A7040" stroke="#4A3A10" stroke-width="1.4"/>')
        o.append('<path d="M100 134 Q96 116 104 102" stroke="#14061A" stroke-width="2.6" fill="none"/>')
    return "".join(o)
def borboleta(morta=False):
    o=[]
    if not morta:
        o.append(P("M100 180 Q96 150 100 120","none","#2A7A2A",4))
        for a in range(10):
            t=a*math.pi/5; o.append(f'<ellipse cx="{100+16*math.cos(t):.1f}" cy="{116+16*math.sin(t):.1f}" rx="11" ry="5" transform="rotate({a*36} {100+16*math.cos(t):.1f} {116+16*math.sin(t):.1f})" fill="#FFFFFF" stroke="#8A8A9A" stroke-width="1.2"/>')
        o.append('<circle cx="100" cy="116" r="9" fill="#F8D040" stroke="#8A6A08" stroke-width="1.6"/>')
        for s in (-1,1):
            o.append(P(f"M100 96 Q{100+s*60} {40} {100+s*64} {84} Q{100+s*44} {100} 100 100Z","#F08A20","#3A1A08"))
            o.append(P(f"M100 100 Q{100+s*44} {108} {100+s*40} {126} Q{100+s*14} {122} 100 104Z","#F0A040","#3A1A08"))
            o.append(f'<circle cx="{100+s*50}" cy="72" r="4" fill="#FFF"/><circle cx="{100+s*36}" cy="58" r="3" fill="#FFF"/>')
        o.append(P("M100 78 L100 106","none","#1A0A04",4)+'<path d="M100 80 Q94 64 88 60 M100 80 Q106 64 112 60" stroke="#1A0A04" stroke-width="1.6" fill="none"/>')
    else:
        o.append(P("M0 176 L200 176","none","#6A8A5A",3))
        o.append(P("M100 174 Q92 150 98 120","none","#6A5A30",4)+'<circle cx="98" cy="118" r="7" fill="#8A7A40" stroke="#4A3A10" stroke-width="1.4"/>')
        o.append(P("M120 172 Q130 140 150 140 Q148 160 128 174Z","#9A9AA0","#3A3A40",2))
        o.append(P("M118 172 L150 170","none","#1A1A1A",3))
        o.append('<path d="M70 150 Q82 136 98 130" stroke="#14061A" stroke-width="2.2" fill="none"/>')
    return "".join(o)
def bola():
    return '<circle cx="100" cy="100" r="60" fill="#F04A4A" stroke="#6A0A10" stroke-width="2.6"/><path d="M40 100 Q100 70 160 100 M100 40 Q80 100 100 160" stroke="#FFFFFF" stroke-width="10" fill="none"/><path d="M62 66 Q76 52 94 50" stroke="#FFF" stroke-width="5" fill="none" opacity="0.6"/>'
def guarda_chuva():
    return (P("M20 100 Q100 10 180 100 Q160 90 140 100 Q120 90 100 100 Q80 90 60 100 Q40 90 20 100Z","#3A8AE0","#14306A")
            +'<path d="M100 22 Q80 60 60 100 M100 22 Q120 60 140 100" stroke="#14306A" stroke-width="1.6" fill="none"/>'
            +P("M100 100 L100 180 Q100 192 88 190","none","#5A3A20",5)+'<path d="M100 22 L100 10" stroke="#14306A" stroke-width="3"/>')
def bicicleta():
    o=""
    for cx in (50,150): o+=f'<circle cx="{cx}" cy="140" r="38" fill="none" stroke="#2A2A34" stroke-width="6"/><circle cx="{cx}" cy="140" r="5" fill="#8A8A96"/>'+"".join(f'<path d="M{cx} 140 L{cx+36*math.cos(t):.0f} {140+36*math.sin(t):.0f}" stroke="#8A8A96" stroke-width="1"/>' for t in [i*math.pi/6 for i in range(12)])
    o+=P("M50 140 L90 90 L140 90 L150 140 M90 90 L104 140 L140 90 M104 140 L50 140","none","#2A8A5A",6)
    o+=P("M84 80 L100 80","none","#1A1A1A",7)+P("M140 90 L134 64 L150 60","none","#2A2A34",5)
    o+='<circle cx="104" cy="140" r="10" fill="none" stroke="#2A2A34" stroke-width="3"/><circle cx="150" cy="58" r="5" fill="#F8D040" stroke="#6A5008" stroke-width="1.4"/>'
    return o

def _limb(p0,p1,w,fill,line,lw=2.4):
    d=f"M{p0[0]} {p0[1]} L{p1[0]} {p1[1]}"
    return f'<path d="{d}" stroke="{line}" stroke-width="{w+2*lw}" stroke-linecap="round"/><path d="{d}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round"/>'
def ciclista():
    """adulto semi-realista numa bicicleta desgovernada (caixa 300x300, chão em y=292)"""
    SK,SKL="#E8B890","#8A5A3A"; SH,SHL="#E8703A","#7A2A0A"; PA,PAL="#3A4A6A","#141C30"; FR,FRL="#2A8A5A","#0E3A22"
    o=[]
    for i,(y,l) in enumerate(((70,60),(100,80),(130,50),(170,70))):
        o.append(f'<path d="M{20-i*4} {y} l-{l*0.5} 0" stroke="#5A5560" stroke-width="3" stroke-linecap="round" opacity="0.55"/>')
    # roda traseira
    o.append(f'<circle cx="70" cy="245" r="45" fill="none" stroke="#24242C" stroke-width="8"/><circle cx="70" cy="245" r="38" fill="none" stroke="#8A8A96" stroke-width="1"/>'+"".join(f'<path d="M70 245 L{70+38*math.cos(t):.0f} {245+38*math.sin(t):.0f}" stroke="#9A9AA6" stroke-width="1"/>' for t in [i*math.pi/8 for i in range(16)]))
    # perna de trás (no pedal) – lado de longe, mais escura
    o.append(_limb((118,152),(150,196),22,"#2A3854",PAL)+_limb((150,196),(124,258),17,"#C89870",SKL))
    o.append('<path d="M110 262 L140 262 Q146 254 136 252 L118 252Z" fill="#E8E8EE" stroke="#3A3A44" stroke-width="2"/>')
    # quadro
    for a,b in (((140,250),(70,245)),((118,162),(70,245)),((140,250),(118,160)),((118,166),(210,150)),((140,250),(212,166))):
        o.append(_limb(a,b,7,FR,FRL,1.6))
    o.append('<circle cx="140" cy="250" r="11" fill="none" stroke="#3A3A44" stroke-width="4"/><path d="M140 250 L126 262 M140 250 L156 236" stroke="#3A3A44" stroke-width="4"/>')
    # garfo torto + roda dianteira balançando
    o.append(f'<g transform="rotate(14 222 200)">'+_limb((210,150),(236,248),7,FR,FRL,1.6)+'<ellipse cx="236" cy="248" rx="43" ry="45" fill="none" stroke="#24242C" stroke-width="8"/>'+"".join(f'<path d="M236 248 L{236+36*math.cos(t):.0f} {248+38*math.sin(t):.0f}" stroke="#9A9AA6" stroke-width="1"/>' for t in [i*math.pi/8 for i in range(16)])+'</g>')
    o.append('<path d="M268 200 q8 10 0 20 M276 196 q10 14 0 28" stroke="#5A5560" stroke-width="2.4" fill="none" opacity="0.6"/>')
    o.append(_limb((210,150),(206,124),6,"#3A3A44","#14141A",1.4)+_limb((192,126),(224,118),6,"#3A3A44","#14141A",1.4))
    o.append('<path d="M106 156 Q120 150 136 156 L132 162 L108 162Z" fill="#24242C" stroke="#000" stroke-width="1.6"/>')
    # tronco inclinado para trás
    o.append(P("M104 64 C88 72 90 120 106 152 L136 154 C140 124 132 82 120 66 Q112 60 104 64Z",SH,SHL,2.4))
    o.append('<path d="M110 80 Q120 100 124 140" stroke="#FFF8EC" stroke-width="3" fill="none" opacity="0.35"/>')
    o.append(P("M104 140 L138 140 L142 160 L110 162Z",PA,PAL,2.2))
    # perna da frente (pé fora do pedal, chutando)
    o.append(_limb((124,150),(170,150),24,PA,PAL)+_limb((170,150),(206,198),18,SK,SKL))
    o.append('<path d="M198 196 L228 192 Q236 198 228 206 L202 208Z" fill="#F4F4F6" stroke="#3A3A44" stroke-width="2"/>')
    # braço esticado até o guidão
    o.append(_limb((110,74),(160,98),17,SH,SHL)+_limb((160,98),(206,118),14,SK,SKL))
    o.append('<path d="M200 112 C208 108 216 112 216 120 C214 128 204 128 200 124Z" fill="#E8B890" stroke="#8A5A3A" stroke-width="2"/>')
    # cabeça de perfil, cabelo ao vento
    o.append('<path d="M98 56 L104 70 L114 68 L108 52Z" fill="#E8B890" stroke="#8A5A3A" stroke-width="2"/>')
    o.append(P("M84 30 C84 14 104 8 114 18 C122 26 122 40 116 50 C112 56 104 58 96 56 C88 54 84 44 84 30Z",SK,SKL,2.4))
    o.append(P("M84 32 C80 18 92 6 108 8 C118 10 122 16 122 22 C112 18 100 20 92 26 L60 20 L82 30 L56 34 L84 38Z","#4A3020","#1A0E06",2))
    o.append('<ellipse cx="112" cy="30" rx="5" ry="6" fill="#FFFFFF" stroke="#2A1A10" stroke-width="1.6"/><circle cx="114" cy="30" r="2" fill="#1A0E06"/>')
    o.append('<path d="M106 22 L118 20" stroke="#2A1A10" stroke-width="2.4" stroke-linecap="round"/>')
    o.append('<ellipse cx="116" cy="46" rx="4" ry="5" fill="#5A1A1A" stroke="#2A0A0A" stroke-width="1.4"/>')
    o.append('<path d="M120 36 L124 40 L119 41" fill="none" stroke="#8A5A3A" stroke-width="1.6"/><path d="M128 14 q4 6 0 10 M134 22 q4 6 0 10" stroke="#8AC8F0" stroke-width="2.4" fill="none"/>')
    return "".join(o)
