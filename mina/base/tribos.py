import subprocess
from chars import P, clip, sh, mirror, uid, char, lock_curve
LEGL="M164 566 C160 610 165 640 168 664 C163 700 170 740 177 768 L190 768 C191 740 195 700 193 664 C194 640 197 610 197 566Z"
MTORSO="M164 366 Q200 360 236 366 C252 370 258 382 258 398 C256 430 254 460 254 498 Q200 506 146 498 C146 460 144 430 142 398 C142 382 148 370 164 366Z"
FTORSO="M168 366 Q200 360 232 366 C246 370 254 380 254 396 C252 420 246 446 246 466 C250 474 252 482 252 490 Q200 500 148 490 C148 482 150 474 154 466 C154 446 148 420 146 396 C146 380 154 370 168 366Z"
PANTS="M150 500 L250 500 C252 560 248 660 242 768 L208 768 C206 680 204 600 202 548 L198 548 C196 600 194 680 192 768 L158 768 C152 660 148 560 150 500Z"
OXF="M158 762 C144 766 136 780 140 792 C144 802 160 804 182 803 C196 802 200 796 199 786 C198 774 196 766 192 762Z"
def pair(d,f,l,shade=None):
    o=""
    for x in (d,mirror(d)):
        o+=P(x,f,l)+(clip(x,sh("M120 792 L280 792 L280 812 L120 812Z",shade)) if shade else "")
    return o
def net(k,col):
    return (f'<defs><pattern id="{k}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<path d="M0 0 L0 7 M0 0 L7 0" stroke="{col}" stroke-width="1.3"/></pattern></defs>')
def plaid(k,base,l1,l2):
    return (f'<defs><pattern id="{k}" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="{base}"/>'
            f'<rect x="0" y="7" width="20" height="6" fill="{l1}" opacity="0.55"/><rect x="7" y="0" width="6" height="20" fill="{l1}" opacity="0.55"/>'
            f'<path d="M0 3 L20 3 M3 0 L3 20" stroke="{l2}" stroke-width="1.2" opacity="0.8"/></pattern></defs>')

# 1 ---------- SOCIAL
def social():
    SK,SKL,SKS="#C68A5E","#6E3E1E","#A8704A"
    BK,BKL,BKS="#24262E","#08090E","#16181E"
    outer="M300 220 C312 170 312 126 294 98 C270 60 236 48 200 48 C164 48 126 60 104 98 C88 126 88 170 100 220 "
    front=outer+"Q102 186 108 164 Q130 122 170 114 Q176 140 160 168 Q196 128 230 112 Q270 112 292 150 Q300 180 300 220Z"
    def upper():
        o=P(MTORSO,BK,BKL)+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z",BKS))
        o+=P("M178 364 L222 364 L210 446 L200 456 L190 446Z","#FFFFFF","#8E96B0",1.8)
        o+=P("M180 362 L200 380 L192 392 Z M220 362 L200 380 L208 392Z","#F4F6FA","#8E96B0",1.4)
        o+=P("M194 380 L206 380 L209 390 L205 440 L200 448 L195 440 L191 390Z","#8E1C2E","#4A0A14",1.6)+'<path d="M190 412 L210 412" stroke="#D8C070" stroke-width="2.4"/>'
        lap="M178 364 L164 370 C160 390 168 420 186 444 L196 456 L190 430 L184 406 L172 398 L184 384Z"
        o+=P(lap,"#30323C",BKL,1.8)+P(mirror(lap),"#30323C",BKL,1.8)
        o+=P("M224 408 L244 406 L244 412 L224 414Z","#FFFFFF","#8E96B0",1.2)+'<path d="M228 408 L232 400 L236 408 M236 408 L240 401 L243 407" stroke="#C8304A" stroke-width="2" fill="#E04A5A"/>'
        o+="".join(f'<circle cx="203" cy="{y}" r="3.2" fill="#3A3C48" stroke="#08090E"/>' for y in (468,486))
        o+='<rect x="120" y="508" width="22" height="9" rx="2" fill="#D8B860" stroke="#7A5A10" stroke-width="1.4"/><circle cx="131" cy="512" r="2.6" fill="#FFF"/>'
        return o
    def lower():
        return P(PANTS,BK,BKL)+clip(PANTS,sh("M140 496 L178 496 L174 780 L140 780Z",BKS))+'<path d="M176 512 L174 764 M224 512 L226 764" stroke="#3A3C48" stroke-width="1.4"/>'+P("M150 498 L250 498 L250 510 L150 510Z","#14151A",BKL,1.6)
    def shoes():
        return pair(OXF,"#1A1A20","#000","#08080C")+'<path d="M152 782 Q160 774 170 774 M248 782 Q240 774 230 774" stroke="#FFF" stroke-width="2.4" fill="none" opacity="0.6"/><path d="M168 772 L188 770 M232 772 L212 770" stroke="#4A4A56" stroke-width="1.4"/>'
    return dict(sk=SK,skL=SKL,skS=SKS,hairL="#0A0604",hairS="#1A100A",hairg=("#4A3020","#140C08"),irisg=("#2A1608","#7A4A1E","#D8A860"),iris=("#1A0C04",),
        blush="#C87060",browc="#140A06",brow_w=3.6,lash_t=0.5,flick=0.3,lashc="#1A0E08",eye_s=0.9,ears=True,front=front,legs="pants",
        shoes=shoes,lower=lower,upper=upper,sleeve=(BK,BKL,BKS),cuff=("#FFFFFF","#8E96B0"),
        mouth='<path d="M186 312 Q200 320 214 310" stroke="#6A2A1E" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
        hair_lines=['<path d="M170 114 Q190 80 240 70 M150 92 Q180 70 230 62" stroke="#3A2414" stroke-width="1.6" fill="none" opacity="0.7"/>'],
        shine='<path d="M200 66 Q240 62 272 84 L266 92 Q238 74 206 76Z" fill="#FFFFFF" opacity="0.45"/>')

# 2 ---------- GÓTICA
def gotica():
    SK,SKL,SKS="#F6E8EC","#B89AA6","#DCC6D2"
    BK,BKL,BKS="#221A22","#060306","#120C12"
    back=("M80 150 C72 80 130 34 200 34 C270 34 328 80 320 150 C330 260 344 380 340 520 Q330 548 314 530 Q304 556 286 536 Q272 556 254 538 "
          "L146 538 Q128 556 114 536 Q96 556 86 530 Q70 548 60 520 C56 380 70 260 80 150Z")
    pts=[(100,232),(116,190),(132,214),(150,158),(170,196),(194,124),(206,124),(230,196),(250,158),(268,214),(284,190),(300,232)]
    front=("M322 330 C330 250 334 150 300 96 C270 50 230 38 200 38 C170 38 130 50 100 96 C66 150 70 250 78 330 L94 400 Q90 300 100 232 "
           +lock_curve(pts)+"Q310 300 306 400 Z")
    def lower():
        k=uid(); o=net(k,"#1A1218")
        for L in (LEGL,mirror(LEGL)): o+=clip(L,f'<rect x="140" y="560" width="120" height="220" fill="url(#{k})"/>')
        sk1="M150 470 L250 470 C270 540 292 610 306 676 Q290 662 272 670 Q258 640 240 650 L160 650 Q142 640 128 670 Q110 662 94 676 C108 610 130 540 150 470Z"
        sk2="M154 470 L246 470 C262 520 278 570 290 612 Q260 626 230 616 Q200 630 170 616 Q140 626 110 612 C122 570 138 520 154 470Z"
        o+=P(sk1,"#7A1424","#3A0610")+P(sk2,BK,BKL)+clip(sk2,sh("M100 460 L150 460 L120 640 L100 640Z",BKS))
        o+='<path d="M112 610 Q140 624 170 614 Q200 628 230 614 Q260 624 288 610" stroke="#E8DCE2" stroke-width="3" fill="none" stroke-dasharray="2 4" opacity="0.8"/>'
        o+=f'<path d="M180 474 L160 614 M200 474 L200 624 M220 474 L240 614" stroke="{BKL}" stroke-width="1.4"/>'
        return o
    def upper():
        o=P(FTORSO,BK,BKL)+clip(FTORSO,sh("M130 360 L166 360 L170 500 L130 500Z",BKS))
        cors="M162 404 L238 404 L242 470 L250 492 Q200 502 150 492 L158 470Z"
        o+=P(cors,"#3A1424","#12040A")+"".join(f'<path d="M190 {y} L210 {y+10} M210 {y} L190 {y+10}" stroke="#C8243A" stroke-width="2"/>' for y in range(414,484,14))
        o+='<path d="M186 410 L186 488 M214 410 L214 488" stroke="#12040A" stroke-width="1.4"/>'
        o+=P("M178 350 Q200 358 222 350 L222 360 Q200 368 178 360Z","#0A0408","#000",1.4)
        o+=P("M197 362 L203 362 L203 368 L209 368 L209 374 L203 374 L203 388 L197 388 L197 374 L191 374 L191 368 L197 368Z","#D8D8E4","#6A6A7A",1.2)
        o+='<path d="M162 404 Q170 396 178 404 Q186 396 194 404 Q200 398 206 404 Q214 396 222 404 Q230 396 238 404" stroke="#E8DCE2" stroke-width="2" fill="none"/>'
        cuffL="M112 494 L148 498 L144 516 L120 520 L108 512Z"
        o+=P(cuffL,"#3A2434","#12040A",1.6)+P(mirror(cuffL),"#3A2434","#12040A",1.6)
        return o
    def shoes():
        bL="M164 690 L196 690 L198 768 L198 792 C198 802 190 808 176 808 C158 808 146 804 146 794 L150 780 C154 772 162 766 164 760Z"
        o=pair(bL,"#1C181E","#000")+P("M146 792 L198 792 L198 808 L146 808Z","#0A080C","#000",1.6)+P(mirror("M146 792 L198 792 L198 808 L146 808Z"),"#0A080C","#000",1.6)
        for y in (706,726,746): o+=f'<path d="M166 {y} L194 {y} M234 {y} L206 {y}" stroke="#7A7A8A" stroke-width="3"/><rect x="186" y="{y-3}" width="6" height="6" fill="#C8C8D4"/><rect x="208" y="{y-3}" width="6" height="6" fill="#C8C8D4"/>'
        return o
    return dict(sk=SK,skL=SKL,skS=SKS,hairL="#0A0408",hairS="#1A0A12",hairg=("#3A1E30","#9A1E34","#14080E"),irisg=("#3A0008","#C0182A","#FF9A9A"),iris=("#2A0004",),
        blush="#C890A8",browc="#140A10",lash_t=1.35,flick=1.4,lid=3,back=back,back_bot=540,front=front,legs=("#F6E8EC","#B89AA6"),
        shoes=shoes,lower=lower,upper=upper,sleeve=(BK,BKL,BKS),cuff=("#3A2434","#12040A"),
        mouth='<path d="M187 310 Q200 318 213 310 Q200 314 187 310Z" fill="#3A0A24" stroke="#1A0410" stroke-width="2.2" stroke-linejoin="round"/>',
        shine='<path d="M118 92 Q150 66 190 64 L186 76 Q154 80 126 100Z M210 64 Q250 66 282 92 L274 100 Q246 80 214 76Z" fill="#C8A0C0" opacity="0.45"/>',
        top_extra=[P("M176 60 Q200 40 224 60 Q214 74 200 66 Q186 74 176 60Z","#1A0A12","#000",1.6)+'<path d="M168 62 L156 80 L172 74 Z M232 62 L244 80 L228 74Z" fill="#8A1C2E" stroke="#3A0610" stroke-width="1.4"/><circle cx="200" cy="58" r="5" fill="#C0182A"/>'])

# 3 ---------- ROQUEIRO
def roqueiro():
    SK,SKL,SKS="#F2CDB0","#A87A5A","#DEAE90"
    JK,JKL,JKS="#2E2A30","#0A080C","#1C1A1E"
    back="M80 150 C72 80 130 34 200 34 C270 34 328 80 320 150 C326 250 332 360 330 470 L312 462 L296 476 L280 462 L120 462 L104 476 L88 462 L70 470 C68 360 74 250 80 150Z"
    pts=[(100,250),(114,196),(130,230),(150,170),(168,214),(188,150),(212,150),(232,214),(250,170),(270,230),(286,196),(300,250)]
    front=("M322 340 C330 250 334 150 300 96 C270 50 230 38 200 38 C170 38 130 50 100 96 C66 150 70 250 78 340 L96 420 Q88 320 100 250 "
           +lock_curve(pts)+"Q312 320 304 420 Z")
    guitar=('<g transform="rotate(-35 290 585)"><path d="M282 300 L298 300 L298 540 L282 540Z" fill="#6A4020" stroke="#2A1408" stroke-width="2"/>'
            '<path d="M278 270 L302 270 L304 304 L276 304Z" fill="#1A1A20" stroke="#000" stroke-width="2"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#D8D8E0"/>' for x in (274,306) for y in (278,290))
            + '<path d="M290 520 C250 520 244 560 256 580 C240 600 250 650 290 650 C330 650 340 600 324 580 C336 560 330 520 290 520Z" fill="#C8202E" stroke="#5A0A10" stroke-width="2.2"/>'
            '<circle cx="290" cy="590" r="10" fill="#1A1A20"/></g>')
    def upper():
        o=P(MTORSO,"#1C1C22","#000")
        o+='<path d="M200 412 C186 412 180 424 182 436 C184 446 190 448 192 452 L208 452 C210 448 216 446 218 436 C220 424 214 412 200 412Z" fill="#D8D8DE"/><circle cx="193" cy="432" r="5" fill="#1C1C22"/><circle cx="207" cy="432" r="5" fill="#1C1C22"/><path d="M196 452 L196 460 M200 452 L200 460 M204 452 L204 460" stroke="#D8D8DE" stroke-width="2.4"/>'
        o+='<path d="M170 470 L230 470" stroke="#D8D8DE" stroke-width="3" stroke-dasharray="6 3"/>'
        jL="M164 366 C148 370 142 382 142 398 C144 430 146 460 146 498 L182 502 L178 440 L172 396 L186 368Z"
        for j in (jL,mirror(jL)): o+=P(j,JK,JKL)+clip(j,sh("M130 360 L160 360 L162 510 L130 510Z",JKS))
        o+=P("M186 368 L172 378 L180 404 L172 396Z",JK,JKL,1.6)+P(mirror("M186 368 L172 378 L180 404 L172 396Z"),JK,JKL,1.6)
        o+="".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#E0E0E8" stroke="#5A5A66" stroke-width="0.8"/>' for x,y in ((152,382),(160,376),(248,382),(240,376),(156,392),(244,392)))
        o+='<path d="M178 440 L182 500 M222 440 L218 500" stroke="#8A8A96" stroke-width="1.4" stroke-dasharray="2 2"/>'
        o+='<path d="M160 370 L250 500" stroke="#5A3A22" stroke-width="7" opacity="0.9"/>'
        o+='<path d="M200 362 Q200 380 200 386" stroke="#D8D8DE" stroke-width="1.2"/><path d="M194 386 L206 386 L200 398Z" fill="#E0A020" stroke="#7A5008"/>'
        o+='<rect x="117" y="498" width="27" height="14" rx="3" fill="#1A1A20" stroke="#000"/>'+"".join(f'<circle cx="{x}" cy="505" r="2" fill="#E0E0E8"/>' for x in (123,130,137))
        return o
    def lower():
        o=P(PANTS,"#5A6E8E","#26324A")+clip(PANTS,sh("M140 496 L178 496 L174 780 L140 780Z","#4A5C7A"))
        for cx,cy in ((176,640),(226,668)):
            o+=f'<ellipse cx="{cx}" cy="{cy}" rx="13" ry="7" fill="#F2CDB0" stroke="#26324A" stroke-width="1.4"/><path d="M{cx-13} {cy-3} L{cx+13} {cy-3} M{cx-12} {cy+3} L{cx+12} {cy+3}" stroke="#E8EEF6" stroke-width="1.4"/>'
        o+=P("M150 498 L250 498 L250 510 L150 510Z","#1A1A20","#000",1.6)+'<rect x="192" y="497" width="16" height="14" fill="#C8C8D4" stroke="#5A5A66"/>'
        o+='<path d="M210 512 Q236 540 248 520" stroke="#C8C8D4" stroke-width="2" fill="none" stroke-dasharray="3 2"/>'
        return o
    def shoes():
        return pair(OXF,"#1A1A20","#000","#08080C")+'<path d="M160 772 L190 772 M240 772 L210 772" stroke="#C8C8D4" stroke-width="2.4"/>'
    return dict(sk=SK,skL=SKL,skS=SKS,hairL="#2A1A10",hairS="#3A2618",hairg=("#7A5638","#3A2414"),irisg=("#1A2A3A","#4A7A9A","#B0D8E8"),iris=("#0C1820",),
        blush="#E0A090",browc="#2A1A10",brow_w=3.4,brow_tilt=-2,lash_t=0.6,flick=0.4,lashc="#2A1A14",eye_s=0.9,lid=5,
        back=back,back_bot=470,front=front,legs="pants",shoes=shoes,lower=lower,upper=upper,sleeve=(JK,JKL,JKS),cuff=(JKS,JKL),
        back_extra=[guitar],
        mouth='<path d="M186 312 Q196 316 212 308" stroke="#8A4A3A" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
        top_extra=[P("M96 180 Q200 150 304 180 L302 196 Q200 168 98 196Z","#C8202E","#5A0A10",1.8)+'<path d="M300 186 L326 200 L314 212 M302 190 L322 222" stroke="#5A0A10" stroke-width="2" fill="#C8202E"/>'+"".join(f'<circle cx="{x}" cy="180" r="2" fill="#FFF"/>' for x in (140,170,230,260))])

# 4 ---------- PUNK
def punk():
    SK,SKL,SKS="#FBE0CC","#B88A70","#E8BFA8"
    front=("M150 132 L136 72 L166 100 L168 30 L190 86 L200 10 L212 86 L234 30 L236 100 L264 72 L250 132 "
           "L262 150 Q276 204 256 236 Q246 200 232 176 Q212 156 186 154 Q160 152 150 132Z")
    def stub():
        return clip("M92 200 C92 262 120 306 160 324 C176 331 190 334 200 334 C210 334 224 331 240 324 C280 306 308 262 308 200 C308 128 262 92 200 92 C138 92 92 128 92 200Z",
                    '<path d="M80 80 L320 80 L320 190 Q300 170 290 200 L110 200 Q100 170 80 190Z" fill="#6A4A60" opacity="0.22"/>')
    def upper():
        o=P(FTORSO,"#1A1A20","#000")
        o+='<path d="M186 420 L200 402 L214 420 L206 420 L206 446 L194 446 L194 420Z" fill="#E8E8EE" opacity="0.9"/><text x="200" y="468" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="14" fill="#E8E8EE">NO!</text>'
        vL="M168 366 C154 370 146 380 146 396 C148 420 154 446 154 466 C150 474 148 482 148 490 L176 494 L178 420 L190 368Z"
        for v in (vL,mirror(vL)): o+=P(v,"#5A78A8","#24365A")+clip(v,sh("M130 360 L160 360 L160 500 L130 500Z","#4A6694"))
        o+='<circle cx="164" cy="420" r="9" fill="#F0D040" stroke="#5A4808" stroke-width="1.4"/><path d="M160 418 L162 420 M166 418 L168 420 M159 424 Q164 428 169 424" stroke="#1A1A20" stroke-width="1.4" fill="none"/>'
        o+='<path d="M236 400 L240 410 L250 410 L242 416 L246 426 L236 420 L228 426 L230 416 L222 410 L232 410Z" fill="#E0304A" stroke="#6A0A14" stroke-width="1.2"/>'
        o+='<path d="M170 452 L178 440 M232 452 L224 440" stroke="#D8D8E0" stroke-width="2.4"/><circle cx="170" cy="452" r="2.4" fill="none" stroke="#D8D8E0" stroke-width="1.4"/><circle cx="232" cy="452" r="2.4" fill="none" stroke="#D8D8E0" stroke-width="1.4"/>'
        o+=P("M178 350 Q200 358 222 350 L222 362 Q200 370 178 362Z","#14141A","#000",1.4)+"".join(f'<path d="M{x} 362 L{x+3} 372 L{x+6} 362Z" fill="#D8D8E0" stroke="#5A5A66" stroke-width="0.8"/>' for x in (182,191,200,209))
        o+='<path d="M114 496 L146 500" stroke="#14141A" stroke-width="12"/><path d="M254 500 L286 496" stroke="#14141A" stroke-width="12"/>'+"".join(f'<circle cx="{x}" cy="{498 if x<200 else 498}" r="2.2" fill="#E0E0E8"/>' for x in (120,128,136,264,272,280))
        return o
    def lower():
        k=uid(); n=uid(); o=net(n,"#3A2A30")+plaid(k,"#C8202E","#1A0A0C","#F0D040")
        for L in (LEGL,mirror(LEGL)): o+=clip(L,f'<rect x="140" y="560" width="120" height="220" fill="url(#{n})"/>')
        skirt="M152 478 L248 478 C258 510 270 545 280 570 L120 570 C130 545 142 510 152 478Z"
        o+=P(skirt,f"url(#{k})","#5A0A10")+'<path d="M172 482 L160 570 M200 482 L200 570 M228 482 L240 570" stroke="#5A0A10" stroke-width="1.4"/>'
        o+=P("M150 478 L250 478 L250 490 L150 490Z","#14141A","#000",1.4)
        o+='<path d="M160 492 Q186 530 218 506 Q234 498 244 520" stroke="#C8C8D4" stroke-width="2.6" fill="none" stroke-dasharray="4 2"/>'
        o+='<path d="M222 640 L232 650 M226 700 L236 704" stroke="#FBE0CC" stroke-width="4"/>'
        return o
    def shoes():
        bL="M166 700 L194 700 L196 778 C197 792 192 804 178 806 C158 808 146 802 146 792 C146 780 158 772 166 762Z"
        o=pair(bL,"#24202A","#000")
        for y in (712,726,740,754): o+=f'<path d="M170 {y} L190 {y+6} M190 {y} L170 {y+6} M230 {y} L210 {y+6} M210 {y} L230 {y+6}" stroke="#E0E0E8" stroke-width="1.6"/>'
        o+=P("M146 794 L198 794 L198 808 L146 808Z","#3A3A42","#000",1.4)+P(mirror("M146 794 L198 794 L198 808 L146 808Z"),"#3A3A42","#000",1.4)
        return o
    pierce=('<circle cx="84" cy="262" r="3" fill="none" stroke="#D8D8E0" stroke-width="2"/><circle cx="316" cy="262" r="3" fill="none" stroke="#D8D8E0" stroke-width="2"/>'
            '<circle cx="88" cy="244" r="2.4" fill="#D8D8E0"/><circle cx="312" cy="244" r="2.4" fill="#D8D8E0"/>'
            '<circle cx="270" cy="194" r="2.4" fill="#D8D8E0"/><circle cx="272" cy="204" r="2.4" fill="#D8D8E0"/>'
            '<path d="M206 296 Q212 302 206 304" stroke="#D8D8E0" stroke-width="2" fill="none"/>')
    return dict(sk=SK,skL=SKL,skS=SKS,hairL="#7A1A50",hairS="#C02A7A",hairg=("#FF7AC0","#3ACC8A","#E03A9A"),irisg=("#0A3A1A","#2AB060","#B0F0C0"),iris=("#04200C",),
        blush="#F09AB0",browc="#2A1A20",lash_t=1.3,flick=1.3,lashc="#0A0608",ears=True,front=front,legs=("#FBE0CC","#B88A70"),
        shoes=shoes,lower=lower,upper=upper,sleeve=(SK,SKL,SKS),cuff=("#14141A","#000"),face_extra=[stub(),pierce],
        mouth='<path d="M188 310 Q200 316 212 308" stroke="#5A1A3A" stroke-width="2.8" fill="none" stroke-linecap="round"/>',
        shine='<path d="M190 40 L196 24 L200 60Z M174 60 L172 44 L182 70Z" fill="#FFFFFF" opacity="0.6"/>')

# 5 ---------- SKATISTA
def skatista():
    SK,SKL,SKS="#8A5A3C","#3E2412","#6E4428"
    front="M96 204 C88 120 140 66 200 66 C260 66 312 120 304 204 Q200 176 96 204Z"
    locks=P("M104 198 Q112 236 124 214 Q132 238 146 206 Q158 226 168 200Z","#1A100A","#000",1.6)+P("M296 198 Q288 232 276 214 Q266 234 254 206Z","#1A100A","#000",1.6)
    board=('<g transform="rotate(8 330 640)"><rect x="314" y="470" width="34" height="320" rx="17" fill="#E0A030" stroke="#5A3A08" stroke-width="2.2"/>'
           '<rect x="320" y="480" width="22" height="300" rx="11" fill="#2A2A32" opacity="0.85"/><path d="M322 600 L340 640 L322 680" stroke="#E0A030" stroke-width="4" fill="none"/>'
           '<rect x="306" y="520" width="50" height="10" rx="3" fill="#9A9AA6"/><rect x="306" y="730" width="50" height="10" rx="3" fill="#9A9AA6"/>'
           '<circle cx="306" cy="525" r="7" fill="#F0F0F4" stroke="#5A5A66"/><circle cx="356" cy="525" r="7" fill="#F0F0F4" stroke="#5A5A66"/></g>')
    def upper():
        o=P(MTORSO,"#F4F4F6","#8E96B0")+clip(MTORSO,sh("M130 360 L166 360 L170 510 L130 510Z","#DCE0EA"))
        o+='<path d="M170 440 Q185 420 200 440 Q215 460 230 440" stroke="#3A9AD8" stroke-width="6" fill="none"/><path d="M172 456 Q186 440 200 456 Q214 472 228 456" stroke="#E0A030" stroke-width="4" fill="none"/>'
        capL="M164 366 C148 370 138 382 134 400 L126 436 L152 440 L158 404Z"
        for c in (capL,mirror(capL)): o+=P(c,"#F4F4F6","#8E96B0")
        o+=P("M180 362 Q200 376 220 362","none","#8E96B0",1.8)
        k=uid(); o+=plaid(k,"#B02A2A","#1A0A0A","#E8C060")
        tie="M144 486 Q200 500 256 486 L258 508 Q200 522 142 508Z"
        o+=P(tie,f"url(#{k})","#4A0A0A")+P("M188 500 L200 494 L212 500 L222 560 L206 556 L200 506 L194 556 L178 560Z",f"url(#{k})","#4A0A0A",1.8)
        o+='<rect x="117" y="499" width="27" height="10" rx="3" fill="#E0A030" stroke="#5A3A08"/><rect x="256" y="499" width="27" height="10" rx="3" fill="#3A9AD8" stroke="#1A4A6A"/>'
        return o
    def lower():
        sh_="M148 504 L252 504 C256 560 258 610 256 650 L206 652 L202 560 L198 560 L194 652 L144 650 C142 610 144 560 148 504Z"
        o=P(sh_,"#B0A070","#5A5030")+clip(sh_,sh("M140 500 L176 500 L174 660 L140 660Z","#968858"))
        o+=P("M150 580 L178 578 L178 612 L150 614Z","#B0A070","#5A5030",1.6)+P(mirror("M150 580 L178 578 L178 612 L150 614Z"),"#B0A070","#5A5030",1.6)
        o+='<path d="M150 590 L178 588 M250 590 L222 588" stroke="#5A5030" stroke-width="1.4"/>'
        return o
    def shoes():
        snL="M158 760 C146 764 136 778 138 792 C140 802 156 804 180 803 C196 802 200 796 199 786 C198 774 196 764 192 760Z"
        o=pair(snL,"#1C1C24","#000")+P("M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z","#F4F4F6","#5A5A66",1.6)+P(mirror("M138 790 C140 802 156 804 180 803 C196 802 200 796 199 790Z"),"#F4F4F6","#5A5A66",1.6)
        o+='<path d="M150 780 Q170 770 190 778 M250 780 Q230 770 210 778" stroke="#F4F4F6" stroke-width="3" fill="none"/>'
        return o
    return dict(sk=SK,skL=SKL,skS=SKS,hairL="#5A3A08",hairS="#B07818",hairg=("#F0C040","#C08A18"),irisg=("#1A0C04","#5A3418","#C89060"),iris=("#0C0602",),
        blush="#B86A50",browc="#1A100A",brow_w=3.4,lash_t=0.55,flick=0.35,lashc="#140A04",eye_s=0.92,ears=True,front=front,legs="skin",
        socks=("#FFFFFF","#8E96B0","#DCE0EA"),shoes=shoes,lower=lower,upper=upper,sleeve=(SK,SKL,SKS),cuff=(SK,SKL),fs_op=0.6,
        back_extra=[board],face_extra=[locks],
        mouth='<path d="M184 308 Q200 324 216 308 Q200 314 184 308Z" fill="#FFFFFF" stroke="#4A1A10" stroke-width="2"/>',
        hair_lines=['<path d="M120 120 L120 190 M150 96 L150 186 M180 84 L180 182 M220 84 L220 182 M250 96 L250 186 M280 120 L280 190" stroke="#B07818" stroke-width="2" opacity="0.6"/>'],
        shine='<path d="M128 110 Q160 84 200 80 L198 92 Q164 96 136 118Z" fill="#FFF4C8" opacity="0.6"/>',
        top_extra=[P("M96 186 Q200 158 304 186 L306 212 Q200 186 94 212Z","#D8A028","#5A3A08",2)+'<circle cx="200" cy="58" r="16" fill="#3A9AD8" stroke="#1A4A6A" stroke-width="2"/><path d="M190 52 L210 64 M190 64 L210 52 M200 44 L200 72" stroke="#1A4A6A" stroke-width="1.4"/>'])

if __name__=="__main__":
    people=[("Rafael","Traje social",["terno preto com lapela, gravata","vinho com prendedor, lenço no bolso,","relógio dourado e sapato brilhante"],social()),
            ("Morgana","Gótica",["cabelo preto com pontas vermelhas, olhos","vermelhos, batom escuro, corset com laço,","cruz no choker, meia arrastão, plataforma"],gotica()),
            ("Léo","Roqueiro",["cabelo longo com bandana, jaqueta","de couro com tachas, camiseta caveira,","jeans rasgado, palheta, guitarra nas costas"],roqueiro()),
            ("Kira","Punk",["moicano rosa-verde com lateral raspada,","piercings, colete jeans com patches,","saia xadrez, corrente e coturno"],punk()),
            ("Theo","Skatista",["gorro com pompom, camiseta com onda,","camisa xadrez na cintura, bermuda cargo,","meião, tênis e skate"],skatista())]
    CW,CH=620,1100; W=CW*2+20
    out=[]; defs=[]
    out.append('<text x="630" y="70" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="48" fill="#2A2438">5 estilos · formato Mina v2</text>')
    for i,(n,t,lines,C) in enumerate(people):
        x=10+(i%2)*CW; y=100+(i//2)*CH
        d,b=char(C); defs.append(d)
        out.append(f'<rect x="{x+10}" y="{y+10}" width="{CW-20}" height="{CH-20}" rx="26" fill="#FFF"/>')
        sc=1.0
        out.append(f'<ellipse cx="{x+CW/2}" cy="{y+40+(806-20)*sc}" rx="90" ry="11" fill="#000" opacity="0.1"/>')
        out.append(f'<g transform="translate({x+CW/2-200*sc},{y+40-20*sc}) scale({sc})">{b}</g>')
        out.append(f'<text x="{x+CW/2}" y="{y+900}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="34" fill="#2A2438">{n} · {t}</text>')
        for j,l in enumerate(lines):
            out.append(f'<text x="{x+CW/2}" y="{y+950+j*34}" text-anchor="middle" font-family="DejaVu Sans" font-size="22" fill="#6A6280">{l}</text>')
    # 6º cartão: todos juntos
    x=10+CW; y=100+2*CH
    out.append(f'<rect x="{x+10}" y="{y+10}" width="{CW-20}" height="{CH-20}" rx="26" fill="#F6F3FA"/>')
    out.append(f'<text x="{x+CW/2}" y="{y+120}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="32" fill="#2A2438">Turma completa</text>')
    sc=0.42
    for j,(_,_,_,_) in enumerate(people):
        d,b=char([social,gotica,roqueiro,punk,skatista][j]()); defs.append(d)
        gx=x+40+j*108-200*sc+60; gy=y+260
        out.append(f'<g transform="translate({gx:.0f},{gy}) scale({sc})">{b}</g>')
    out.append(f'<text x="{x+CW/2}" y="{y+700}" text-anchor="middle" font-family="DejaVu Sans" font-size="22" fill="#6A6280">mesmo corpo base, só muda</text><text x="{x+CW/2}" y="{y+734}" text-anchor="middle" font-family="DejaVu Sans" font-size="22" fill="#6A6280">cabelo, rosto, roupa e acessórios</text>')
    H=100+3*CH+10
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#EFEAF4"/><defs>{"".join(defs)}</defs>{"".join(out)}</svg>'
    open("tribos.svg","w").write(svg)
    subprocess.run(["rsvg-convert","tribos.svg","-o","5_estilos.png"],check=True); print("ok",W,H)
