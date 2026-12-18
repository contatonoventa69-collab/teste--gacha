const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  await p.goto('http://127.0.0.1:9123/', { waitUntil: 'networkidle' }); await p.waitForTimeout(4000);
  const bt = p.locator('button').filter({ hasText: /^\s*render\s*$/i }); console.log('botoes', await bt.count()); await bt.first().click(); await p.waitForTimeout(3000); await p.screenshot({ path: '/tmp/claude-0/mc_click.png' });
  for (let i = 0; i < 120; i++) { await p.waitForTimeout(2000); const n = fs.existsSync('output') ? fs.readdirSync('output', { recursive: true }).filter(f => String(f).endsWith('.png')).length : 0; process.stdout.write(n + ' '); if (n >= 150) { await p.waitForTimeout(3000); break; } }
  await b.close();
})();
