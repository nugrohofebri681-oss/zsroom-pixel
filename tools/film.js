// look at every kind of film scene: node film.js WxH name hour  -> out/f_<name>_<i>.png
const { chromium } = require('playwright'), [, , wh, name, jam = 10] = process.argv, [W, H] = wh.split('x').map(Number);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: W, height: H } }); p.on('pageerror', e => console.log('ERR', e.stack)); p.on('console', e => e.type() === 'error' && console.log('CON', e.text()));
  await p.goto('http://localhost:8123/'); await p.waitForSelector('#start', { state: 'visible', timeout: 50000 }); await p.click('#start'); await p.waitForTimeout(950);
  const S = [{ j: 'darat', bio: 'aceh', judul: 'Lhokseumawe → Bandara' }, { j: 'darat', bio: 'gunung', mob: 'jeep' }, { j: 'dmobil', bio: 'jawa', siapa: ['zila', 'febri'], kata: 'z+Halo.' }, { j: 'dpesawat', luar: 'awan', siapa: ['zila', null], kata: 'p+Selamat datang.', p: 'vina' }, { j: 'lepas', pes: 'atr', bio: 'aceh' }, { j: 'terbang', pes: 'jet' }, { j: 'peta', rute: ['LSW', 'KNO', 'YIA'], a: .5, b: 1 }, { j: 'mendarat', pes: 'jet', bio: 'jawa' }, { j: 'kereta', bio: 'jawa' }, { j: 'dkereta', bio: 'jawa', siapa: ['zila', 'febri'] }, { j: 'kapal' }, { j: 'darat', bio: 'kota' }];
  for (let i = 0; i < S.length; i++) { await p.evaluate(([s, h]) => { __zs.G.hour = __zs.G.target = +h; __zs.film([{ ...s, d: 4 }]); }, [S[i], jam]); await p.waitForFunction(() => __zs.F?.s?.t > 2.9, 0, { timeout: 20000 }); await p.screenshot({ path: `/home/user/zsroom-pixel/out/f_${name}_${i}.png` }); await p.evaluate(() => document.getElementById('fskip').click()); await p.waitForFunction(() => !__zs.F, 0, { timeout: 9000 }); }
  await b.close();
})();
