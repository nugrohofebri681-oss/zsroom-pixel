// does Escape really close a menu and a drawing? node esc.js
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 900, height: 600 } }); await p.goto('http://localhost:8123/'); await p.waitForSelector('#start', { state: 'visible', timeout: 50000 }); await p.click('#start'); await p.waitForTimeout(900);
  const tutup = () => p.evaluate(() => document.getElementById('panel').hidden); await p.evaluate(() => { const R = __zs.R, f = R.frame.bind(R); let n = 0; R.frame = S => { if (n++ % 20 === 0) f(S); }; });
  await p.click('#akt'); await p.waitForTimeout(700); const a = await tutup(); await p.keyboard.press('Escape'); await p.waitForTimeout(900); console.log('menu terbuka', !a, 'Escape menutup', await tutup());
  await p.evaluate(() => { __zs.fotoBareng; __zs.lihatCG('gudeg', false); }); await p.waitForSelector('.polaroid'); await p.waitForTimeout(600); await p.keyboard.press('Escape'); await p.waitForTimeout(500); console.log('Escape menutup ilustrasi', await tutup()); await b.close(); })();
