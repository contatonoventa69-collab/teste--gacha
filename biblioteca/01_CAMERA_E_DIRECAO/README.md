# 01 · Câmera e direção

## Técnicas estudadas
Enquadramentos (8 tamanhos), ângulos (7), 28 movimentos de câmera em 8 famílias, intensidade do movimento, regra dos 180°, câmera motivada, presets por emoção, parallax 2.5D, dolly zoom, rack focus, crash zoom, whip pan e câmera na mão (handheld).

## 1. Vocabulário padrão (Storyboard Studio, `src/shared/profiles.ts`)
- **Tamanhos de plano:** extreme wide (plano geral extremo) · wide · full (corpo inteiro) · medium wide · medium · medium close-up · close-up · extreme close-up.
- **Ângulos:** eye level · low angle (contra-plongée) · high angle (plongée) · overhead/top-down (zenital) · dutch (inclinado) · over-the-shoulder · POV (ponto de vista).
- **Movimentos:** Static · Pan L→R / R→L · Tilt up/down · Dolly in/out · Push-in · Pull-back · Track L/R · Crane up/down · Handheld · Whip pan · Zoom in/out.
- **Clima:** neutral, tense, warm, melancholy, dreamy, gritty, romantic, ominous, energetic, serene.

## 2. Os 28 movimentos do Kunpeng Director (`packages/core/src/cameraTemplates.ts`)
Cada movimento tem família e intensidade (contido / padrão / forte). Os valores vêm da função `createCameraKeyframes`:

| Família | Movimento | O que faz | Valor no código | Intensidade |
|---|---|---|---|---|
| Estável | static | Câmera travada: destaca atuação e composição | — | contido |
| Push/Pull | push / pull | Aproxima / afasta pela linha do olhar | avança 1,6 u / recua 1,8 u | padrão |
| | zoom-in / zoom-out | Só a lente muda, a câmera fica | FOV ×0,68 / ×1,35 | padrão |
| | **dolly-zoom** (efeito Vertigo) | Câmera avança e a lente abre: o espaço "estica" | avança 1,8 u + FOV ×1,45 | **forte** |
| Lateral | truck-left/right | Desliza paralela ao sujeito | 1,8 u | padrão |
| Panorâmica | pan-left/right · tilt-up/down | Gira no eixo; tilt-up "revela o alto" | alvo desloca 2,4 u / sobe 1,5 u | padrão |
| | **whip-pan** | Fica **parado até 72%** do tempo e gira de uma vez entre 72% e 90% | 3 keyframes | **forte** |
| Grua | crane-up/down · jib-up/down | Sobe/desce; o jib move também o ponto de mira | +1,6 u; jib mira +0,7 | padrão |
| Arco | orbit / arc-left / arc-right | Gira ao redor do sujeito | 55° / ±28° | padrão |
| Seguir | follow · tracking · steadicam | Mantém a distância; steadicam com "respiração" | — | padrão |
| Expressivo | handheld / **handheld-intense** | Tremor de câmera na mão | amplitude 0,025 / 0,085, seno a 13,7 Hz | contido / forte |
| | roll-left/right | Inclina o quadro progressivamente (dutch) | ±14° | forte |

**O que tirar disso:** o whip pan bom **segura e depois dispara** (antecipação de câmera). A câmera na mão "intensa" tem cerca de 3,4× a amplitude da "leve". O dolly zoom é o movimento mais forte da lista: use no máximo uma vez por vídeo.

### Validação automática (`playback.ts`): regras de direção que o código checa
- **Regra dos 180° (eixo):** entre um plano e o seguinte, se o lado da câmera em relação ao sujeito inverte (produto escalar < −0,45), o sistema acusa **"possível quebra de eixo"**.
- Câmera dentro do chão, câmera colidindo com objeto, plano sem sujeito visível, ação saindo do tempo do plano, personagem "teleportando" entre ações (> 0,8 u), velocidade anormal (> 6 u/s).
- A skill do Kunpeng resume a direção numa frase: **"Prefira poucos movimentos de câmera motivados a movimento constante."** Ela também pede tempo em **quadros inteiros a 24 fps**.

## 3. Presets por emoção (KinetiFrame, `CameraRecipes.kt`)
| Preset | Ação | Força | Duração | Parâmetros |
|---|---|---|---|---|
| **Dramatic reveal** (revelação) | pull-out | 0,8 | 3 s | começa em zoom 1,8 e abre até 1,0; espera 0,5 s antes e assenta 0,5 s depois |
| **Comic impact** (impacto) | shake | 0,9 | 1 s | 18 Hz, rotação 0,4 |
| **Suspense push** (suspense) | push-in | 0,4 (lento) | 4 s | espera 1 s e entra com ease-in (acelerando) |
| **Energetic pan** (energia) | whip pan | 0,8 | 2 s | assentamento = 60% do movimento |
| **Documentary handheld** (realismo) | handheld | 0,5 | 4 s | 0,8 Hz, rotação 0,15 |

O motor (`SceneCamera.kt`) diferencia **shake** (13 Hz, amplitude 0,018) de **handheld** (1,3 Hz, amplitude 0,006): o tremor de impacto é cerca de 10× mais rápido e 3× mais forte que o da mão.

## 4. Receitas de câmera do Emulsion (`SKILL.md`)
- **Push-in:** 2–3 keys ao longo da linha do olhar, FOV constante.
- **Dolly/track:** keys paralelas ao caminho do sujeito, com `follow` ligado.
- **Órbita:** 3–5 keys num círculo de raio e altura fixos.
- **Grua:** começa com y≈0,5–1 m perto do chão e termina com y≈4–8 m afastada, sempre mirando o sujeito.
- **Zoom:** keys que só mudam o FOV.
- **Época:** filme dos anos 1930 = tripé fixo, um pan lento, FOV 34–40. Moderno = câmera que segue, ângulos baixos, FOV 24–32.
- Duração de um plano de blocking: **4–12 s**.

## 5. Movimentos prontos da Opus Motion Library (`src/motions/camera/`)
- **crash-zoom:** soco de zoom em poucos quadros com curva *expo-out*, cópias fantasma (zoom blur), tremor que decai, linhas de velocidade e flash. Opcionalmente "solta" de volta. ✅ Renderizado em 9:16.
- **whip-pan:** desliza de uma imagem para outra em *expo in-out*, com borrão direcional máximo no meio, riscos de velocidade e um flash pequeno.
- **dolly-zoom:** o sujeito fica do mesmo tamanho enquanto as camadas de fundo escalam em quantidades diferentes. Funciona com **PNG recortado do personagem**.
- **rack-focus:** 3 camadas (fundo, sujeito, frente); o foco viaja entre elas com bokeh e "respiração" da lente.
- **orbit-parallax**, **board-camera**, **auto-frame-camera**.

## 6. Stick Figure Studio
- **Director view (tecla C):** mostra o set inteiro com a câmera como moldura verde-azulada.
- **Profundidade (Depth)** por camada gera **parallax** automático no movimento de câmera.
- A câmera roda em paralelo às ações e não "consome" tempo da cena (`mcp/API.md` §4).

## Quando e como usar (guia rápido, já no estilo fluido do projeto)
| Intenção | Plano | Movimento | Fonte |
|---|---|---|---|
| Situar (onde estamos) | wide / extreme wide | truck ou crane lento e contínuo | Kunpeng: pull "交代环境" (apresenta o ambiente) |
| Intimidade, emoção | close / medium close | push-in lento (0,4) | KinetiFrame: Suspense push |
| Perigo súbito | medium → close | **push-in acelerado com freio suave** (ease-in-out) ou **rack focus** para o perigo | Opus rack-focus; Kunpeng push |
| Revelação | close → wide | **pull-out** de 1,8 para 1,0, sem corte | KinetiFrame Dramatic reveal |
| Algo está errado | medium | **roll** lento até ±8–10°, ao longo de 2–3 s | Kunpeng roll |
| Choque, vertigem | medium | **dolly zoom** lento (2–3 s) | Kunpeng / Opus |
| Mudança de lugar ou tempo | — | arco ou truck contínuo + corte escondido atrás de um oclusor | Kunpeng arc; Opus `occluder` |
| Tensão contínua | medium | steadicam com respiração leve (no lugar de handheld) | Kunpeng steadicam |
| **Momento máximo (reserva de impacto)** | close → extreme close | **crash zoom**: só 1–2 vezes no vídeo inteiro | Opus crash-zoom |

## Aplicação em vídeos Gacha (personagem 2D + cenário 3D)
1. **Câmera 2.5D:** o personagem Gacha é uma imagem plana. Em vez de girar uma câmera 3D em volta dele, que distorce a figura, separe em **camadas** (fundo 3D renderizado, personagem, primeiro plano) e mova cada uma com velocidade diferente. É o "Depth" do Stick Figure e o "parallax" da Opus.
2. **Escala segura:** push-in no personagem de no máximo **8–15%** por plano, para o traço não pixelar. Crash zoom pode ir mais longe por **3–6 quadros**, porque o borrão esconde a perda de definição.
3. **Órbita e arco:** só no **cenário 3D**. O personagem 2D fica de frente e a impressão de giro vem do fundo.
4. **Regra dos 180°:** em diálogo, o personagem A olha sempre para a direita e o B para a esquerda. Espelhar a imagem do personagem para "virar" exige trocar também o lado do cabelo e de acessórios (como a pulseira), senão quebra a continuidade.
5. **Exemplo: A Guardiã, Parte 1 (vaso caindo):** plano lateral com truck lento acompanhando o menino → corte para close do gato com **crash zoom** (6 quadros) + shake curto → **roll** de 10° enquanto o vaso tomba → contra-plongée com **push-in rápido** no rosto do menino → **congela** quando a mão aparece (ver 03_EFEITOS).

## 7. Estilo do projeto: câmera fluida
**Regra fixa, definida pelo usuário:** movimentos de câmera fluidos; **no máximo 1–2 zooms de impacto por vídeo**; **nada de impacto na abertura**. Tremor de câmera, crash zoom e whip seco viram exceção, não ferramenta padrão.

### Como conseguir fluidez
1. **Curvas de easing em S** (ease-in-out, cúbica ou senoidal) em todo movimento. Nunca linear numa câmera que começa ou para em tela, porque linear "dá tranco".
2. **Um movimento contínuo por plano** em vez de vários curtos. Push + truck + crane podem acontecer **juntos**, como uma câmera de grua real, em vez de um depois do outro.
3. **Movimentos encadeados se sobrepõem:** o próximo começa antes do anterior terminar (10–20% de sobreposição). É o que tira o "travado" de câmera feita em keyframes.
4. **Velocidade guiada pelo sujeito:** a câmera acompanha o ritmo de quem anda e chega **um pouco depois** (follow-through de câmera). Ela nunca chega antes do personagem.
5. **Amplitudes pequenas e longas:** push-in de 1,00 → 1,08 em 3–5 s; roll de no máximo 8–10° em 2–3 s; arco de 15–30° no cenário 3D.
6. **Camera animada "em 1s"** (todo quadro), nunca "em 2s". Motion blur leve só em movimentos rápidos.
7. **Steadicam no lugar de handheld:** uma respiração de 0,5–1% da tela a ~0,3–0,5 Hz dá vida sem tremer.
8. **Revelar com movimento, não com corte:** crane descendo, truck passando atrás de um objeto, **rack focus** mudando o foco do primeiro plano para o perigo.
9. **Cortes escondidos:** quando precisar mudar de plano sem quebrar a fluidez, corte durante um movimento, atrás de um oclusor (poste, árvore, guarda-chuva) ou em match cut de movimento.

### Orçamento de impacto (máximo 2 por vídeo)
- Use só no **momento de maior força dramática**, normalmente o clímax ou a revelação.
- Fora desses dois, a "força" vem de **parada**: um movimento fluido que freia e segura, ou um silêncio súbito. Não vem de tremor nem de soco de zoom.

## Referências (código e documentação originais)
- `pengfeiqiao/kunpeng-director`: `packages/core/src/cameraTemplates.ts`, `packages/core/src/playback.ts`, `plugins/kunpeng-director/skills/kunpeng-director/SKILL.md`
- `DonnC/kinetiframe`: `modules/studio/.../camera/CameraRecipes.kt`, `modules/engine/.../camera/SceneCamera.kt`
- `dennisonbertram/emulsion`: `SKILL.md` (Camera rig recipes)
- `GovinduSasanka/opus-motion-library`: `src/motions/camera/*.tsx`
- `NAMDIE/STORYBOARD-STUDIO`: `src/shared/profiles.ts`
- `mariobilly/stick-figure-studio`: `README.md`, `mcp/API.md`
