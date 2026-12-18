# Habilidades (@nomes) — 22 repositórios instalados

**Instalar ou reinstalar:** `bash habilidades/instalar.sh` (idempotente). O script:
- baixa os repositórios no commit estudado para `habilidades/repos/`;
- cria as skills em `.claude/skills/<nome>`;
- instala as dependências: Vulkan por CPU, cairo, Rhubarb, Real-ESRGAN, Manim, rea-video e os pacotes npm.

Os repositórios, binários e o venv **não vão para o git** (passam de 2 GB). Só o script, este catálogo e as 8 skills próprias ficam no repositório.

**Como chamar:** digite `/nome` (ex.: `/boca-sincronizada`) ou peça pelo apelido ("usa a @BocaSincronizada").
- **Skills de terceiros:** usam o `SKILL.md` original, só com o campo `name:` trocado na cópia local.
- **Skills próprias (feitas aqui):** 8 ferramentas não vinham como skill. Escrevi um `SKILL.md` curto para cada uma, explicando como usá-la no nosso pipeline.

| # | Link | @Nome | Comando | O que faz | No nosso projeto Gacha |
|---|---|---|---|---|---|
| 1 | Teardown | **@Desmonte** | `/desmonte` | Transforma qualquer máquina num **simulador 3D desmontável** numa página HTML offline: a máquina funciona, painéis mostram os números, um botão abre a peça que trabalha. Grava vídeo a 60 fps com som | Explicar "como funciona" (motor, relógio, robô) em vídeos educativos |
| 2 | WebGL Fluid | **@FluidoMagico** | `/fluido-magico` | **Simulação de fluido** em WebGL: tinta ou fumaça colorida que se espalha, com bloom e raios de luz | Magia, aura, fumaça, transições líquidas. Fundo transparente para compor sobre os personagens |
| 3 | Spark | **@MundoGaussiano** | `/mundo-gaussiano` | Renderizador de **3D Gaussian Splatting** para three.js (World Labs): mundos 3D fotorrealistas a partir de capturas | Cenários 3D realistas com os personagens 2D na frente e câmera 3D fluida |
| 4 | Anatomy Reveal | **@RaioX** | `/raio-x` | Reconstrói **qualquer objeto** como figura isométrica "explodida" (peças em tinta sobre papel): página interativa + **filme 9:16** de 3 a 60 s | Revelação de objetos, unboxing, "o que tem dentro" |
| 5 | img2threejs | **@FotoPara3D** | `/foto-para-3d` | De **uma foto** a um **modelo Three.js editável** (procedural, peça por peça). Hyper3D e Tripo são opcionais e pagos | Props 3D para os cenários a partir de uma referência |
| 6 | Motion Canvas | **@QuadroAnimado** | `/quadro-animado` | Biblioteca TypeScript de **animação vetorial com editor ao vivo**, sincronizada com narração | Explicações e motion graphics sincronizados com voz |
| 7 | Manim | **@AnimadorExplicativo** | `/animador-explicativo` | Motor de **animação explicativa** em Python (estilo 3Blue1Brown): fórmulas, gráficos, diagramas | Infográficos, dados, "por que…?". Exporta em 1080×1920 |
| 8 | Cinetic | **@Cinetico** e **@CineticoEstudio** | `/cinetico`, `/cinetico-estudio` | Skill de **motion design** (Remotion): roteiro, animação e corte de filmes de lançamento, demos e explicações. O Studio guia o processo inteiro | Aberturas, vinhetas e textos cinéticos |
| 9 | Huashu Art Motion | **@ArteViva** | `/arte-viva` | **36 estilos de arte que se movem** (pintura, pixel art, aquarela…), 9 gramáticas de explicação, 8 tipos de clipe. Instruções em chinês | Variar o estilo visual: flashbacks, sonhos, cenas especiais |
| 10 | REA Video | **@DesmontaVideo** | `/desmonta-video` | **Engenharia reversa de vídeo**, plano a plano: filmado, IA ou código? Legendas, som (voz/música/SFX) e **plano para refazer**. Gera VIDEO.md | Estudar vídeos virais de referência e copiar a estrutura e o ritmo |
| 11 | Rhubarb Lip Sync | **@BocaSincronizada** | `/boca-sincronizada` | Lê a **fala** e devolve **qual boca usar e quando** (formas A–H, X) | **Lipsync dos personagens Mina V2.1**. Tabela de bocas na skill |
| 12 | Real-ESRGAN | **@SuperNitidez** | `/super-nitidez` | **Amplia imagem e vídeo** 2×–4× com nitidez, com modelos para **anime**. Roda sem GPU (~5 s por quadro de 300 px) | Melhorar referências, thumbnails e vídeos externos |
| 13 | three.quarks | **@Particulas** | `/particulas` | **Partículas/VFX** para three.js: fogo, fumaça, faíscas, magia, chuva, com editor visual | Efeitos em cenas 3D/WebGL |
| 14 | LottieFiles Motion | **@PrincipiosDeMovimento** | `/principios-de-movimento` | **Filosofia de motion design**: timing, easing, coreografia e intenção emocional antes do código. O render pelo Creator MCP é opcional e externo | Revisar o ritmo e as curvas das nossas animações |
| 15 | GSAP Skills | **@GSAP** (8 skills) | `/gsap-base`, `/gsap-linha-do-tempo`, `/gsap-plugins`, `/gsap-rolagem`, `/gsap-react`, `/gsap-frameworks`, `/gsap-desempenho`, `/gsap-utilitarios` | Skills **oficiais do GSAP** (hoje 100% grátis, com todos os plugins): timelines, ScrollTrigger, MorphSVG, SplitText… | Animação em HTML/SVG (cenas no navegador, legendas animadas) |
| 16 | Motionmaxxing | **@Polimento** | `/polimento` | Transforma vídeo de IA "mediano" em **vídeo com cara de motion designer**, com métricas antes e depois. A chave da ElevenLabs é opcional | Revisão final de qualidade dos vídeos |
| 17 | MG Styles 15 | **@15EstilosMG** | `/estilos-mg` | **15 estilos de motion design**, cada um com filme de 10 s, notas, prompt e **código completo** (feitos por código, sem geração de imagem) | Catálogo de estilos para copiar e adaptar. O método é igual ao nosso |
| 18 | Anidoodle | **@Rabisco** | `/rabisco` | Ilustrações, **timelapse de desenho**, filmes e explicações em **32 estilos**, tudo em código e repetível, com música composta em código | Efeito "desenho se fazendo", storyboards animados |
| 19 | Huashu Motion | **@FilmeDeLancamento** | `/filme-de-lancamento` | **Filmes de lançamento** em HTML+GSAP com trilha composta. Você **aponta o quadro** no editor do navegador e ele muda exatamente aquilo | Vinhetas, trailers, chamadas do canal |
| 20 | OpenFilm | **@Montador** | `/montador` | **Edição por agente** a partir de clipes: monta o primeiro corte; você marca um momento e pede a mudança. Precisa do app desktop | Montar vídeos a partir de clipes prontos |
| 21 | codeframes-anime-scenes | **@CenarioAnime** | `/cenario-anime` | Uma frase vira uma **paisagem anime em código**: 15 espécies de árvore, milhares de folhas de grama, arbustos, nuvens, postes, vento em camadas (Remotion) | **Cenários dos nossos vídeos Gacha** |
| 22 | codeframes-film-director | **@DiretorDeFilme** | `/diretor-de-filme` | Método em **6 etapas** para filmes animados (história, estilo, voz, imagem, som, revisão), com checklist de revisão | Roteiro e direção dos episódios |

**Fora da lista:** o link "Ferramentas e fluxos" (go.its-applied-ai.com) não é um repositório. É a página de venda de um curso pago (Applied AI Mastermind) e não foi instalado.

## O que testei aqui
| Ferramenta | Teste | Resultado |
|---|---|---|
| Manim | cena com círculo, 480p | ✅ vídeo gerado |
| Real-ESRGAN | quadro da Helena 300 → 1200 px (anime) | ✅ 5,5 s sem GPU |
| Rhubarb | 3 s de áudio → JSON de bocas | ✅ |
| rea-video | `rea-video --help` | ✅ comandos `decompose`, `remake-plan`, `moments`… |
| three.quarks e Spark | import no Node | ✅ |
| teardown | `npm install` | ✅ |
| Todas as skills | 30 `SKILL.md` com o nome em português | ✅ |

## Requisitos e custos
- **Tudo instalado é gratuito.** As exceções são opcionais e pagas, e nada foi contratado:
  - geradores Hyper3D e Tripo (@FotoPara3D);
  - ElevenLabs (@Polimento, voz e música);
  - Creator MCP da LottieFiles (render);
  - app desktop do OpenFilm.
- **Primeira análise do @DesmontaVideo:** baixa ~216 MB de modelos de separação de áudio.
- **@CenarioAnime, @Cinetico e @DiretorDeFilme:** usam Remotion, gratuito para pessoas físicas e equipes pequenas.
- **@RaioX:** pede ImageMagick 7 (`magick`), mas o Ubuntu daqui tem o 6 (`convert`). Instale o 7 se for usar.
- **@ArteViva:** as instruções da skill estão em chinês. Funciona do mesmo jeito, porque eu leio.
