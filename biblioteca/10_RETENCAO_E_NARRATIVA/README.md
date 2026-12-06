# 10 · Retenção e narrativa para vídeos curtos

## Técnicas estudadas
Gancho visual (visual hook), lacuna de curiosidade (curiosity gap), abertura a frio (cold open), quebra de padrão (pattern interrupt), suspense visual, progressão de revelações, ritmo de cortes, sincronia de som e imagem, payoff, loops abertos, regra pico-fim, teste sem som, zonas seguras do 9:16.

## 1. O que as plataformas medem (retention-playbook, Parte 1, com fontes)
- **Instagram:** tempo assistido, curtidas e **envios** (sends).
- **YouTube Shorts:** **assistido × deslizado para longe** e "mostrado no feed". Muita impressão e pouco assistido = **gancho fraco**.
- Todo vídeo precisa vencer três coisas: **Parar** (ninguém desliza em 1–2 s) → **Ficar** (porcentagem assistida, loops) → **Enviar** (algo que vale mandar para alguém).
- **Mitos a ignorar:** "atenção de 8 segundos, menos que um peixinho" (sem fonte), hashtags em excesso e horário mágico.

## 2. Psicologia da atenção (com fontes citadas no playbook)
1. **Decisão em ~1,7 s** no feed mobile (Facebook IQ): **o primeiro quadro é o argumento de venda.**
2. **Lacuna de curiosidade** (Loewenstein, 1994): **um pouco de contexto + uma pergunta específica**. Contexto zero = curiosidade zero.
3. **Loops abertos** (efeito Zeigarnik): pergunta primeiro, resposta depois; um loop novo a cada 20–25 s.
4. **Quebra de expectativa:** um "mas…" verdadeiro que vira a suposição do espectador.
5. **Resposta de orientação:** movimento, cor ou som novo prendem por reflexo. **Uma mudança visual a cada 1,5–3 s; nos 3 primeiros segundos, a cada 0,5–0,8 s.**
6. **Emoções de alta excitação se compartilham** (Berger & Milkman): espanto, diversão, raiva e ansiedade. Tristeza reduz o compartilhamento.
7. **Transporte narrativo:** quem está imerso na história esquece de deslizar. **Um personagem, uma aposta, um destino.**
8. **Regra pico-fim** (Kahneman): a memória guarda **o momento mais forte e o final**.
9. **Assistir sem som:** só a imagem precisa contar a história.
10. **Loop:** se o fim leva de volta ao começo, a pessoa assiste de novo.
11. **O olho vai primeiro ao centro.**

## 3. Estrutura (Parte 3)
**GANCHO (0–3 s) → INTENSIFICADOR (3–10 s) → BATIDAS + REGANCHO a cada 20–25 s → PICO/PAYOFF → MOMENTO "VALE ENVIAR" → LOOP**
- **Comece a história em 70 de 100** e empilhe picos. Nada de construção lenta.
- **Tipos de gancho:** chamada direta · pergunta específica · fato surpreendente · **cold open** · contrário ao senso comum · erro ou perda · **in medias res** · **objeto misterioso** · **prova visual** · contagem regressiva.
- **Scorecard do gancho (6 critérios, 0–2 cada; reescreva se ficar abaixo de 10/12):** contexto claro · lacuna específica · relevância para quem assiste · **cabe num quadro** · 100% verdadeiro · ≤ 3 s.
- **Promessa = entrega (regra dura):** o que o gancho promete, o vídeo entrega. Senão é clickbait.

## 4. Edição da abertura (Parte 4)
- **Quadro 0 = imagem principal + movimento + uma batida de som.** Sem logo, intro, fade ou silêncio.
- **4–6 eventos visuais entre 0 e 3 s.**
- Gaste **25–30% do esforço** de produção na abertura.
- Sem fade no meio do vídeo. Uma quebra de padrão em cada regancho (troca de cor ou fundo, cartão de "MAS…").
- ⚠️ **Ajuste do nosso projeto:** a playbook é pensada para vídeos de cortes rápidos. Aqui a regra é **câmera fluida, sem impacto na abertura e no máximo 1–2 zooms de impacto no vídeo**. Os "eventos visuais" vêm de dentro de movimentos contínuos (revelar ao passar, rack focus, câmera lenta). O "som de impacto" no quadro 0 vira um **som ambiente marcante**. Ver `METODO_ABERTURA_5S.md`.

## 5. Ganchos visuais (hook-engineer, Template Set A)
1. **Ação visual + áudio que contradiz** → "Espera, o que aconteceu?"
2. **Close extremo + sussurro** → intriga pela intimidade.
3. **Movimento súbito + congelamento + pergunta** → quebra de padrão + curiosidade.
4. **Antes/depois lado a lado** → valor instantâneo.
5. **Objeto inesperado + conexão relevante** → novidade que leva ao tema.

## 6. Exemplo real analisado quadro a quadro (Opus `analysis/video10.md`, short 9:16 de 42 s)
- **0–3,5 s (cold open):** cena forte já em andamento (rua ao pôr do sol, pessoa curvada) + push-in lento de 3% + título "San Francisco".
- **~12 s, regancho com virada:** "Parece algo novo." → "Não é." → **match cut** da mesma composição em outra época.
- **Revelações aceleram:** Roma → Londres → China → EUA a cada ~1,7–2 s, com o mesmo enquadramento (prova visual + ritmo).
- **Final em espelho:** volta ao plano de abertura, mais aberto, com a pergunta "Podemos terminar diferente?". É **loop** e **pico-fim** ao mesmo tempo.

## 7. Zonas seguras do 9:16 (retention-playbook, `references/safe-zones.md`)
| Zona | Altura (y) | O que vai |
|---|---|---|
| Z0 topo da plataforma | 0–8,5% | **nada** |
| Z1 HUD | 8,5–13% | marca pequena (não essencial) |
| **Z2 título** | **14–25%** | gancho, título, **cartela de idade** |
| **Z3 conteúdo principal** | **26–67%** | personagem, rosto, ação. Centro visual ≈ 47% |
| **Z4 legendas** | **69–76,5%** | só legenda |
| Z5 interface de baixo | 77–100% (e coluna direita > 82% da largura abaixo de 44%) | **nada importante** (nome, botões) |
- **Caixa segura:** x 14–86% da largura, y 15–76,5% da altura.
- **Pés do personagem em ≈ 63% da altura**, para o rosto cair no meio do quadro.
- **Personagem no rodapé com o centro vazio = REPROVADO.**
- Em cortes com punch-in, mantenha a **linha dos olhos na mesma altura (≈ 38–42%)**, para o rosto não pular entre os cortes.

→ **Método de abertura:** `METODO_ABERTURA_5S.md` (nesta pasta).

## Referências
- `farzankhanx/retention-skills`: `skills/retention-playbook/SKILL.md`, `references/safe-zones.md`, `references/sfx-map.md`
- `dungnotnull/shortform-video-script-builder-agent-skill`: `skills/sub-hook-engineer.md`, `skills/sub-retention-scorer.md`
- `GovinduSasanka/opus-motion-library`: `analysis/video10.md`
- `Weinssy/short-video-agent-kit`: `skills/wein-story-script/references/storyboard-template-60fps.md`
- `nexu-io/openmotion`: `docs/motion-md.md` (gramática narrativa: gancho, ordem de revelações, prova, fecho)
- `NeuraCerebra-AI/story-architect-skill`: `references/ch08_plot.md` (revelações)
