# Batalha de cavaleiros (10 s, 9:16, traço Mina V2.1)

**Sir Lorenzo** (aço claro, verde e dourado, elmo aberto) × **Cavaleiro Sombrio** (aço escuro, sobreveste preta, capa roxa, elmo fechado com olhos acesos).
O Cavaleiro Sombrio é a armadura do Lorenzo recolorida (`cavaleiro.RIVAL_MAP`), para ter uma combinação de cores única.

## Roteiro
| Tempo | Ação | Câmera |
|---|---|---|
| 0–1,6 s | Encaram-se em guarda; vento, folhas, olhos do rival pulsando; tambor grave | aproximação lenta (sem impacto na abertura) |
| 1,6–3,2 s | Investida: passos de armadura, espadas erguidas | segue o centro |
| **3,2 s** | **1º choque**: faíscas, flash de 2 quadros | **zoom de impacto 1** + tremor que decai |
| 3,2–4,1 s | Travamento: lâminas cruzadas, força tremendo, metal raspando | aproximação lenta |
| 4,3–6,4 s | Troca: rival corta na horizontal → Lorenzo apara; Lorenzo ataca → rival bloqueia; rival desce a espada → Lorenzo recua e a lâmina bate no chão (terra) | trilha fluida |
| 6,8–7,8 s | Lorenzo carrega o golpe: a lâmina acende; riser → 0,15 s de silêncio | aproxima no Lorenzo |
| **7,95 s** | **Golpe final**: desarma o rival | **zoom de impacto 2** |
| 8–10 s | A espada voa girando e crava no chão; o rival recua e cai de joelhos; Lorenzo aponta a espada | abre devagar |

## Técnica
- `cavaleiro.py`: o corpo é gerado **sem braços**. Os dois braços (braço V3 articulado, com ombreira e cotoveleira da base) são desenhados uma vez só, presos ao tronco. As pernas são próprias: base aberta, passada de frente (o pé que avança sobe e encurta) e agachamento com os pés no chão.
- **Espada presa no punho**: a mão fecha em volta do cabo. O ângulo da lâmina é controlado no espaço do corpo; o punho gira até ±75° e o resto vai para a pegada.
- **Coreografia por quadros-chave** (`LOR_KEYS` e `RIV_KEYS`): alvo da mão → IK → ângulos. A interpolação é feita **nos ângulos**, então os golpes fazem arcos. Cada chave tem uma curva própria: `in` acelera até o impacto, `snap` sai rápido e assenta.
- **Faíscas no ponto exato do choque**: o ponto mais próximo entre as duas lâminas é calculado a partir das poses.
- Rastro do golpe (cunha entre a lâmina atual e a do quadro anterior), poeira, lâmina acesa, espada voando em parábola.
- Câmera: spline com velocidade contínua e recorte em raster. São só 2 zooms de impacto (punch + tremor), com um recuo mínimo antes de cada um.
- Som (`som.py`): todo sintetizado com numpy. Inclui vento, tambor, passos de armadura, whooshes, choques de metal (parciais inarmônicos), riser → silêncio → impacto, espada girando e cravando, e um acorde final.

## Rodar
```
python3 som.py som.wav
python3 cena.py frames quadros/
ffmpeg -framerate 30 -i quadros/f%04d.png -i som.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -shortest batalha-cavaleiros-10s.mp4
```
