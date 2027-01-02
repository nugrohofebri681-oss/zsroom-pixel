// the drawing cannot be fetched -> the game's own camera; an old journal still opens; keyboard works. node cgputus.js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 900, height: 600 } }); let er = 0, putus = true;
  p.on('pageerror', e => { er++; console.log('ERR', e.stack); });
  await p.route(u => u.pathname.startsWith('/art/cg/') && !/\/k\d+\.webp/.test(u.pathname), r => putus ? r.abort() : r.continue());
  await p.goto('http://localhost:8123/'); await p.waitForSelector('#start', { state: 'visible', timeout: 50000 }); await p.click('#start'); await p.waitForTimeout(700);
  const siap = jp => p.evaluate(async jp => {
    const Z = __zs, R = Z.R, f = R.frame.bind(R); if (!window.__p) { window.__p = 1; let n = 0; R.frame = S => { if (Z.G.jepret || n++ % 20 === 0) f(S); }; }
    Z.G.hujan = false; Z.G.hour = Z.G.target = 19; Z.G.jp = jp ? { t: 'jogja', arah: 'pergi', f: 'sana', di: 'YIA', ke: 'YIA', moda: 'mobil', sama: true, koper: ['#maroon'], done: {}, kop: null, hotel: { no: '207' }, mob: 'jogja', hari: 1 } : null;
    Object.assign(Z.febri, { vis: true, map: Z.map.id, follow: true }); Z.go(jp ? 'tuguj' : 'pantai', jp ? 560 : 1000, jp ? 196 : 170, 0);
  }, jp);
  const main = (pakai, lihat) => p.evaluate(async ([k, lihat]) => {
    const Z = __zs, $ = i => document.getElementById(i), zz = t => new Promise(r => setTimeout(r, t)), L = [], t0 = performance.now(); let d = 0;
    if (k === 'foto') Z.fotoBareng(); else Z.use(Z.SPOT.find(s => s.id === k)); await zz(150);
    for (;;) { if (performance.now() - t0 > 30000) return 'MACET'; if (!$('panel').hidden) { d = 0; if ($('panel').querySelector('.polaroid')) { L.push('ILUSTRASI'); if (lihat) return 'polaroid'; } const B = [...$('panel').querySelectorAll('button')]; (B.find(b => /Foto/.test(b.textContent)) || B.at(-1)).click(); } else if (!$('talk').hidden) { d = 0; $('talk').click(); } else if (!Z.G.busy && !Z.zila.moving && !Z.zila.way.length && !Z.G.fading && ++d > 9) break; await zz(50); }
    const J = Z.G.hd.jurnal || [], F = Z.fotoA(), a = Object.keys(F).filter(k => k[0] === '@').at(-1); return [L.join() || 'kamera game', 'foto ' + String(F[a]).slice(0, 22), 'jurnal ' + J.length].join(' | ');
  }, [pakai, !!lihat]);
  const tiba = m => p.waitForFunction(m => __zs.map.id === m && !__zs.G.busy, m, { timeout: 20000 });
  await siap(true); await p.waitForTimeout(400); await tiba('tuguj'); console.log('jaringan putus:', await main('tugu'));
  putus = false; console.log('nyambung lagi:', await main('tugu', true)); await p.waitForTimeout(900); await p.keyboard.press('Enter'); await p.waitForTimeout(300); console.log('Enter menutup:', await p.evaluate(() => document.getElementById('panel').hidden)); await p.evaluate(async () => { for (let i = 0; i < 60 && __zs.G.busy; i++) { document.getElementById('talk').click(); await new Promise(r => setTimeout(r, 60)); } });
  await siap(false); await p.waitForTimeout(400); await tiba('pantai'); console.log('di Lhokseumawe:', await main('foto'));
  await p.evaluate(() => { __zs.G.hd.jurnal = [{ k: 'jogja', n: 1, h: 2, j: 9, t: 'Lama sendiri', x: 'Catatan lama tanpa foto.', f: null, b: 0 }, { k: 'jogja', n: 1, h: 2, j: 10, t: 'Lama berdua', x: 'Foto lama hilang.', f: '~hilang', b: 1 }]; __zs.albumJ(); }); await p.waitForTimeout(400); console.log('album lama:', await p.evaluate(() => [...document.querySelectorAll('#panel figure')].map(f => f.className + ':' + f.textContent).join(' | '))); await p.screenshot({ path: 'out/cg_lama.png' });
  console.log('errors', er); await b.close();
})();
