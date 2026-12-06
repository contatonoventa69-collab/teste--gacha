# 04 · Traços, contornos, linhas de velocidade e impacto

## Técnicas estudadas
Linhas de velocidade radiais (focus lines de mangá), linhas paralelas, "boil" (linha que treme viva), smear frames (quadro borrado), animar "em 2s", contorno por offset, limpeza de linha, inbetween que preserva o comprimento do traço, estilos de traço de anime (cel, linha colorida), retícula (screentone).

## 1. Linhas de velocidade radiais

### Nemo (`src/js/labs/speed-lines.js`): algoritmo simples e claro
- `count` linhas (padrão **60**, de 3 a 400) saindo de um centro (cx, cy).
- Raio externo `r1` = **75% da maior dimensão** da tela. Raio interno `r0` = **45% de r1**. Isso deixa um **círculo limpo** ao redor do sujeito.
- **Jitter 0,35:** cada linha tem ângulo e comprimento levemente aleatórios, para parecer feita à mão.
- Espessura variando de **0,6× a 1,4×** o tamanho do pincel, com ponta arredondada.

### Opus Motion Library (`src/motions/shape/speed-lines.tsx`): versão animada para vídeo
- Linhas **afinadas** como cunhas, vindas de fora do quadro em direção ao ponto de foco, parando antes de uma **elipse limpa** em volta do sujeito.
- **Redesenhadas com nova semente a cada quadro de render, animando em 2s:** é o "boil" que dá vida.
- **No impacto:** a tela vira por **2 quadros** para um contraste duro de duas cores (ex.: amarelo/violeta), com linhas mais grossas e uma onomatopeia gigante. Depois as linhas ficam vermelhas e somem em ~4 quadros, enquanto o raio interno cresce 10%. Então voltam linhas brancas calmas.
- Modos: `manga` (clássico), `super` (golpe especial com explosão solar e retícula) e `carved`.
- ✅ Renderizado aqui em 9:16: `../exemplos/speed-lines-916.mp4`.

## 2. Boil: a linha viva (Nemo `src/js/labs/boil-effect.js`, estilo Moho)
- Pega o desenho parado e gera **3 variações com jitter** nos quadros seguintes (padrão: 3 quadros, amplitude 3 px).
- Mexe só nos **pontos**, não nas alças das curvas, para manter o caráter da linha.
- Usa **semente fixa por quadro**: reproduzir dá sempre o mesmo boil.
- **Para quê:** um desenho parado em tela ganha vida sem parecer congelado.

## 3. Smear frames (borrão de movimento desenhado)
- **Opus `smear-frame`** (adaptado de *mg-styles-15 cel-boil*, MIT): o objeto **segura** (≥ 6 quadros), faz um movimento curto, desenha **um smear de ~2 quadros** (o corpo esticado como rastro) e **assenta**. Os valores 6, 2 e 8 vêm das constantes do código; a interpretação das fases é minha.
- **Opus `smear-trail`:** rastro de smear seguindo um mascote em movimento.
- No anime, o smear aparece em 1–2 quadros de gestos rápidos (soco, virada de cabeça, mão agarrando). O olho não vê como quadro separado, só sente velocidade.

## 4. Ferramentas de linha (Fanimate, `docs/manual/README.md` §6b, sem IA)
- **Clean Up Lines:** reajusta o traço com o menor número de curvas suaves dentro de uma tolerância e mantém os cantos.
- **Offset Path:** cria um **contorno** a uma distância fixa da forma (positivo para fora, negativo para dentro). Serve para a borda branca de adesivo ou para o contorno brilhante da mão da Guardiã.
- **Suggest Inbetween:** cria o desenho intermediário. Os pontos andam em **arcos**, então um braço girando **mantém o comprimento**.
- **Nemo:** inbetween automático com *correspondência de traços por característica*, mais inteligente que interpolar ponto a ponto.

## 5. Estilos de traço (Opus `docs/STYLES.md`)
| Estilo | Traço | Ritmo |
|---|---|---|
| `anime-cel` | **Traço de tinta fino e limpo**, cor achatada em 2–3 tons de cel, bloom suave nos brilhos | animado **em 2s** |
| `cel-anime-80s` | **Linha colorida, nunca preta**, sombras puxadas para o violeta, halo neon | em 2s |
| `game-show` | contorno de tinta **grosso**, sem degradê | em 1s |
| `rubber-hose` | linha que "ferve" em 2s, preto e branco | em 2s |

**"Em 2s" (on twos):** cada desenho dura 2 quadros. Em 24 fps são 12 desenhos por segundo, o ritmo clássico de animação à mão. No Stick Figure Studio: `obj.step = 2`. No EffectCraft: o efeito **Posterize Time**.

## 6. Luz de contorno no traço (Rigby2D *Light shading*)
Sombra do lado oposto à luz e **contorno claro do lado que encara a luz**, seguindo a silhueta da camada. É o "rim light" típico das edições Gacha no ibisPaint.

## Quando e como usar
| Momento | Recurso | Parâmetros-guia |
|---|---|---|
| Susto / percepção súbita | linhas radiais (manga) | 60 linhas, círculo limpo a 45%, 6–12 quadros |
| Golpe / impacto | linhas + inversão de 2 quadros | depois somem em ~4 quadros |
| Corrida / velocidade lateral | linhas **paralelas** na direção do movimento | atrás do personagem, nunca por cima do rosto |
| Plano parado longo | boil | 3 variações, amplitude 2–3 px, em 2s |
| Gesto rápido | smear de 1–2 quadros | entre a pose inicial e a final |

## Aplicação em vídeos Gacha
- **Regra de identidade:** o traço do personagem Gacha **não muda**. Efeitos de linha ficam em **camadas separadas** (por cima ou por trás). O boil vale para o **fundo e os efeitos**, nunca para o rosto do personagem, que precisa ficar estável e reconhecível.
- **Contorno brilhante da mão da Guardiã:** Offset Path + glow ciano, igual em todas as aparições, como continuidade.
- **Linha escura do sacrifício:** um traço fino de 2–3 px em `#1A0F1F`, desenhado com *trim path / write-on* (EffectCraft) ou animação de `stroke-dashoffset`, indo da mão até a vítima em ~0,4–0,6 s. Sempre igual nas quatro proteções.
- **Close do gato assustado:** linhas radiais (cerca de 40, jitter 0,35) por 8 quadros, junto com o crash zoom.

## Referências
- `mysteropodes/nemo`: `src/js/labs/speed-lines.js`, `src/js/labs/boil-effect.js`, `README.md`
- `GovinduSasanka/opus-motion-library`: `src/motions/shape/speed-lines.tsx`, `src/motions/fx/smear-frame.tsx`, `src/motions/mascot/smear-trail.tsx`, `docs/STYLES.md`
- `toonittmedia/fanimate`: `docs/manual/README.md` §6b
- `jaisurya-dev-art/rigby2d`: `docs/film-effects.md`
- `mariobilly/stick-figure-studio`: `mcp/API.md` §3 (`obj.step = 2`)
- `storytold/effectcraft`: `README.md` (Posterize Time, trim paths, Write-on)
