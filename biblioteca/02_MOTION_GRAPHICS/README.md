# 02 · Motion graphics e tipografia animada

## Técnicas estudadas
- Biblioteca de motions parametrizáveis: cada motion é uma função do tempo controlada por props JSON.
- Composição em camadas (fundo + sujeito + tipo + acento).
- Legendas cinéticas palavra por palavra e animadores de texto por caractere, palavra ou linha.
- Easing por tipo de elemento.
- "Forma no tempo" de um movimento: preparação → deslocamento → contato → follow-through → leitura.
- Documento Motion.md: guarda o gancho, a ordem de revelações e o ritmo de uma referência.

## 1. Opus Motion Library: a caixa de ferramentas principal (✅ testada aqui)
- **616 motions em 18 famílias:** 3d, camera, character, data, document, environment, fx, game, hud, image, map, mascot, mix, music, product, shape, text, texture, transition, ui.
- **97 transições, 148 estilos, 33 receitas.**
- Formatos **16:9, 1:1 e 9:16** a partir do mesmo motion. Saída determinística (aleatoriedade com seed), sem nuvem.
- **Camadas e mistura:** uma cena empilha `layers` com blend modes. Exemplo da receita `social-short-captions`: `ken-burns` (foto com push lento) + `kinetic-captions` (`"Every *city* has"`, com asterisco marcando a palavra destacada) + transição `flash:plain`.
- **Estilos aplicáveis por id**, sem mexer no código. Mais relevantes para nós:
  - `anime-cel`: traço fino, cor em 2–3 tons de cel, céu saturado, bloom nos brilhos, animado *em 2s*.
  - `cel-anime-80s`: linha colorida, nunca preta.
- **Comandos (testados):**
  ```bash
  node cli/mgl.mjs suggest "anime impact speed lines vertical"   # sugere motions
  node cli/mgl.mjs render speed-lines --props '{"label":"BAM!"}' --format portrait --frames 90 --concurrency 3
  node cli/mgl.mjs export impact-frame --as webm-alpha --format portrait   # camada transparente
  ```
- **Motions de texto úteis para Gacha:**
  - Legendas e títulos: `kinetic-captions`, `kinetic-type-slam`, `stamp-slam` (carimbo + palavra-chave), `comic-burst` (onomatopeia em estrela), `per-letter-wave`, `text-scramble-decode`, `typewriter-delete-retype`, `mask-rise-title`, `scene-tag`, `chapter-header`, `story-caption-box`.
  - Para a idade explícita em "A Guardiã": `intertitle-card`, `hanazi-caption`.
- **Motions de personagem:**
  - `character-rig-2d`, `paper-critter-rig`, `collage-puppet`, `crowd-bob`, `silhouette-runner`, `stickman-rig`.
  - Mascote: `emotion-sheet`, `emotion-idle-beat`, `smear-trail`.

## 2. Legenda cinética em vídeo vertical: especificação medida (`analysis/video10.md`)
Análise de um short 9:16 real, com números exatos:

| Elemento | Posição (1080×1920) | Tamanho | Animação |
|---|---|---|---|
| Margem lateral segura | 58 px (5,4% da largura) | — | — |
| Título serifado | centro, y≈315 px (16,5% da altura) | ~78 px | sai seco, entra em 5 quadros |
| **Legenda** | centro, **y≈1415 px (73,7% da altura)** | 56 px Bold, branco, contorno 3 px `#161616` + sombra | blocos de 2–4 palavras; entra em 3 quadros; sai com corte seco |
| **Destaque da palavra falada** | caixa atrás da palavra, raio 8 px, padding 6×12 | cor de acento | **pula instantaneamente** para a próxima palavra, sem animação entre elas |
| Palavra-chave grande ("GIN") | y≈1225 px (64% da altura) | ~140 px | pop na palavra falada |
| Carimbo ("LONDON 1736") | 52–60% da largura, y≈18–20% da altura, girado −4° a −6° | — | slam de ~4 quadros |

## 3. Animadores de texto (Fanimate e EffectCraft)
- **Fanimate:** o animador atua **por caractere, palavra ou linha**.
  - Presets prontos: *fade in by character*, *typewriter*, *rise in by word*, *pop in by character* e *wave* em loop.
  - Tem um **range** (onde atua) e uma **forma de seleção** (borda dura, rampa ou sino). Mover o range ao longo do texto é o que cria a "varredura".
  - Ordem aleatória com seed. Easings: *ease in/out, overshoot, bounce, elastic*.
  - Importa legendas `.srt`/`.vtt`: cada legenda vira uma camada de texto com contorno escuro. "Restyle All Captions" copia o estilo de uma legenda para todas.
- **EffectCraft:** formas com *trim paths* (traço que se desenha), repeaters, wiggle, zig-zag e expressões (`wiggle`, `loopOut`).

## 4. Easing por tipo de elemento (retention-playbook, Parte 4)
| Elemento | Easing |
|---|---|
| Gancho e intro | **cubic out** (entra rápido, freia no lugar) |
| Pop-up de imagem | ease/quad out |
| Corte seco e comédia | **sem animação** |
| Saída de texto | quad/ease **in** |
| Clipe longo | zoom lento **linear** (1,00 → 1,08) |
| CTA | rebound / overshoot out |

**Fontes:** títulos em sans condensada bold (Bebas Neue, Archivo Black, Anton); legendas em Montserrat ou Inter; narrativa em Inter, Playfair Display ou EB Garamond.

## 5. Princípios de direção de movimento (OpenMotion, `skills/openmotion-director/references/motion-craft.md`, traduzido)
1. **Defina a experiência antes do efeito:** como o sujeito evolui, para onde o olho vai, em que momento o movimento acumula força, pausa ou solta.
2. **Escolha eventos visuais memoráveis do próprio conteúdo:** algo que o espectador reconheça, como a silhueta do produto, a forma das letras ou o próprio personagem. Não use decoração genérica.
3. **O sujeito é o material do movimento:** a ação principal acontece no que tem significado. Um contêiner deslizando para dentro da tela não conta como ação.
4. **Escreva a "forma no tempo" do movimento-chave:** preparação → deslocamento rápido → contato/virada → follow-through → leitura estável. Nem todo movimento precisa de todas as fases.
5. **Planos vizinhos compartilham atenção, não necessariamente objetos:** registre onde o foco antigo terminou e onde o novo começa. Continuidade pode ser um corte de correspondência (match cut), não precisa ser morph.
6. **Unidade com variação:** uma só gramática visual no filme inteiro; densidade, escala e intensidade mudam por trecho.
7. **Som e movimento formam uma frase:** o som marca contato, parada ou revelação, não só o início da animação. O som pode antecipar a imagem.
8. **Teste:** se o movimento principal ainda é "bloco desliza e espera", volte à forma no tempo. **Não acrescente movimento aleatório só para parecer dinâmico.**

## 6. Motion.md: documentar o "DNA" de um vídeo (`docs/motion-md.md`)
Seções: identidade e procedência · **gramática narrativa (público, gancho, ordem de revelações, prova, fecho)** · hierarquia visual (foco de cada pausa) · tempo e movimento (cortes, pausas, easing, câmera, transições) · materiais e som · **invariantes** (o que não muda quando trocamos o conteúdo) · entradas substituíveis · revisão.

→ Vamos usar esse formato para registrar cada episódio que der certo, como um "molde" reutilizável.

## Quando e como usar
- Texto na tela **só** quando acrescenta algo. Em "A Guardiã" a regra é sem texto explicativo; a exceção são as **cartelas de idade** ("7 anos", "9 anos"…), que o roteiro exige.
- Onomatopeias (`comic-burst`) e carimbos (`stamp-slam`) funcionam em comédia e ação. Em terror, use pouco ou nada.
- Toda legenda fica na **zona de legenda 69–76,5% da altura** (ver 10_RETENCAO, zonas seguras).

## Aplicação em vídeos Gacha
- **Cartela de idade (A Guardiã):** `intertitle-card` ou `mask-rise-title` com "9 ANOS", 0,6 s, entrando com cubic out na zona de título (14–25% da altura), em fonte serifada branca com sombra. Some com corte seco junto com a transição.
- **Balão de fala Gacha:** a Opus tem `chat-bubbles`, com pop em 1–2 quadros. Mantenha o balão **acima** da cabeça e dentro da área segura.
- **Emotes** (!, ?, gota de suor, corações, lâmpada): ver 07_EXPRESSOES, `emote-pop`.

## Referências
- `GovinduSasanka/opus-motion-library`: `README.md`, `docs/STYLES.md`, `docs/TECHNIQUES.md`, `analysis/video10.md`, `recipes/social-short-captions.json`, `recipes/lyric-video-vertical.json`, `src/motions/text/`
- `toonittmedia/fanimate`: `docs/manual/README.md` §6a (texto e legendas)
- `storytold/effectcraft`: `README.md` (Animate)
- `nexu-io/openmotion`: `skills/openmotion-director/references/motion-craft.md`, `docs/motion-md.md`
- `farzankhanx/retention-skills`: `skills/retention-playbook/SKILL.md` (Parte 4)
