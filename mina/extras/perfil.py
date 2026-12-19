"""Mina V3 — cabeça de PERFIL redesenhada (olhando para a direita) + expressões próprias de perfil.

Estudo aplicado (perfil chibi/anime):
  * crânio = círculo grande; rosto ocupa só o quarto da frente; testa redonda, nariz = só um ‘bico’ pequeno,
    bochecha cheia e queixo pequeno e arredondado; mandíbula sobe macia até a nuca (nada reto);
  * olho de perfil = mesmo olho da frente (mesma íris, brilhos e cílio grosso), mas estreito (~60%) e encostado
    na frente do rosto; o ‘rabinho’ do cílio vai para TRÁS (canto externo);
  * cabelo com volume por cima (como na frente), mechas de franja apontando para a frente e para baixo,
    costeleta na frente da orelha e nuca curta com pontas;
  * expressão em perfil depende de 3 peças: pálpebra (corte do olho), sobrancelha (ângulo) e boca (forma na
    borda do rosto) — mais extras (rubor, suor, veia de raiva).
"""
import math
from chars import P, clip, sh, uid

CABECA = ("M196 94 C254 92 296 126 304 186 C307 208 306 226 309 244 C311 256 316 263 318 271 "
          "C319 277 315 282 309 283 C309 290 310 296 308 302 C306 314 300 326 286 334 "
          "C270 342 246 342 226 336 C210 332 198 326 188 318 L150 300 C112 284 92 248 92 200 C92 136 136 96 196 94Z")
ORELHA = "M178 228 C196 220 210 238 207 258 C205 274 192 282 178 276 C185 262 185 244 178 228Z"

CABELO = {
    "kenzo": ("M84 214 C74 132 122 50 202 46 C274 44 322 96 320 158 "
              "C320 166 318 174 314 182 L304 166 L298 188 L286 168 C270 172 252 174 238 180 "
              "C222 186 212 200 212 222 L210 246 L198 230 C190 224 180 228 174 242 "
              "C168 262 160 282 146 296 L136 314 L128 296 L114 306 L112 288 C96 272 88 248 84 214Z"),
    "bruno": ("M90 214 C80 136 124 64 202 60 C268 58 312 98 314 152 "
              "C314 160 310 166 304 168 C288 164 268 164 250 170 C232 176 218 190 214 212 "
              "L212 236 C200 226 186 226 178 238 C170 256 162 274 146 288 C120 284 98 256 90 214Z"),
}
MECHAS = {   # traços internos do cabelo (direção do penteado)
    "kenzo": "M120 150 Q170 96 250 86 M110 204 Q150 140 236 128 M124 256 Q150 196 210 176 M262 120 Q296 138 308 170",
    "bruno": "M116 150 Q170 100 250 92 M110 206 Q150 150 230 140 M128 252 Q150 206 204 190",
}

# ------------------------------------------------------------------ expressões de perfil
#  olho: aberto | bravo | arregalado | fechado | feliz | dor | ko      sob: (y_tras, y_meio, y_frente) relativo
#  boca: neutra | sorriso | sorriso_aberto | aberta | dentes | o | dor | torta
EXPR = {
    "neutro":      dict(olho="aberto", sob=(0, -6, 2), boca="neutra"),
    "serio":       dict(olho="aberto", lid=6, sob=(2, 0, 6), boca="neutra"),
    "sorrindo":    dict(olho="aberto", sob=(-2, -8, 0), boca="sorriso", blush=.5),
    "feliz":       dict(olho="feliz", sob=(-4, -10, -2), boca="sorriso_aberto", blush=.6),
    "determinado": dict(olho="bravo", lid=8, sob=(-2, 2, 12), boca="torta"),
    "irritado":    dict(olho="bravo", lid=10, sob=(-4, 4, 16), boca="dentes", veia=True),
    "furioso":     dict(olho="bravo", lid=13, sob=(-8, 6, 20), boca="dentes", veia=True),
    "grito":       dict(olho="bravo", lid=12, sob=(-8, 6, 20), boca="aberta", veia=True),
    "surpreso":    dict(olho="arregalado", sob=(-12, -18, -10), boca="o"),
    "chocado":     dict(olho="arregalado", sob=(-12, -18, -10), boca="aberta", suor=True),
    "choque":      dict(olho="arregalado", sob=(-10, -16, -8), boca="dor", suor=True),
    "dor":         dict(olho="dor", sob=(6, -10, -4), boca="dor"),
    "nocaute":     dict(olho="ko", sob=(4, -8, -2), boca="aberta_ko"),
    "cansada":     dict(olho="aberto", lid=16, sob=(6, -4, 0), boca="torta", suor=True),
    "panico":      dict(olho="arregalado", sob=(-6, -20, -14), boca="aberta", suor=True),
}
NOME_FRENTE = {"grito": "furioso", "dor": "choque", "feliz": "sorrindo"}   # equivalentes para a arte de frente

def _olho(p, e, piscar):
    ia, ib = p["iris"]; sob = p["sobr"]; ska, skl, sks = p["sk"]
    tipo = "fechado" if piscar and e["olho"] in ("aberto", "bravo", "arregalado") else e["olho"]
    k = uid(); o = ""
    if tipo == "fechado":
        return f'<path d="M248 256 Q270 268 294 254" stroke="{sob}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if tipo == "feliz":
        return f'<path d="M248 262 Q270 236 294 258" stroke="{sob}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
    if tipo == "dor":
        return f'<path d="M294 234 L258 252 L294 270" stroke="{sob}" stroke-width="5.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    if tipo == "ko":
        a = ""
        for i in range(34):
            t = i/33*4.2*math.pi; r = 2 + t*1.6
            a += ("M" if i == 0 else "L") + f"{272 + r*math.cos(t)*.7:.1f} {254 + r*math.sin(t):.1f} "
        return f'<path d="{a}" stroke="{sob}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
    arr = tipo == "arregalado"
    escl = "M250 222 C262 208 284 206 292 218 C297 242 295 268 288 284 C276 292 259 290 252 279 C245 262 245 240 250 222Z"
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ia}"/>'
          f'<stop offset="1" stop-color="{ib}"/></linearGradient></defs>')
    o += P(escl, "#FFFFFF", skl, 1.6)
    rx, ry = (8, 16) if arr else (12.5, 27)
    lid = e.get("lid", 0)
    dentro = (f'<ellipse cx="279" cy="{255 if not arr else 252}" rx="{rx}" ry="{ry}" fill="url(#{k})"/>'
              f'<ellipse cx="281" cy="{257 if not arr else 252}" rx="{rx*.42:.1f}" ry="{ry*.45:.1f}" fill="#06080C"/>'
              f'<ellipse cx="273" cy="{241 if not arr else 244}" rx="{4.8 if not arr else 3.4}" ry="{9 if not arr else 5}" fill="#FFFFFF"/>'
              f'<circle cx="285" cy="267" r="2.8" fill="#FFFFFF" opacity=".9"/>'
              f'<path d="M244 204 L298 204 L298 226 Q272 232 244 228Z" fill="{sks}" opacity=".35"/>')
    if lid:   # pálpebra de cima cortando o olho (bravo = corte inclinado descendo para a frente)
        inc = 1.0 if tipo == "bravo" else .35
        y_tras, y_frente = 214 + lid*(1 - inc*.6), 214 + lid*(1 + inc)
        dentro += f'<path d="M240 196 L300 196 L300 {y_frente:.1f} L240 {y_tras:.1f}Z" fill="{ska}"/>'
    o += clip(escl, dentro)
    # cílio de cima grosso com o ‘rabinho’ para trás; acompanha a pálpebra
    dl = (lid*(1.0 if tipo == "bravo" else .35)) if lid else 0
    y0, y1 = 222 + dl*.4, 218 + dl*1.6
    o += (f'<path d="M296 {y1:.1f} C288 {y1-12:.1f} 262 {y0-16:.1f} 250 {y0:.1f} L236 {y0-10:.1f} L244 {y0+8:.1f} '
          f'C258 {y0-6:.1f} 284 {y1-4:.1f} 294 {y1+6:.1f}Z" fill="{sob}"/>')
    o += f'<path d="M256 284 Q272 292 288 286" stroke="{skl}" stroke-width="1.6" fill="none" opacity=".6" stroke-linecap="round"/>'
    return o

def _boca(p, tipo):
    bc = p["boca"]; lw = 2.6
    if tipo == "neutra":  return f'<path d="M292 304 Q300 306 306 303" stroke="{bc}" stroke-width="{lw}" fill="none" stroke-linecap="round"/>'
    if tipo == "torta":   return f'<path d="M290 306 Q298 302 306 303" stroke="{bc}" stroke-width="{lw}" fill="none" stroke-linecap="round"/>'
    if tipo == "sorriso": return f'<path d="M286 298 Q296 312 307 300" stroke="{bc}" stroke-width="{lw}" fill="none" stroke-linecap="round"/>'
    if tipo == "sorriso_aberto":
        d = "M286 298 Q297 300 308 296 Q305 316 293 316 Q285 310 286 298Z"
        return P(d, "#7A2A2A", "#3A1010", 2) + clip(d, '<ellipse cx="296" cy="316" rx="9" ry="6" fill="#E07A7A"/>'
                                                     '<path d="M284 296 L310 294 L310 301 L284 302Z" fill="#FFFFFF"/>')
    if tipo in ("aberta", "aberta_ko"):
        d = ("M284 292 L309 289 C310 300 308 314 302 322 Q292 328 285 318 Q281 304 284 292Z" if tipo == "aberta"
             else "M288 296 L307 294 C308 302 306 312 300 316 Q292 318 289 310 Q286 302 288 296Z")
        return P(d, "#5A1A1A", "#2A0808", 2) + clip(d, '<ellipse cx="296" cy="322" rx="11" ry="8" fill="#D86868"/>'
                                                     '<path d="M282 288 L312 286 L312 296 L282 298Z" fill="#FFFFFF"/>')
    if tipo == "dentes":
        d = "M284 294 L308 292 L307 308 Q296 312 285 308Z"
        return P(d, "#FFFFFF", "#3A1010", 2) + f'<path d="M285 301 L307 300 M296 293 L296 309" stroke="#B8B0B0" stroke-width="1.4"/>'
    if tipo == "o":       return P("M296 302 m-6 0 a6 9 0 1 0 12 0 a6 9 0 1 0 -12 0", "#5A1A1A", "#2A0808", 2)
    if tipo == "dor":
        d = "M284 296 L308 293 L306 310 Q300 305 295 310 Q290 306 285 310Z"
        return P(d, "#5A1A1A", "#2A0808", 2) + clip(d, '<path d="M282 290 L312 290 L312 299 L282 300Z" fill="#FFFFFF"/>')
    return ""

def cabeca(p, kind, expr="neutro", piscar=False, mola=0.0):
    e = EXPR.get(expr, EXPR["neutro"])
    ska, skl, sks = p["sk"]; ca, cl, cs = p["cab"]
    o = P(CABECA, ska, skl)
    o += clip(CABECA, sh("M92 92 L156 92 L190 340 L92 340Z", sks, .55) +                         # meia-sombra da nuca
              f'<path d="M224 330 Q266 342 306 314 L306 346 L224 346Z" fill="{sks}" opacity=".55"/>' +   # sob o queixo
              f'<path d="M300 150 Q312 200 306 240" stroke="#FFFFFF" stroke-width="8" opacity=".12" fill="none"/>')
    if e.get("blush"): o += f'<ellipse cx="268" cy="296" rx="18" ry="9" fill="{p["blush"]}" opacity="{.5*e["blush"]+.2:.2f}"/>'
    o += f'<path d="M309 276 Q313 281 308 284" stroke="{skl}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'   # narina
    o += _olho(p, e, piscar)
    yt, ym, yf = e["sob"]
    o += f'<path d="M244 {198+yt} Q268 {190+ym} 296 {198+yf}" stroke="{p["sobr"]}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
    o += _boca(p, e["boca"])
    # cabelo e orelha
    k = uid(); cab = CABELO.get(kind, CABELO["kenzo"])
    o += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{cs}"/>'
          f'<stop offset=".55" stop-color="{ca}"/><stop offset="1" stop-color="{cl}"/></linearGradient></defs>')
    cabelo = P(cab, f"url(#{k})", cl)
    cabelo += clip(cab, f'<path d="M140 76 Q220 56 292 100" stroke="{p["brilho"]}" stroke-width="11" fill="none" opacity=".45" stroke-linecap="round"/>'
                   f'<path d="{MECHAS.get(kind, MECHAS["kenzo"])}" stroke="#000" stroke-width="1.5" fill="none" opacity=".28"/>')
    if abs(mola) > .05:   # cabelo balança: preso no topo, as pontas (franja e nuca) atrasam
        cabelo = f'<g transform="translate(200,70) skewX({mola:.2f}) rotate({mola*.25:.2f}) translate(-200,-70)">{cabelo}</g>'
    o += cabelo
    o += P(ORELHA, ska, skl) + f'<path d="M185 240 Q198 248 194 264" stroke="{skl}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    if e.get("veia"):
        o += f'<path d="M150 150 l10 -4 l-2 10 M162 160 l8 2 l-6 6" stroke="#E04040" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if e.get("suor"):
        o += P("M232 176 Q226 192 230 198 Q238 202 240 194 Q240 186 232 176Z", "#BFE6FF", "#5A8AB0", 1.6)
    return o
