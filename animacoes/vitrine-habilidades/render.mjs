// Renderizador comum: abre seg/<nome>.html, chama window.renderAt(t) e grava PNGs 1080x1920 a 30 fps.
import { createRequire } from 'module'; const require = createRequire(import.meta.url); const { chromium } = require('playwright');
import fs from 'fs'; import path from 'path';
const [,, html, outDir, durS = '5', fpsS = '30', startS = '0'] = process.argv;
const dur = +durS, fps = +fpsS, start = +startS;
fs.mkdirSync(outDir, { recursive: true });
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
page.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
page.on('pageerror', e => console.error('[pageerror]', e.message));
await page.goto('file://' + path.resolve(html));
await page.waitForFunction(() => window.ready === true || (window.renderAt && window.ready === undefined), null, { timeout: 120000 });
const N = Math.round(dur * fps);
const t0 = Date.now();
for (let i = 0; i < N; i++) {
  const f = Math.round(start * fps) + i;
  const out = `${outDir}/f${String(i).padStart(4, '0')}.png`; if (fs.existsSync(out) && fs.statSync(out).size > 1000) continue;
  await page.evaluate(async t => { await window.renderAt(t); }, f / fps);
  page.setDefaultTimeout(0);
  await page.screenshot({ path: out, timeout: 0 });
  if (i % 30 === 0) process.stdout.write(`${i}/${N} `);
}
console.log(`\nok ${N} quadros em ${((Date.now() - t0) / 1000).toFixed(1)}s`);
await browser.close();
