# 03 · Efeitos visuais e composição

## Técnicas estudadas
Impact frame, flash branco ou preto de 1–2 quadros, inversão de cor, separação RGB (aberração cromática), glitch por faixas, tremor que decai, punch de zoom, congelamento com colchetes, revelação de olho gigante, olhos brilhando no escuro, brilho (glow), luz de contorno (rim light), partículas determinísticas, motion blur, profundidade de campo, grade de cor, VHS/CRT.

## 1. Receitas prontas (Opus Motion Library, `src/motions/fx/`)
| Efeito | Como funciona (do código) | Uso |
|---|---|---|
| **impact-frame** | Em cada impacto: **1 quadro invertido + 1 quadro branco**, tremor que decai, zoom punch **1,06 → 1**, separação cromática e rajada de linhas de velocidade. Com `scene:false` e fundo transparente vira **só overlay** | Golpe, susto, a mão pegando o vaso |
| **freeze-frame-brackets** | A imagem **para** no instante X, flash branco (0,14 s), punch-in 1 → 1,12, a cor drena para 45%, colchetes amarelos fecham no sujeito e aparece um selo de pausa | "Espera — olha isso" (bom para gancho) |
| **giant-eye-reveal** | Um olho enorme se abre de uma fenda em 1,3 s (*easeOutCubic*) com halo que acende junto; a pupila contrai (1 → 0,85); variante com **push exponencial** até a pupila encher a tela | Final de "A Guardiã" (os olhos no escuro) |
| **eyes-blink** (variante *watching eyes*) | Pares de olhos amendoados brilhando no escuro aparecem em 0,3 s, defasados ~0,4 s, piscam 1 → 0,1 → 1 em 4 quadros | Presença invisível, terror |
| **glitch-image**, **vhs-crt-pass**, **tape-stutter** | Faixas horizontais deslocadas, cor vazando, quadros travando | Revelação da forma demoníaca |
| **portal-glow**, **swirl-portal**, **sparkle-burst**, **star-glint** | Brilhos e portais | Aparição da anja |
| **smoke-puffs**, **fire-flames**, **electric-arcs**, **explosion-burst** | Elementos de VFX 2D | Ação |
| **focus-desaturate** | Tira a cor de tudo menos do foco | Isolar o detalhe (a flor morrendo) |
| **practical-light-shadow-jump** | Luz prática que salta e projeta sombra | Terror: sombra na parede |

## 2. Efeitos de filme do Rigby2D (`docs/film-effects.md`)
Aplicados num **osso** (o personagem inteiro vira uma camada) ou num **slot** (uma peça só):
- **Drop shadow** (sombra projetada), **Light shading** (sombra do lado oposto à luz + **contorno de luz do lado que encara a luz**), **Glow**, **Blur**, **Color grade**.
- A luz do *light shading* é **uma só para o projeto inteiro**: todos os personagens são iluminados do mesmo lado. Essa é a regra de continuidade de luz.
- **Partículas presas a um osso:**
  - Parâmetros: taxa, vida, direção, espalhamento, velocidade, gravidade, vento, turbulência, tamanho inicial e final, giro e cor.
  - **Warm-up** simula segundos antes do quadro 0, então a chuva já está caindo no primeiro quadro.
  - **Seed** garante que cada quadro saia sempre igual (determinístico).
- **Motion blur** e **profundidade de campo** no projeto.

## 3. EffectCraft: catálogo completo de compositor (`README.md`)
- **308 efeitos.** Categorias: desfoque/nitidez, canais, correção de cor (Curves, Levels, painel de grading), distorção (Warp, Bulge, **Turbulent Displace**), geração (Fractal Noise, Stroke, **Write-on**), keying, ruído e grão.
- **Simulação:** Shatter (estilhaçar), Rainfall (chuva), Card Dance, Caustics.
- **Tempo:** **Echo** (rastro), **Posterize Time** (animar "em 2s"), Timewarp.
- **Estilo:** Glow, Glass Relief.
- 9 estilos de camada (sombra, brilho interno e externo, bisel, traço) com **Global Light**.

## 4. Nemo
Biblioteca de efeitos em GPU (shaders WGSL) com blur, cor, distorção e estilização. Os Labs incluem **screentone** (retícula de mangá) e **boil** (ver 04_TRAÇOS).

## Quando e como usar
- **Efeito nos pontos de virada, não o tempo todo** (regra repetida nas fontes e na direção de "A Guardiã"). Use um impact frame por evento importante e no máximo 2–3 crash zooms por vídeo (o mapa de SFX da playbook de retenção diz o mesmo).
- **Flash de 1 quadro:** branco = salvamento/força; preto = ameaça/corte. Em 30 fps, 1 quadro = 33 ms.
- **Ordem de um impacto completo:** antecipação (2–4 quadros parado ou recuando) → quadro invertido → quadro branco → imagem com zoom 1,06 e tremor decaindo em 6–10 quadros → linhas de velocidade somem em ~4 quadros.
- **Separação RGB:** desloque os canais vermelho e azul em ±4–12 px por 1–3 quadros. Mais do que isso cansa.

## Aplicação em vídeos Gacha
- **Personagem Gacha + efeito = camadas.** Renderize o efeito com fundo transparente (`export --as webm-alpha`) e componha **por cima** do personagem, sem redesenhar o personagem. Isso preserva a identidade visual.
- **Estilo do projeto:** impact frame, tremor e flash ficam **reservados para 1–2 momentos no vídeo inteiro**, nunca na abertura. No resto, a força vem de câmera lenta, silêncio e glow suave.
- **A Guardiã, mão salvando o vaso:** **câmera lenta** + **glow** ciano suave no contorno da mão (sem impact frame) + `focus-desaturate` no close da flor murchando.
- **A Guardiã, revelação final (Partes 5–6):**
  1. Micro-glitch de 1–2 quadros com separação RGB no sorriso.
  2. Glitch por faixas (transição `glitch`, 12–20 faixas que se reorganizam a cada 1,5 quadro).
  3. Flashes branco e preto alternados.
  4. Tela preta.
  5. `giant-eye-reveal` com os olhos vermelhos, na mesma posição dos olhos da anja.
- **Continuidade de luz:** defina uma direção de luz por cenário (ex.: luz da janela à direita) e aplique o *rim light* sempre do mesmo lado em todos os personagens.

## Referências
- `GovinduSasanka/opus-motion-library`: `src/motions/fx/impact-frame.tsx`, `freeze-frame-brackets.tsx`, `giant-eye-reveal.tsx`, `eyes-blink.tsx`, `focus-desaturate.tsx`; `docs/TECHNIQUES.md` (video12, video17, video21, video23)
- `jaisurya-dev-art/rigby2d`: `docs/film-effects.md`
- `storytold/effectcraft`: `README.md` (Effects)
- `mysteropodes/nemo`: `README.md`, `src/js/labs/`
- `farzankhanx/retention-skills`: `references/sfx-map.md` (limite de crash zooms)
