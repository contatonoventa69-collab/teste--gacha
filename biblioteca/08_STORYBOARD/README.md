# 08 · Storyboard e planejamento de tomadas

## Técnicas estudadas
- Shot list profissional: campos e vocabulário.
- Blocking 3D antes da arte; clipe de referência de câmera para modelos de vídeo.
- Pipeline quadro → tomadas → aprovação → imagem-para-vídeo → animatic.
- Personagens por `@handle` para manter consistência.
- Regras de prompt de movimento para imagem-para-vídeo; prompt de imagem por gerador.
- Decupagem automática (estilo 1º assistente de direção); template de storyboard 9:16 com gancho em três camadas.

## 1. Campos de uma shot list (Storyboard Studio, export CSV)
`cena · plano · tamanho do plano · ângulo · lente · movimento · transição · duração`.
Vocabulário completo em 01_CAMERA §1.
A análise de quadro por visão extrai: **tamanho do plano, ângulo, sensação de lente (grande-angular distorcida / normal / tele comprimida + profundidade de campo), sujeitos, blocking (onde cada um está no quadro), ambiente, luz (direção, qualidade, hora do dia), cor/clima, 4–8 palavras-chave de estilo** e o prompt pronto (`src/main/describe.ts`).

**O mesmo prompt muda conforme o gerador (`src/shared/profiles.ts`):**
- **Midjourney:** frases separadas por vírgula (sujeito → blocking → ambiente → luz → lente), terminando em `--ar 9:16 --style raw`.
- **Flux:** frases em linguagem natural, câmera e luz primeiro.
- **GPT-Image:** um parágrafo diretivo ("Crie um plano … mostrando …").
- **Nano Banana:** descrição curta + "Match this framing:".

## 2. Decupagem automática (StoryBored, `backend/storybored/llm/breakdown.py`)
Papel: *"1º assistente de direção experiente"*. Regras:
- Dividir o roteiro em cenas.
- Propor shot list **filmável**: variar tamanhos de plano, cobrir o diálogo, descrições **visuais e concretas**, duração **2–8 s** por plano.
- Cada cena ganha um **"look"**: uma frase de linguagem fotográfica (lugar, fonte e qualidade da luz, clima, paleta).
- **Regra de consistência de personagem:** *prefira planos com UM personagem* (singles, plano e contraplano). Com identidade treinada, **dois personagens no mesmo plano tendem a sair parecidos**.

## 3. Prompt de movimento para imagem-para-vídeo (StoryBored, `llm/motion.py`)
Regras do "PromptSmith", diretamente aplicáveis ao Wan 2.2 e similares:
1. **Descreva movimento, não aparência:** como o sujeito se move, como a câmera se move, como o ambiente vive (vento, chuva, vapor, cintilação). O modelo já vê a imagem; **nunca a descreva de novo**.
2. Preserve os marcadores de personagem (`@heroi`) exatamente como escritos.
3. Se a imagem é o **primeiro quadro**, o movimento sai dela. Se é o **último**, descreva a ação que **chega** exatamente naquela composição.
4. Respeite as notas e o movimento de câmera indicados; melhore, não reinvente. Sem notas, invente **movimento modesto e fisicamente plausível**: "o sutil vence o grandioso".
5. Termine com uma frase **"Áudio: …"** descrevendo o som.
6. **Um parágrafo, menos de 90 palavras**, presente do indicativo, sem jargão ou lista de tags.

## 4. Blocking 3D antes da arte (Emulsion e Kunpeng)
- **Emulsion:** primitivos (caixa, esfera, cilindro, cone, pessoa de 1,6 m), keyframes de objetos e câmera, export de **clipe de referência**.
  - Pipeline: **(1)** bloquear cena e câmera → **(2)** exportar o clipe → **(3)** gerar imagens de referência → **(4)** escrever prompt batida a batida igual à timeline → **(5)** clipe + imagens + prompt no modelo de vídeo.
- **Kunpeng:** plano → planos com câmera e ações → validar → exportar MP4 1080p 24 fps. **Travas humanas**: o que o diretor aprovou o agente não sobrescreve.

## 5. Quadro → tomadas → animatic (StoryBored)
Projeto → cenas → planos. Cada plano gera **várias tomadas**: compare, escolha, aprove. Planos aprovados viram vídeo curto (o still pode ser o primeiro **ou o último** quadro). **Animatic** = todos os planos em sequência com a duração de cada um.

## 6. Template de storyboard 9:16 com gancho em três camadas (Weinssy, `storyboard-template-60fps.md`)
- **FALA** (o que se diz em 0–4 s) · **ESCRITA** (título na tela, 2–4 palavras) · **IMAGEM, quadro 0** (a ação **já está acontecendo** no quadro 0).
- Tabela por segundo e por quadro, com a coluna **"Ação visual e palavra-gatilho"**: cada ação dispara numa palavra falada.

## Quando e como usar
1. Roteiro → **decupagem** (2–8 s por plano, singles quando possível).
2. Para cada plano: tamanho, ângulo, movimento, transição, duração e a **"forma no tempo"** do movimento principal (02_MOTION §5).
3. **Animatic primeiro** (stills + tempo + som-guia). Só depois gerar vídeo.
4. Prompt de imagem por gerador; prompt de movimento pelas regras do §3.

## Template nosso para vídeos Gacha (9:16, ~60 s)
```markdown
# <Título> — 9:16 · 1080×1920 · 30 fps · 60 s
## Gancho (0–5 s) — ver 10_RETENCAO/METODO_ABERTURA_5S.md
- QUADRO 0: <ação já em andamento>
- 0–1 s: <o que prende o olho>    - 1–3 s: <a lacuna/pergunta>    - 3–5 s: <a virada>
- TESTE MUDO: <entende-se sem som?>
## Planos
| # | Tempo | Quadros (30fps) | Plano | Ângulo | Movimento | Ação (forma no tempo) | Expressão | Efeito | SFX/Música | Transição |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,0–1,2 | 0–36 | full | eye level | truck R lento | menino anda (deslize + bob 3 px) | neutro | — | passos, rua | corte seco |
## Personagens em cena: @menino7, @gato (1 personagem por plano sempre que possível)
## Invariantes (não mudam): <paleta, luz, lado do eixo, roupa da parte>
```

## Aplicação em "A Guardiã"
- **Parte 1:** 8 planos, durações de 0,8–2,0 s (o roteiro tem cortes rápidos). O plano do vaso caindo é do tipo "o still é o **último quadro**": gere a imagem da mão segurando o vaso e o vídeo **chega** nela.
- **Parte 5 (anja + adolescente no mesmo quadro):** é exceção à regra de um personagem por plano. Para manter as identidades separadas, gere **cada personagem numa camada** e componha depois, em vez de pedir os dois numa imagem só.

## Referências
- `NAMDIE/STORYBOARD-STUDIO`: `README.md`, `src/shared/profiles.ts`, `src/main/describe.ts`
- `storybored-app/storybored`: `README.md`, `backend/storybored/llm/breakdown.py`, `backend/storybored/llm/motion.py`
- `dennisonbertram/emulsion`: `SKILL.md`, `README.md` (Pipeline)
- `pengfeiqiao/kunpeng-director`: `README.md`, `SKILL.md`
- `Weinssy/short-video-agent-kit`: `skills/wein-story-script/references/storyboard-template-60fps.md`
