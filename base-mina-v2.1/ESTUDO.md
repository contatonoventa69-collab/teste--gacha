# Estudo da base "Mina V2.1" (06/12/2026)

O material enviado (`original/`, cópia **intacta** do zip `mina_v2.1_base`) é uma **biblioteca em Python que desenha personagens 2D em SVG** no padrão "Mina V2.1" e um **pipeline de animação vertical 9:16** usado no curta "Ogro? Não, Ciclope!".

A partir de agora ela substitui os personagens e a história de "A Guardiã", que não vamos mais usar.

## 1. O que roda aqui (testado)
| Teste | Resultado |
|---|---|
| Folha do elenco (`lista.py`) | ✅ `renders/elenco_lista.png`: 14 personagens |
| Fichas de personagem (`sheet_n.py`) | ✅ `renders/ficha_helena.png`, `ficha_rafael.png` (frente, acenando, 6 expressões, detalhes, paleta) |
| Poses (`poses_n.py`) | ✅ `renders/poses_helena.png`, `poses_rafael.png` (15 poses: acenando, apontando, mãos na cintura, pensando, no celular, mostrando o celular, café na mão, andando, correndo, pulando, sentado, envergonhado, triste, bravo, surpreso) |
| Quadros do curta Ciclope (`animacao/ogshots.py`) | ✅ `renders/ciclope_sheet.png`: 15 momentos de 65 s. Precisei de um compositor próprio mínimo (`ciclope_sheet.py`) porque o original não veio no zip (ver §6) |

**Dependências:** Python 3 + Pillow + NumPy + `rsvg-convert` (instalei o `librsvg2-bin`) + ffmpeg. Para o áudio, também `scipy` (ainda não instalado).

## 2. Elenco
- **Femininas (5):** Helena (25, ruiva), Nina (22, artista), Mina (estudante), Valentina (24, ilustradora), Dra. Lúcia (42, médica).
- **Masculinos (9):** Rafael (rapaz urbano), Caio (19, universitário), Dante (27, roqueiro anos 90), Kenzo (28, minimalista), Bruno (30, personal), Diego (26, barista), Léo (22, gamer), Seu Arlindo (68, vovô, bengala), Sir Lorenzo (cavaleiro, espada).
- **Outros "kinds" no código:** `guerreiro`, `ciclope` (curta Ciclope); `mae`, `filho`, `crianca` (curta da ligação); `cop1`, `cop2`, `att`, `falcao`, `valdir`, `man`.

## 3. Padrão visual "Mina V2.1" (regras do `LEIAME.md`)
- Braços em cápsula girando na ponta do ombro (`armfix.py`); mãos com polegar e dedos; acessórios de braço em `armfix.DECOR`.
- Olhos V2.2 (`olho_v22.py`): anel na íris, sombra do cílio, brilho em estrela. As femininas têm dobra e cílios inferiores.
- Nariz padrão obrigatório (falha se faltar).
- Formato de rosto próprio por personagem (`ROSTOS` / `aplicar_rosto`). Masculinos usam `masculino(C)`, só com maxilar médio ou normal.
- **Sem orelhas.** Mechas saem da massa do cabelo. A calça termina acima do calçado. Sombreamento e degradê sutis.
- **Cada personagem tem uma combinação de cores única.**

## 4. API para desenhar um personagem (`lshots.py`)
```python
import sys; sys.path.insert(0, "base-mina-v2.1/original")
import pers_n, pers_nina, pers_caio, pers_lucia, pers_mina_n, pers_val, pers_kenzo, pers_trio, pers_rock, pers_vovo, pers_cav
import lshots as L
from sheet_n import svg_png
svg = L.FIG("helena", "sorrindo", x=300, y=870, s=1.0, T=0.0,
            ar=(ombro, cotovelo), al=(ombro, cotovelo),     # braços direito/esquerdo em graus
            hr=L.HI(svg_objeto, escala, rot=..., dx=..., dy=..., behind=False),   # objeto na mão
            front_arm="r"|"l"|"both", walkph=fase, runf=fase, sit=True, flip=False, rot=0, sq=1.0, op=1.0)
png = svg_png(svg, 600, 900, largura_px)
```
- **Pés em (x, y)**, escala `s`. `T` é o tempo em segundos: controla respiração automática (1,2% de amplitude) e piscadas (tabela `L.BLINKS`).
- **Close-up:** `L.CU(kind, expr, cx, cy, s)`. **IK:** `armfix.ik(lado, (x, y))` devolve os ângulos para a mão chegar num ponto.
- **Objetos prontos:** celular (`L.PHONE`, com tela e animação), bengala, espada, espadona; `seres.py` tem gato, vaso, pássaro, planta, borboleta, bola, guarda-chuva, bicicleta, ciclista.
- **Movimento:** `walkph` (fase da caminhada), `runf` (corrida de frente), `sit=True` (sentado, com pernas desenhadas), `sq` (squash/stretch), `rot`, `flip`.
- **81 expressões**, entre elas: neutro, sorriso, sorrindo, sorriso_largo, sorriso_triste, rindo, feliz, contente, emocionado, carinhosa, triste, chorando, choroso, lacrimejando, bravo, furioso, irritado, indignado, berrando, gritando, surpreso, chocado, choque, assustado, medo, pânico, nervoso, preocupada, pensativo, curioso, intrigado, desconfiado, confuso, sem_jeito, hesitante, sly, desdém, revira, pisca, determinado, heroico, sereno, tranquila, cansada, derrotado, nocaute, cochicho, cantarolando… e variantes falando (`triste_fala`, `desespero_fala`).

## 5. Pipeline de animação (curta "Ogro? Não, Ciclope!", 65,4 s, `animacao/`)
- **Cada plano é uma função `S_X(t, T)`** (t = tempo no plano, T = tempo global) que devolve **camadas SVG + efeitos**: `zoom`, `zc` (centro do zoom), `shake`, `grade` (warm/cool), `vignette`, `grain`, `flash`, `cap_op`.
- `CUTS` (tempos de corte) + `FNS` (funções) → `SHOTS`.
- **Fala sincronizada:** `SPK` diz quem fala quando. A **boca abre pela energia do áudio** (RMS por quadro > −23 dB), alternando 2 bocas a cada 2 quadros.
- **Legendas:** fonte Anton 50 px, contorno 9 px, **centralizadas a 23% da base** (dentro da zona segura), palavras com `*asterisco*` destacadas em cor por personagem, entrada com *back-ease* em 0,14 s.
- **Cenários:** `cenas_c.py` (clareira com pinheiros, pedras, flores, grama ao vento, folhas, chamas, raios de luz, pólen, montanha, árvore) e `cenas_l.py` (escritório, sala, rua à noite com chuva, corredor, sala de espera). `eng.py` é um mini-motor **pseudo-3D** (caixas, painéis, salas com profundidade, sombras) para cenários "3D ilustrados".
- **Efeitos:** linhas de velocidade, aura de fogo, lágrimas de anime, nuvem de poeira, marcas "!" e "?", veia de raiva, vinheta.
- **Render** (`render_c.py`): quadros SVG → raster → ffmpeg em partes de 150 quadros → concat sem reencode.
- **Áudio** (`audio_c.py` + `synth.py`): SFX e música sintetizados, com **ducking** (abaixa a música quando há voz).

## 6. O que falta no zip (para rodar o pipeline completo)
| Item | Onde é usado | Impacto |
|---|---|---|
| `compose_l.py` (`svg_frame`, `rasterize`, `post`, `overlay`) | `render_c.py` | **Sem ele o render final não roda.** Fiz um substituto mínimo (`ciclope_sheet.py`: zoom, centro e tremor) só para gerar quadros de estudo; faltam grade, grão, vinheta e flash |
| `src16.wav` / `src48.wav` (voz original) | `ogshots.py`, `audio_c.py` | Sem a voz, as bocas não sincronizam e não há mix. Criei um WAV **mudo** em `/home/claude/ciclope/` só para permitir o import |
| Fonte **Anton** | legendas | Cai para uma fonte padrão |
| `scipy` | `audio_c.py`, `synth.py` | Instalável via pip |
| Caminhos fixos `/home/claude/...` | vários arquivos | Funcionam com `PYTHONPATH` apontando para a pasta |

Se você tiver o `compose_l.py` e os áudios, me mande que eu rodo o pipeline completo.

## 7. Comparação com a nossa biblioteca de produção
- ✅ **Resolve o problema dos personagens:** traço consistente, poses articuladas, objetos nas mãos, 81 expressões e cores únicas. É bem superior aos meus desenhos anteriores.
- ✅ Já segue as zonas seguras do 9:16 (legenda a 23% da base) e tem lipsync por energia do áudio.
- ⚠️ **Conflito com a regra de câmera fluida:**
  - O curta Ciclope dá um **"punch" de +2,5% de zoom em todo corte** (`_wrap`).
  - Usa tremor (`shake`) e linhas de velocidade em vários planos.
  - Pela regra do projeto (no máximo 1–2 impactos por vídeo, nenhum na abertura), nos próximos vídeos eu **desligo o punch no corte**, troco tremores por movimentos suaves e guardo os impactos para 1–2 momentos.
- ✅ A arquitetura "plano = função do tempo" combina com o que estudamos (Opus Motion, Kunpeng): dá para aplicar as curvas de câmera fluida (spline com velocidade contínua) que usei no teste de 5 s.

## 8. Lições do primeiro teste (Helena e a borboleta)
- **Conflito de IDs:** o cenário `clareira2(T, k=...)` cria gradientes com o prefixo `k` (ex.: `c2s`, `c2g`…), e os personagens geram IDs internos parecidos (`c25b`…). Com `k="c2"` apareceram **manchas cinzas sob os olhos**. Use um prefixo único (ex.: `k="zbg"`).
- **Câmera:** aplicar zoom como `transform` no SVG inteiro fez o `rsvg-convert` desenhar artefatos no rosto. Funciona bem renderizar a cena sem transformação, em resolução maior (largura × zoom), e **recortar a janela da câmera em raster**. A janela fica limitada ao cenário, então nunca aparece a borda.
- **Não importe `sheet_n.py`** em scripts novos: ele gera as fichas ao ser importado (e falha sem a pasta `out/`). Copie a função `svg_png` se precisar.
