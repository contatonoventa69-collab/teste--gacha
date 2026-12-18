"""Demo Mina V3 — 4 gêneros (luta, faroeste, comédia, romance), 4 s cada, fundo liso + chão simples.
Uso: python3 generos.py still <T> <png>  |  python3 generos.py video <mp4>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(AQUI))
from motor.nucleo import *
from motor import fx as FX, figurino as F, boca as BC, render as R
from motor.legenda import Legendas

PES = 1700; CH = 1330; S = 1.3          # pés dos personagens, linha do chão (horizonte), escala
def cues(n): return [tuple(c) for c in json.load(open(os.path.join(AQUI, "audio", n + ".json")))]
CUE = {n: cues(n) for n in ("nina_buu", "leo_quase", "rafael_flor", "helena_linda")}
def fala(base, cue, t, t0):
    """expressão com a boca da fala 'cue' começando em t0 (antes/depois: boca fechada da própria expressão)."""
    if t < t0 or t > t0 + CUE[cue][-1][0] + .05: return base
    return BC.falando(base, BC.visema(CUE[cue], t - t0))

REVOLVER = ('<g><rect x="-10" y="-24" width="96" height="22" rx="5" fill="#5A5E6A" stroke="#22242A" stroke-width="5"/>'
            '<circle cx="12" cy="-12" r="18" fill="#6E7280" stroke="#22242A" stroke-width="5"/>'
            '<path d="M-14 -10 L6 -10 L-2 46 L-30 42Z" fill="#7A4A2A" stroke="#3A200E" stroke-width="5" stroke-linejoin="round"/></g>')
FLOR = ('<g><path d="M0 0 Q-6 -70 4 -140" stroke="#3A8A3A" stroke-width="8" fill="none"/><path d="M-2 -70 Q-40 -86 -46 -60 Q-20 -52 -2 -64Z" fill="#5AB04A"/>'
        + "".join(f'<ellipse cx="{4 + 26*math.cos(a*1.2566):.0f}" cy="{-150 + 26*math.sin(a*1.2566):.0f}" rx="22" ry="16" transform="rotate({a*72} {4 + 26*math.cos(a*1.2566):.0f} {-150 + 26*math.sin(a*1.2566):.0f})" fill="#FF6A8A" stroke="#C8385A" stroke-width="3"/>' for a in range(5))
        + '<circle cx="4" cy="-150" r="14" fill="#FFD24A" stroke="#C8962A" stroke-width="3"/></g>')

# =========================================================== 1. LUTA — Kenzo × Bruno
CAM1 = Camera([(0, 540, 1100, 1.0), (1.1, 560, 1090, 1.03), (1.30, 610, 1080, 1.06), (1.42, 680, 1000, 1.22),
               (2.4, 610, 1070, 1.08), (4.0, 560, 1100, 1.01)], tremores=[(1.36, 26)])
def luta(t):
    T = t; bounce = lambda ph: -abs(math.sin(T*7 + ph))*14*(1 - seg(t, 1.0, 1.15))
    # Kenzo: guarda → antecipação → avanço → soco → follow-through → volta à guarda
    xk = chaves(t, [(0, 300), (1.0, 270), (1.15, 255), (1.35, 440), (2.0, 430), (3.2, 380)], ein)
    if t > 1.35: xk = mix(440, 290, back(seg(t, 1.9, 3.0), 1.0))
    rk = 0.0 + (-7*eio(seg(t, .85, 1.12)) if t < 1.15 else 0) + (12*eout(seg(t, 1.15, 1.35)) - 12*eio(seg(t, 1.5, 2.3)) if t >= 1.15 else 0)
    sqk = 1 - .07*bump(t, .85, 1.2) + .05*bump(t, 1.15, 1.4)
    soco = eout(seg(t, 1.2, 1.36)) * (1 - eio(seg(t, 1.9, 2.5)))
    ark = (mix(55, 92, soco), mix(-135, 0, soco)); alk = (55, -140)
    ek = "determinado" if t < 1.15 else ("furioso" if t < 1.9 else "determinado")
    # Bruno: guarda → golpe (recua com squash) → escorrega → se recupera
    hit = seg(t, 1.36, 1.6); xb = 820 + 110*eout(hit) - 20*eio(seg(t, 2.2, 3.2))
    rb = -16*mola(t, 1.36, 1, 1.6, 3.5) if t > 1.36 else 0
    sqb = 1 - .1*bump(t, 1.36, 1.6)
    eb = "serio" if t < 1.36 else ("nocaute" if t < 2.3 else "irritado")
    abr = (55, -140) if t < 1.36 else (mix(150, 30, eio(seg(t, 1.6, 2.6))), -20)
    corpos = [fig("bruno", eb, xb, PES + bounce(1.3)*(t < 1.36), S, T=T, flip=True, rot=rb, sq=sqb, ar=abr, al=abr),
              fig("kenzo", ek, xk, PES + bounce(0), S, T=T, rot=rk, sq=sqk, ar=ark, al=alk)]
    corpos[1] = (corpos[1][0], corpos[1][1] + F.vestir([("faixa", {})], xk, PES + bounce(0), S, T=T, rot=rk, sq=sqk))
    fxs = FX.impacto(745, PES - 570*S, t - 1.36, .9) + FX.faiscas(745, PES - 570*S, t - 1.36, 30) + FX.poeira(xb, PES, t - 1.45, s=1.1) + FX.poeira(xk, PES, t - 1.2, s=.8, seed=8)
    tela = FX.linhas_velocidade(540, 900, t, k=.7*bump(t, 1.12, 1.7), cor="#E8ECFF", n=34)
    return dict(fundo=(48, 44, 64), chao=dict(y=CH, cor=(72, 66, 92)), cam=CAM1, corpos=corpos, fx=fxs, fx_tela=tela, pes_y=[PES],
                luz=dict(amb=(.85, .88, 1.1), amb_k=.3, rim=(.6, .8, 1), rim_k=1, dir=(1, -.4), rim_px=7, sombra_k=.6, sombra_px=24),
                grade="luta", bloom=.35, mb=3 if 1.1 < t < 1.7 else 1, sombra_inclina=-.6)

# =========================================================== 2. FAROESTE — Dante × Diego
CAM2 = Camera([(0, 540, 1100, 1.0), (2.4, 540, 1020, 1.14), (2.62, 545, 1015, 1.16), (4.0, 540, 1060, 1.06)])
def faroeste(t):
    T = t; tw = 4*math.sin(t*1.7)
    saque = back(seg(t, 2.55, 2.72), 1.2); saque2 = eout(seg(t, 2.75, 3.0))*.4
    ard = (mix(14 + tw*.3, 88, saque), mix(-30, -4, saque))               # Dante saca primeiro
    ald = (mix(14, 70, saque2), mix(-30, -20, saque2))
    ed = "desconfiado" if t < 2.55 else ("determinado" if t < 3.1 else "sly")
    ei = "serio" if t < 2.7 else ("choque" if t < 3.4 else "sem_jeito")
    xd, xi = 290, 790
    gun = L.HI(REVOLVER, .7, rot=-4) if t >= 2.6 else None
    cd = fig("dante", ed, xd, PES, S, T=T, ar=ard, al=(18, -36), hr=gun)
    ci = fig("diego", ei, xi, PES, S, T=T, flip=True, ar=(16 + tw*.2, -34), al=ald)
    acc_d = F.vestir(["chapeu_cowboy", "bandana"], xd, PES, S, T=T)
    # o chapéu do Diego voa com o tiro e cai girando
    if t < 2.75: acc_i = F.vestir(["chapeu_preto", "estrela"], xi, PES, S, T=T, flip=True)
    else:
        u = t - 2.75; hx = 60*u; hy = -520*u + 1100*u*u; hr = 260*u
        acc_i = F.vestir(["estrela"], xi, PES, S, T=T, flip=True)
        acc_i += f'<g transform="translate({hx:.0f},{min(hy, 700*S):.0f}) rotate({hr:.0f} {xi} {PES - 710*S:.0f})">{F.vestir(["chapeu_preto"], xi, PES, S, T=0, flip=True, breath=False)}</g>'
    fxs = FX.impacto(xd + 330, PES - 545*S, t - 2.7, .45, "#FFE6A0") + FX.faiscas(xd + 330, PES - 545*S, t - 2.7, 12, cor="#FFC85A", dur=.35)
    tela = FX.vento_poeira(t, 1250, 1850, k=1) + FX.flash_tela(t - 2.7, .08, "#FFF2D0")
    return dict(fundo=(236, 196, 146), chao=dict(y=CH, cor=(206, 160, 112)), cam=CAM2, corpos=[(cd[0], cd[1] + acc_d), (ci[0], ci[1] + acc_i)],
                fx=fxs, fx_tela=tela, pes_y=[PES], grade="faroeste", bloom=.3, sombra_inclina=.9, sombra_k=.35,
                luz=dict(amb=(1.08, .95, .82), amb_k=.3, rim=(1, .78, .45), rim_k=1, dir=(-1, -.5), rim_px=8, sombra_k=.6, sombra_px=26))

# =========================================================== 3. COMÉDIA — Nina assusta o Léo
CAM3 = Camera([(0, 520, 1100, 1.0), (1.3, 510, 1080, 1.04), (2.2, 560, 1020, 1.1), (4.0, 540, 1080, 1.03)])
def comedia(t):
    T = t
    # Nina entra na ponta dos pés
    xn = chaves(t, [(0, -160), (1.25, 310)], lambda u: u)
    hop = -abs(math.sin(t*9))*22*(t < 1.25)
    sust = eout(seg(t, 1.35, 1.5))
    arn = (mix(60, 155, sust), mix(-120, -20, sust)) if t < 2.3 else (mix(155, 30, eio(seg(t, 2.3, 2.7))), -40)
    en = fala("sly", "nina_buu", t, 1.38) if t < 2.3 else ("rindo" if t < 3.9 else "sorriso_largo")
    laugh = abs(math.sin(t*16))*10*(t > 2.3)
    cn = fig("nina", en, xn, PES + hop - laugh, S, T=T, walkph=(t*9 if t < 1.25 else None), ar=arn, al=arn, sq=1 - .04*(laugh/10))
    # Léo: no celular → pulo (antecipação, estica, encolhe no pouso, mola)
    pulo = seg(t, 1.5, 2.05); yj = -330*math.sin(math.pi*pulo) if 0 < pulo < 1 else 0
    sq = 1 - .1*bump(t, 1.42, 1.52) + .18*bump(t, 1.52, 1.8) - .16*bump(t, 2.03, 2.2) + .04*mola(t, 2.2, 1, 3, 6)
    el = "contente" if t < 1.45 else ("panico" if t < 2.35 else fala("bravo", "leo_quase", t, 2.45))
    al = (20, -120) if t < 1.45 else ((165, -10) if t < 2.2 else (40, -60))
    phone = L.PHONE("chamada", T, .36) if t < 1.5 else None
    cl = fig("leo", el, 770, PES + yj, S, T=T, flip=True, ar=(20, -120) if t < 1.45 else al, al=al, hr=phone, sq=sq)
    # o celular voa
    fxs = ""
    if t >= 1.5:
        u = t - 1.5; px = 880 + 200*u; py = PES - 560*S - 900*u + 1900*u*u
        if py > PES - 20: py = PES - 20
        fxs += f'<g transform="translate({px:.0f},{py:.0f}) rotate({720*min(u, .9):.0f}) scale(.36)">{L.celular("chamada", T) if hasattr(L, "celular") else ""}</g>'
    fxs += FX.linhas_susto(770, PES - 760*S + yj, t - 1.5, 1.3) + FX.emote(930, PES - 860*S + yj, t - 1.55, "!", 1.3)
    fxs += FX.gota_suor(920, PES - 700*S, t - 1.7, 1.2) + FX.gota_suor(640, PES - 680*S, t - 1.85, 1.0)
    fxs += FX.emote(930, PES - 830*S, t - 2.5, "raiva", 1.1, 1.5) + FX.poeira(770, PES, t - 2.05, s=1.1)
    return dict(fundo=(255, 222, 120), chao=dict(y=CH, cor=(242, 192, 92)), cam=CAM3, corpos=[cn, cl], fx=fxs, pes_y=[PES],
                grade="comedia", bloom=.2, sombra_k=.25,
                luz=dict(amb=(1.0, .97, .9), amb_k=.15, rim=(1, 1, .85), rim_k=.6, dir=(.6, -1), rim_px=6, sombra_k=.45, sombra_px=22))

# =========================================================== 4. ROMANCE — Rafael e Helena
CAM4 = Camera([(0, 545, 1100, 1.0), (2.0, 545, 1040, 1.08), (4.0, 540, 980, 1.2)])
def romance(t):
    T = t
    da = eio(seg(t, 1.7, 2.35)); da2 = back(seg(t, 1.8, 2.45), 1.0)
    arr = (mix(25, 78, da), mix(-150, -30, da2))                      # o braço traz a flor de trás das costas
    flor = L.HI(FLOR, .5, rot=-10, behind=t < 1.9)
    er = fala("sem_jeito", "rafael_flor", t, .35) if t < 2.6 else "sorriso"
    cr = fig("rafael", er, 720, PES, S, T=T, flip=True, ar=arr, al=(20, -40), hr=flor)
    reac = seg(t, 2.3, 2.6)
    eh = "neutro" if t < 2.35 else ("surpreso" if t < 2.9 else fala("emocionado", "helena_linda", t, 3.0))
    hand = eio(seg(t, 2.8, 3.4)); ahl = (mix(10, 40, hand), mix(-20, -120, hand))
    ch = fig("helena", eh, 370, PES, S, T=T, ar=ahl, al=ahl, rot=-2*eio(reac))
    ch = (ch[0], ch[1] + F.vestir([("rubor", {"k": eio(seg(t, 2.6, 3.2))})], 370, PES, S, T=T, rot=-2*eio(reac)))
    fxs = FX.coracoes(370, PES - 820*S, t, k=eio(seg(t, 2.9, 3.4)), s=1.1) + FX.brilhos(545, 900, t, 14, raio=420, k=.7 + .3*eio(seg(t, 2.4, 3)))
    return dict(fundo=(250, 218, 226), chao=dict(y=CH, cor=(236, 192, 206)), cam=CAM4, corpos=[ch, cr], fx=fxs, pes_y=[PES],
                grade="romance", bloom=.55, sombra_k=.22, vinheta=.3,
                luz=dict(amb=(1.05, .92, .98), amb_k=.25, rim=(1, .8, .9), rim_k=.9, dir=(.3, -1), rim_px=8, sombra_k=.5, sombra_px=28))

LEG = Legendas([(0.2, 1.3, "Ele avisou uma vez."), (1.45, 3.9, "A segunda foi um *recado*."),
                (4.3, 6.5, "Meio-dia. Ninguém piscou."), (6.75, 7.9, "Quase *ninguém*."),
                (9.38, 10.3, "*Buuu!*"), (10.45, 11.95, "Nina! Quase *morri*!"),
                (12.35, 14.2, "Eu trouxe isso pra você."), (15.0, 15.98, "É *linda*.")])
FILME = R.Filme([(4.0, luta), (4.0, faroeste), (4.0, comedia), (4.0, romance)], LEG)

if __name__ == "__main__":
    if sys.argv[1] == "still": FILME.still(float(sys.argv[2]), sys.argv[3])
    else: FILME.render(sys.argv[2], audio=sys.argv[3] if len(sys.argv) > 3 else None)
