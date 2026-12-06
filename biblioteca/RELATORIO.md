# Relatório: download, análise e o que podemos aproveitar

**Data:** 06/12/2026.
**Escopo:** 15 repositórios pedidos + busca de complementares no GitHub.
**Método:** clone somente leitura → leitura de README, docs e código-fonte relevante → testes de execução em cópias separadas → síntese por especialidade.

## 1. Resultado do download
- **14 de 15 baixados.** `liltaxolotl/animation-toolkit` **não existe ou é privado** (o GitHub pediu login).
- **4 complementares baixados:** `farzankhanx/retention-skills`, `dungnotnull/shortform-video-script-builder-agent-skill`, `Samin12/viral-video-script`, `Weinssy/short-video-agent-kit`.
- Nenhum original foi modificado. Instalações e testes rodaram em cópias.

## 2. O que realmente funciona (testado aqui)
| Ferramenta | Teste | Resultado |
|---|---|---|
| **Opus Motion Library** | `npm ci` + render de 3 motions em **9:16 1080×1920** | ✅ Funciona. `speed-lines` (90 quadros), `crash-zoom` e `emote-pop` renderizados (`exemplos/`). Precisou de um ajuste: apontar o render para o Chromium do sistema, porque o navegador interno da Remotion não confiava no certificado da rede da nuvem ao baixar fontes. Fiz isso só na cópia. Também é preciso usar `--concurrency 3` (a máquina tem 4 núcleos) |
| **Stick Figure Studio** | Abrir `index.html` em navegador headless | ✅ Carregou a cena demo "The Cup" com timeline, câmera e camadas, sem erros |
| Skills de escrita e retenção | Leitura integral | ✅ Aplicáveis direto aos roteiros |

**Não testado** (sem como ou sem necessidade agora): KinetiFrame (app Android), Kunpeng (deve rodar com Node e FFmpeg), Nemo e Fanimate web (exigem WebGPU), EffectCraft e Fanimate desktop, StoryBored (GPU), OpenMotion (chaves pagas para gerar mídia).

## 3. Principais descobertas por área
- **Câmera:** o Kunpeng tem 28 movimentos com **valores concretos** (push 1,6 u; dolly zoom = avança 1,8 + FOV ×1,45; whip pan = segura até 72% e dispara; câmera na mão 0,025 / 0,085 a 13,7 Hz) e **checa a regra dos 180° automaticamente**. O KinetiFrame tem presets por emoção (revelação, impacto, suspense, energia, documental).
- **Motion graphics:** a Opus é a peça central: 616 motions, 97 transições, 148 estilos (inclusive `anime-cel`), tudo por JSON e em 9:16. Ela também tem uma **análise quadro a quadro de 23 vídeos reais**, incluindo um short vertical com medidas exatas de legenda e título.
- **Efeitos:** receitas completas de impact frame (quadro invertido + quadro branco + zoom 1,06 + tremor + RGB), olho gigante, olhos no escuro, glitch por faixas. O Rigby2D define luz global para manter o rim light consistente.
- **Traço:** algoritmo de linhas de velocidade (60 linhas, círculo limpo a 45%, jitter 0,35), "boil" para dar vida a desenhos parados, smear frames, animar "em 2s".
- **Animação:** estrutura de keyframes partida → 18% → **pico em 50%** → 82% → assentamento; "sempre chave a pose de partida"; molas com rigidez, amortecimento e inércia (amortecimento ≈ 2√rigidez para não ultrapassar); **AutoRig de PSD em camadas**, ótimo para peças de Gacha.
- **Corpo e rosto:** catálogo de 56 ações com duração padrão; piscada em 5 quadros, sacada em 2; as 9 bocas do lipsync com **boca 2 quadros antes do som**; emotes com pop em 1–2 quadros.
- **Storyboard:** campos de shot list; **regras de prompt de movimento para imagem-para-vídeo** (descrever movimento, não aparência; < 90 palavras; terminar com "Áudio:"); **um personagem por plano** para manter a identidade em geração por IA.
- **Roteiro:** causalidade "portanto/mas"; revelações lógicas, mais fortes e mais próximas; cena em triângulo invertido; finais falsos; diálogo em três trilhas.
- **Retenção:** decisão em ~1,7 s; mudança visual a cada 0,5–0,8 s nos 3 primeiros segundos; scorecard de gancho; **zonas seguras do 9:16 com números**; mapa SFX→movimento com dB e tempo.
- **Método próprio:** [abertura em 5 segundos](10_RETENCAO_E_NARRATIVA/METODO_ABERTURA_5S.md), com exemplo aplicado a "A Guardiã".

## 4. O que podemos aproveitar agora
1. **Eu renderizo, aqui na nuvem, sem custo,** efeitos e transições em 9:16 com a Opus (com transparência, para compor sobre os personagens Gacha). Já está provado.
2. **Você, no celular,** pode usar o **KinetiFrame** (Android 9+, offline) para animar e o **editor web do Rigby2D** (melhor em tablet ou tela grande) para montar rig a partir de PSD em camadas.
3. **Todo roteiro e storyboard** a partir de agora seguem o processo e os templates desta biblioteca (README, seção "Processo de produção").

## 5. Limitações e cuidados
- **Sem gerador de imagem ou vídeo por IA nesta sessão:**
  - ElevenLabs: a ferramenta de imagem está desligada.
  - pollinations: o gratuito é instável e não mantém o rosto do personagem.
  - A biblioteca melhora a direção, mas **não substitui** um gerador de imagens consistente para a arte final dos personagens.
- **Licenças:** quase tudo é MIT ou Apache (reuso livre com atribuição). O **Nemo é GPL-3.0**: copiar código dele obriga o projeto a ser GPL.
- **Alpha:** EffectCraft, Nemo e Fanimate ainda têm bugs, segundo os próprios autores.
- **Segurança:** a skill do Emulsion manda o agente abrir pull requests automáticos no repositório original. **Ignorei** essa instrução.
- **Custos:** OpenMotion, StoryBored e Storyboard Studio só custam se você conectar chaves de API pagas. Nada foi conectado.
- **GitHub:** os commits desta biblioteca continuam sem poder ser enviados (erro 403 de acesso ao repositório).

## 6. Próximos passos sugeridos
1. Reescrever o storyboard de "A Guardiã" com o método (planos, quadros, som, transições). A abertura de 0–5 s já está pronta como exemplo.
2. Renderizar, com a Opus, os efeitos de "A Guardiã" em camadas transparentes: impact frame da mão, linha escura, glitch da revelação, olho gigante final.
3. Resolver a fonte de imagens dos personagens (gerador por IA consistente, ou arte que você mandar) para montar os planos.
