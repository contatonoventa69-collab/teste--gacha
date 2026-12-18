// @Cinetico — filme vertical de 5 s montado só com a biblioteca de movimentos do kit Cinetic:
// DropWord (letras caem e quicam) → TileFlood (inundação isométrica) → GiantTruck (linha gigante passando) →
// WhipGate (chicote) → EchoStack (eco em pilha que mergulha num fragmento de letra).
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { Ground, DropWord, TileFlood, GiantTruck, WhipGate, EchoStack, fonts } from '../../kit';

const T = { open: 0, flood: 36, truck: 40, whip: 92, echo: 96, zoom: 128, end: 150 } as const;
export const JOINS = [{ at: T.flood, len: 22 }, { at: T.whip, len: 10 }];

const A = () => (
  <AbsoluteFill>
    <Ground color="#FFD23F" />
    <DropWord text="cinético" at={-6} gap={4} size={250} color="#141414" leaveAt={T.flood + 2} seed={7}
      actors={[{ color: '#FF4F79', shape: 'round', size: 90 }, { color: '#3D6BFF', shape: 'pill', size: 80 }, { color: '#16C79A', shape: 'square', size: 74 }]} />
  </AbsoluteFill>
);
const B = () => (
  <AbsoluteFill>
    <Ground color="#141414" />
    <GiantTruck text="TIPOGRAFIA COM PESO E RITMO" at={T.truck} color="#FFD23F" weight={800} start={0.05} v0={0.14} decay={0.88} drift={0.03} />
  </AbsoluteFill>
);
const C = () => (
  <AbsoluteFill>
    <Ground color="#FF4F79" />
    <EchoStack text="VIVA" at={T.echo} labels={['peso', 'ritmo', 'eco', 'corte']} labelsAt={T.echo + 6} zoomAt={T.zoom} size={210} color="#141414" ground="#FF4F79" weight={800} font={fonts.inter} />
  </AbsoluteFill>
);
export const VitrineFilm: React.FC = () => (
  <AbsoluteFill>
    <TileFlood from={<A />} to={<WhipGate from={<B />} to={<C />} at={T.whip} />} at={T.flood} dur={22} tiles={8} />
  </AbsoluteFill>
);
export const vitrineDuration = T.end;
