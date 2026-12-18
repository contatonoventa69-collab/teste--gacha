"""Personagens no formato Mina v2 (parametrizado) + objetos, traço Oficial GL2."""
import re, subprocess
_n=[0]
def uid():
    _n[0]+=1; return f"c{_n[0]}"
LW=2.2
def P(d, fill, line, w=LW):
    return f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def clip(shape, inner):
    c=uid(); return f'<clipPath id="{c}"><path d="{shape}"/></clipPath><g clip-path="url(#{c})">{inner}</g>'
def sh(d, col, op=1.0): return f'<path d="{d}" fill="{col}" opacity="{op}"/>'
def mirror(d):
    toks=re.findall(r'[A-Za-z]|-?\d+\.?\d*', d); out=[]; x=True
    for t in toks:
        if t.isalpha(): out.append(t); x=True; continue
        v=float(t); v=400-v if x else v; out.append(f"{v:g}"); x=not x
    return " ".join(out)
def lg(i, a, b, c=None):
    st=f'<stop offset="0" stop-color="{a}"/>'+(f'<stop offset="0.55" stop-color="{c}"/>' if c else "")+f'<stop offset="1" stop-color="{b}"/>'
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient>'

def lock_curve(pts):
    d=""
    for i in range(1,len(pts)):
        (x0,y0),(x1,y1)=pts[i-1],pts[i]
        if y1<y0: cx,cy=x0+(x1-x0)*0.2,y0-(y0-y1)*0.75
        else: cx,cy=x0+(x1-x0)*0.25,y0+(y1-y0)*0.85
        d+=f"Q{cx:.1f} {cy:.1f} {x1} {y1} "
    return d

FACE="M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 C280 306 308 262 308 200 C308 128 262 92 200 92 C138 92 92 128 92 200Z"

def eye(cx, side, C, k):
    cy=250+C.get("eye_dy",0); sc=C.get("eye_s",1.0); o=[]
    def X(v): return cx+(v-cx)*sc
    ex, ix = cx+31*side*sc, cx-28*side*sc
    h=sc
    scl=(f"M{ix} {cy-14*h} C{ix+8*side*sc} {cy-34*h} {ex-14*side*sc} {cy-38*h} {ex} {cy-22*h} "
         f"C{ex+2*side*sc} {cy+8*h} {ex-6*side*sc} {cy+34*h*C.get('eye_hy',1)} {cx} {cy+36*h*C.get('eye_hy',1)} C{ix+4*side*sc} {cy+34*h*C.get('eye_hy',1)} {ix-3*side*sc} {cy+10*h} {ix} {cy-14*h}Z")
    c=uid()
    o.append(f'<clipPath id="{c}"><path d="{scl}"/></clipPath><path d="{scl}" fill="{C.get("sclera","#FFFFFF")}"/><g clip-path="url(#{c})">')
    lid=C.get("lid",0)
    o.append(sh(f"M{cx-40} {cy-50} L{cx+40} {cy-50} L{cx+40} {cy-14*h+lid} Q{cx} {cy-2*h+lid} {cx-40} {cy-14*h+lid}Z","#C8B8D8",0.5))
    icx=cx+2*side*sc
    gx,gy=C.get("gaze",(0,0)); o.append(f'<g transform="translate({gx},{gy})">')
    o.append(f'<ellipse cx="{icx}" cy="{cy+4*h}" rx="{22*sc*C.get("iris_s",1)}" ry="{30*sc*C.get("iris_s",1)}" fill="url(#{k}i)"/>')
    o.append(f'<ellipse cx="{icx}" cy="{cy+4*h}" rx="{22*sc}" ry="{30*sc}" fill="none" stroke="{C["iris"][0]}" stroke-width="1.6" opacity="0.7"/>')
    o.append(f'<ellipse cx="{icx}" cy="{cy+6*h}" rx="{9*sc*C.get("pup",1)}" ry="{13*sc*C.get("pup",1)}" fill="{C.get("pupc","#0B0E1A")}"/>')
    o.append(f'<path d="M{icx-16*sc} {cy+16*h} Q{icx} {cy+30*h} {icx+16*sc} {cy+16*h} Q{icx} {cy+24*h} {icx-16*sc} {cy+16*h}Z" fill="#FFFFFF" opacity="0.45"/>')
    o.append(f'<ellipse cx="{icx-8*side*sc}" cy="{cy-9*h}" rx="{8.5*sc}" ry="{10*sc}" fill="#FFFFFF"/><circle cx="{icx+9*side*sc}" cy="{cy+15*h}" r="{3.6*sc}" fill="#FFFFFF"/>')
    o.append('</g>')
    if lid: o.append(f'<path d="M{cx-40} {cy-50} L{cx+40} {cy-50} L{cx+40} {cy-14*h+lid} Q{cx} {cy-2*h+lid} {cx-40} {cy-14*h+lid}Z" fill="{C["sk"]}"/>')
    o.append('</g>')
    t=C.get("lash_t",1.0); fl=C.get("flick",1.0); lc=C.get("lashc","#2B1630")
    ly=lid*0.85
    lash=(f"M{ix-2*side} {cy-12*h+ly} C{ix+8*side*sc} {cy-36*h+ly} {ex-14*side*sc} {cy-41*h+ly} {ex+4*side} {cy-25*h+ly} "
          f"L{ex+13*side*fl} {cy-31*h*fl+ly} L{ex+7*side} {cy-18*h+ly} L{ex+3*side} {cy-14*h+ly} "
          f"C{ex-10*side*sc} {cy-(41-10*t)*h+ly} {ix+10*side*sc} {cy-(39-10*t)*h+ly} {ix-2*side} {cy-12*h+ly}Z")
    o.append(f'<path d="{lash}" fill="{lc}"/>')
    o.append(f'<path d="M{cx-12*sc} {cy+37*h*C.get("eye_hy",1)} Q{cx} {cy+39.5*h*C.get("eye_hy",1)} {cx+12*sc} {cy+37*h*C.get("eye_hy",1)}" stroke="#7A4A60" stroke-width="1.8" fill="none" stroke-linecap="round" opacity="0.6"/>')
    bt=C.get("brow_tilt",0)
    C=dict(C); C["brow_dy"]=C.get("brow_dy",0)+C.get("brow_dyLR",(0,0))[0 if side<0 else 1]
    o.append(f'<path d="M{ix-1*side} {cy-48*h+C.get("brow_dy",0)-bt} Q{cx+2*side} {cy-58*h+C.get("brow_dy",0)} {ex+2*side} {cy-50*h+C.get("brow_dy",0)+bt}" stroke="{C["browc"]}" stroke-width="{C.get("brow_w",2.6)}" fill="none" stroke-linecap="round"/>')
    if C.get("bags"): o.append(f'<path d="M{cx-14*sc} {cy+46*h} Q{cx} {cy+50*h} {cx+16*sc} {cy+44*h}" stroke="{C["skL"]}" stroke-width="1.3" fill="none" opacity="0.7"/>')
    return "".join(o)

def char(C):
    k=uid(); d=[]
    d.append(lg(k+"h",*C["hairg"])); d.append(lg(k+"i",*C["irisg"]))
    d.append(f'<filter id="{k}b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter>')
    d.append(f'<radialGradient id="{k}r"><stop offset="0" stop-color="{C["blush"]}" stop-opacity="0.5"/><stop offset="1" stop-color="{C["blush"]}" stop-opacity="0"/></radialGradient>')
    HAIR=f"url(#{k}h)"; s=[]
    SK,SKL,SKS=C["sk"],C["skL"],C["skS"]
    HL,HS=C["hairL"],C["hairS"]
    for x in C.get("behind",[]): s.append(x)
    if C.get("back"):
        b=C["back"]; s.append(P(b,HAIR,HL)+clip(b,f'<path d="M120 250 Q200 230 280 250 L300 {C.get("back_bot",430)} L100 {C.get("back_bot",430)}Z" fill="{HS}" opacity="0.6" filter="url(#{k}b)"/>'))
    for x in C.get("back_extra",[]): s.append(x.replace("HAIR",HAIR))
    body_start=len(s)
    neck="M181 318 L219 318 L221 372 L179 372Z"
    s.append(P(neck,SK,SKL)+clip(neck,sh("M170 310 L230 310 L230 342 Q200 352 170 342Z",SKS)))
    # pernas / meias / calça
    legL="M164 566 C160 610 165 640 168 664 C163 700 170 740 177 768 L190 768 C191 740 195 700 193 664 C194 640 197 610 197 566Z"
    if C.get("legs","skin")!="pants":
        lc,ll=(SK,SKL) if C["legs"]=="skin" else C["legs"]
        for L_ in (legL,mirror(legL)): s.append(P(L_,lc,ll))
        s.append(clip(legL,sh("M150 560 L200 560 L200 604 Q180 612 150 604Z",C.get("legS",SKS)))+clip(mirror(legL),sh("M200 560 L250 560 L250 604 Q220 612 200 604Z",C.get("legS",SKS))))
        if C.get("socks"):
            scol,sl,ss=C["socks"]
            sockL="M166 650 C163 700 170 740 177 768 L190 768 C191 740 195 700 194 650Z"
            for so in (sockL,mirror(sockL)):
                s.append(P(so,scol,sl)+clip(so,sh("M150 640 L176 640 L176 780 L150 780Z",ss)+sh("M224 640 L250 640 L250 780 L224 780Z",ss)))
            s.append(f'<path d="M166 662 L194 662 M206 662 L234 662" stroke="{sl}" stroke-width="1.4"/>')
    # sapatos
    s.append(C["shoes"]())
    # parte de baixo
    s.append(C["lower"]())
    pose=C.get("pose")
    if pose: s.append(pose["back"](C))
    else:
        # braços
        armL="M150 372 C136 376 128 392 126 410 C122 440 120 470 120 500 L142 502 C142 472 146 444 150 420Z"
        a,al,ash=C["sleeve"]
        for arm in (armL,mirror(armL)):
            s.append(P(arm,a,al)+clip(arm,sh("M110 380 L132 380 L128 510 L110 510Z",ash)+sh("M268 380 L290 380 L290 510 L272 510Z",ash)))
        cuffL="M119 496 L143 498 L143 512 L118 510Z"
        cu,cul=C["cuff"]
        for cf in (cuffL,mirror(cuffL)): s.append(P(cf,cu,cul))
        handL="M121 510 C116 522 115 536 118 548 C120 556 124 561 129 561 C134 561 137 556 138 550 C140 540 141 528 142 512Z"
        for hd in (handL,mirror(handL)): s.append(P(hd,SK,SKL))
        s.append(f'<path d="M138 516 C131 522 130 532 134 540 M262 516 C269 522 270 532 266 540" stroke="{SKL}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
        s.append(f'<path d="M122 546 Q127 552 133 550 M278 546 Q273 552 267 550 M120 536 Q124 540 128 539 M280 536 Q276 540 272 539" stroke="{SKL}" stroke-width="1.3" fill="none" stroke-linecap="round"/>')
        s.append(clip(handL,sh("M110 506 L150 506 L150 520 L110 518Z",SKS))+clip(mirror(handL),sh("M250 506 L290 506 L290 518 L250 520Z",SKS)))
    # tronco
    s.append(C["upper"]())
    if pose: s.append(pose["front"](C))
    if C.get("body_s"):
        kx,ky=C["body_s"]
        s[body_start:]=[f'<g transform="translate(200,340) scale({kx},{ky}) translate(-200,-340)">'+"".join(s[body_start:])+'</g>']
    if pose and pose.get("mid"): s.append(pose["mid"](C))
    # orelhas (cabelo curto)
    if C.get("ears"):
        earL="M96 232 C80 228 78 252 84 266 C88 276 96 278 102 272Z"
        for e in (earL,mirror(earL)): s.append(P(e,SK,SKL))
        s.append(f'<path d="M92 244 Q86 254 92 264 M308 244 Q314 254 308 264" stroke="{SKL}" stroke-width="1.5" fill="none"/>')
    # rosto
    front=C["front"]
    s.append(P(FACE,SK,SKL))
    fs=f'<path d="{front}" fill="{SKS}" opacity="{C.get("fs_op",1)}" transform="translate(0,10)"/>'
    s.append(clip(FACE,fs+f'<ellipse cx="138" cy="292" rx="28" ry="16" fill="url(#{k}r)"/><ellipse cx="262" cy="292" rx="28" ry="16" fill="url(#{k}r)"/>'))
    if C.get("wrinkle"): s.append(f'<path d="M150 316 Q160 322 168 320 M250 316 Q240 322 232 320" stroke="{SKL}" stroke-width="1.3" fill="none" opacity="0.6"/>')
    s.append(eye(150,-1,C,k)+eye(250,1,C,k))
    s.append(f'<path d="M202 292 Q205 296 201 298" stroke="{SKL}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    s.append(C.get("mouth",'<path d="M186 310 Q200 320 214 310 Q200 316 186 310Z" fill="#B44C5A" stroke="#9A3848" stroke-width="1.6" stroke-linejoin="round"/>'))
    for x in C.get("face_extra",[]): s.append(x)
    s.append(P(front,HAIR,HL)+clip(front,sh("M40 0 L360 0 L360 400 L40 400Z",HS,0.75)+f'<path d="{front}" fill="{HAIR}" transform="translate(0,-13) scale(1,0.985)"/>'))
    for x in C.get("hair_lines",[]): s.append(x)
    s.append(C.get("shine",'<path d="M118 92 Q150 66 196 64 L190 76 Q154 80 126 100Z M206 64 Q252 66 282 92 L274 100 Q246 80 212 76Z" fill="#FFFFFF" opacity="0.6"/>'))
    for x in C.get("top_extra",[]): s.append(x)
    return "".join(d), "".join(s)

# ---------------- DAVI ----------------
def davi():
    SK,SKL,SKS="#F6D7C0","#B98266","#E6B79C"
    RED,REDL,REDS="#E0474C","#8A1C26","#B8303A"
    JE,JEL,JES="#4D6FA8","#22345E","#3A5688"
    pts=[(110,214),(124,180),(138,212),(156,168),(170,206),(190,164),(204,204),(222,168),(236,208),(256,172),(270,210),(284,184),(292,218)]
    outer="M300 250 C318 200 318 150 306 128 L324 116 L300 106 C288 74 262 56 236 50 L246 28 L216 42 L204 20 L188 42 L160 30 L164 52 C130 62 108 84 98 110 L76 108 L92 132 C82 160 82 200 100 250 "
    front=outer+"Q100 236 "+f"{pts[0][0]} {pts[0][1]} "+lock_curve(pts)+"Q298 236 300 250Z"
    def upper():
        o=[]
        hood="M150 372 C150 350 176 340 200 346 C224 340 250 350 250 372 L240 386 L160 386Z"
        o.append(P(hood,RED,REDL)+clip(hood,sh("M140 340 L260 340 L260 360 L140 360Z",REDS,0.6)))
        torso="M164 366 Q200 360 236 366 C252 370 258 382 258 398 C256 430 254 460 254 498 Q200 506 146 498 C146 460 144 430 142 398 C142 382 148 370 164 366Z"
        o.append(P(torso,RED,REDL)+clip(torso,sh("M130 360 L270 360 L270 392 Q200 404 130 392Z",REDS,0.7)+sh("M130 360 L166 360 L170 510 L130 510Z",REDS,0.7)+sh("M130 484 L270 484 L270 510 L130 510Z",REDS,0.8)))
        o.append(P("M178 362 Q200 384 222 362 Q200 356 178 362Z",SK,SKL))
        o.append(P("M170 448 L230 448 L238 486 L162 486Z",RED,REDL,1.8)+f'<path d="M172 452 L166 482 M228 452 L234 482" stroke="{REDL}" stroke-width="1.2" opacity="0.6"/>')
        o.append('<path d="M188 380 L186 420 M212 380 L214 420" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/><circle cx="186" cy="422" r="3.4" fill="#E8E8EE" stroke="#8E96B0"/><circle cx="214" cy="422" r="3.4" fill="#E8E8EE" stroke="#8E96B0"/>')
        o.append(P("M146 490 Q200 498 254 490 L254 504 Q200 512 146 504Z",REDS,REDL,1.8))
        return "".join(o)
    def lower():
        pants="M150 500 L250 500 C252 560 248 660 242 768 L208 768 C206 680 204 600 202 548 L198 548 C196 600 194 680 192 768 L158 768 C152 660 148 560 150 500Z"
        o=P(pants,JE,JEL)+clip(pants,sh("M140 496 L180 496 L176 780 L140 780Z",JES,0.7)+sh("M196 540 L204 540 L210 780 L190 780Z",JES))
        o+=f'<path d="M168 520 Q176 540 190 536 M232 520 Q224 540 210 536 M200 504 L200 540 M150 760 L192 760 M208 760 L242 760" stroke="{JEL}" stroke-width="1.3" fill="none" opacity="0.7"/>'
        o+='<path d="M172 506 L168 600 M228 506 L232 600" stroke="#F2C14E" stroke-width="1" stroke-dasharray="3 3" opacity="0.6"/>'
        return o
    def shoes():
        snL="M158 760 C146 764 136 778 138 792 C140 802 156 804 180 803 C196 802 200 796 199 786 C198 774 196 764 192 760Z"
        o=""
        for sn in (snL,mirror(snL)):
            o+=P(sn,"#FFFFFF","#7C8296")+clip(sn,sh("M130 790 L270 790 L270 810 L130 810Z","#C8CCDA"))
        o+=P("M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z","#E0474C","#8A1C26",1.6)+P(mirror("M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z"),"#E0474C","#8A1C26",1.6)
        o+='<path d="M164 768 L184 772 M162 776 L184 778 M236 768 L216 772 M238 776 L216 778" stroke="#7C8296" stroke-width="1.6"/>'
        return o
    C=dict(sk=SK,skL=SKL,skS=SKS,hairL="#4A2A18",hairS="#5A341E",hairg=("#9C6A44","#5E3A22"),irisg=("#123C24","#1F8A4E","#9CE6B0"),iris=("#0C2A18",),
           blush="#F0A090",browc="#4A2A18",brow_w=3.4,lash_t=0.55,flick=0.35,lashc="#2A1A14",eye_s=0.92,ears=True,
           front=front,legs="pants",shoes=shoes,lower=lower,upper=upper,sleeve=(RED,REDL,REDS),cuff=(REDS,REDL),
           mouth='<path d="M188 312 Q200 318 212 311" stroke="#9A4A44" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
           hair_lines=['<path d="M150 70 Q140 110 140 160 M200 46 L196 110 M252 70 Q262 110 262 160" stroke="#4A2A18" stroke-width="1.4" fill="none" opacity="0.5"/>'],
           shine='<path d="M128 96 Q156 74 194 72 L188 84 Q160 88 136 104Z M210 72 Q246 74 272 96 L264 104 Q242 88 214 84Z" fill="#FFE8D0" opacity="0.5"/>')
    return C

# ---------------- LARA ----------------
def lara():
    SK,SKL,SKS="#FBEDEA","#C9A0A0","#E8CCD2"
    BK,BKL,BKS="#2A2434","#0C0812","#18121F"
    back="M80 150 C72 80 130 34 200 34 C270 34 328 80 320 150 C326 300 330 420 332 540 L310 532 L292 544 L272 534 L250 546 L150 546 L128 534 L108 544 L90 532 L68 540 C70 420 74 300 80 150Z"
    pts=[(98,204)]+[(x, 204 if i%2==0 else 198) for i,x in enumerate(range(116,300,16))]+[(302,204)]
    pts=[(98,204),(130,206),(150,200),(176,207),(200,201),(224,207),(250,200),(270,206),(302,204)]
    outer="M300 204 C330 180 330 120 300 90 C270 52 230 40 200 40 C170 40 130 52 100 90 C70 120 70 180 100 204 "
    front=outer+"".join(f"L{x} {y} " for x,y in pts)+"Z"
    lockL="M96 196 L120 200 L122 360 L100 364 L98 300Z"
    def upper():
        o=[]
        torso="M168 366 Q200 360 232 366 C246 370 254 380 254 396 C252 420 246 446 246 470 L154 470 C154 446 148 420 146 396 C146 380 154 370 168 366Z"
        o.append(P(torso,BK,BKL)+clip(torso,sh("M130 360 L166 360 L170 480 L130 480Z",BKS)))
        o.append(P("M174 362 Q160 378 168 392 Q186 396 198 378 Z","#FFFFFF","#8E96B0",1.8)+P(mirror("M174 362 Q160 378 168 392 Q186 396 198 378 Z"),"#FFFFFF","#8E96B0",1.8))
        o.append('<path d="M200 380 L200 466" stroke="#0C0812" stroke-width="1.4"/>'+"".join(f'<circle cx="200" cy="{y}" r="2.6" fill="#8A6AB0"/>' for y in (404,428,452)))
        o.append(P("M154 466 L246 466 L246 478 L154 478Z","#4A2E5E","#1C1028",1.8))
        o.append(P("M190 380 L200 372 L210 380 L200 388Z","#8A6AB0","#3A2450",1.4))
        return "".join(o)
    def lower():
        sk="M154 476 L246 476 C262 520 278 570 294 612 Q276 622 258 614 Q240 624 222 616 Q208 626 200 618 Q192 626 178 616 Q160 624 142 614 Q124 622 106 612 C122 570 138 520 154 476Z"
        o=P(sk,BK,BKL)+clip(sk,sh("M100 470 L150 470 L120 640 L100 640Z",BKS)+sh("M100 590 L300 590 L300 640 L100 640Z","#4A2E5E",0.35))
        o+=f'<path d="M176 480 L150 614 M200 480 L200 618 M224 480 L250 614" stroke="{BKL}" stroke-width="1.5"/>'
        o+='<path d="M108 610 Q124 618 142 612 Q160 620 178 614 Q192 622 200 616 Q208 622 222 614 Q240 620 258 612 Q276 618 292 610" stroke="#8A6AB0" stroke-width="2" fill="none" opacity="0.7"/>'
        return o
    def shoes():
        bL="M166 700 L194 700 L196 778 C197 792 192 802 178 803 C160 804 150 800 150 792 C150 780 160 772 166 760Z"
        o=""
        for b in (bL,mirror(bL)):
            o+=P(b,"#24202C","#08060C")+clip(b,sh("M140 794 L260 794 L260 810 L140 810Z","#0C0A10")+sh("M160 696 L172 696 L170 790 L156 790Z","#3A3446",0.8))
        o+='<path d="M170 716 L192 720 M170 734 L192 738 M230 716 L208 720 M230 734 L208 738" stroke="#8A6AB0" stroke-width="1.6"/>'
        o+='<path d="M158 786 Q164 778 172 778 M242 786 Q236 778 228 778" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.4"/>'
        return o
    C=dict(sk=SK,skL=SKL,skS=SKS,hairL="#0E0A18",hairS="#141020",hairg=("#4A4060","#1A1426","#2C2440"),irisg=("#2A0E44","#7A3AC0","#D8B0FF"),iris=("#1E0830",),
           blush="#D890B0",browc="#1A1424",lash_t=1.15,lid=4,
           back=back,back_bot=540,legs=("#3A3046","#120E18"),legS="#241C2E",shoes=shoes,lower=lower,upper=upper,
           sleeve=(BK,BKL,BKS),cuff=("#FFFFFF","#8E96B0"),front=front,
           back_extra=[P(lockL,"HAIR","#0E0A18"),P(mirror(lockL),"HAIR","#0E0A18")],
           mouth='<path d="M190 312 Q200 316 210 312" stroke="#7A3A5A" stroke-width="2" fill="none" stroke-linecap="round"/>',
           shine='<path d="M114 98 Q150 70 196 68 L190 80 Q154 84 122 106Z M206 68 Q252 70 286 98 L278 106 Q246 84 212 80Z" fill="#B8A8E0" opacity="0.55"/>',
           top_extra=[P("M262 78 Q276 62 290 70 Q282 86 262 78Z M262 78 Q262 56 248 54 Q244 72 262 78Z","#5A2A7A","#2A0E40",1.8)+'<circle cx="262" cy="77" r="4.4" fill="#C8A0F0"/>'])
    C["front_locks"]=True
    return C

# ---------------- SEU OTÁVIO ----------------
def otavio():
    SK,SKL,SKS="#E8C0A0","#A07050","#D4A584"
    pts=[(104,170),(118,150),(130,166),(146,140),(160,156)]
    outer="M300 220 C312 170 312 130 296 104 C272 66 236 52 200 52 C164 52 124 66 102 104 C88 130 88 170 100 220 "
    front=outer+"Q100 190 104 170 Q150 120 200 118 Q252 116 286 150 Q298 180 300 220Z"
    def upper():
        o=[]
        torso="M164 366 Q200 360 236 366 C254 370 260 382 260 400 C258 432 256 462 256 500 Q200 508 144 500 C144 462 142 432 140 400 C140 382 146 370 164 366Z"
        o.append(P(torso,"#B8D0E8","#5A7490"))
        o.append(P("M180 362 L200 384 L220 362 L212 360 L200 374 L188 360Z","#DCE8F4","#5A7490",1.8))
        cardL="M164 366 C150 370 142 382 142 400 C142 432 144 462 144 500 L186 504 L190 420 L196 388 L184 366Z"
        for cd in (cardL,mirror(cardL)):
            o.append(P(cd,"#8A6A48","#4A3018")+clip(cd,sh("M130 360 L160 360 L162 510 L130 510Z","#6E5236")))
        o.append('<path d="M150 400 L150 496 M250 400 L250 496" stroke="#4A3018" stroke-width="1.2" stroke-dasharray="2 4" opacity="0.6"/>')
        o.append("".join(f'<circle cx="187" cy="{y}" r="3" fill="#D8C090" stroke="#4A3018" stroke-width="1"/>' for y in (430,456,482)))
        o.append(P("M214 412 L238 412 L238 432 L214 432Z","#8A6A48","#4A3018",1.4)+'<path d="M222 404 L222 418" stroke="#2A3A6A" stroke-width="3"/>')
        return "".join(o)
    def lower():
        pants="M146 498 L254 498 C256 560 250 660 244 768 L208 768 C206 680 204 600 202 548 L198 548 C196 600 194 680 192 768 L156 768 C150 660 144 560 146 498Z"
        o=P(pants,"#6A6E7A","#2E3038")+clip(pants,sh("M140 496 L178 496 L174 780 L140 780Z","#565A66")+sh("M196 540 L204 540 L210 780 L190 780Z","#4A4E58"))
        o+=P("M146 498 L254 498 L254 512 L146 512Z","#3A2A20","#1A100A",1.8)+P("M192 498 L208 498 L208 512 L192 512Z","#C8A850","#7A5A20",1.4)
        o+='<path d="M176 520 L172 760 M224 520 L228 760" stroke="#2E3038" stroke-width="1" opacity="0.5"/>'
        return o
    def shoes():
        sL="M158 762 C144 766 136 780 140 792 C144 802 160 804 182 803 C196 802 200 796 199 786 C198 774 196 766 192 762Z"
        o=""
        for x in (sL,mirror(sL)):
            o+=P(x,"#6A4024","#2E1808")+clip(x,sh("M130 792 L270 792 L270 810 L130 810Z","#4A2A14"))
        o+='<path d="M152 782 Q158 774 168 774 M248 782 Q242 774 232 774" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.45"/>'
        return o
    glasses=('<g fill="#FFFFFF" fill-opacity="0.12" stroke="#5A4030" stroke-width="3">'
             '<rect x="112" y="218" width="78" height="66" rx="18"/><rect x="210" y="218" width="78" height="66" rx="18"/></g>'
             '<path d="M190 236 Q200 230 210 236 M112 236 L94 230 M288 236 L306 230" stroke="#5A4030" stroke-width="3" fill="none"/>'
             '<path d="M122 228 L136 228 M220 228 L234 228" stroke="#FFFFFF" stroke-width="3" opacity="0.7"/>')
    stache='<path d="M176 304 Q186 296 200 302 Q214 296 224 304 Q218 314 206 310 Q200 308 194 310 Q182 314 176 304Z" fill="#D8D8DE" stroke="#8A8A96" stroke-width="1.6"/>'
    C=dict(sk=SK,skL=SKL,skS=SKS,hairL="#7A7A88",hairS="#A8A8B4",hairg=("#F2F2F6","#B8B8C4"),irisg=("#2A1C10","#6A4A2A","#C8A878"),iris=("#1A1008",),
           fs_op=0.35,blush="#E09A80",browc="#8A8A96",brow_w=4.2,brow_dy=2,lash_t=0.45,flick=0.2,lashc="#3A2A20",eye_s=0.78,eye_hy=0.85,lid=9,bags=True,wrinkle=True,ears=True,
           front=front,legs="pants",shoes=shoes,lower=lower,upper=upper,sleeve=("#8A6A48","#4A3018","#6E5236"),cuff=("#6E5236","#4A3018"),
           mouth='<path d="M190 318 Q200 322 210 318" stroke="#8A4A3A" stroke-width="2" fill="none" stroke-linecap="round"/>',
           face_extra=[stache,glasses],
           hair_lines=['<path d="M130 100 Q170 120 196 118 M150 80 Q190 96 230 98" stroke="#8A8A96" stroke-width="1.4" fill="none" opacity="0.6"/>'],
           shine='<path d="M140 78 Q180 62 230 66 L226 76 Q186 74 148 88Z" fill="#FFFFFF" opacity="0.7"/>')
    return C

# ---------------- OBJETOS ----------------
def obj_celular():
    o='<defs><linearGradient id="og1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FD0FF"/><stop offset="1" stop-color="#1A4AB0"/></linearGradient><radialGradient id="og1g"><stop offset="0" stop-color="#7FD8FF" stop-opacity="0.5"/><stop offset="1" stop-color="#7FD8FF" stop-opacity="0"/></radialGradient></defs>'
    o+='<ellipse cx="100" cy="100" rx="90" ry="100" fill="url(#og1g)"/>'
    o+=P("M62 20 L138 20 Q150 20 150 32 L150 172 Q150 184 138 184 L62 184 Q50 184 50 172 L50 32 Q50 20 62 20Z","#2A2A36","#0C0C14")
    o+=P("M58 34 L142 34 L142 168 L58 168Z","url(#og1)","#0C1A40",1.4)
    o+='<rect x="84" y="25" width="32" height="5" rx="2.5" fill="#0C0C14"/>'
    o+='<circle cx="100" cy="82" r="18" fill="#FFFFFF" opacity="0.9"/><path d="M92 76 Q92 70 98 72 L102 78 Q100 82 102 86 L108 90 Q112 96 106 98 Q94 98 92 76Z" fill="#E0474C"/>'
    o+='<rect x="70" y="112" width="60" height="7" rx="3.5" fill="#FFFFFF" opacity="0.85"/><rect x="80" y="126" width="40" height="5" rx="2.5" fill="#FFFFFF" opacity="0.6"/>'
    o+='<circle cx="80" cy="152" r="9" fill="#E0474C"/><circle cx="120" cy="152" r="9" fill="#3CC060"/>'
    o+='<path d="M60 36 L90 36 L60 70Z" fill="#FFFFFF" opacity="0.25"/>'
    return o
def obj_lanterna():
    o='<defs><linearGradient id="og2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6B0" stop-opacity="0.9"/><stop offset="1" stop-color="#FFF6B0" stop-opacity="0"/></linearGradient><linearGradient id="og2b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C030"/><stop offset="1" stop-color="#B07810"/></linearGradient></defs>'
    o+='<path d="M120 84 L196 40 L196 160 L120 116Z" fill="url(#og2)"/>'
    o+=P("M18 88 L84 88 L84 112 L18 112 Q10 112 10 100 Q10 88 18 88Z","url(#og2b)","#6A4408")
    o+=P("M84 78 L118 74 L118 126 L84 122Z","#3A3A44","#12121A")+P("M114 80 L124 80 L124 120 L114 120Z","#FFF8C8","#8A7A30",1.6)
    o+='<path d="M30 92 L30 108 M42 92 L42 108 M54 92 L54 108" stroke="#8A5A10" stroke-width="2"/><rect x="62" y="94" width="12" height="8" rx="2" fill="#E0474C" stroke="#6A1010"/>'
    o+='<path d="M18 92 L80 92" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>'
    return o
def obj_chave():
    o='<defs><linearGradient id="og3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C878"/><stop offset="1" stop-color="#A06A28"/></linearGradient></defs>'
    o+=P("M50 64 a34 34 0 1 0 0.1 0Z M50 80 a18 18 0 1 1 -0.1 0Z","url(#og3)","#5A3810")
    o+=P("M82 92 L176 92 L176 108 L82 108Z","url(#og3)","#5A3810")
    o+=P("M150 108 L150 136 L162 136 L162 124 L170 124 L170 136 L176 136 L176 108Z","url(#og3)","#5A3810")
    o+='<circle cx="34" cy="78" r="4" fill="#FFFFFF" opacity="0.7"/><path d="M86 96 L170 96" stroke="#FFF2C8" stroke-width="2.4" opacity="0.7"/>'
    o+=P("M30 96 a4 4 0 1 0 0.1 0Z","#E0474C","#6A1010",1.2)
    return o
def obj_vela():
    o='<defs><radialGradient id="og4"><stop offset="0" stop-color="#FFE070" stop-opacity="0.7"/><stop offset="1" stop-color="#FF9020" stop-opacity="0"/></radialGradient><linearGradient id="og4f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8D0"/><stop offset="0.5" stop-color="#FFC030"/><stop offset="1" stop-color="#FF6A10"/></linearGradient></defs>'
    o+='<circle cx="100" cy="52" r="60" fill="url(#og4)"/>'
    o+=P("M76 80 L124 80 L124 176 L76 176Z","#F4ECDC","#A89878")
    o+=P("M76 80 L124 80 L124 92 Q118 110 114 92 Q108 86 104 104 Q100 116 96 98 Q90 88 84 112 Q80 118 78 96 L76 92Z","#FFFFFF","#A89878",1.6)
    o+='<path d="M80 96 L80 172" stroke="#D8CCB4" stroke-width="5" opacity="0.7"/>'
    o+='<path d="M100 80 L100 68" stroke="#2A2020" stroke-width="2.4"/>'
    o+=P("M100 26 Q114 48 108 60 Q104 70 100 70 Q96 70 92 60 Q86 48 100 26Z","url(#og4f)","#E07010",1.4)
    o+=P("M56 176 L144 176 Q150 176 150 182 L150 186 L50 186 L50 182 Q50 176 56 176Z","#8A6A48","#4A3018",1.8)
    return o
def obj_boneca():
    o=P("M70 112 L130 112 L140 176 L60 176Z","#B86A7A","#6A2A3A")+'<path d="M80 120 L76 172 M100 118 L100 176 M120 120 L124 172" stroke="#6A2A3A" stroke-width="1" stroke-dasharray="3 3"/>'
    o+=P("M64 118 L44 150 L52 154 L72 128Z","#E8D2B4","#8A6A48",1.8)+P("M136 118 L156 150 L148 154 L128 128Z","#E8D2B4","#8A6A48",1.8)
    o+=P("M100 24 C130 24 144 46 144 70 C144 96 124 112 100 112 C76 112 56 96 56 70 C56 46 70 24 100 24Z","#F0DEC4","#8A6A48")
    o+=''.join(f'<path d="M{x} 30 Q{x-10} 70 {x-6} 110" stroke="#4A2A1A" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (64,70))+''.join(f'<path d="M{x} 30 Q{x+10} 70 {x+6} 110" stroke="#4A2A1A" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (130,136))
    o+=P("M62 50 Q100 14 138 50 Q120 36 100 40 Q80 36 62 50Z","#5A3220","#2A140A",1.8)
    o+='<circle cx="84" cy="70" r="9" fill="#1A1A22"/><circle cx="116" cy="70" r="9" fill="#1A1A22"/><path d="M80 66 L88 74 M88 66 L80 74 M112 66 L120 74 M120 66 L112 74" stroke="#C8C8D0" stroke-width="1.6"/>'
    o+='<path d="M84 94 L116 94 M88 90 L88 98 M96 90 L96 98 M104 90 L104 98 M112 90 L112 98" stroke="#6A2A3A" stroke-width="1.8"/>'
    o+='<path d="M122 74 Q124 88 120 96" stroke="#8A1C26" stroke-width="2.4" fill="none" opacity="0.8"/>'
    return o
def obj_carta():
    o=P("M24 54 L176 54 L176 156 L24 156Z","#F4E6C8","#9A8058")
    o+=P("M24 54 L100 112 L176 54Z","#EAD8B0","#9A8058")
    o+='<path d="M24 156 L84 104 M176 156 L116 104" stroke="#9A8058" stroke-width="1.6"/>'
    o+=P("M100 98 C112 98 120 106 120 116 C120 128 112 134 100 134 C88 134 80 128 80 116 C80 106 88 98 100 98Z","#B8202E","#6A0A14")
    o+='<path d="M92 116 L100 106 L108 116 L100 126Z" fill="none" stroke="#6A0A14" stroke-width="2"/><path d="M86 104 Q90 100 96 100" stroke="#FFFFFF" stroke-width="2.2" fill="none" opacity="0.6"/>'
    return o

if __name__=="__main__":
    people=[("Davi","adolescente, moletom",davi()),("Lara","gótica misteriosa",lara()),("Seu Otávio","porteiro idoso",otavio())]
    W=1260; CW=420; CH=980
    out=[f'<rect width="{W}" height="2000" fill="#EFEAF4"/>']; defs=[]
    for i,(n,sub,C) in enumerate(people):
        x=i*CW
        dd,body=char(C); defs.append(dd)
        out.append(f'<rect x="{x+12}" y="12" width="{CW-24}" height="{CH-24}" rx="24" fill="#FFF"/>')
        out.append(f'<ellipse cx="{x+CW/2}" cy="{30+ (803-20)*1.0}" rx="80" ry="10" fill="#000" opacity="0.1"/>')
        out.append(f'<g transform="translate({x+10},10)">{body}</g>')
        out.append(f'<text x="{x+CW/2}" y="{CH-110}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="#2A2438">{n}</text>')
        out.append(f'<text x="{x+CW/2}" y="{CH-74}" text-anchor="middle" font-family="DejaVu Sans" font-size="21" fill="#7A7290">{sub}</text>')
    objs=[("Celular",obj_celular),("Lanterna",obj_lanterna),("Chave antiga",obj_chave),("Vela",obj_vela),("Boneca de pano",obj_boneca),("Carta lacrada",obj_carta)]
    oy=CH; ow=W/3; oh=330
    for j,(n,f) in enumerate(objs):
        x=(j%3)*ow; y=oy+(j//3)*oh
        out.append(f'<rect x="{x+12}" y="{y+8}" width="{ow-24}" height="{oh-24}" rx="24" fill="#FFF"/>')
        out.append(f'<g transform="translate({x+ow/2-120},{y+20}) scale(1.2)">{f()}</g>')
        out.append(f'<text x="{x+ow/2}" y="{y+oh-36}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="24" fill="#2A2438">{n}</text>')
    H=oy+2*oh+10
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>{"".join(out)}</svg>'
    open("personagens3.svg","w").write(svg)
    subprocess.run(["rsvg-convert","personagens3.svg","-o","Personagens_e_objetos.png"],check=True); print("ok",H)
