# 07 · Expressões faciais, olhos e lipsync

## Técnicas estudadas
Piscada (tempo de quadro), sacada do olhar (saccade), olhos que mudam para "^ ^", sliders de rosto misturando poses, troca de imagem na metade da mistura, 9 formas de boca (visemas), avanço do lipsync, lipsync por volume, emotes acima da cabeça, olho gigante, olhos no escuro, microexpressões.

## 1. Olhos (Opus `src/motions/fx/eyes-blink.tsx`, medido em vídeos reais)
| Ação | Tempo |
|---|---|
| **Piscada** | escala vertical 1 → 0,1 → 1 em **5 quadros** |
| Piscada (variante) | pálpebra fecha em **2 quadros**, segura **1**, abre em **3** |
| **Sacada** (o olhar pula de um alvo para outro) | **2 quadros** com easeOutExpo e pausa de **0,25–0,35 s** em cada alvo |
| Desvio do olhar | ±15 px em 3 quadros e segura |
| Felicidade | troca para arcos **"^ ^"** |
| Olhos no escuro | aparecem em 0,3 s, defasados ~0,4 s, piscam em 4 quadros, derivam levemente |

## 2. Sliders de rosto (Rigby2D, `docs/poses-and-faces.md`)
- Um slider mistura **duas poses**. Exemplo do próprio projeto: *Mood* indo de *Happy* para *Thinking*.
- Pode criar sliders como *Sobrancelhas para cima*, *Olhos fechados*, *Boca aberta*.
- Rotações vão pelo caminho mais curto. **Trocas de imagem acontecem no meio da mistura**: arrastar o slider de olhos até 50% fecha os olhos.

## 3. Lipsync: as 9 formas de boca (Rigby2D, `docs/lip-sync.md`)
| Forma | Som |
|---|---|
| **A** | "á", como em "pai" |
| **E** | "é", como em "pé" |
| **I** | "i" e a maioria das consoantes (C D G K N R S T Y Z) |
| **O** | "ó" |
| **U** | "u" e "w" |
| **MBP** | lábios fechados: M, B, P |
| **FV** | lábio inferior nos dentes: F, V |
| **L** | língua para cima: L, TH |
| **rest** | silêncio entre palavras |

- **Avanço (lead):** cada boca chega **2 quadros antes** do som, porque a boca exatamente no som "parece atrasada".
- **Segurar no mínimo X quadros:** evita a boca piscando em fala rápida.
- **Tempo das palavras:** transcrição automática com **Whisper no computador** (português incluído), texto digitado ou arquivo de tempos.
- **Lipsync por volume:** a boca abre conforme o volume do áudio. É mais simples e funciona bem para Gacha com 2–3 bocas.

## 4. Expressões prontas
- **Stick Figure Studio:** `neutral`, `happy`, `delighted`, `sad`, `angry`, `surprised`, `scared`, `suspicious`, `smug`. Bocas: `auto`, `closed`, `smile`, `grin`, `frown`… (`mcp/API.md` §4–5).
- **KinetiFrame:** vem com o personagem *Tavi* e **pacotes de expressões e de bocas** prontos (stamp packs).
- **Fanimate:** *switch layers* para bocas, olhos e mãos. Uma camada de troca mostra um filho por vez.

## 5. Emotes acima da cabeça (Opus `src/motions/fx/emote-pop.tsx`, ✅ renderizado em 9:16)
- Ícones a ~0,4 altura de corpo acima do personagem: **"!" vermelho com raios**, **"?"** a tinta, **lâmpada** amarela com brilho, **corações** rosa subindo, **gota de suor** azul, notas musicais.
- **Pop em 1–2 quadros** (escala 0,85 → 1, sem ultrapassar), **segura 0,6–1,2 s**, some com fade linear de **5 quadros**.
- Corações sobem 3–5% da altura em 1 s, defasados 0,15–0,25 s, com ±10° de inclinação.
- Emotes encadeados começam no quadro seguinte ao fim do anterior.

## 6. Olho gigante (Opus `giant-eye-reveal.tsx`)
Abre de uma fenda em **1,3 s (39 quadros, easeOutCubic)**, o halo acende junto, a pupila em fenda contrai, a íris brilha a ~0,5 Hz. Variante: **push exponencial para dentro da pupila** até encher o quadro.

## Quando e como usar
- **Piscar dá vida:** a cada 2–6 s, aleatório, às vezes duas seguidas. Nunca pisque no exato momento de uma revelação, porque o espectador perde o olhar.
- **Mudança de expressão = 3 tempos:** antecipação (1–2 quadros de expressão neutra ou contrária) → troca → assentamento (sobrancelha "cai" 1–2 px).
- **Olhar antes da cabeça:** os olhos mudam primeiro e a cabeça segue 2–4 quadros depois.
- **Sem diálogo** (como em "A Guardiã"): a expressão é o diálogo. Segure o close **0,8–1,5 s** depois da mudança de expressão para o espectador "ler".

## Aplicação em vídeos Gacha
- **Kit mínimo de rosto por personagem** (imagens prontas para troca): olhos abertos, semicerrados, fechados (calmos), fechados (felizes "^ ^"), arregalados; bocas rest, sorriso, aberta A, O, MBP; sobrancelhas neutra, triste, brava, surpresa.
- **Gacha geralmente tem poucas bocas:** use **lipsync por volume** com 3 bocas (fechada, meia, aberta) ou o mapa de 9 visemas reduzido (A/E/I → aberta; O/U → O; MBP/FV/L/rest → fechada).
- **A Guardiã:**
  - Gato assustado: pupilas contraindo (escala 1 → 0,6 em 4 quadros) + orelhas baixando.
  - Menino percebendo: **sacada** para a varanda (2 quadros) e pausa de 0,3 s.
  - **Microexpressão da anja (Parte 5):** o sorriso abre um pouco além do normal por **4–6 quadros** e volta. É mudança de forma, não troca de imagem, para não parecer erro.
  - **Final:** `giant-eye-reveal` nos olhos vermelhos na mesma posição dos olhos da anja, **piscada lenta** (fecha em 6 quadros, segura 4, abre em 8), depois glitch.

## Referências
- `GovinduSasanka/opus-motion-library`: `src/motions/fx/eyes-blink.tsx`, `emote-pop.tsx`, `giant-eye-reveal.tsx`; `../exemplos/emote-pop-916.mp4`
- `jaisurya-dev-art/rigby2d`: `docs/poses-and-faces.md`, `docs/lip-sync.md`
- `mariobilly/stick-figure-studio`: `mcp/API.md` §4–5
- `DonnC/kinetiframe`: `README.md` (Packs: expressions, mouths)
- `toonittmedia/fanimate`: `docs/manual/README.md` §6
