const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('http://127.0.0.1:9123/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(4000);
  const btns = await p.$$eval('button, [role=button]', els => els.map(e => (e.innerText || e.title || e.getAttribute('aria-label') || '').trim()).filter(Boolean));
  console.log(JSON.stringify(btns).slice(0, 1500));
  await p.screenshot({ path: '/tmp/claude-0/mc_ui.png' });
  await b.close();
})();
