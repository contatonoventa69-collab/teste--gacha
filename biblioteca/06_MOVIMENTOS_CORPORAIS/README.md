# 06 · Movimentos corporais e atuação

## Técnicas estudadas
Catálogo de 56 ações com durações padrão, ações com IK (alcançar, pegar, jogar), gestos prontos, ciclo de caminhada, pé fixo, atuação gravada com o dedo, idle e respiração, olhar que guia o corpo, regras de deslocamento.

## 1. Catálogo de ações com duração padrão (Kunpeng Director, `motionTemplates.ts`)
Tradução do catálogo, com a duração padrão em segundos. É ótimo para cronometrar storyboards.

| Categoria | Ação (duração) |
|---|---|
| **Básico** | ficar em pé (2) · esperar com respiração leve (2) · respiração natural contida (3) · parar, segurando o peso (0,8) · virar corpo e olhar juntos (1,2) |
| **Deslocamento** | andar (2,5) · andar rápido (2) · correr (1,8) · um passo à frente (1) · **um passo atrás, alerta (1)** · seguir alguém (2,5) · passar de raspão (2,2) · **esquivar (0,9)** |
| **Olhar** | levantar os olhos (0,9) · abaixar a cabeça (0,9) · olhar fixo (1,2) · **olhar para trás, cabeça e ombro em sequência (1,1)** · olhadela rápida (0,7) · examinar detalhes (1,8) |
| **Comunicação** | falar com gesto contido (2) · ouvir com corpo aberto (2) · acenar sim (0,8) · balançar não (0,9) · ficar frente a frente (1,2) · entregar (1,2) · receber (1,2) |
| **Mãos** | estender a mão (1) · segurar (1,4) · pegar (1,3) · largar (1,3) · apontar (1) · tchau (1,2) · levantar a mão (0,8) · aplaudir (1,4) · bater (1,1) · telefone (1,5) · beber (1,8) |
| **Postura** | sentar (1,5) · **levantar (1,5)** · agachar (1,2) · ajoelhar (1,4) · deitar (1,8) · reverência (1,3) · braços cruzados (1,2) · mãos na cintura (1,2) |
| **Emoção** | **hesitar, "quer falar e não fala" (1,5)** · abraçar (1,8) · **cair (1,2)** · levantar do chão (1,8) |
| **Especial** | ler (2) · escrever (2) · costurar (2) · abrir porta (1,5) · fechar porta (1,4) · empurrar (1,5) · puxar (1,5) · entrar no carro (2,2) · sair do carro (2,2) |

**Regras de validação do Kunpeng:** ação que se desloca **precisa de caminho** (de A para B ≥ 0,15 u); ações do mesmo personagem não se sobrepõem; velocidade > 6 u/s é suspeita; um salto de posição > 0,8 u entre ações é "teleporte".

## 2. Ações e gestos prontos (Stick Figure Studio, `mcp/API.md` §4)
- **Movimento:** `walkTo` (andar até um ponto), `reach` (**IK**: coloca o pulso num ponto da cena), `pickUp` / `throwIt` / `drop` / `putDown`, `attachTo` (prende um objeto na mão, cabeça ou coluna sem salto visual).
- **Atuação:** `emote` (expressão), `lookAt` (olhos; **gira o corpo se o alvo estiver atrás**), `pointAt`, `say` (balão + boca mexendo).
- **Gestos:** Wave, Nod, Shrug, Blink, Jump, Bow, Dance (loop), Laugh, Shake head, Think, Cheer, **Surprise take**, Walk cycle.
- **Convenção:** membros "L" são o lado de trás (desenhados atrás) e "R" o da frente. Segurar e apontar usam o braço da frente.
- **📌 Pin foot:** prende o pé de apoio para não "patinar" (o erro mais comum de animação de caminhada).

## 3. Atuação gravada (KinetiFrame)
**Performance:** você move o personagem com o dedo em tempo real e a atuação é gravada e reaproveitável em qualquer projeto. Para quem só tem celular, é o jeito mais rápido de criar movimento natural.

## 4. Ciclo de caminhada
- **Rigby2D:** faça meio ciclo e use **colar pose espelhada** para a outra metade.
- **Emulsion:** pessoas andam automaticamente quando as keys as deslocam. Use `ease: linear` para caminhada e veículos (velocidade constante).

## Quando e como usar: direção de atuação
- **Hierarquia do olhar:** olhos → cabeça → ombros → corpo, nessa ordem, com 2–4 quadros de atraso entre cada parte ("olhar para trás: cabeça e ombro em sequência").
- **Peso:** antes de levantar, o corpo vai para a frente; antes de parar, a cabeça continua um pouco (follow-through).
- **Hesitar (1,5 s):** pequenos movimentos sem completar a ação. Ótimo para criar subtexto sem diálogo.

## Aplicação em vídeos Gacha (movimentos simples que preservam o personagem)
| Ação Gacha | Como fazer sem deformar | Duração |
|---|---|---|
| Andar (plano lateral) | **deslizar** o personagem + subir e descer 2–4 px a cada passo + troca de pose de pernas (2 imagens) | ciclo de 0,5 s por passo |
| Virar para olhar | trocar a imagem de frente pela de 3/4, com a cabeça girando primeiro | 0,7–1,1 s |
| Susto | **pulo curto** (sobe 15–25 px em 3 quadros e desce em 5) + olhos arregalados + braços para cima (troca de pose) | 0,5 s |
| Puxado para trás | translação rápida (4–6 quadros) com `overshoot`, cabelo com mola | 0,4 s |
| Sentar ou levantar | corte entre duas poses + pequeno movimento vertical | 1,5 s |
| Hesitar | cabeça abaixa e levanta, mão ameaça subir e volta | 1,5 s |

**A Guardiã, Parte 4–5 (16 anos):**
1. Sentado triste com respiração lenta (ciclo de 4 s).
2. **Olha por cima do ombro**: olhos, depois cabeça, depois ombro, em 1,1 s.
3. **Levanta** em 1,5 s com a câmera subindo junto (tilt-up).
4. Fecha os olhos ao receber a mão: troca de olhos com mistura e sorriso.

## Referências
- `pengfeiqiao/kunpeng-director`: `packages/core/src/motionTemplates.ts`, `packages/core/src/playback.ts`
- `mariobilly/stick-figure-studio`: `mcp/API.md` §4–5, `README.md` (Pin foot)
- `DonnC/kinetiframe`: `README.md` (Record a performance)
- `jaisurya-dev-art/rigby2d`: `docs/poses-and-faces.md` (Paste pose flipped)
- `dennisonbertram/emulsion`: `SKILL.md` (Scene spec)
