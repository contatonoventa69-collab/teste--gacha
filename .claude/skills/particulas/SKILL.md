---
name: particulas
description: "@Particulas — three.quarks: sistema de partículas/VFX de alto desempenho para three.js (fogo, fumaça, faíscas, magia, chuva, poeira, explosões, rastros). Use para efeitos em cenas 3D/WebGL."
---
# @Particulas (three.quarks)
Pacotes: `habilidades/web/node_modules/three.quarks` e `three`. Repositório com exemplos: `habilidades/repos/three.quarks` (editor visual: quarks.art/create, que importa partículas do Unity).
```js
import * as THREE from 'three';
import {BatchedRenderer, ParticleSystem, ConeEmitter, ConstantValue, IntervalValue, ColorRange,
        ColorOverLife, SizeOverLife, PiecewiseBezier, Bezier, RenderMode, Vector4} from 'three.quarks';
const batch = new BatchedRenderer(); scene.add(batch);
const fx = new ParticleSystem({
  duration: 1, looping: true, shape: new ConeEmitter({radius: .2, angle: .4}),
  startLife: new IntervalValue(.4, .9), startSpeed: new IntervalValue(4, 9), startSize: new IntervalValue(.05, .15),
  startColor: new ColorRange(new Vector4(1, .9, .4, 1), new Vector4(1, .5, .1, 1)),
  emissionOverTime: new ConstantValue(80), material: new THREE.MeshBasicMaterial({transparent: true, blending: THREE.AdditiveBlending}),
  renderMode: RenderMode.BillBoard,
});
fx.addBehavior(new SizeOverLife(new PiecewiseBezier([[new Bezier(1, .8, .4, 0), 0]])));
batch.addSystem(fx); scene.add(fx.emitter);
// no loop: batch.update(dt)
```
- **Vídeo determinístico** (render quadro a quadro em headless Chrome): avance com `dt` fixo (1/30) a partir de uma semente fixa, nunca com o relógio real.
- Para as cenas SVG da base Mina (faíscas da batalha etc.), o efeito em SVG continua mais simples. Use three.quarks quando a cena for 3D/WebGL.
