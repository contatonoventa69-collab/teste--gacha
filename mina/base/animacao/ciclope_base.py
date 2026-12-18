import subprocess, sys
sys.path.insert(0,"/home/claude/andar/estilo/v2")
from chars import P, clip, sh, mirror, uid

SK,SKL,SKS,SKD="#E2B88E","#8A5A3A","#C89A70","#B08060"
LE,LEL,LES="#8A6A44","#3E2A14","#6E5232"
PA,PAL,PAS="#6A6248","#2E2A1C","#565038"
WD,WDL,WDS="#B07A44","#4A2C10","#8A5A2C"
HR,HRL="#5A3A22","#2A180A"

CEX=dict(sereno=dict(lid=10,bt=0,pup=1.0,mouth="smile"),confuso=dict(lid=2,bt=6,pup=0.9,mouth="o",gaze=(8,0)),ofendido=dict(lid=12,bt=-10,pup=1.0,mouth="frown"),
         fala=dict(lid=8,bt=0,pup=1.0,mouth="talk"),paz=dict(closed=True,bt=2,mouth="smile_big"),curioso=dict(lid=0,bt=10,pup=0.8,mouth="flat",tilt=True),
         pena=dict(lid=0,bt=-8,pup=0.75,mouth="open"),feliz=dict(lid=4,bt=2,pup=1.1,mouth="smile_big"),pisca=dict(closed=True,bt=0,mouth="smile"))
def head(expr="sereno", back=False, gaze=None, blink=False, talk=None, k=None, turn=0.0):
    e=dict(CEX.get(expr,CEX["sereno"]))
    if gaze is not None: e["gaze"]=gaze
    if blink: e["closed"]=True
    if talk: e["mouth"]="talk" if e.get("mouth") not in ("open","frown") else ("open" if e.get("mouth")=="open" else "talk")
    k=uid(); s=[]
    s.append(f'<defs><linearGradient id="{k}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EECAA2"/><stop offset="1" stop-color="{SK}"/></linearGradient>'
             f'<linearGradient id="{k}i" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1406"/><stop offset="0.55" stop-color="#7A4620"/><stop offset="1" stop-color="#E0B070"/></linearGradient>'
             f'<linearGradient id="{k}h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5432"/><stop offset="1" stop-color="#4A3020"/></linearGradient></defs>')
    SKF=f"url(#{k}s)"; HF=f"url(#{k}h)"
    earL="M122 214 C100 206 90 230 96 252 C100 266 112 270 124 262Z"
    for ea in (earL,mirror(earL)): s.append(P(ea,SKF,SKL)+clip(ea,sh("M90 240 L130 240 L130 280 L90 280Z",SKS)))
    sideL="M134 150 C112 160 100 184 100 212 C100 232 104 248 112 258 L120 250 L118 236 L126 240 L124 222 L132 226 L132 200Z"
    for sd in (sideL,mirror(sideL)): s.append(P(sd,HF,"#2A1A0A",1.8))
    s.append('<path d="M110 190 Q106 214 112 236 M290 190 Q294 214 288 236" stroke="#9A7050" stroke-width="2" fill="none" opacity="0.6"/>')
    hd="M120 200 C118 140 150 100 200 100 C250 100 282 140 280 200 C288 248 292 292 272 320 C252 346 148 346 128 320 C108 292 112 248 120 200Z"
    s.append(P(hd,SKF,SKL))
    hair="M118 190 C112 130 150 92 200 92 C250 92 290 130 282 190 L270 170 L262 186 L248 150 L236 176 L222 140 L208 172 L194 138 L180 174 L166 144 L154 180 L142 156 L134 186 L128 170Z"
    if back:
        s.append(clip(hd,sh("M90 90 L310 90 L310 360 L90 360Z",SKS,0.8)))
        s.append(P("M116 180 C110 230 118 268 140 290 Q200 310 260 290 C282 268 290 230 284 180 C274 210 262 226 240 232 Q200 240 160 232 C138 226 126 210 116 180Z",HF,"#2A1A0A",1.8))
        s.append('<path d="M150 128 Q200 108 250 128" stroke="#FFFFFF" stroke-width="7" fill="none" opacity="0.35" stroke-linecap="round"/>')
        return "".join(s)
    s.append(clip(hd,sh("M90 90 L310 90 L310 360 L90 360Z",SKS,0.8)+f'<path d="{hd}" fill="{SKF}" transform="translate(6,-16)"/>'
                  +f'<ellipse cx="146" cy="282" rx="18" ry="10" fill="#E07A6A" opacity="0.35"/><ellipse cx="254" cy="282" rx="18" ry="10" fill="#E07A6A" opacity="0.35"/>'))
    s.append(f'<g transform="translate({turn*30:.1f},0)">')
    # olho único, estilo Mina (íris em degradê, pupila, 2 brilhos, reflexo, cílio grosso)
    ex,ey,rx,ry=200,228,54,42
    bt=e.get("bt",0)
    if bt<-3: brow=f"M138 {176} Q172 {174} 200 {190} Q228 {174} 262 {176} L262 {184} Q228 {182} 200 {198} Q172 {182} 138 {184}Z"
    else: brow=f"M138 {180+bt*0.5:.0f} Q200 {156-bt:.0f} 262 {180+bt*0.5:.0f} L262 {188+bt*0.5:.0f} Q200 {165-bt:.0f} 138 {188+bt*0.5:.0f}Z"
    s.append(P(brow,"#4A3020","#2A1A0A",1.6))
    if e.get("closed"):
        s.append(f'<path d="M{ex-40} {ey+2} Q{ex} {ey+26} {ex+40} {ey+2}" stroke="#2A1A0A" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{ex-36} {ey+10} l-8 8 M{ex+36} {ey+10} l8 8" stroke="#2A1A0A" stroke-width="3" stroke-linecap="round"/>')
    else:
        c=uid(); lid=e.get("lid",0)
        scl=f"M{ex-rx} {ey} C{ex-rx} {ey-ry-4} {ex+rx} {ey-ry-4} {ex+rx} {ey} C{ex+rx} {ey+ry} {ex-rx} {ey+ry} {ex-rx} {ey}Z"
        s.append(f'<clipPath id="{c}"><path d="{scl}"/></clipPath><path d="{scl}" fill="#FFFFFF"/><g clip-path="url(#{c})">')
        s.append(f'<ellipse cx="{ex}" cy="{ey-ry+4}" rx="{rx}" ry="12" fill="#D8C8E0" opacity="0.55"/>')
        gx,gy=e.get("gaze",(0,0)); ir=33; p=e.get("pup",1)
        ix,iy=ex+gx,ey+4+gy
        s.append(f'<ellipse cx="{ix}" cy="{iy}" rx="{ir}" ry="{ir*1.12:.1f}" fill="url(#{k}i)" stroke="#2A1406" stroke-width="1.4"/>')
        s.append(f'<ellipse cx="{ix}" cy="{iy+2}" rx="{ir*0.42*p:.1f}" ry="{ir*0.56*p:.1f}" fill="#120804"/>')
        s.append(f'<path d="M{ix-18} {iy+12} Q{ix} {iy+26} {ix+18} {iy+12} Q{ix} {iy+19} {ix-18} {iy+12}Z" fill="#FFFFFF" opacity="0.5"/>')
        s.append(f'<ellipse cx="{ix-9}" cy="{iy-11}" rx="8" ry="10" fill="#FFF"/><circle cx="{ix+11}" cy="{iy+12}" r="3.6" fill="#FFF"/>')
        if lid: s.append(f'<rect x="{ex-rx-2}" y="{ey-ry-6}" width="{2*rx+4}" height="{lid+6}" fill="{SK}"/>')
        s.append('</g>')
        ly=lid*0.85
        s.append(f'<path d="M{ex-rx-4} {ey-2+ly*0.3:.0f} C{ex-rx+2} {ey-ry-6+ly:.0f} {ex+rx-2} {ey-ry-6+ly:.0f} {ex+rx+4} {ey-2+ly*0.3:.0f} L{ex+rx+12} {ey-12+ly*0.3:.0f} L{ex+rx+2} {ey+2+ly*0.3:.0f} C{ex+rx-6} {ey-ry+4+ly:.0f} {ex-rx+6} {ey-ry+4+ly:.0f} {ex-rx-4} {ey+4+ly*0.3:.0f}Z" fill="#2A1A0A"/>')
        s.append(f'<path d="M{ex-14} {ey+ry+3} Q{ex} {ey+ry+6} {ex+14} {ey+ry+3}" stroke="#A07050" stroke-width="2" fill="none" stroke-linecap="round"/>')
    # nariz pequeno
    s.append(f'<path d="M202 270 Q207 276 201 280" stroke="{SKL}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    m=e.get("mouth","smile"); MI="#5A1E1E"
    if m=="smile": s.append('<path d="M180 300 Q200 312 220 300" stroke="#6A3020" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif m=="smile_big": s.append(P("M176 298 Q200 304 224 298 Q218 320 200 320 Q182 320 176 298Z",MI,"#3A1010",2)+'<path d="M186 314 Q200 308 214 314 Q208 320 200 320 Q192 320 186 314Z" fill="#E07070"/>')
    elif m=="o": s.append(P("M192 304 Q200 296 208 304 Q210 316 200 318 Q190 316 192 304Z",MI,"#3A1010",2))
    elif m=="frown": s.append('<path d="M178 312 Q200 300 222 312" stroke="#6A3020" stroke-width="3.4" fill="none" stroke-linecap="round"/>')
    elif m=="flat": s.append('<path d="M186 306 L214 306" stroke="#6A3020" stroke-width="3" stroke-linecap="round"/>')
    elif m=="talk": s.append(P("M182 300 Q200 296 218 300 Q214 318 200 318 Q186 318 182 300Z",MI,"#3A1010",2)+'<ellipse cx="200" cy="314" rx="9" ry="4" fill="#E07070"/>')
    else: s.append(P("M178 298 Q200 290 222 298 Q220 326 200 328 Q180 326 178 298Z",MI,"#3A1010",2)+'<ellipse cx="200" cy="322" rx="12" ry="5" fill="#E07070"/>')
    s.append('</g>')
    s.append('<path d="M150 124 Q200 104 250 124" stroke="#FFFFFF" stroke-width="7" fill="none" opacity="0.4" stroke-linecap="round"/><ellipse cx="236" cy="132" rx="14" ry="7" fill="#FFFFFF" opacity="0.35"/>')
    return "".join(s)

def body(back=False):
    k=uid(); s=[]
    s.append(f'<defs><linearGradient id="{k}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EECAA2"/><stop offset="1" stop-color="{SK}"/></linearGradient>'
             f'<linearGradient id="{k}w" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C89058"/><stop offset="1" stop-color="{WDS}"/></linearGradient></defs>')
    SKF=f"url(#{k}s)"
    club=("M300 600 L318 596 C330 650 344 700 352 760 C360 790 356 812 336 816 C312 820 300 800 300 770 C298 720 300 660 300 600Z")
    if back: club=mirror(club)
    def club_draw():
        o=P(club,f"url(#{k}w)",WDL)+clip(club,sh("M296 600 L310 600 L320 820 L296 820Z",WDS))
        cx=0 if not back else 1
        o+=f'<g transform="{"" if not back else "translate(400,0) scale(-1,1)"}"><ellipse cx="330" cy="740" rx="6" ry="9" fill="{WDS}" stroke="{WDL}" stroke-width="1.6"/><ellipse cx="318" cy="690" rx="4" ry="6" fill="{WDS}" stroke="{WDL}" stroke-width="1.4"/><path d="M326 780 L344 774 M332 800 L350 792" stroke="{WDL}" stroke-width="1.4"/></g>'
        return o
    # pernas grossas
    legL="M136 640 C130 680 132 720 138 760 L188 760 C190 720 194 680 194 640Z"
    ftL="M136 752 C116 758 104 776 108 790 C112 800 130 802 160 801 C186 800 196 796 194 784 C192 770 190 760 188 752Z"
    for i,(L,F) in enumerate(((legL,ftL),(mirror(legL),mirror(ftL)))):
        lf=LIFT[0][i]
        s.append(f'<g transform="translate(0,{-24*lf:.1f}) translate(0,640) scale(1,{1-0.1*lf:.3f}) translate(0,-640)">')
        s.append(P(L,SKF,SKL)+clip(L,sh("M120 640 L160 640 L156 770 L120 770Z" if i==0 else "M240 640 L280 640 L280 770 L244 770Z",SKS)))
        s.append(P(F,SKF,SKL)+clip(F,sh("M100 790 L300 790 L300 806 L100 806Z",SKS))+clip(F,f'<path d="M100 776 L300 776 L300 806 L100 806Z" fill="#7A5A3A"/>'))
        s.append('<path d="M130 760 L180 790 M180 760 L130 790" stroke="#7A5A3A" stroke-width="5"/>' if i==0 else '<path d="M270 760 L220 790 M220 760 L270 790" stroke="#7A5A3A" stroke-width="5"/>')
        s.append('</g>')
    if False:
        for x in (118,132,146,160):
            s.append(f'<path d="M{x} 786 Q{x+3} 794 {x+7} 788" stroke="{SKL}" stroke-width="1.5" fill="none"/>'+f'<path d="M{400-x} 786 Q{400-x-3} 794 {400-x-7} 788" stroke="{SKL}" stroke-width="1.5" fill="none"/>')
    # calça rasgada com remendo
    pants="M112 560 L288 560 C296 600 300 640 300 690 L276 682 L262 694 L246 680 L230 692 L214 682 L204 560 L196 560 L186 682 L170 692 L154 680 L138 694 L124 682 L100 690 C100 640 104 600 112 560Z"
    s.append(P(pants,PA,PAL)+clip(pants,sh("M96 556 L150 556 L140 700 L96 700Z",PAS)+sh("M196 556 L204 556 L214 700 L186 700Z",PAS)))
    pt="M238 610 L270 606 L272 640 L240 644Z" if not back else "M130 606 L162 610 L160 644 L128 640Z"
    s.append(P(pt,"#A84A3A","#5A1A10",1.6)+f'<path d="{pt}" fill="none" stroke="#F0E0C0" stroke-width="1.4" stroke-dasharray="4 4" transform="translate(0,0)"/>')
    for side in ("l","r"):
        fr=ARMS[0][side]["front"]
        if not fr: s.append(arm_svg(side,SKF,back,"all"))
        elif fr!="full": s.append(arm_svg(side,SKF,back,"upper"))
    # tronco com barriga
    torso="M136 362 Q200 352 264 362 C296 370 310 392 308 424 C306 452 314 490 314 524 C314 552 300 568 280 572 Q200 584 120 572 C100 568 86 552 86 524 C86 490 94 452 92 424 C90 392 104 370 136 362Z"
    s.append(P(torso,SKF,SKL)+clip(torso,sh("M80 360 L320 360 L320 392 Q200 408 80 392Z",SKS)+sh("M80 520 Q200 560 320 520 L320 590 L80 590Z",SKS)))
    if not back:
        s.append(f'<path d="M160 430 Q176 446 198 436 M240 430 Q224 446 202 436" stroke="{SKL}" stroke-width="1.6" fill="none" opacity="0.7"/><ellipse cx="200" cy="510" rx="5" ry="7" fill="{SKS}" stroke="{SKL}" stroke-width="1.4"/>')
        s.append('<path d="M150 470 Q200 456 250 470" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.25" stroke-linecap="round"/>')
        vL="M136 362 C104 370 90 392 92 424 C94 452 86 490 86 524 C86 552 100 568 120 572 L150 574 C152 520 156 460 166 410 C172 384 176 370 176 358Z"
        tun="M136 362 Q200 384 264 362 C296 370 310 392 308 424 C306 452 314 490 314 524 C314 552 300 568 280 572 Q200 584 120 572 C100 568 86 552 86 524 C86 490 94 452 92 424 C90 392 104 370 136 362Z"
        s.append(P(tun,LE,LEL)+clip(tun,sh("M80 360 L130 360 L130 580 L80 580Z",LES)))
        s.append(P("M126 420 L160 414 L158 446 L124 450Z","#A8885A","#3E2A14",1.6)+'<path d="M128 424 L156 444 M156 418 L128 446" stroke="#5A3A1A" stroke-width="1.6"/>')
        s.append(P("M250 480 L280 476 L282 504 L252 508Z","#6A8A5A","#2A3A1A",1.6))

    else:
        vb="M136 362 Q200 352 264 362 C296 370 310 392 308 424 C306 452 314 490 314 524 C314 552 300 568 280 572 Q200 584 120 572 C100 568 86 552 86 524 C86 490 94 452 92 424 C90 392 104 370 136 362Z"
        s.append(P(vb,LE,LEL)+clip(vb,sh("M80 360 L120 360 L120 580 L80 580Z",LES)+sh("M80 360 L320 360 L320 386 Q200 400 80 386Z",LES)))
        s.append(P("M170 420 L230 420 L236 470 L164 470Z","#A84A3A","#5A1A10",1.6))
        s.append('<path d="M200 380 L200 560" stroke="#3E2410" stroke-width="1.6" opacity="0.6"/>')
    # cinto
    s.append(P("M90 552 Q200 572 310 552 L312 572 Q200 592 88 572Z","#C8A86A","#6A5020"))
    if not back: s.append('<path d="M196 580 Q190 606 184 626 M206 580 Q212 604 220 622" stroke="#C8A86A" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="200" cy="578" r="9" fill="#B8984A" stroke="#6A5020" stroke-width="2"/>')
    s.append(f'<g transform="translate(0,262)">{head(back=back) if back else ""}</g>' if False else "")
    return "".join(s)

LIFT=[(0.0,0.0)]
ARMS=[{"l":dict(ts=0,te=0,hand="fist",front=False),"r":dict(ts=0,te=0,hand="fist",front=False)}]
import math
SH={"l":(100,398),"r":(300,398)}; EL={"l":(86,490),"r":(314,490)}; HA={"l":(86,622),"r":(314,622)}
UA,FA=math.dist(SH["l"],EL["l"]),math.dist(EL["l"],HA["l"])
def ik(side,T,bend=1):
    """ângulos (ombro, cotovelo) em graus para o punho alcançar T, com os formatos originais do braço."""
    S,E,H=SH[side],EL[side],HA[side]
    dx,dy=T[0]-S[0],T[1]-S[1]; d=max(abs(UA-FA)+1,min(UA+FA-0.5,math.hypot(dx,dy)))
    base=math.atan2(dy,dx); c=(UA*UA+d*d-FA*FA)/(2*UA*d); c=max(-1,min(1,c))
    sg=(1 if side=="l" else -1)*bend
    au=base+sg*math.acos(c)
    Ex,Ey=S[0]+UA*math.cos(au),S[1]+UA*math.sin(au)
    af=math.atan2(T[1]-Ey,T[0]-Ex)
    au0=math.atan2(E[1]-S[1],E[0]-S[0]); af0=math.atan2(H[1]-E[1],H[0]-E[0])
    ts=math.degrees(au-au0); te=math.degrees(af-af0)-ts
    while te>180: te-=360
    while te<-180: te+=360
    return ts,te
def hand_extra(side,hand,SKF):
    """dedos sobre o punho original (no referencial do braço em repouso: dedos para baixo)."""
    sx=1 if side=="l" else -1; cx=86 if side=="l" else 314
    def fing(x,y0,L,w=11): return P(f"M{x-w/2} {y0} L{x-w/2} {y0+L-w/2} Q{x} {y0+L+w*0.6} {x+w/2} {y0+L-w/2} L{x+w/2} {y0}Z",SKF,SKL,1.6)
    if hand=="two": return fing(cx-8*sx,640,46)+fing(cx+8*sx,640,50)
    if hand=="one": return fing(cx+4*sx,640,52)
    if hand=="thumb": return P(f"M{cx+22*sx} 600 Q{cx+48*sx} 596 {cx+58*sx} 604 Q{cx+60*sx} 616 {cx+48*sx} 618 Q{cx+34*sx} 618 {cx+22*sx} 620Z",SKF,SKL,1.6)
    if hand=="open": return fing(cx-14*sx,636,34,10)+fing(cx-3*sx,640,40,10)+fing(cx+8*sx,640,38,10)+fing(cx+18*sx,636,30,9)
    return ""
def arm_svg(side,SKF,back,part):
    A=ARMS[0][side]; S,E=SH[side],EL[side]
    armL="M108 372 C72 380 56 420 56 470 C54 520 58 560 64 596 L112 596 C110 560 112 520 116 480 C118 440 124 410 136 392Z"
    brL="M60 556 L114 556 L114 590 L62 592Z"
    fistL="M58 588 C50 600 50 628 60 642 C70 654 100 656 112 642 C120 630 120 604 114 588Z"
    ar,br,fi=(armL,brL,fistL) if side=="l" else (mirror(armL),mirror(brL),mirror(fistL))
    k=uid()
    up=f'<clipPath id="{k}u"><rect x="-200" y="-200" width="800" height="{500+200}"/></clipPath><clipPath id="{k}d"><rect x="-200" y="482" width="800" height="600"/></clipPath>'
    shade=sh("M40 380 L80 380 L84 600 L40 600Z" if side=="l" else "M320 380 L360 380 L360 600 L316 600Z",SKS)
    arm_full=P(ar,SKF,SKL)+clip(ar,shade)
    lower=f'<g clip-path="url(#{k}d)">{arm_full}</g>'+P(br,LE,LEL)+f'<path d="{br}" fill="none" stroke="#D8B080" stroke-width="1.2" stroke-dasharray="3 3"/>'
    lower+=P(fi,SKF,SKL)+clip(fi,sh("M40 586 L130 586 L130 600 L40 600Z" if side=="l" else "M270 586 L360 586 L360 600 L270 600Z",SKS))
    if not back:
        lower+=('<path d="M62 612 Q74 616 84 610 M64 626 Q76 630 88 624 M66 640 Q78 642 92 636" stroke="{0}" stroke-width="1.6" fill="none"/>' if side=="l" else '<path d="M338 612 Q326 616 316 610 M336 626 Q324 630 312 624 M334 640 Q322 642 308 636" stroke="{0}" stroke-width="1.6" fill="none"/>').format(SKL)
        lower+=hand_extra(side,A.get("hand","fist"),SKF)
    elbow=f'<circle cx="{E[0]}" cy="{E[1]}" r="27" fill="{SKF}"/>'
    ts,te=A["ts"],A["te"]
    U=f'<g transform="rotate({ts:.1f} {S[0]} {S[1]})">{up}<g clip-path="url(#{k}u)">{arm_full}</g>{elbow if abs(te)>8 else ""}</g>'
    D=f'<g transform="rotate({ts:.1f} {S[0]} {S[1]}) rotate({te:.1f} {E[0]} {E[1]})">{up if part=="lower" else ""}{lower}</g>'
    if part=="upper": return U
    if part=="lower": return D
    return U+D
def ciclope_fig(expr="sereno", back=False, arms=None, lift=(0,0), tilt=0.0, turn=0.0, **kw):
    """arms: {'l': dict(T=(x,y) ou ts/te, hand, front), 'r': ...} no referencial do corpo (400x806)."""
    A={"l":dict(ts=0,te=0,hand="fist",front=False),"r":dict(ts=0,te=0,hand="fist",front=False)}
    for sd,v in (arms or {}).items():
        v=dict(v)
        if "T" in v: v["ts"],v["te"]=ik(sd,v.pop("T"),v.pop("bend",1))
        A[sd].update(v)
    ARMS[0]=A; LIFT[0]=lift
    SKF0=f"url(#cyc_skin)"
    o=body(back)
    o+=f'<g transform="rotate({tilt:.1f} 200 360) translate(0,30)">{head(expr,back,turn=turn,**kw)}</g>'
    for sd in ("l","r"):
        if A[sd]["front"]=="full": o+=arm_svg(sd,SKF0,back,"all")
        elif A[sd]["front"]: o+=arm_svg(sd,SKF0,back,"lower")
    return '<defs><linearGradient id="cyc_skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EECAA2"/><stop offset="1" stop-color="#E2B88E"/></linearGradient></defs>'+o

