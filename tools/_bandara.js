/* ================= away from home: the two airports, YIA, and Yogyakarta =================
   every place is one row here; the journey itself (phone, suitcase, films, meeting) lives in _perjalanan.js and never names a place */
const DD_J = { lsw: @@WLSW@@, lswin: @@WLSWIN@@, lswap: @@WLSWAP@@, sub: @@WSUB@@, subin: @@WSUBIN@@, subar: @@WSUBAR@@, yia: @@WYIA@@, jogja: @@WJOGJA@@ };
const jalanL = xs => xs.map(x => [x, 194, 122, 200, 3.1, 2.0, .95, 3]), pintuL = (xs, c = [1.0, .84, .6]) => xs.map(([x, y, z, r]) => [x, y, z, r || 130, ...c, 2]);
const LUAR_J = { /* id: width, where you stand first, lamps */
  lsw: [1240, [480, 92, 0], [...jalanL([206, 866, 1012]), ...pintuL([[480, 92, 62], [612, 92, 62, 150], [744, 92, 62], [350, 92, 62], [900, 92, 62]]), [96, 96, 46, 110, 1.2, .8, .42, 2]]],
  lswap: [980, [66, 92, 0], [...pintuL([[66, 84, 60, 120], [173, 84, 60, 120], [300, 84, 60, 120]]), [420, 200, 70, 190, 1.5, 1.4, 1.2, 3], [640, 210, 80, 220, 1.5, 1.4, 1.2, 3], [840, 200, 80, 200, 1.5, 1.4, 1.2, 3]], { sepi: true, y0: 62 }],
  sub: [1640, [960, 92, 0], [...jalanL([66, 366, 908, 1196, 1470]), ...pintuL([[270, 92, 66, 150], [420, 92, 66, 130], [560, 92, 66, 150], [740, 92, 66, 140], [960, 92, 66, 150], [1100, 92, 66, 130]]), [1380, 110, 54, 130, 1.3, .84, .4, 2]]],
  jogja: [2000, [366, 92, 0], [...jalanL([80, 330, 620, 880, 1200, 1410, 1680, 1900]), ...pintuL([[150, 130, 60, 150], [366, 92, 56, 140], [598, 92, 56, 130], [741, 92, 56, 130], [880, 92, 56, 130], [1515, 110, 64, 190]], [1.25, .84, .42]), [1105, 120, 40, 130, 1.5, .95, .42, 2], [1262, 124, 38, 130, 1.6, .95, .4, 2], [1837, 130, 50, 190, .7, .9, .55, 3]]]
}, DALAM_J = { /* id: width, depth, first stand, light, lamp columns, glass */
  lswin: [1000, 244, [110, 200, 4], [.44, .39, .31], 6, [566, 690, 22, 86]], subin: [1500, 280, [230, 240, 4], [.37, .40, .43], 8, [1078, 1420, 12, 100]], subar: [900, 270, [61, 60, 0], [.38, .40, .42], 5], yia: [1180, 270, [57, 60, 0], [.43, .39, .33], 6, [1066, 1112, 12, 92]]
};
Object.assign(NAMA_R, { lsw: 'Bandara Malikussaleh', lswin: 'terminal Malikussaleh', lswap: 'apron Malikussaleh', sub: 'Bandara Juanda', subin: 'keberangkatan Juanda', subar: 'kedatangan Juanda', yia: 'bandara YIA', jogja: 'Yogyakarta' });
Object.assign(KESAN_R, { lsw: 'Kecil, tapi ini pintu ke mana-mana', lswin: 'Dingin. Bau kopi sama bau koper', lswap: 'Anginnya kenceng kalii. Pesawatnya dekat!', sub: 'Ya ampun gede kali. Atapnya kayak pendapa', subin: 'Jauh juga jalan ke gate-nya', subar: 'Jawa. Aku beneran udah di Jawa', yia: 'Langit-langitnya ada motif batiknya!', jogja: 'Jogjaaa. Pelan-pelan, ga ada yang dikejar' });
for (const id in LUAR_J) { const [W, p, L, o] = LUAR_J[id]; MAPS[id] = { tex: id, out: true, OX: 20, OY: 246, cw: (W + 40) * 2, ch: 1196, W, D: 340, zs: 255, hsz: [W + 40, 380], hof: [20, 20], win: [0, 1, 0, 1, 0, 1, 0, 1], split: 1e4, x0: 14, x1: W - 14, y0: 70, y1: 310, anchor: .82, ride: [208, 298], lane: [232, 274], WALL: DD_J[id], LAMPS: L, ...o }; AWAL_R[id] = p; KAKI[id] = 176; }
for (const id in DALAM_J) {
  const [W, D, p, c, n, w] = DALAM_J[id], L = []; for (const y of [56, D - 54]) for (let i = 0; i < n; i++) L.push([W * (i + .5) / n, y, 106, 250, ...c.map(v => v * 1.2), 10]);
  MAPS[id] = { tex: id, OX: 20, OY: 136, cw: (W + 40) * 2, ch: (D + 152) * 2, W, D, zs: 127.5, hsz: [W + 40, D + 14], hof: [20, 0], win: w ? [...w, ...w] : [0, 1, 0, 1, 0, 1, 0, 1], split: 1e4, x0: 9, x1: W - 9, y0: 14, y1: D - 6, anchor: .64, env: 11, dim: .86, grp: [0, .7, .8, .7, .6, .5, 1, 1], door: [p[0], D - 4], WALL: DD_J[id], LAMPS: L }; AWAL_R[id] = p;
}
const ORANG_J = { lsw: ['cutwa'], lswin: ['rina', 'tomo', 'vina', 'cutwa'], lswap: ['vina'], sub: ['tomo'], subin: ['arga', 'tomo', 'gilang', 'vina'], subar: ['tomo'], yia: ['arga', 'tomo', 'vina', 'sekar'], jogja: ['sekar', 'ning', 'pakno'] };
for (const id in DD_J) { kisi(id); LANJUT_R[id] = 'Lanjut di ' + NAMA_R[id]; GBR_R[id] = [id, id + '_g', id + '_e', id + '_h', 'portrait_j', 'koper', 'koper_g', 'film_lapis', 'film_benda', 'film_kabin', ...(MAPS[id].out ? ['lalin', 'lalin_g', 'motorku', 'motorku_g', 'payung', 'payung_g'] : []), ...ORANG_J[id].flatMap(k => [k, k + '_g'])]; }
const JAUH = id => id in DD_J, TETANGGA_J = { lsw: ['lswin', 'jalan'], lswin: ['lsw', 'lswap'], lswap: ['lswin'], sub: ['subin', 'subar'], subin: ['sub'], subar: ['sub'], yia: ['jogja'], jogja: ['yia'] };
