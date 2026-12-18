---
name: mundo-gaussiano
description: "@MundoGaussiano — Spark (World Labs): renderizador de 3D Gaussian Splatting para three.js. Use para cenários 3D fotorrealistas (capturas .ply/.spz/.splat) misturados com malhas e personagens, com câmera livre."
---
# @MundoGaussiano (Spark)
Pacote: `habilidades/web/node_modules/@sparkjsdev/spark` (+ `three`). Repositório com exemplos: `habilidades/repos/spark/examples`.
```js
import * as THREE from 'three';
import {SplatMesh} from '@sparkjsdev/spark';
const splat = new SplatMesh({url: 'cenario.spz'});      // .ply, .spz, .splat, .ksplat
splat.quaternion.set(1, 0, 0, 0); scene.add(splat);       // muitas capturas vêm de cabeça para baixo
```
- **De onde vêm os splats:** captura de celular (Polycam, Luma, Scaniverse), geradores de mundo (World Labs Marble) ou 360°. Não há splats no projeto ainda.
- **Uso no Gacha 2D/3D:** cenário 3D realista como fundo, com os personagens 2D (PNG/SVG) em planos (`THREE.Sprite`) na frente. A câmera faz movimentos fluidos de verdade em 3D (dolly, orbit, crane).
- **Render de vídeo:** página com `renderAt(t)` + Chromium headless (`/opt/pw-browsers/chromium`) capturando quadro a quadro. É WebGL2 e roda com SwiftShader sem GPU, só que devagar.
