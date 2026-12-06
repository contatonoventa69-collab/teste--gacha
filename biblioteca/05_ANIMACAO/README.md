# 05 · Animação (princípios, rigs e animação secundária)

## Técnicas estudadas
- Tipos de easing e quando usar cada um; segurar antes de mover; estrutura de keyframes de uma ação.
- Animação "em 2s"; troca de imagem em degrau (stepped).
- Bibliotecas de poses com mistura parcial; rig de recorte (cutout) com ossos e IK; AutoRig de PSD em camadas; camadas de troca (switch layers); pacotes de carimbos (stamp packs).
- Animação secundária com molas (spring) e física; inbetween automático; os 12 princípios.

## 1. Easings disponíveis (Stick Figure Studio, `mcp/API.md` §3)
`linear` · `in` · `out` · `inout` · `snap` · **`overshoot`** (passa do ponto e volta) · **`anticipate`** (recua antes de ir) · `hold` (degrau) · ou curva bezier `[x1,y1,x2,y2]`.

**Pegadinha importante (§9, Gotchas):** *"Comece todo movimento com `A.hold`, senão ele interpola desde o keyframe anterior, por mais antigo que seja."* Ou seja: **sempre chave a pose de partida no início do movimento**. Sem isso o personagem "derrete" lentamente desde o começo da cena.

## 2. Estrutura de keyframes de uma ação (Kunpeng, `motionTemplates.ts`)
Toda ação de 0 a 100% do tempo recebe 5 keyframes:

| Tempo | Nota no código | Significado | Interpolação |
|---|---|---|---|
| 0% | 起势 | **início** (pose de partida) | ease-out |
| 18% | — | saída / antecipação | smooth |
| **50%** | 动作峰值 | **pico da ação** | smooth |
| 82% | — | desaceleração | smooth |
| 100% | 收势 | **assentamento** | ease-out |

Para animar uma ação de Gacha, os três momentos essenciais são **pose de partida, pico e pose final**, com suavização nas pontas.

## 3. Poses, rostos e trocas de imagem (Rigby2D, `docs/poses-and-faces.md` e `docs/animating.md`)
- **Biblioteca de poses:** guarda posição dos ossos **e quais imagens estão visíveis** (boca, olhos abertos/fechados, mãos).
- **Aplicar a menos de 100%** mistura a pose atual com a salva: meio sorriso, leve inclinação.
- **Colar pose espelhada:** troca esquerda por direita (`_l`/`_r`, `.L`/`.R`). É o jeito rápido de fazer a segunda metade de um ciclo de caminhada.
- **Trocas de imagem são em degrau:** a imagem muda exatamente na chave. Nos sliders de rosto, a troca acontece **no meio** da mistura.

## 4. Rig de recorte para personagens Gacha
| Ferramenta | Como monta o rig | Por que serve para Gacha |
|---|---|---|
| **Rigby2D AutoRig** | PSD, SVG ou Aseprite **em camadas** viram rig editável num passo: ossos, juntas, malhas que dobram e IK | Personagens Gacha podem ser exportados em partes (cabelo, cabeça, olhos, boca, tronco, braços, pernas) |
| **Fanimate Auto-Rig** | Ossos criados a partir dos **nomes das camadas** (torso, head, arm, forearm, hand, leg, thigh, shin, foot, tail; lado = L/R) | Só nomear as camadas direito |
| **KinetiFrame** | Esqueleto + arte recortada; **vistas separadas** de frente, costas, perfil e 3/4; **grava a atuação com o dedo** | Roda no celular |
| **Stick Figure Studio** | Esqueleto escondido com IK nos pulsos e tornozelos; **📌 Pin foot** evita o pé deslizar | Navegador, sem instalar nada |

**Camadas de troca (Fanimate):** mostram um filho por vez (bocas, mãos, olhos). É a técnica ideal para Gacha: cada expressão é uma imagem pronta e a animação só troca qual aparece.
**Stamp packs (KinetiFrame):** pacotes de desenhos reutilizáveis (olhos, bocas, objetos) para arrastar em qualquer quadro.

## 5. Animação secundária: cabelo, roupa, acessórios
- **Molas no Fanimate** (§6a, *Secondary motion*):
  - **Rigidez (stiffness):** ~**100** = cauda solta; ~**1000** = rígida.
  - **Amortecimento (damping):** ≈ **2 × √rigidez** faz a mola parar sem ultrapassar. Use menos para balançar mais.
  - **Inércia:** 0 = nenhuma; 1 = peso livre; mais que 1 = chicote.
  - Depois **"Bake Spring Motion"**: vira keyframes comuns e editáveis.
- **Restrição de física no Rigby2D:** *follow-through* com mola em ossos de cabelo, tranças, brincos, tecido e antenas, com força e vento animáveis.
- **Exemplo de valores para Gacha:**
  - Cabelo longo da anja: rigidez ~150, damping ~20 (balança e assenta devagar).
  - Franja do menino: rigidez ~400, damping ~40 (mexe pouco).

## 6. Os 12 princípios num só exemplo (Opus `docs/TECHNIQUES.md`, video17 "12 Principles. 0 Cuts. 1 Ball.")
Técnicas que a biblioteca recria:
- `squash-stretch-bounce` (comprimir e esticar)
- `anticipation-charge-launch` (antecipação)
- `ribbon-follow-through` (continuação)
- `onion-skin-trail` (rastro de onion skin)
- `ease-compare-tracks` (comparar easings)
- `ground-crack-debris` (impacto no chão)
- `character-eyes` (olhos vivos)

Motion de referência: `bouncing-ball`.

## 7. Inbetween automático
- **Nemo:** define dois keyframes e gera os intermediários casando os traços por características (não ponto a ponto).
- **Fanimate Suggest Inbetween:** pontos andam em **arcos**, mantendo o comprimento dos membros.

## Quando e como usar
- **Movimento de personagem:** comece com `hold`, vá até o pico em ~50% e assente com ease-out.
- **Impacto ou susto:** `anticipate` (recuo de 2–4 quadros) → movimento rápido (2–4 quadros) → `overshoot` → assentamento.
- **Gestos cômicos:** `snap` e cortes secos, sem suavização.
- **Fundo e efeitos:** em 2s. **Câmera:** em 1s (suave).

## Aplicação em vídeos Gacha
- **Princípio do usuário: "movimentos simples são aceitáveis quando preservam a qualidade do personagem".** Na prática:
  1. Animar **o que não deforma**: posição, escala leve (respiração 1,00–1,02), rotação de cabeça (±3°), troca de olhos e boca, cabelo com mola.
  2. **Evitar** dobrar braços e pernas desenhados quando não há peças separadas, porque deforma o traço.
  3. Ações grandes (correr, cair) **fora de quadro ou com corte**: mostre o início, corte para a reação e mostre a consequência.
- **Respiração idle:** escala vertical do tronco 1,00 → 1,02 em ciclo de 3–4 s, cabeça subindo 2 px. Já usamos isso nos protótipos.
- **Piscada:** ver 07_EXPRESSOES (5 quadros, intervalo de 2–6 s).
- **A Guardiã, mão salvando o menino:** mão com `anticipate` (aparece de trás em 3 quadros) → agarra (1 quadro de smear) → puxa com `overshoot` → o menino assenta em 6–8 quadros com mola no cabelo.

## Referências
- `mariobilly/stick-figure-studio`: `mcp/API.md` §3, §4, §9
- `pengfeiqiao/kunpeng-director`: `packages/core/src/motionTemplates.ts` (`createMotionKeyframes`)
- `jaisurya-dev-art/rigby2d`: `docs/poses-and-faces.md`, `docs/animating.md`, `docs/constraints.md`, `docs/autorig.md`
- `toonittmedia/fanimate`: `docs/manual/README.md` §5, §6, §6a (Secondary motion), §6b
- `DonnC/kinetiframe`: `README.md` (Rigged characters, Packs)
- `mysteropodes/nemo`: `README.md` (Automatic inbetweening)
- `GovinduSasanka/opus-motion-library`: `docs/TECHNIQUES.md` (video17)
