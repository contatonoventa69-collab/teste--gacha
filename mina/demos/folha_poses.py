"""Folha de poses nomeadas, para aprovação.
Gera uma folha por biblioteca (boxe, espada, magia). Cada pose tem um código (B01, E01, M01...),
o nome usado no código e uma descrição curta. As pernas aparecem como nas lutas (CO.neutras).
Uso:  python demos/folha_poses.py [saida_dir]
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from motor.nucleo import *
from motor import boneco as BN, coreo as CO, poses_boxe as PB, poses_espada as PE, poses_magia as PM
import numpy as np
from PIL import Image

# (nome, descrição, expressão)
BOXE = [
 ("G", "Guarda", "determinado"), ("G_BAIXA", "Guarda baixa (provoca)", "serio"),
 ("JAB_FINTA", "Finta de jab", "determinado"), ("JAB", "Jab", "grito"),
 ("DIR_ANT", "Prepara direto", "determinado"), ("DIRETO", "Direto", "grito"),
 ("GANCHO_ANT", "Prepara gancho", "determinado"), ("GANCHO", "Gancho", "grito"),
 ("UPPER_ANT", "Prepara upper", "determinado"), ("UPPER", "Uppercut", "grito"),
 ("FIGADO_ANT", "Prepara soco no fígado", "determinado"), ("FIGADO", "Soco no fígado", "grito"),
 ("APARA", "Apara o golpe", "surpreso"), ("APARA_FIM", "Fim da aparada", "determinado"),
 ("PENDULO", "Pêndulo (esquiva)", "determinado"), ("COBRE", "Cobre o rosto", "panico"),
 ("ATINGIDO_ROSTO", "Atingido no rosto", "dor"), ("ATINGIDO_FIGADO", "Atingido no fígado", "dor"),
 ("ATINGIDO_UPPER", "Atingido pelo upper", "dor"), ("CAMBALEIA", "Cambaleia", "cansada"),
 ("DESEQUILIBRIO", "Perde o equilíbrio", "choque"), ("RESPIRA", "Respira (cansado)", "cansada"),
 ("VITORIA", "Vitória", "feliz"),
]
ESPADA = [
 ("GUARDA", "Guarda", "determinado"), ("ESTOCADA_ANT", "Prepara estocada", "determinado"),
 ("ESTOCADA", "Estocada", "grito"), ("ALTO", "Espada no alto", "furioso"),
 ("DESCE", "Corte descendo", "grito"), ("DESCE_MEIO", "Corte descendo (meio)", "grito"),
 ("DESCE_FIM", "Fim do corte descendo", "determinado"), ("BAIXO_ANT", "Prepara corte de baixo", "determinado"),
 ("SOBE_MEIO", "Corte subindo (meio)", "grito"), ("SOBE", "Corte subindo", "grito"),
 ("CORTE_H", "Corte horizontal", "grito"), ("GIRO", "Giro", "furioso"),
 ("BLOQ_ALTO", "Bloqueio alto", "surpreso"), ("BLOQ_BAIXO", "Bloqueio baixo", "determinado"),
 ("APARA", "Apara", "determinado"), ("APARA_FORA", "Apara para fora", "determinado"),
 ("PRESSIONA", "Pressiona (lâminas cruzadas)", "furioso"), ("OMBRO_F", "Empurra com o ombro", "grito"),
 ("BATE", "Bate na lâmina", "irritado"), ("DESVIADO", "Golpe desviado", "surpreso"),
 ("RECUA", "Recua", "panico"), ("PULO", "Salto", "grito"), ("ATERRA", "Aterrissa", "determinado"),
 ("DESARMADO", "Desarmado", "choque"), ("RENDE", "Se rende", "panico"),
 ("PONTA_GARGANTA", "Ponta na garganta", "serio"),
]
MAGIA = [
 ("BASE", "Base", "determinado"), ("CONJURA_ANT", "Prepara conjuração", "determinado"),
 ("CONJURA", "Conjura (uma mão)", "grito"), ("DUAS", "Conjura com as duas mãos", "furioso"),
 ("DUAS_FORCA", "Duas mãos, fazendo força", "grito"), ("DUAS_CEDE", "Duas mãos, cedendo", "dor"),
 ("CEU_ANT", "Prepara chamado ao céu", "determinado"), ("CEU", "Chama o céu (raio)", "grito"),
 ("ESCUDO", "Escudo", "determinado"), ("ESCUDO_CEDE", "Escudo cedendo", "dor"),
 ("REBATE_ANT", "Prepara rebatida", "determinado"), ("REBATE", "Rebate a magia", "grito"),
 ("ESQUIVA", "Esquiva", "surpreso"), ("CARREGA_PULO", "Carrega o salto", "determinado"),
 ("PULO", "Salto", "grito"), ("PULO_LANCA", "Lança no ar", "grito"), ("ATERRA", "Aterrissa", "determinado"),
 ("ATINGIDO", "Atingido", "dor"), ("CAI", "Cai", "nocaute"), ("ALIVIO", "Alívio", "feliz"),
 ("INVOCA_ANT", "Prepara invocação", "determinado"), ("INVOCA", "Invoca", "grito"),
 ("REGE", "Rege (controla a invocação)", "determinado"), ("SOCO_CHAO_ANT", "Prepara soco no chão", "furioso"),
 ("SOCO_CHAO", "Soco no chão", "grito"), ("COMANDA", "Comanda (aponta)", "furioso"),
 ("GIRA", "Gira", "determinado"), ("LANCA_ANT", "Prepara lança", "determinado"),
 ("LANCA", "Arremessa lança", "grito"), ("VOANDO", "Voando", "feliz"), ("SENTADO", "Sentado", "serio"),
]

TW, TH, S, PES, COLS = 340, 560, .5, 500, 6
FUNDO, CHAO, TXT, MUT = "#2E2B40", "#4A4560", "#FFFFFF", "#B9B3CC"

def ladrilho(mod, nome, desc, expr, cod):
    p = getattr(mod, nome)
    if nome not in ("SENTADO",): p = CO.neutras(p)   # sentado precisa das pernas dobradas
    d, b, _ = BN.boneco("kenzo", "lado", p, expr, 135, PES, S, T=1, piscar=False, respira=False)
    svg = (f'<rect width="{TW}" height="{TH}" fill="{FUNDO}"/>'
           f'<rect y="{PES}" width="{TW}" height="{TH-PES}" fill="{CHAO}"/>' + b +
           f'<rect y="0" width="{TW}" height="62" fill="#00000055"/>'
           f'<text x="12" y="27" font-family="Poppins" font-weight="800" font-size="22" fill="#FFD65A">{cod}</text>'
           f'<text x="70" y="27" font-family="Poppins" font-weight="600" font-size="17" fill="{TXT}">{desc}</text>'
           f'<text x="12" y="51" font-family="DejaVu Sans Mono" font-size="14" fill="{MUT}">{nome}</text>')
    return raster(doc(svg, d, TW, TH), w=TW)

def folha(titulo, mod, lista, pre, saida):
    tiles = [ladrilho(mod, n, ds, e, f"{pre}{i+1:02d}") for i, (n, ds, e) in enumerate(lista)]
    vazio = np.ones_like(tiles[0]); vazio[..., :3] = (.09, .085, .12)
    linhas = []
    for i in range(0, len(tiles), COLS):
        r = tiles[i:i+COLS]; r += [vazio]*(COLS - len(r))
        linhas.append(np.concatenate(r, 1))
    corpo = np.concatenate(linhas, 0)
    cab = raster(doc(f'<rect width="{TW*COLS}" height="90" fill="#17151F"/>'
                     f'<text x="24" y="58" font-family="Poppins" font-weight="800" font-size="40" fill="#fff">{titulo}</text>'
                     f'<text x="{TW*COLS-24}" y="58" text-anchor="end" font-family="Poppins" font-size="22" fill="{MUT}">'
                     f'{len(lista)} poses · responda com os códigos para aprovar ou ajustar</text>', "", TW*COLS, 90), w=TW*COLS)
    img = np.concatenate([cab, corpo], 0)
    Image.fromarray((np.clip(img[..., :3], 0, 1)*255).astype(np.uint8)).save(saida, optimize=True)
    print(saida, img.shape)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    folha("Poses de boxe", PB, BOXE, "B", os.path.join(out, "poses_boxe.png"))
    folha("Poses de espada", PE, ESPADA, "E", os.path.join(out, "poses_espada.png"))
    folha("Poses de magia", PM, MAGIA, "M", os.path.join(out, "poses_magia.png"))
