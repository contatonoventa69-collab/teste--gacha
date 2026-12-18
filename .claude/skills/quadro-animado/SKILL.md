---
name: quadro-animado
description: "@QuadroAnimado — Motion Canvas: animação vetorial em TypeScript com editor de pré-visualização em tempo real e sincronia com narração. Use para explicações animadas, gráficos e motion graphics vetorial sincronizados com voz."
---
# @QuadroAnimado (Motion Canvas)
Pacotes já instalados em `habilidades/web/node_modules/@motion-canvas/` (core e 2d). Repositório: `habilidades/repos/motion-canvas`.

Novo projeto (cria o editor Vite):
```sh
npm init @motion-canvas@latest     # nome, pasta; depois: npm install && npm start  → editor em http://localhost:9000
```
```tsx
import {makeScene2D, Circle} from '@motion-canvas/2d';
import {createRef, waitFor} from '@motion-canvas/core';
export default makeScene2D(function* (view) {
  const c = createRef<Circle>();
  view.add(<Circle ref={c} size={160} fill="#E8B04A" />);
  yield* c().scale(1.4, 0.6);      // geradores: cada yield* é um passo da timeline
  yield* waitFor(0.3);
});
```
- Formato 9:16: em `project.meta`/settings defina 1080×1920. Exporte em imagens (sequência) e junte com ffmpeg, ou use o exportador de vídeo do plugin `@motion-canvas/ffmpeg`.
- Sincronia com voz: `waitUntil('nome-do-evento')` cria marcadores ajustáveis na timeline do editor.
