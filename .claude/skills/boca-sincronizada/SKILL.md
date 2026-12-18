---
name: boca-sincronizada
description: "@BocaSincronizada — Rhubarb Lip Sync: lê um áudio de fala e devolve, com tempo, qual forma de boca usar (A–H e X). Use para sincronizar a boca dos personagens Mina V2.1 com a voz (diálogos, narração, dublagem)."
---
# @BocaSincronizada (Rhubarb Lip Sync)
Binário: `habilidades/bin/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb` (instalado por `habilidades/instalar.sh`). Repositório: `habilidades/repos/rhubarb-lip-sync`.

## Gerar as bocas
```sh
ffmpeg -i fala.mp3 -ac 1 -ar 16000 fala.wav
habilidades/bin/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb -r phonetic -f json fala.wav -o bocas.json
# com o texto da fala o resultado fica bem melhor:  --dialogFile fala.txt   (use -r pocketSphinx só para inglês)
```
Para português use `-r phonetic`: o reconhecedor padrão é treinado em inglês.

## As 9 formas e o equivalente na base Mina V2.1
| Rhubarb | Som | Boca Mina |
|---|---|---|
| X | silêncio | a boca da expressão (fechada) |
| A | M, B, P | fechada e apertada |
| B | a maioria das consoantes | entreaberta (dentes) |
| C | É, Ê | aberta média |
| D | A | bem aberta |
| E | Ó, Ô | arredondada (como em "admirado") |
| F | U, V | pequena e projetada |
| G | F, V (dentes no lábio) | entreaberta |
| H | L | aberta, língua aparente |

## Usar na cena (Python)
```python
import json, bisect
cues = json.load(open("bocas.json"))["mouthCues"]
starts = [c["start"] for c in cues]
def boca(t, antecipa=2/30):          # a boca antecipa o som em ~2 quadros (07_EXPRESSOES)
    i = bisect.bisect_right(starts, t + antecipa) - 1
    return cues[max(0, i)]["value"]   # "A".."H" ou "X"
```
Troque o `mouth=` da expressão pelo SVG da forma correspondente. Uma forma deve durar pelo menos 2 quadros: junte trocas mais curtas.
