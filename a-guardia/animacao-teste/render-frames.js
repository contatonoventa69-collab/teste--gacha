const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/cena01.html');
  const FPS = 30, N = 150;
  for (let f = 0; f < N; f++) {
    await p.evaluate(t => renderAt(t), f / FPS);
    await p.screenshot({ path: __dirname + `/frames/f${String(f).padStart(4, '0')}.png` });
  }
  console.log('frames', N, 'errors', errs);
  await b.close();
})();
