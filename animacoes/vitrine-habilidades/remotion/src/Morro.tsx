// @CenarioAnime — cena nova, vertical 1080x1920, com o motor de árvores, capim, nuvens e vento da skill:
// "Fim de tarde no alto de um morro: um carvalho antigo segura uma rajada forte; capim alto, folhas arrancadas voando."
import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {plant, drawTree, HTree, Look, leafColours} from './anime/hillside/trees';
import {makeBlades, drawBlades, Blade, rng} from './anime/hillside/grass';
import {cloudDeck} from './anime/hillside/clouds';
import {wind, windInt} from './anime/hillside/wind';

const VW = 1080, VH = 1920, HOR = 1180;
const SUN = {x: 760, y: 820};
const mk = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const LOOK: Look = {filter: 'brightness(0.98)', hz: 0, hzCol: '#f3c9a8', blur: 0};
const FAR: Look = {filter: 'brightness(1.02) saturate(0.8)', hz: 0.35, hzCol: '#e8b9a0', blur: 0.6};
type Set = {sky: HTMLCanvasElement; clouds: HTMLCanvasElement; hills: HTMLCanvasElement; back: Blade[]; front: Blade[]; trees: HTree[]; far: HTree[]};
let S: Set | null = null;
function build(): Set {
  const sky = mk(VW, VH), g = sky.getContext('2d')!;
  const sk = g.createLinearGradient(0, 0, 0, HOR);
  sk.addColorStop(0, '#2d3f86'); sk.addColorStop(0.35, '#7e6fb3'); sk.addColorStop(0.68, '#f09a7c'); sk.addColorStop(0.9, '#ffd39a'); sk.addColorStop(1, '#fff0c4');
  g.fillStyle = sk; g.fillRect(0, 0, VW, HOR + 10);
  const sg = g.createRadialGradient(SUN.x, SUN.y, 0, SUN.x, SUN.y, 620); sg.addColorStop(0, 'rgba(255,246,214,0.95)'); sg.addColorStop(0.08, 'rgba(255,236,190,0.75)'); sg.addColorStop(1, 'rgba(255,200,150,0)');
  g.fillStyle = sg; g.fillRect(0, 0, VW, HOR);
  const clouds = cloudDeck(VW + 900, 900, [[220, 330, 1.25, 0.1, 1.1], [760, 480, 0.9, 0.2, 0.8], [1250, 260, 1.4, 0.05, 1.2], [1650, 560, 0.7, 0.35, 0.7], [420, 640, 0.6, 0.45, 0.7]], {x: SUN.x, y: SUN.y}, 77);
  const hills = mk(VW, VH), h = hills.getContext('2d')!;
  const ridge = (y0: number, a: number, f: number, col: string) => { h.fillStyle = col; h.beginPath(); h.moveTo(0, VH); for (let x = 0; x <= VW; x += 6) h.lineTo(x, y0 - a * Math.sin(x * f + y0) - a * 0.4 * Math.sin(x * f * 3.1)); h.lineTo(VW, VH); h.fill(); };
  ridge(HOR - 40, 34, 0.004, '#b99ab4'); ridge(HOR - 6, 26, 0.006, '#8f8aa8');
  // o alto do morro: encosta que sobe da direita para a esquerda
  const gr = h.createLinearGradient(0, HOR, 0, VH); gr.addColorStop(0, '#9cbf63'); gr.addColorStop(0.4, '#6c9e45'); gr.addColorStop(1, '#2f5f30');
  h.fillStyle = gr; h.beginPath(); h.moveTo(0, VH); for (let x = 0; x <= VW; x += 6) h.lineTo(x, HOR + 60 + x * 0.12 + 14 * Math.sin(x * 0.01)); h.lineTo(VW, VH); h.fill();
  h.globalCompositeOperation = 'screen'; const rim = h.createRadialGradient(SUN.x, HOR + 120, 0, SUN.x, HOR + 120, 520); rim.addColorStop(0, 'rgba(255,214,140,0.45)'); rim.addColorStop(1, 'rgba(255,214,140,0)'); h.fillStyle = rim; h.fillRect(0, 0, VW, VH); h.globalCompositeOperation = 'source-over';
  const ground = (x: number) => HOR + 60 + x * 0.12;
  const back = makeBlades({seed: 41, w: VW + 60, y0: HOR + 70, y1: 1560, n: 2600, size0: 10, size1: 60, par: () => 0, hz: 0.12, hazeCol: '#f2c9a4', skip: (x, y) => y < ground(x) + 4});
  const front = makeBlades({seed: 42, w: VW + 80, y0: 1540, y1: VH + 30, n: 2200, size0: 70, size1: 230, par: () => 0, hz: 0, clumps: 60});
  const trees = [plant('hero', 3, 430, 1590, 1.55, 0, LOOK), plant('shrub', 4, 900, 1620, 1.0, 0, LOOK)];
  const far = [plant('poplar', 2, 960, HOR + 150, 0.42, 0, FAR), plant('pine', 5, 1040, HOR + 160, 0.38, 0, FAR), plant('linden', 1, 120, HOR + 95, 0.35, 0, FAR)];
  return {sky, clouds, hills, back, front, trees, far};
}
export const Morro: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null);
  const frame = useCurrentFrame(), {fps} = useVideoConfig();
  useLayoutEffect(() => {
    const c = ref.current; if (!c) return;
    if (!S) S = build();
    const g = c.getContext('2d')!, tc = frame / fps, t = 5.6 + tc;   // janela da rajada mais forte do motor (pico ~7.5 s)
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, VW, VH);
    const z = 1 + 0.05 * tc / 5;  // aproximação lenta
    g.translate(VW / 2, VH * 0.62); g.scale(z, z); g.translate(-VW / 2, -VH * 0.62);
    g.drawImage(S.sky, 0, 0);
    g.drawImage(S.clouds, -260 - windInt(t) * 40, 40);
    g.drawImage(S.hills, 0, 0);
    for (const T of S.far) drawTree(g, T, t, 0, 0);
    drawBlades(g, S.back, t, 0, 0);
    for (const T of S.trees) drawTree(g, T, t, 0, 0);
    // folhas arrancadas pela rajada, levadas pelo mesmo campo de vento
    const cols = leafColours('hero'), r = rng(9);
    for (let i = 0; i < 160; i++) {
      const born = 6.6 + r() * 3.2, x0 = 250 + r() * 420, y0 = 820 + r() * 420, ph = r() * 6.28, sz = 6 + r() * 10, col = cols[i % cols.length];
      if (t < born) continue; const age = t - born; const dx = (windInt(t) - windInt(born)) * 1300 + age * 60;
      const x = x0 + dx, y = y0 + age * 70 + Math.sin(age * 5 + ph) * 26 - age * age * 8; if (x > VW + 40) continue;
      g.save(); g.translate(x, y); g.rotate(age * 7 + ph); g.scale(1, Math.abs(Math.sin(age * 9 + ph)) * 0.8 + 0.2);
      g.fillStyle = col; g.beginPath(); g.ellipse(0, 0, sz, sz * 0.45, 0, 0, 6.283); g.fill(); g.restore();
    }
    drawBlades(g, S.front, t, 0, 0);
    // luz do fim de tarde: brilho do sol, raios, vinheta
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.globalCompositeOperation = 'screen';
    const sb = g.createRadialGradient(SUN.x, SUN.y, 0, SUN.x, SUN.y, 900); sb.addColorStop(0, 'rgba(255,220,160,0.35)'); sb.addColorStop(1, 'rgba(255,200,140,0)'); g.fillStyle = sb; g.fillRect(0, 0, VW, VH);
    g.globalCompositeOperation = 'soft-light'; g.fillStyle = 'rgba(255,170,110,0.35)'; g.fillRect(0, 0, VW, VH);
    g.globalCompositeOperation = 'source-over';
    const v = g.createRadialGradient(VW / 2, VH * 0.55, VH * 0.35, VW / 2, VH * 0.55, VH * 0.85); v.addColorStop(0, 'rgba(20,10,30,0)'); v.addColorStop(1, 'rgba(20,10,30,0.4)'); g.fillStyle = v; g.fillRect(0, 0, VW, VH);
  }, [frame, fps]);
  return <AbsoluteFill style={{backgroundColor: '#000'}}><canvas ref={ref} width={VW} height={VH} style={{width: VW, height: VH}} /></AbsoluteFill>;
};
