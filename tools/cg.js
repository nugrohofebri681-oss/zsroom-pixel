// do the real activities with Febri there (or not) and see which drawing opens. node cg.js <desk|port|land> <list or -> [sendiri|tunggu]
const { chromium } = require('playwright'), [, , mode, pilih = '-', cara = ''] = process.argv;
// id: [map, x, y, hour, what to do, buttons to prefer]
const KERJA = {
  malioboro: ['jogja', 842, 176, 16.5, 's:malioboro', ['Panggil', 'Foto', 'Cium']],
  siang: ['jogja', 842, 176, 11, 's:malioboro', ['sambil jajan', 'Foto', 'Rangkul']],
  pagi: ['jogja', 842, 176, 11, 's:malioboro', ['sekarang aja', 'Foto']],
  bangku: ['jogja', 560, 176, 17, 's:bangku', ['Udah', 'Berdiri']],
  gudeg: ['jogja', 985, 176, 19, 'c:ning', ['Makan gudeg', 'Pesan']],
  batik: ['jogja', 446, 120, 16, 'k:batik', []],
  andong: ['jogja', 1250, 176, 17, 's:andong', ['Tugu']],
  tugu: ['tuguj', 560, 196, 12, 's:tugu', ['Panggil', 'lampunya', 'Foto']],
  tugu2: ['tuguj', 560, 196, 17, 'foto', ['Gaya dua']],
  angkring: ['angkrg', 420, 176, 19, 's:angkringan', ['Pesan', 'Duduk', 'Makan']],
  joss: ['angkrg', 860, 160, 20, 'c:yem', ['Minum kopi', 'Pesan']],
  taman: ['tamansr', 620, 226, 10, 's:kolam', ['Panggil', 'Foto']],
  tamanmalam: ['tamansr', 620, 226, 20, 's:kolam', ['Foto']],
  batikc: ['bering', 430, 120, 12, 'pas', ['dua-duanya', 'Foto dulu', 'Balikin']],
  balkon: ['hotelk', 472, 90, 20, 's:balkon', []],
  senja: ['paris', 486, 160, 17.4, 's:tikar', ['Tunggu']],
  masangin: ['alkid', 620, 176, 20, 'k:masangin', []],
  mobkay: ['alkid', 1310, 220, 20, 'k:mobkay', []],
  kuda: ['paris', 960, 214, 16, 'k:kuda', []],
  becak: ['jogja', 1122, 176, 17, 's:becak', ['Taman Sari']],
  oleh: ['jogja', 728, 120, 16, 'k:oleh', []],
  sumur: ['sumur', 260, 236, 12, 's:tangga', ['Foto']],
  puncak: ['hutans', 1146, 130, 10, 's:dek', []],
  ombak: ['tigas', 300, 120, 10, 's:kejar', []],
  kelapa: ['hutans', 1446, 170, 10, 'c:cutwa', ['Makan di sini', 'Minum', 'Beli', 'Pesan', 'Iya', 'Boleh']],
  huruf: ['tigas', 1000, 170, 10, 's:huruf', ['Panggil', 'Foto', 'Rangkul']]
};
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const o = { desk: { viewport: { width: 1100, height: 680 } }, port: { viewport: { width: 390, height: 780 }, hasTouch: true, isMobile: true }, land: { viewport: { width: 800, height: 370 }, hasTouch: true, isMobile: true } }[mode];
  const p = await (await b.newContext(o)).newPage(); let er = 0;
  p.on('pageerror', e => { er++; console.log('ERR', e.stack); });
  p.on('response', r => r.status() > 399 && console.log('HTTP', r.status(), r.url()));
  await p.goto('http://localhost:8123/'); await p.waitForSelector('#start', { state: 'visible', timeout: 50000 }); await p.click('#start'); await p.waitForTimeout(700);
  await p.evaluate(() => {
    const Z = __zs, R = Z.R, f = R.frame.bind(R); window.__n = 0;
    R.frame = S => { if (Z.G.jepret || window.__n++ % 20 === 0) f(S); };
    Z.G.uang = 9e6; Z.G.hujan = false; const seen = window.__cg = [], $ = i => document.getElementById(i), zz = t => new Promise(r => setTimeout(r, t));
    window.__main = async (mau, batas) => {
      const t0 = performance.now(), klik = {}; let d = 0;
      for (;;) {
        if (performance.now() - t0 > batas) return 'MACET ' + ($('panel').hidden ? $('line').textContent : $('panel').innerText.slice(0, 90));
        if (Z.F) { $('fskip').click(); d = 0; } else if (!$('panel').hidden) {
          d = 0; const q = $('panel').querySelector('.polaroid');
          if (q) { const im = q.querySelector('img'), r = q.getBoundingClientRect(); seen.push(im.src.split('/').pop() + ' ' + im.naturalWidth + ' "' + q.querySelector('figcaption').innerText.split('\n').join(' / ') + '" ' + [r.width, r.height, r.left, r.top].map(Math.round)); window.__poto = 1; while (window.__poto) await zz(30); }
          const B = [...$('panel').querySelectorAll('button')].filter(e => e.offsetParent && !e.disabled), c = mau.map(m => B.find(b => new RegExp(m).test(b.textContent) && (klik[b.textContent] || 0) < 2)).find(Boolean) || B.at(-1);
          klik[c.textContent] = (klik[c.textContent] || 0) + 1; if ($('panel').querySelector('.gaya')) await zz(700); c.click(); await zz(120);
        } else if (!$('talk').hidden) { d = 0; $('talk').click(); } else if (!Z.G.busy && !Z.G.fading && !Z.zila.moving && ++d > 7) return 'ok';
        await zz(40);
      }
    };
  });
  for (const k of pilih === '-' ? Object.keys(KERJA) : pilih.split(',')) {
    const [m, x, y, h, t, mau] = KERJA[k], t0 = Date.now();
    await p.evaluate(([m, x, y, h, c]) => {
      const Z = __zs; const S_ = ['hutans', 'tigas', 'iboih', 'baloh', 'kmnol'].includes(m); Z.G.jp = { t: S_ ? 'sabang' : 'jogja', arah: 'pergi', f: 'sana', di: S_ ? 'BTJ' : 'YIA', ke: S_ ? 'BTJ' : 'YIA', moda: 'mobil', sama: c !== 'sendiri', koper: ['#maroon'], done: {}, kop: null, hotel: { no: '207' }, mob: 'jogja', hari: 1 };
      Object.assign(Z.febri, { vis: c !== 'sendiri', map: Z.map.id, follow: c !== 'tunggu', plane: undefined, lift: 0, pose: 'idle' }); Object.assign(Z.zila, { plane: undefined, lift: 0, pose: 'idle' });
      Z.G.hour = Z.G.target = h; window.__cg.length = 0; Z.go(m, x, y, 0);
    }, [m, x, y, h, cara]);
    await p.waitForTimeout(500); await p.waitForFunction(m => __zs.map.id === m && !__zs.G.busy, m, { timeout: 20000 });
    await p.evaluate(([t, mau, c]) => {
      const Z = __zs, F = Z.febri, [fx, fy] = Z.near(Z.zila.x + 60, Z.zila.y + 6);
      if (c !== 'sendiri') Object.assign(F, { vis: true, map: Z.map.id, x: fx, y: fy, follow: c !== 'tunggu' }); else F.vis = false;
      if (c === 'tunggu') Z.G.tunggu = 1; window.__r = null;
      (async () => {
        const [a, id] = t.split(':');
        if (a === 'foto') Z.fotoBareng(); else if (a === 'pas') Z.pasJ(); else if (a === 'k') Z.capaiJ(id); else if (a === 'c') Z.CHAT[id](); else { const s = Z.SPOT.find(q => q.id === id); if (!s) { window.__r = 'ga ada: ' + Z.SPOT.map(q => q.id); return; } Z.use(s); }
        await new Promise(r => setTimeout(r, 120)); window.__r = await __main(mau, 40000);
      })();
    }, [t, mau, cara]);
    for (;;) {
      const s = await p.evaluate(() => [window.__poto, window.__r]);
      if (s[0]) { await p.waitForTimeout(950); await p.screenshot({ path: `out/cg_${mode}_${k}.png` }); await p.evaluate(() => { window.__poto = 0; }); } else if (s[1]) {
        const q = await p.evaluate(() => [window.__cg.join(' ; ') || '(tanpa ilustrasi)', JSON.stringify((__zs.G.hd.jurnal || []).slice(-2).map(l => [l.t, l.f, l.b])), __zs.G.hour.toFixed(1)]);
        console.log(k, ((Date.now() - t0) / 1000).toFixed(0) + 's', s[1], q[0], q[1], 'jam', q[2]); break;
      }
      if (!globalThis.gy && await p.$('.gaya')) { globalThis.gy = 1; await p.screenshot({ path: `out/cg_${mode}_gaya.png` }); }
      await p.waitForTimeout(60);
    }
  }
  await p.evaluate(() => { __zs.albumJ(); }); await p.waitForTimeout(700); await p.screenshot({ path: `out/cg_${mode}_album.png` });
  const br = await p.$$('#panel .lbr'); if (br.length) { await br[0].click(); await p.waitForTimeout(900); await p.screenshot({ path: `out/cg_${mode}_besar.png` }); await p.click('.besar'); }
  console.log('bisa dibesarkan', br.length, 'sisa .besar', await p.$$eval('.besar', e => e.length), 'errors', er); await b.close();
})();
