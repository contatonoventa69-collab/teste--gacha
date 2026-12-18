"""Mina V3 — boca sincronizada (@BocaSincronizada / Rhubarb).

Formas de boca A–H e X desenhadas no espaço do rosto da base (boca centrada em ~200,314).
Uso:
    cues = analisar("fala.wav", "texto opcional")        # [(t, 'A'..'X'), ...]
    expr = falando("sorriso", visema(cues, t))            # nome de expressão pronto para fig()
"""
import os, json, subprocess, copy
from . import nucleo as N

RHUBARB = os.path.join(N.RAIZ, "..", "habilidades", "bin", "Rhubarb-Lip-Sync-1.14.0-Linux", "rhubarb")
_L, _D, _T = "#C8505E", "#7A2A3A", "#F49AA6"     # lábio, fundo da boca, língua
VIS = {
    "X": f'<path d="M190 314 Q200 318 210 314" stroke="{_D}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
    "A": f'<path d="M189 314 Q200 316 211 314" stroke="{_D}" stroke-width="3" fill="none" stroke-linecap="round"/>',
    "B": f'<path d="M188 311 Q200 316 212 311 Q209 320 200 320 Q191 320 188 311Z" fill="{_D}"/><path d="M190 312 L210 312 L208 315 L192 315Z" fill="#FFF"/>',
    "C": f'<path d="M187 309 Q200 313 213 309 Q211 325 200 325 Q189 325 187 309Z" fill="{_D}"/><path d="M190 310 L210 310 L208 313 L192 313Z" fill="#FFF"/><ellipse cx="200" cy="321" rx="6" ry="3" fill="{_T}"/>',
    "D": f'<path d="M185 307 Q200 311 215 307 Q213 332 200 332 Q187 332 185 307Z" fill="{_D}"/><path d="M188 308 L212 308 L210 312 L190 312Z" fill="#FFF"/><ellipse cx="200" cy="327" rx="8" ry="4" fill="{_T}"/>',
    "E": f'<ellipse cx="200" cy="317" rx="9" ry="10" fill="{_D}"/><ellipse cx="200" cy="322" rx="5" ry="3" fill="{_T}"/>',
    "F": f'<ellipse cx="200" cy="316" rx="5.5" ry="6.5" fill="{_D}" stroke="{_L}" stroke-width="2"/>',
    "G": f'<path d="M189 312 Q200 316 211 312 Q208 320 200 320 Q192 320 189 312Z" fill="{_D}"/><path d="M190 312 L210 312 L208 316 L192 316Z" fill="#FFF"/>',
    "H": f'<path d="M188 310 Q200 314 212 310 Q210 323 200 323 Q190 323 188 310Z" fill="{_D}"/><path d="M194 313 Q200 309 206 313 Q200 318 194 313Z" fill="{_T}"/>',
}

def analisar(wav, texto=None, saida=None):
    cmd = [RHUBARB, "-f", "json", "-r", "phonetic", "--extendedShapes", "GHX", wav]
    if texto:
        tf = wav + ".txt"; open(tf, "w").write(texto); cmd[1:1] = ["-d", tf]
    j = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
    cues = [(c["start"], c["value"]) for c in j["mouthCues"]]
    if saida: json.dump(cues, open(saida, "w"))
    return cues

def visema(cues, t, atraso=0.0):
    v = "X"
    for t0, s in cues:
        if t0 <= t - atraso: v = s
        else: break
    return v

def falando(base, v):
    """registra (uma vez) e devolve o nome da expressão 'base' com a boca 'v'."""
    nome = f"{base}~{v}"
    if nome not in N.L.EXPR:
        e = copy.deepcopy(N.L.EXPR[base]); e["mouth"] = VIS[v]; N.L.EXPR[nome] = e
    return nome
