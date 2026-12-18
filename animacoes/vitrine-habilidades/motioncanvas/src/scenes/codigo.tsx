// @QuadroAnimado (Motion Canvas): o código na tela é o próprio controle da animação.
// Cada edição no código muda um sinal, e os círculos reagem ao mesmo tempo.
import {makeScene2D, Code, Circle, Txt, Rect, Line, word, lines} from '@motion-canvas/2d';
import {all, createRef, createSignal, waitFor, easeOutBack, easeInOutCubic, range, sequence, linear} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  view.fill('#141824');
  const code = createRef<Code>();
  const raio = createSignal(60), bolas = createSignal(3), giro = createSignal(0), pop = createSignal(0), cor = createSignal(0);
  const PAL = ['#ff6b8b', '#ffcf3f', '#5fd1ff', '#8affc1', '#c38bff', '#ff9a4a', '#6f7fff'];
  view.add(<Txt y={-820} fontSize={64} fontWeight={800} fill={'#ffffff'} fontFamily={'DejaVu Sans'} text={'quadro animado'} />);
  view.add(<Txt y={-740} fontSize={32} fill={'#8f9bd8'} fontFamily={'DejaVu Sans'} text={'o código é o controle'} />);
  view.add(
    <Rect y={-430} width={960} height={460} radius={28} fill={'#0c0f18'} stroke={'#2c3557'} lineWidth={3} padding={40} layout alignItems={'center'}>
      <Code ref={code} fontSize={44} fontFamily={'DejaVu Sans Mono'} code={''} />
    </Rect>,
  );
  const ringY = 380;
  view.add(<Circle y={ringY} size={() => 2 * (230 + raio() * 0.6)} stroke={'#2c3557'} lineWidth={3} lineDash={[12, 12]} rotation={() => giro()} />);
  range(7).forEach(i => {
    const ang = () => (i / bolas()) * Math.PI * 2 + (giro() * Math.PI) / 180 - Math.PI / 2;
    const vis = () => Math.max(0, Math.min(1, bolas() - i));
    view.add(
      <Line points={() => [[0, ringY], [Math.cos(ang()) * (230 + raio() * 0.6), ringY + Math.sin(ang()) * (230 + raio() * 0.6)]]} stroke={'#3a4670'} lineWidth={4} opacity={() => vis() * pop()} />,
    );
    view.add(
      <Circle x={() => Math.cos(ang()) * (230 + raio() * 0.6)} y={() => ringY + Math.sin(ang()) * (230 + raio() * 0.6)}
        size={() => raio() * 2 * vis() * pop()} fill={() => (cor() > 0.5 ? PAL[i] : '#5fd1ff')} opacity={() => vis()} />,
    );
  });
  view.add(<Circle y={ringY} size={() => 70 * pop()} fill={'#ffffff'} />);
  // 1) o código aparece sendo digitado
  yield* code().code('const raio  = 60;\nconst bolas = 3;', 0.8, linear);
  yield* pop(1, 0.5, easeOutBack);
  // 2) muda o raio no código → as bolas crescem junto
  yield* all(code().code.replace(word(0, 14, 2), '120', 0.6), raio(120, 0.6, easeInOutCubic));
  // 3) muda a quantidade → as bolas se redistribuem no anel
  yield* all(code().code.replace(word(1, 14, 1), '7', 0.6), bolas(7, 0.8, easeInOutCubic));
  // 4) nova linha: girar e colorir
  yield* all(code().code.append('\ngirar(360);\ncolorir();', 0.5), giro(360, 1.0, easeInOutCubic), cor(1, 0.3));
  yield* code().selection(lines(2, 3), 0.3);
  yield* waitFor(1.0);
});
