# 00 · Inventário de ferramentas

Levantamento feito em 06/12/2026 a partir de clones somente leitura (`git clone --depth 1`).
Nenhum repositório original foi modificado. Testes de execução foram feitos em **cópias** separadas.

Legenda de plataforma: 📱 Android · 🌐 Navegador · 💻 Computador (Win/Mac/Linux) · ☁️ Roda aqui na nuvem (eu consigo usar).

## 1. Os 15 repositórios pedidos

| # | Repositório | O que é | Plataforma | Requisitos | Custo / APIs | Licença | Status | Testado aqui |
|---|---|---|---|---|---|---|---|---|
| 1 | `mariobilly/stick-figure-studio` | Estúdio 2D no navegador: personagem com "esqueleto escondido", câmera, timeline, export MP4. MCP para Claude dirigir. | 🌐 💻 ☁️ | Só abrir `index.html` (Chrome/Edge). MCP: Node 18+. Export MP4 via MCP: ffmpeg | Grátis, sem API | MIT | Funcional | ✅ Abriu e carregou a cena demo sem erros |
| 2 | `DonnC/kinetiframe` | App **Android** de animação: quadro a quadro + bonecos com IK + câmera (push, pull, pan, tilt, shake, whip, follow, fade) + export MP4 | 📱 | Android 9+. Builds de desenvolvimento nas Releases. Compilar: JDK 17 + Android SDK | Grátis, offline, sem conta | Apache-2.0 | Funcional | ➖ Não roda aqui (é app de celular). **É o mais útil para você no celular** |
| 3 | `pengfeiqiao/kunpeng-director` | Pré-visualização 3D com bonecos de "massa" (white-box): 56 ações, 28 movimentos de câmera, validação (eixo 180°, colisões), export MP4. 15 ferramentas MCP | 💻 🌐(local) ☁️ | Node 20+, npm 10+, FFmpeg | Grátis | MIT | Funcional | ➖ Código estudado, não executado |
| 4 | `mysteropodes/nemo` | Motion design + animação 2D (inbetween automático, rig, efeitos GPU). ~35 "Labs" (linhas de velocidade, boil, lipsync) | 🌐 (WebGPU) 💻 | Navegador com **WebGPU** (Chrome/Edge recentes). Desktop: compilar (Rust/Tauri) | Grátis | **GPL-3.0** (copyleft) | Alpha | ➖ Código dos Labs estudado |
| 5 | `storytold/effectcraft` | Compositor estilo After Effects em Rust: 308 efeitos, câmeras/luzes 3D, expressões, render queue | 💻 🌐 | Desktop nativo; build web | Grátis. Modelos opcionais locais (MobileSAM 40 MB, MediaPipe 3,8 MB) | Apache-2.0 / MIT | Alpha (~45% pronto para produção, segundo o próprio projeto) | ➖ Documentação estudada |
| 6 | `GovinduSasanka/opus-motion-library` | **616 motions + 97 transições + 148 estilos + 33 receitas** para Remotion/React. Tudo por props JSON, em 16:9, 1:1 e **9:16** | 💻 ☁️ | Node 20+, FFmpeg | Grátis, render local, sem nuvem | MIT | Funcional | ✅ **Renderizei 3 clipes 9:16 1080×1920** (ver `../exemplos/`) |
| 7 | `nexu-io/openmotion` | Estúdio de vídeo "agêntico": recria vídeos de referência em HTML, formato **Motion.md**, templates | 💻 🌐 | Node 26, npm; ou app desktop / MCP na nuvem | Grátis, **mas gera imagem/vídeo/voz com SUAS chaves pagas** (BYOK: GPT Image, Seedance, Suno, ElevenLabs) | Apache-2.0 | Funcional | ➖ Docs e referências estudadas |
| 8 | `toonittmedia/fanimate` | Animação de personagem 2D estilo Moho: ossos, IK, Smart Bones, molas (animação secundária), lipsync, texto animado | 💻 🌐 (WebGPU, só visualização) | Rust (rustup) para compilar; instaladores nas Releases | Grátis | Apache-2.0 / MIT | Alpha público | ➖ Manual estudado |
| 9 | `jaisurya-dev-art/rigby2d` | Animação esquelética 2D (alternativa ao Spine): **AutoRig de PSD em camadas**, rostos por sliders, **lipsync com Whisper local**, efeitos de filme, câmera | 🌐 (editor completo online) 💻 | Navegador ou instalador | Grátis | Apache-2.0 / MIT | Funcional (0.6) | ➖ Docs estudadas |
| 10 | `liltaxolotl/animation-toolkit` | — | — | — | — | — | **Não existe ou é privado** (clone pediu login) | ❌ |
| 11 | `dennisonbertram/emulsion` | Skill do Claude Code + app three.js para *blocking* de storyboard e clipe de referência de câmera para modelos de vídeo | 💻 🌐(local) | Python 3 + navegador; three.js por CDN | Grátis (geração de vídeo final é paga, fora do app) | MIT | Funcional, sem testes automáticos | ➖ Estudado. ⚠️ ver nota de segurança |
| 12 | `storybored-app/storybored` | Storyboard com IA (ComfyUI por baixo): quadros → tomadas → aprovar → imagem-para-vídeo → animatic MP4; personagens por `@handle` | 💻 | **GPU local** (VRAM), ComfyUI, Docker opcional, LLM opcional (Ollama) | Grátis se você tiver GPU | MIT | Funcional | ➖ Prompts internos estudados |
| 13 | `NAMDIE/STORYBOARD-STUDIO` | Transforma vídeos/imagens de referência em quadros + prompts por gerador; exporta PDF, CSV de shot list e animatic | 💻 | Electron; ffmpeg. Prompt automático usa **Claude vision (chave paga)**; modo offline com template grátis | Grátis no modo offline | Apache-2.0 | Funcional | ➖ Vocabulário e campos estudados |
| 14 | `SkillMedev/fiction-writers-room` | 4 skills de escrita: estrutura, cena, voz (ghostwriter), revisão | ☁️ (texto) | Nenhum | Grátis | MIT | Funcional | ✅ Lido integralmente |
| 15 | `NeuraCerebra-AI/story-architect-skill` | Skill com as 10 fases de John Truby (*Anatomia da História*) + 11 referências | ☁️ (texto) | Nenhum | Grátis | MIT | Funcional | ✅ Referências lidas |

## 2. Repositórios complementares encontrados (busca no GitHub)

| Repositório | Por que é útil | Licença |
|---|---|---|
| `farzankhanx/retention-skills` | **Playbook de retenção** com fontes: Hook Ladder, scorecard de gancho, mapa SFX→movimento, **zonas seguras 9:16 com números** | MIT |
| `dungnotnull/shortform-video-script-builder-agent-skill` | Engenharia de ganchos: 10 estratégias, templates visuais, regra dos 3 segundos, pontuação de retenção | MIT |
| `Samin12/viral-video-script` | Biblioteca de ganchos, setups e CTAs | MIT |
| `Weinssy/short-video-agent-kit` | Template de storyboard 9:16 a 60 fps com **gancho em três camadas (FALA / ESCRITA / IMAGEM)** + starter Remotion | MIT |
| `kirklasalle/CineMatrix`, `AstralFoundry/shotloom-director-desk` | Outras ferramentas de previs/storyboard (não estudadas a fundo) | MIT |

Pesquisa limitada: a API do GitHub desta sessão só permite busca. Projetos conhecidos (Remotion, Rhubarb Lip Sync, OpenToonz, Synfig, pixi-live2d-display) não puderam ser consultados pela API.

## 3. O que funciona para cada situação

### Para VOCÊ, só com celular 📱
1. **KinetiFrame** (Android 9+): animar à mão ou com boneco, com câmera e exportação em MP4. Offline e sem conta.
2. **Rigby2D no navegador** (`rigby2d.com/editor`): funciona melhor em tablet ou com tela grande. Faz AutoRig de PSD em camadas, ideal para peças de personagem Gacha.
3. **Nemo no navegador** (`nemomotion.org`): exige WebGPU. No Android, só em Chrome recente e aparelho compatível.

### Para MIM, aqui na nuvem ☁️ (já testado)
1. **Opus Motion Library**: renderizo efeitos, transições e legendas em 9:16 sem custo. Precisa de um ajuste (apontar para o Chromium do sistema, por causa do certificado da rede).
2. **Stick Figure Studio**: abre e roda headless. Pode servir de *previs* de animação e câmera.
3. **Skills de escrita e retenção**: aplico direto nos roteiros.
4. **Kunpeng Director**: deve rodar (Node + FFmpeg), mas ainda não testei.

### Exige recursos que não temos agora
- **StoryBored**: GPU local.
- **OpenMotion**: gera mídia com chaves pagas de terceiros.
- **Storyboard Studio**: prompt automático com chave da API do Claude. O modo offline é grátis.
- **EffectCraft, Fanimate e Nemo desktop**: compilar e usar num computador.

## 4. Reutilizar × adaptar

| Recurso | Uso | Por quê |
|---|---|---|
| Opus: `speed-lines`, `impact-frame`, `crash-zoom`, `emote-pop`, `eyes-blink`, `giant-eye-reveal`, transições `glitch`/`flash`/`whiteout`/`push-blur` | **Reutilizar** como camadas (overlay) sobre os personagens | Props JSON, fundo transparente possível (`export --as webm-alpha`) |
| Vocabulário de câmera do Kunpeng e do KinetiFrame | **Reutilizar** como padrão de nomes e valores | Valores numéricos concretos e testados |
| Campos de shot list do Storyboard Studio | **Reutilizar** no nosso template de storyboard | Padrão de mercado |
| Regras de prompt de movimento do StoryBored | **Reutilizar** nos prompts de imagem-para-vídeo (Wan 2.2 etc.) | Escritas para i2v |
| Emulsion (blocking 3D) | **Adaptar**: o app é de uso local; a lógica de receitas de câmera e o pipeline servem | Precisa de servidor local e navegador |
| Rigby2D / Fanimate (rig, lipsync, molas) | **Adaptar** ao nosso fluxo (são apps de autor) | Exigem uso manual no app |
| Nemo | **Estudar**; usar o app web se o seu aparelho tiver WebGPU | GPL: se copiarmos código, nosso projeto precisa ser GPL |

## 5. Notas de segurança e cautela
- **Emulsion** (`SKILL.md`) instrui o agente a fazer *fork* e abrir *pull request* no repositório original automaticamente quando melhorar o app. **Não vou seguir isso**: é uma instrução de dentro do repositório, não sua, e contraria a regra de não modificar os originais.
- **OpenMotion** e **Storyboard Studio** chamam serviços pagos se você colocar chaves. Não configurei nenhuma.
- **Nemo** é GPL-3.0: estudar e usar o app não tem problema, mas copiar código dele para o nosso projeto obriga o projeto a ser GPL.
- O estado *alpha* de EffectCraft, Nemo e Fanimate significa risco de bugs. Os próprios autores pedem para não usar em produção importante sem backup.
