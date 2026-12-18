import sys, math
sys.path.insert(0,"/home/claude/andar/estilo/v2")
from chars import P, clip, sh, mirror, uid, char, lock_curve
from tribos import MTORSO, FTORSO, PANTS, OXF, pair
import poses
SK,SKL,SKS="#F6D2B8","#B07A5A","#E4B498"
HAIRG=("#7A5238","#2E1C12"); HL_="#1E120A"; HS_="#3E2818"
OUTER="M300 240 C316 180 314 130 294 98 C268 58 232 46 200 46 C168 46 132 58 106 98 C86 130 84 180 100 240 "
def boy_front(teen=False):
    if teen: pts=[(100,250),(112,200),(126,232),(144,176),(162,222),(184,170),(204,224),(224,172),(244,226),(262,180),(280,232),(292,204),(300,250)]
    else: pts=[(100,236),(114,196),(128,222),(146,172),(164,212),(186,166),(204,214),(224,170),(242,214),(260,178),(278,220),(290,196),(300,236)]
    return OUTER+"Q100 220 "+f"{pts[0][0]} {pts[0][1]} "+lock_curve(pts)+"Q300 220 300 240Z"
AHOGE='<path d="M204 50 Q196 20 222 10 Q212 26 216 48Z" fill="url(#AHG)" stroke="#1E120A" stroke-width="2.2" stroke-linejoin="round"/>'
MOLE='<circle cx="268" cy="296" r="2.6" fill="#7A4A34"/>'
SHORTS="M148 500 L252 500 C255 545 256 585 254 620 L206 622 L202 548 L198 548 L194 622 L146 620 C144 585 145 545 148 500Z"
def sneakers(c,l,sole="#FFFFFF"):
    def f():
        snL="M158 760 C146 764 136 778 138 792 C140 802 156 804 180 803 C196 802 200 796 199 786 C198 774 196 764 192 760Z"
        sl="M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z"
        o=pair(snL,c,l)+P(sl,sole,"#5A5A66",1.6)+P(mirror(sl),sole,"#5A5A66",1.6)
        o+='<path d="M162 770 L186 773 M164 778 L186 780 M238 770 L214 773 M236 778 L214 780" stroke="#FFFFFF" stroke-width="1.8" opacity="0.8"/>'
        return o
    return f
def caps(col,line,lowy=436):
    capL=f"M168 350 C150 356 138 378 134 400 L126 {lowy} L152 {lowy+4} L158 404Z"
    return P(capL,col,line)+P(mirror(capL),col,line)
def yoke(fill,line,shade,ny=346):
    nl=f"M178 {ny} Q200 {ny+9} 222 {ny}"
    Y=f"M178 {ny} Q200 {ny+9} 222 {ny} C234 {ny+3} 245 {ny+10} 251 {ny+23} L258 402 L142 402 L149 {ny+23} C155 {ny+10} 166 {ny+3} 178 {ny}Z"
    o=P(Y,fill,"none",0)+clip(Y,sh("M128 330 L166 330 L170 510 L128 510Z",shade))
    o+=P(f"M149 {ny+23} C155 {ny+10} 166 {ny+3} 178 {ny} Q200 {ny+9} 222 {ny} C234 {ny+3} 245 {ny+10} 251 {ny+23}","none",line,2.4)
    return o
# ---------- roupas por idade
def roupa7():
    def upper():
        o=P(MTORSO,"#F8D040","#8A6A10")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#E0B020"))
        o+=yoke("#F8D040","#8A6A10","#E0B020")
        o+=caps("#F8D040","#8A6A10")
        o+='<path d="M200 404 L209 426 L233 427 L214 441 L221 465 L200 451 L179 465 L186 441 L167 427 L191 426Z" fill="#3A8AE0" stroke="#14366A" stroke-width="2"/>'
        o+=P("M181 351 Q200 361 219 351","none","#8A6A10",1.6)
        return o
    def lower():
        return P(SHORTS,"#3A6AC8","#14306A")+clip(SHORTS,sh("M140 500 L176 500 L174 640 L140 640Z","#2A5AB0"))+'<path d="M200 506 L200 548" stroke="#14306A" stroke-width="1.5"/>'
    return dict(upper=upper,lower=lower,shoes=sneakers("#E0474C","#6A0A14"),sleeve=(SK,SKL,SKS),cuff=(SK,SKL),legs="skin",socks=("#FFFFFF","#8E96B0","#DCE0EA"))
def roupa9():
    def upper():
        o=P(MTORSO,"#7AC84A","#2A5A14")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#5AA83A"))
        o+=yoke("#7AC84A","#2A5A14","#5AA83A",348)
        o+=P("M177 336 L178 352 Q200 361 222 352 L223 336 Q200 345 177 336Z","#5AA83A","#2A5A14",2)
        o+='<path d="M200 345 L200 500" stroke="#2A5A14" stroke-width="2"/><path d="M196 358 L196 500 M204 358 L204 500" stroke="#C8D0D8" stroke-width="1.2" stroke-dasharray="2 3"/>'
        o+=P("M150 440 L180 440 L180 470 L150 470Z","#6AB83A","#2A5A14",1.6)+P("M220 440 L250 440 L250 470 L220 470Z","#6AB83A","#2A5A14",1.6)
        o+='<path d="M162 356 L170 460 M238 356 L230 460" stroke="#E07A20" stroke-width="7"/>'
        return o
    def lower():
        return P(PANTS,"#4D6FA8","#22345E")+clip(PANTS,sh("M140 496 L178 496 L174 780 L140 780Z","#3A5688"))
    def shoes():
        bL="M164 700 L196 700 L198 790 C198 802 190 806 176 806 C158 806 144 802 144 792 C144 782 156 776 164 770Z"
        return pair(bL,"#F8D020","#6A5008")+'<path d="M166 712 L194 712 M206 712 L234 712" stroke="#6A5008" stroke-width="2"/>'
    bag=P("M148 368 Q138 352 160 344 L240 344 Q262 352 252 368 L256 470 Q200 480 144 470Z","#F08A2A","#6A2A08")
    return dict(upper=upper,lower=lower,shoes=shoes,sleeve=("#7AC84A","#2A5A14","#5AA83A"),cuff=("#5AA83A","#2A5A14"),legs="pants",back_extra=[bag])
def roupa11a():
    def upper():
        o=P(MTORSO,"#FFFFFF","#8E96B0")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#DCE0EA"))
        o+=yoke("#FFFFFF","#8E96B0","#DCE0EA")
        o+=caps("#FFFFFF","#8E96B0",450)
        o+=P("M177 344 L200 366 L194 378 L170 356Z M223 344 L200 366 L206 378 L230 356Z","#2A4A9A","#0E1E4A",1.8)
        o+='<path d="M200 366 L200 410" stroke="#8E96B0" stroke-width="1.6"/>'+"".join(f'<circle cx="200" cy="{y}" r="2.2" fill="#C8C8D4"/>' for y in (382,396))
        o+=P("M226 404 L244 404 L244 424 Q235 430 226 424Z","#2A4A9A","#0E1E4A",1.4)+'<path d="M231 412 L235 408 L239 412 L235 418Z" fill="#F8D040"/>'
        return o
    def lower():
        return P(PANTS,"#2A3A6A","#0E163A")+clip(PANTS,sh("M140 496 L178 496 L174 780 L140 780Z","#1E2C58"))+P("M150 498 L250 498 L250 510 L150 510Z","#1A1A20","#000",1.4)
    books=('<g transform="rotate(-6 200 470)">'+P("M156 440 L244 440 L244 462 L156 462Z","#E0474C","#6A0A14",2)+P("M160 462 L240 462 L240 480 L160 480Z","#3A9AD8","#14365A",2)
           +P("M152 480 L248 480 L248 500 L152 500Z","#F0C040","#6A4A08",2)+'<path d="M160 446 L240 446 M164 468 L236 468 M158 486 L244 486" stroke="#FFFFFF" stroke-width="1.6" opacity="0.6"/></g>')
    return dict(upper=upper,lower=lower,shoes=sneakers("#2A2A34","#000"),sleeve=(SK,SKL,SKS),cuff=(SK,SKL),legs="pants")
def roupa11b():
    k=uid()
    def upper():
        o=f'<defs><pattern id="{k}" width="40" height="22" patternUnits="userSpaceOnUse"><rect width="40" height="22" fill="#FFFFFF"/><rect width="40" height="11" fill="#E0474C"/></pattern></defs>'
        o+=P(MTORSO,f"url(#{k})","#6A0A14")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#000",0.12))
        o+=yoke(f"url(#{k})","#6A0A14","#00000020")
        capL="M168 350 C150 356 138 378 134 400 L126 436 L152 440 L158 404Z"
        o+=P(capL,f"url(#{k})","#6A0A14")+P(mirror(capL),f"url(#{k})","#6A0A14")
        o+=P("M178 346 Q200 355 222 346 L222 351 Q200 361 178 351Z","#E0474C","#6A0A14",1.6)
        return o
    def lower():
        return P(SHORTS,"#C8B07A","#5A4A20")+clip(SHORTS,sh("M140 500 L176 500 L174 640 L140 640Z","#A8905A"))+P("M150 560 L176 558 L176 590 L150 592Z","#C8B07A","#5A4A20",1.6)
    return dict(upper=upper,lower=lower,shoes=sneakers("#3A7AD8","#14306A"),sleeve=(SK,SKL,SKS),cuff=(SK,SKL),legs="skin",socks=("#FFFFFF","#8E96B0","#DCE0EA"))
def roupa16():
    def upper():
        o=P(MTORSO,"#2E3E70","#0E163A")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#1E2C58")+sh("M130 484 L270 484 L270 510 L130 510Z","#1E2C58"))
        o+=yoke("#2E3E70","#0E163A","#1E2C58",348)
        o+=P("M166 356 C170 346 176 342 179 346 Q200 362 221 346 C224 342 230 346 234 356 Q200 380 166 356Z","#26355F","#0E163A",2)
        o+=P("M170 448 L230 448 L238 486 L162 486Z","#2E3E70","#0E163A",1.8)
        o+='<path d="M190 364 L187 420 M210 364 L213 420" stroke="#E8E8F0" stroke-width="3" stroke-linecap="round"/>'
        o+='<path d="M180 410 Q200 398 220 410 L214 430 L186 430Z" fill="#E8E8F0" opacity="0.85"/><circle cx="200" cy="418" r="5" fill="#2E3E70"/>'
        return o
    def lower():
        p=P(PANTS,"#8A8E9A","#3A3E48")+clip(PANTS,sh("M140 496 L178 496 L174 780 L140 780Z","#6E727E"))
        p+=P("M156 748 L194 748 L193 768 L157 768Z","#8A8E9A","#3A3E48",1.6)+P(mirror("M156 748 L194 748 L193 768 L157 768Z"),"#8A8E9A","#3A3E48",1.6)
        return p
    def shoes():
        sL="M160 762 C146 766 138 780 140 792 C142 802 158 804 180 803 C194 802 198 796 197 786 C196 774 194 766 190 762Z"
        return pair(sL,"#F4F4F6","#8E96B0")+'<path d="M146 790 Q170 796 196 790 M254 790 Q230 796 204 790" stroke="#C8304A" stroke-width="2.4" fill="none"/>'
    hood=P("M158 368 C154 344 174 334 200 337 C226 334 246 344 242 368Z","#26355F","#0E163A")+P("M172 360 C172 348 184 342 200 343 C216 342 228 348 228 360Z","#1A2546","none",0)
    return dict(upper=upper,lower=lower,shoes=shoes,sleeve=("#2E3E70","#0E163A","#1E2C58"),cuff=("#1E2C58","#0E163A"),legs="pants",back_extra=[hood])
AGES={7:((0.80,0.60),1.22,roupa7,1.04),9:((0.85,0.70),1.33,roupa9,1.0),11:((0.9,0.80),1.45,roupa11a,0.97),"11p":((0.9,0.80),1.45,roupa11b,0.97),16:((1.0,1.04),1.70,roupa16,0.86)}
# ---------- marcas de expressão estilo anime (animadas pelo tempo global TT)
TT=0.0
def _ph(rate,off=0.0): return (TT*rate+off)%1.0
def m_sweat(x=286,y=196,s=1.0):
    dy=6*_ph(0.9)
    return (f'<g transform="translate({x},{y+dy}) scale({s})"><path d="M0 -16 Q10 0 9 8 A9 9 0 0 1 -9 8 Q-10 0 0 -16Z" fill="#CDEBFF" stroke="#5A9AC8" stroke-width="2"/>'
            '<path d="M-4 2 Q-5 6 -2 9" stroke="#FFFFFF" stroke-width="2" fill="none" stroke-linecap="round"/></g>')
def m_shock():
    k=0.85+0.15*abs(math.sin(TT*14))
    return (f'<g transform="translate(306,96) scale({k})" stroke="#2A2A3A" stroke-width="4" stroke-linecap="round">'
            '<path d="M0 0 L26 -18 M8 22 L38 18 M-10 -16 L2 -42"/></g>')
def m_gloom():
    return '<g opacity="0.45" stroke="#4A3A8A" stroke-width="3" stroke-linecap="round">'+"".join(f'<path d="M{x} {150+((x*7)%13)} L{x} {204}"/>' for x in range(150,252,12))+'</g>'
def m_excl():
    b=4*math.sin(TT*9)
    return (f'<g transform="translate(318,{70+b}) rotate(12)"><path d="M-7 -34 L7 -34 L4 6 L-4 6Z" fill="#FFE04A" stroke="#3A2A0A" stroke-width="2.6" stroke-linejoin="round"/>'
            '<circle cx="0" cy="18" r="6" fill="#FFE04A" stroke="#3A2A0A" stroke-width="2.6"/></g>')
def m_quest(x=316,y=78):
    r=10*math.sin(TT*3.2)
    return (f'<g transform="translate({x},{y}) rotate({r})"><path d="M-14 -16 Q-14 -36 2 -36 Q18 -36 18 -20 Q18 -8 6 -2 Q2 2 2 10" fill="none" stroke="#3A2A4A" stroke-width="11" stroke-linecap="round"/>'
            '<path d="M-14 -16 Q-14 -36 2 -36 Q18 -36 18 -20 Q18 -8 6 -2 Q2 2 2 10" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>'
            '<circle cx="2" cy="26" r="6.5" fill="#FFFFFF" stroke="#3A2A4A" stroke-width="2.6"/></g>')
def m_dots():
    n=int(TT*3)%4; o=""
    for i in range(n): o+=f'<circle cx="{300+i*16}" cy="{96-i*10}" r="{5+i*1.5}" fill="#FFFFFF" stroke="#4A4A5A" stroke-width="2"/>'
    return o
def m_notes():
    o=""
    for k in (0.0,0.5):
        p=_ph(0.7,k); x=292+40*p; y=300-130*p; a=math.sin(math.pi*p)
        o+=(f'<g transform="translate({x},{y}) rotate({-10+20*p})" opacity="{a:.2f}"><ellipse cx="0" cy="0" rx="7" ry="5.5" transform="rotate(-20)" fill="#3A2A6A"/>'
            '<path d="M6 -2 L6 -28 Q14 -24 18 -16" stroke="#3A2A6A" stroke-width="3" fill="none" stroke-linecap="round"/></g>')
    return o
def m_sigh():
    p=_ph(0.8); a=math.sin(math.pi*p)*0.85
    return "".join(f'<circle cx="{222+p*40+i*9}" cy="{318-p*14-i*3}" r="{4+p*6-i}" fill="#FFFFFF" opacity="{a:.2f}" stroke="#B8C0D0" stroke-width="1"/>' for i in range(3))
def m_blush_lines():
    return '<path d="M128 288 L120 300 M140 288 L132 300 M152 288 L144 300 M248 288 L240 300 M260 288 L252 300 M272 288 L264 300" stroke="#E0707A" stroke-width="2.4" stroke-linecap="round"/>'
def m_wells(es):
    o=""
    for cx in (150,250):
        o+=f'<path d="M{cx-24*es} {250+26*es} Q{cx} {250+40*es} {cx+24*es} {250+26*es}" stroke="#A8E0FF" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>'
    return o
def m_tear(es):
    o=""
    for cx,off in ((136,0.0),(264,0.45)):
        p=_ph(0.55,off); y=250+36*es+p*42
        o+=(f'<path d="M{cx} {y-10} Q{cx+5} {y} {cx+4} {y+4} A4.5 4.5 0 0 1 {cx-4} {y+4} Q{cx-5} {y} {cx} {y-10}Z" fill="#BFE6FF" stroke="#5A9AC8" stroke-width="1.6" opacity="{(1-p*0.6):.2f}"/>'
            f'<path d="M{cx} {250+36*es} L{cx} {y-8}" stroke="#BFE6FF" stroke-width="3" opacity="0.6"/>')
    return o
def m_joy(es):
    o=""
    for cx,s_ in ((112,-1),(288,1)):
        p=_ph(0.6,0.3 if s_>0 else 0); y=258+p*10
        o+=f'<path d="M{cx} {y-8} Q{cx+5} {y+2} {cx} {y+6} Q{cx-5} {y+2} {cx} {y-8}Z" fill="#CDEBFF" stroke="#5A9AC8" stroke-width="1.4"/>'
    return o
def m_sparkles():
    o=""
    for i,(x,y) in enumerate(((78,150),(66,250),(112,40),(326,246))):
        k=abs(math.sin(TT*4+i*1.3))*1.0+0.2
        o+=f'<path d="M{x} {y-12*k} Q{x+2} {y-2} {x+12*k} {y} Q{x+2} {y+2} {x} {y+12*k} Q{x-2} {y+2} {x-12*k} {y} Q{x-2} {y-2} {x} {y-12*k}Z" fill="#FFF4B0" stroke="#E0B040" stroke-width="1.2"/>'
    return o
MARKS=dict(sweat=lambda es:m_sweat(),sweat2=lambda es:m_sweat()+m_sweat(110,206,0.8),shock=lambda es:m_shock(),gloom=lambda es:m_gloom(),
           excl=lambda es:m_excl(),quest=lambda es:m_quest(),dots=lambda es:m_dots(),notes=lambda es:m_notes(),sigh=lambda es:m_sigh(),
           blushl=lambda es:m_blush_lines(),wells=m_wells,tear=m_tear,joy=m_joy,sparkles=lambda es:m_sparkles())
FACE_MARKS={"blushl","wells","tear","joy","sigh"}
EXPR=dict(
  neutro=dict(),
  assustado=dict(marks=["sweat","shock"],pup=0.55,iris_s=0.85,brow_tilt=-4,brow_dy=-6,mouth='<ellipse cx="200" cy="314" rx="9" ry="11" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="2"/>'),
  confuso=dict(marks=["quest"],brow_tilt=5,mouth='<path d="M186 314 Q192 308 200 314 Q208 320 214 312" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  triste=dict(lid=12,brow_tilt=-6,brow_dy=4,mouth='<path d="M188 318 Q200 310 212 318" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  surpreso=dict(marks=["excl"],pup=0.75,brow_dy=-10,mouth='<ellipse cx="200" cy="316" rx="11" ry="14" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M192 322 Q200 328 208 322" fill="#E07A7A"/>'),
  feliz=dict(closed=True,mouth='<path d="M184 306 Q200 330 216 306 Q200 314 184 306Z" fill="#8A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M192 318 Q200 324 208 318" fill="#E07A7A"/>'),
  sorriso=dict(brow_dy=-3,lid=2,mouth='<path d="M186 308 Q200 324 214 308 Q200 313 186 308Z" fill="#8A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M194 316 Q200 320 206 316" fill="#E07A7A"/>'),
  cantarolando=dict(closed=True,brow_dy=-2,marks=["notes"],mouth='<ellipse cx="204" cy="314" rx="5" ry="6" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="1.8"/>'),
  curioso=dict(brow_dyLR=(2,-11),pup=1.12,marks=["quest"],mouth='<ellipse cx="207" cy="314" rx="4.5" ry="5.5" fill="#6A2A2A" stroke="#4A1A1A" stroke-width="1.8"/>'),
  chocado=dict(pup=0.38,iris_s=0.72,brow_dy=-12,brow_tilt=-5,marks=["sweat","shock","gloom"],
               mouth='<path d="M182 306 Q190 300 200 304 Q210 300 218 306 Q222 328 200 331 Q178 328 182 306Z" fill="#5A1A1A" stroke="#3A0A0A" stroke-width="2"/><path d="M186 308 Q200 312 214 308" stroke="#FFFFFF" stroke-width="3" fill="none"/>'),
  aliviado=dict(lid=11,brow_tilt=-5,brow_dy=-2,marks=["sigh"],mouth='<path d="M188 311 Q200 320 212 311" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  pensativo=dict(lid=7,brow_dyLR=(3,-6),marks=["dots"],mouth='<path d="M192 315 Q202 312 212 316" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  nervoso=dict(pup=0.75,brow_tilt=-6,brow_dy=-4,marks=["sweat2"],mouth='<path d="M186 314 Q191 309 196 314 Q201 319 206 314 Q211 309 216 314" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  choroso=dict(lid=12,brow_tilt=-8,brow_dy=5,iris_s=1.04,marks=["wells","tear"],mouth='<path d="M186 320 Q193 312 200 316 Q207 312 214 320" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'),
  emocionado=dict(closed=True,brow_tilt=-4,marks=["joy","blushl","sparkles"],mouth='<path d="M184 306 Q200 330 216 306 Q200 314 184 306Z" fill="#8A2A2A" stroke="#4A1A1A" stroke-width="2"/><path d="M192 318 Q200 324 208 318" fill="#E07A7A"/>'),
)
def closed_eyes(C):
    s=C.get("eye_s",1.0); o=""
    for cx in (150,250):
        o+=f'<ellipse cx="{cx}" cy="256" rx="{38*s}" ry="{42*s}" fill="{SK}"/>'
        o+=f'<path d="M{cx-26*s} {256} Q{cx} {226} {cx+26*s} {256}" stroke="#2A1610" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o
def menino(age=7, expr="neutro", prop=None, **kw):
    bs,hm,roupa,es=AGES[age]
    R=roupa(); teen=(age==16)
    C=dict(sk=SK,skL=SKL,skS=SKS,hairL=HL_,hairS=HS_,hairg=HAIRG,irisg=("#123A1E","#2E9A56","#B8F0B0"),iris=("#0C2A14",),
           blush="#F0A090",browc="#2A1810",brow_w=3.6 if teen else 3.2,lash_t=0.6,flick=0.35,lashc="#24140C",eye_s=es,ears=True,
           front=boy_front(teen),body_s=bs,
           mouth='<path d="M188 312 Q200 320 212 311" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
           hair_lines=['<path d="M150 70 Q140 110 142 160 M200 50 L198 110 M252 70 Q262 110 262 160" stroke="#1E120A" stroke-width="1.4" fill="none" opacity="0.5"/>'],
           shine='<path d="M128 100 Q156 78 194 76 L188 88 Q160 92 136 108Z M210 76 Q246 78 272 100 L264 108 Q242 92 214 88Z" fill="#E8C8A8" opacity="0.5"/>')
    if teen: C.update(lid=4,brow_dy=2)
    C.update(R); C.update(EXPR[expr]); C.update(kw)
    extra=[MOLE]
    if C.get("closed"): extra=[closed_eyes(C),MOLE]
    es=C.get("eye_s",1.0)
    for m in C.pop("marks",[]):
        (extra if m in FACE_MARKS else C.setdefault("_top",[])).append(MARKS[m](es))
    C["face_extra"]=extra
    tops=[f'<defs><linearGradient id="AHG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HAIRG[0]}"/><stop offset="1" stop-color="{HAIRG[1]}"/></linearGradient></defs>'+AHOGE]
    if R.get("held"):
        kx,ky=bs; tops.append(f'<g transform="translate(200,340) scale({kx},{ky}) translate(-200,-340)">{R["held"]}</g>')
    if prop=="guarda-chuva":
        pz=poses.umbrella_pose(); C["pose"]=pz; tops.append(pz["canopy"]())
    elif prop=="livros": C["pose"]=poses.books_pose()
    elif prop=="bola": C["pose"]=poses.ball_pose()
    C["top_extra"]=tops+C.pop("_top",[])
    d,b=char(C)
    feet=340+(806-340)*bs[1]; top=10
    return d,b,top,feet,hm
