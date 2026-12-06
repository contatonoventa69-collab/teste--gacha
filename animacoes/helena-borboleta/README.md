# Helena e a borboleta (teste de 5 s, traço Mina V2.1)

- `helena-borboleta-5s.mp4`: 1080×1920, 30 fps, 150 quadros, som sintetizado.
- `cena.py`: a cena inteira. `python3 cena.py frames <pasta>` gera os quadros; `python3 cena.py still <t> <png>` gera um quadro de teste.
- Base: `../../base-mina-v2.1/original` (Helena, cenário `clareira2` ao pôr do sol, pólen).
- Câmera fluida: spline com velocidade contínua, zoom 1,07 → 1,47, recorte em raster, **sem zoom de impacto**.

Montagem: `ffmpeg -framerate 30 -i <pasta>/f%04d.png -i som.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -shortest helena-borboleta-5s.mp4`

## Braço V3 (`braco_v3.py`)
O braço da base (cápsula rígida com mão fixa) foi usado só como referência visual e **redesenhado para animar**:
- ombro → cotovelo → **punho independente** → mão com palma, 4 dedos em 2 falanges e polegar;
- `curl` (fechar os dedos), `spread` (abrir) e `thumb` (polegar) animáveis; dobra da manga que aumenta conforme o cotovelo dobra;
- contorno único (passe de contorno + passe de cor), então os dedos não mostram costuras;
- `B3.install()` troca o braço da base com a mesma assinatura, e o estado extra vai em `B3.POSE[lado]` a cada quadro.

Animação do braço que recebe a borboleta (ação sobreposta):
- o **ombro lidera**, o **cotovelo vem atrás** com leve ultrapassagem e o **punho atrasa**, com a mão arrastando antes de virar a palma;
- os **dedos se abrem** por último; quando a borboleta pousa, a mão **cede ao peso**, oscila e se fecha em concha;
- a pose final é calculada por IK: cotovelo junto ao corpo e mão oferecida;
- o outro braço **balança ao andar** e, na surpresa, a **mão vai ao peito**.
