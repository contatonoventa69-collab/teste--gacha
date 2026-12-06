# Método de abertura em 5 segundos (para vídeos Gacha 9:16)

Síntese própria a partir das fontes estudadas: retention-playbook, hook-engineer, Weinssy, análise do video10 da Opus, Truby e OpenMotion. O objetivo é **despertar curiosidade honesta**: a abertura promete exatamente o que o vídeo entrega.

## As 5 regras
1. **Quadro 0 já é ação.** Nada de apresentação, título parado ou cenário vazio. O espectador entra no meio de um acontecimento (*in medias res*).
2. **Contexto mínimo + pergunta específica.** Só mistério confunde; só contexto entedia. O espectador precisa entender **quem** e **o quê** e ficar sem saber **por quê** ou **o que vai acontecer**.
3. **Uma mudança visual a cada 0,5–0,8 s nos primeiros 3 s** (4–6 eventos), sem perder a leitura. Cada evento serve a pergunta.
4. **O som chega junto com a imagem.** Batida no quadro 0; whoosh com pico 2–3 quadros **antes** do pouso; impacto **no quadro exato**.
5. **Teste sem som:** desligue o áudio. Se a pergunta não aparece só com imagem, refaça.

## Estrutura segundo a segundo
| Tempo | Função | O que mostrar | Ferramentas |
|---|---|---|---|
| **Quadro 0** | Parar o dedo | O sujeito principal **em movimento**, no centro (26–67% da altura), com contraste alto | Imagem forte + som de impacto ou ambiente marcante |
| **0–1 s** | Orientar | Quem é e onde está (1 plano, sem texto, ou título curto na zona Z2) | push-in lento; personagem com pés em 63% da altura |
| **1–3 s** | Abrir a lacuna | O **elemento estranho**: algo que contradiz o esperado ou ameaça | crash zoom, quebra de padrão, close extremo, objeto misterioso |
| **3–5 s** | Virar | Primeira resposta parcial **que gera uma pergunta maior** (a revelação 1 de uma série crescente) | impact frame, congelamento, corte seco, sincronia de som |
| 5 s+ | Prometer continuação | Fica claro que **vai piorar** ou **vai ser explicado** | regancho a cada ~20 s |

## Os 6 tipos de abertura que funcionam com Gacha (sem fala)
1. **Ameaça iminente:** perigo entra no quadro, o personagem não vê (suspense de Hitchcock: o público sabe mais que o personagem).
2. **Testemunha assustada:** um animal ou personagem reage a algo **invisível**. A reação vem antes da causa.
3. **Objeto misterioso:** um objeto fora do lugar, em close, com movimento sutil (ex.: uma pena caindo em câmera lenta).
4. **Congelamento com pergunta:** ação rápida → freeze com colchetes → a pergunta fica no ar (`freeze-frame-brackets`).
5. **Antes/depois:** o mesmo lugar ou personagem em dois estados. A pergunta é "o que aconteceu no meio?".
6. **Final primeiro (flash-forward):** 1 s do momento mais forte do fim (sem entregar a resposta) e corte para o começo.

## Checklist antes de aprovar uma abertura
- [ ] Quadro 0 tem movimento e sujeito no centro?
- [ ] Dá para dizer a pergunta do espectador em uma frase? (ex.: "o vaso vai acertar o menino?")
- [ ] A pergunta é **respondida** no vídeo? (promessa = entrega)
- [ ] 4–6 eventos visuais em 0–3 s, todos ligados à pergunta?
- [ ] Funciona **sem som**?
- [ ] Nenhum texto ou personagem importante nas zonas Z0, Z1 ou Z5?
- [ ] Scorecard do gancho ≥ 10/12?
- [ ] Nada de logo, intro, fade, silêncio ou "oi pessoal"?

## Exemplo aplicado: "A Guardiã", 0–5 s (versão do roteiro, otimizada)
| Tempo | Quadros (30 fps) | Plano | Evento | Som |
|---|---|---|---|---|
| 0,0 | 0 | full lateral, truck R | **Já em movimento:** menino de 7 anos andando, com o vaso **já visível na borda da varanda** no alto do quadro (o público vê o perigo antes dele) | passos + ambiente de rua (entram no quadro 0) |
| 0,0–1,2 | 0–36 | idem | Cartela "7 ANOS" na zona Z2 (0,6 s, cubic out) | — |
| 1,2–1,6 | 36–48 | close do gato | **Crash zoom** nos olhos (6 quadros) + pupilas contraindo | whoosh curto (pico 2 quadros antes) + miado cortado |
| 1,6–2,3 | 48–69 | close da borda | O gato recua, bate no vaso, **roll de 10°**, o vaso tomba | arranhão + raspar de cerâmica |
| 2,3–3,2 | 69–96 | contra-plongée | O vaso cai em direção à câmera; **push-in rápido** no rosto distraído do menino | whoosh de queda com o grave subindo |
| 3,2–3,3 | 96–99 | — | **Congela** + flash branco de 1 quadro | **silêncio total por 2 quadros** |
| 3,3–4,4 | 99–132 | close | **A mão translúcida segura o vaso**, impact frame (overlay), tremor curto | impacto grave abafado + som "mágico" invertido |
| 4,4–5,0 | 132–150 | close da flor | **A linha escura** corre pelo caule; a 1ª pétala perde a cor | nota de música desconfortável |

**Pergunta criada:** "quem segurou o vaso?" → e logo depois uma maior: "por que a flor morreu?".
**Promessa:** o vídeo explica as duas coisas (a mão é a guardiã; ela mata para proteger). ✅
**Teste sem som:** perigo → reação do gato → mão misteriosa → flor morrendo. Entende-se só pela imagem. ✅

## Ferramentas para montar essas aberturas
- **Opus Motion Library** (renderizo aqui): `crash-zoom`, `impact-frame` (webm-alpha), `freeze-frame-brackets`, `speed-lines`, transições `flash` / `glitch` / `push-blur`.
- **Mapa SFX→movimento:** `../11_TRANSICOES_E_EDICAO/README.md` §3.
- **Zonas seguras:** `README.md` §7 desta pasta.
