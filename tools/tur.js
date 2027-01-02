// many views in one browser: node tur.js WxH name map,hour,x,y[,js] map,hour,x,y ...  -> out/t_<name>.png (contact sheet pieces t_<name>_i.png)
const { chromium } = require('playwright'), [, , wh, name, ...L] = process.argv, [W, H] = wh.split('x').map(Number);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: W, height: H } }); p.on('pageerror', e => console.log('ERR', e.stack)); p.on('console', e => e.type() === 'error' && console.log('CON', e.text()));
  await p.goto('http://localhost:8123/'); await p.waitForSelector('#start', { state: 'visible', timeout: 50000 }); await p.click('#start'); await p.waitForTimeout(950);
  await p.evaluate(() => { const R = __zs.R, f = R.frame.bind(R); window.__draw = 0; R.frame = S => { if (__draw > 0) { f(S); __draw--; } }; });
  for (let i = 0; i < L.length; i++) { const [m, h, x, y, js = ''] = L[i].split(/,(?=(?:[^"]*"[^"]*")*[^"]*$)/); await p.evaluate(([m, h, x, y]) => { __zs.G.hour = __zs.G.target = +h; __zs.G.lamps = h > 18 || h < 6; __zs.G.seen['m_' + m] = 1; __zs.go(m, +x, +y, 0); }, [m, h, x, y]); await p.waitForTimeout(400); await p.waitForFunction(m => __zs.map.id === m && !__zs.G.busy && __zs.G.dark < .02, m, { timeout: 30000 }); await p.evaluate(js => { __zs.G.think = null; eval(js.replace(/^"|"$/g, '')); __zs.G.snap = true; __draw = 2; }, js); await p.waitForTimeout(700); await p.waitForFunction(() => __draw === 0, 0, { timeout: 15000 }); await p.screenshot({ path: `/home/user/zsroom-pixel/out/t_${name}_${i}.png` }); }
  await b.close();
})();
