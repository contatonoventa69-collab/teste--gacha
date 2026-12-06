# 11 · Transições e ritmo de edição

## Técnicas estudadas
Tipos de corte (seco, match cut, smash cut, J-cut e L-cut), 97 transições com duração recomendada, whip, push-blur, flash, glitch, whiteout, oclusores, sincronia som-imagem, mapa SFX→movimento com níveis em dB, ritmo de troca visual, continuidade de atenção, eixo de 180°.

## 1. Vocabulário de transição (Storyboard Studio)
**Cut** (corte seco) · **Match cut** (corte por correspondência de forma ou movimento) · **Dissolve** · **Fade in/out** · **Whip** · **Smash cut** (corte brusco de calmo para intenso, ou o contrário) · **J-cut** (o som da próxima cena entra antes da imagem) · **L-cut** (o som da cena anterior continua sobre a nova imagem).

## 2. Transições da Opus Motion Library com duração recomendada (`docs/TRANSITIONS.md`)
A 30 fps, 15 quadros = 0,5 s.

| Tipo | Aparência | Quadros | Para quê |
|---|---|---|---|
| `cut` | — | 0 | padrão; ritmo e comédia |
| `fade` | dissolve | 15 | passagem de tempo suave |
| `push-blur` | as duas cenas viajam juntas, com borrão direcional, emenda escura e 4% de ultrapassagem | ~14 | **whip pan entre cenas** |
| `flash` (`plain`) | a imagem antiga estoura para branco e a nova volta do branco | 12 | salvamento, poder, aparição |
| `flash` | buraco de luz que se expande com raios | 20 | revelação mágica |
| `whiteout` | brilho até o branco, segura, a nova cena volta leitosa | 42 | transição celestial, flashback |
| `whiteout` (`burnout`) | luz se intensifica com 24 raios, queima e corta | 24 | clímax luminoso |
| `glitch` | 12–20 faixas horizontais se reorganizam a cada 1,5 quadro, com fatias pretas | 15 | **terror digital, revelação** |
| `tracking` (VHS) | faixa de ruído rolando | 16 | memória, terror analógico |
| `crt` | imagem achata numa linha e depois num ponto (TV desligando) | 16 | **corte para tela preta** |
| `iris` | círculo abre de um ponto; formas: coração, estrela, buraco de fechadura | 8 | foco num detalhe |
| `zoom` | a cena antiga entra ×3,6 com blur e a nova assenta | 14 | mergulho |
| `occluder` | uma coluna desfocada passa na frente e o corte acontece **atrás dela** (variantes: troncos, folhagem, nuvens, ondas) | 16–26 | **corte invisível** em movimento de câmera |
| `mosaic` / `dots` | pixeliza ou vira pontos e volta | 16–24 | estilo jogo |
| `page-turn`, `tear`, `brush`, `storm` (aquarela) | papel virando, rasgando, pincel | 20–60 | estilo ilustrado |
| `shockwave` | flash no centro, anel com franja cromática | — | impacto |
| `lights` | as luzes da casa apagam com um tranco, um tempo escuro, uma luz-chave acende | — | teatral, suspense |

## 3. Mapa SFX→movimento (retention-playbook, `references/sfx-map.md`)
| Movimento | Som | Tempo e nível |
|---|---|---|
| Rápido ≤ 0,3 s (punch-in, whip) | whoosh curto | **pico 2–3 quadros antes do pouso**; −12 a −14 dB |
| Suave 0,3–0,6 s | whoosh aéreo | −15 a −18 dB |
| Pesado ≥ 0,6 s (troca de cena) | whoosh grave | −11 a −13 dB, numa pausa da fala |
| ≥ 1 s ou crescendo | whoosh lento ou **riser** | termina na revelação |
| **Crash zoom** num rosto ou palavra | whoosh curto + clique ou batida | movimento de 4–6 quadros; **no máximo 2–3 por vídeo** |
| **Zoom no payoff** | **riser → 0,2–0,4 s de silêncio → impacto grave** | impacto no quadro do pouso |
| Tremor de câmera ou impacto | sub-boom (+ destroços se algo quebra) | no 1º quadro do tremor |
| Whip pan | swish | **pico no quadro mais borrado** |
| Rampa de velocidade | riser na entrada, tape-stop na saída | — |
| Rack focus | brilho suave | no quadro nítido |
| Glitch | som de glitch | só em temas digitais |
| Parallax ou câmera flutuando | **sem SFX, a música carrega** | — |

**Regras:** o comprimento do whoosh acompanha o do movimento; nunca o mesmo whoosh no mesmo tom duas vezes seguidas.

## 4. Ritmo de edição
- **Uma mudança visual a cada 1,5–3 s** (nos 3 primeiros segundos, a cada 0,5–0,8 s). Nada fica estático: zoom lento de 1,00 → 1,08.
- **Cortes em ação:** corte **durante** o movimento, não antes nem depois. O olho segue o movimento através do corte.
- **Continuidade de atenção (OpenMotion):** anote onde o foco termina num plano e onde começa no próximo. Mantenha o ponto de interesse na mesma região da tela para cortes rápidos ficarem "invisíveis", ou mude de propósito para chocar.
- **Eixo de 180°:** não inverta o lado da câmera entre planos seguidos sem um plano neutro no meio (o Kunpeng acusa automaticamente).
- **Duração dos planos:** 2–8 s na decupagem padrão (StoryBored). Em terror curto, planos de tensão podem durar mais (3–5 s) e as revelações, menos (0,3–1 s).

## 5. Sincronia som e imagem
- **O som pode chegar antes (J-cut)** para criar expectativa, ou **ficar depois (L-cut)** para dar peso.
- **Silêncio é efeito:** 2–10 quadros sem som antes de um impacto o tornam muito maior (o "riser → silêncio → impacto").
- **Boca antecipa o som em 2 quadros** (lipsync, 07_EXPRESSOES).

## Aplicação em vídeos Gacha: "A Guardiã" (estilo fluido)
| Momento | Transição | Por quê |
|---|---|---|
| Entre idades (7 → 9 → 11 → 16) | `occluder` (o guarda-chuva, uma árvore ou uma porta passa na frente durante um truck contínuo) + cartela de idade | passagem de tempo **sem quebrar a fluidez** |
| Proteção (mão aparecendo) | **câmera lenta** (rampa até ~25%) + glow suave; sem flash, sem tremor | fluidez; o "choque" vem do silêncio e da desaceleração |
| Corte para o sacrifício | **match cut**: a linha escura sai da mão e o próximo plano começa com a linha entrando na vítima | conecta visualmente a mão à morte |
| Silhueta no fundo da rua | **flash preto de 1 quadro** + `glitch` de 3–4 quadros | o roteiro pede |
| Parte 4 → 5 (luz surgindo) | `whiteout` curto (~24 quadros) | aparição celestial |
| Revelação (Parte 6) | `glitch` + `tracking` + flashes alternados | crescendo de distorção |
| Tela preta (56–58 s) | `crt` (TV desligando) **ou corte seco** + silêncio absoluto | o roteiro pede corte abrupto: prefira o seco |
| Último glitch (59,5 s) | `glitch` de 6–8 quadros + corte seco + impacto | — |

## Referências
- `GovinduSasanka/opus-motion-library`: `docs/TRANSITIONS.md`, `transitions.json`, `src/transitions.tsx`
- `NAMDIE/STORYBOARD-STUDIO`: `src/shared/profiles.ts` (TRANSITIONS)
- `farzankhanx/retention-skills`: `skills/retention-playbook/SKILL.md` (Partes 4–5), `references/sfx-map.md`
- `nexu-io/openmotion`: `skills/openmotion-director/references/motion-craft.md`
- `pengfeiqiao/kunpeng-director`: `packages/core/src/playback.ts` (eixo)
- `storybored-app/storybored`: `backend/storybored/llm/breakdown.py` (2–8 s por plano)
