/* ================= the moments drawn in full =================
   walking and talking stay pixel art. a photo, or a moment worth looking at closely, opens as a drawing in a frame.
   CG: id -> [file, title, hours it fits, where it loads early [map, x], memory in the home album, what they say about it]
   always the two of them: without Febri beside her there is no photo. outside its hours the game's own camera is used */
const SORE = [14.5, 21.5], MALAM = [17.5, 5];
const CG = {
  rangkul: ['jogja-rangkul', 'Malioboro, berdua', SORE, null, 'malioboro', ['f=Deketan dikit.|z=Ini udah nempel.|f+Masih ada angin lewat.', 'z=Tanganmu di mana?|f=Di pundakmu.|z+Ya udah. Jangan dipindah.']],
  lucu: ['jogja-lucu', 'Gaya dua jari', SORE, null, 'malioboro', ['z=Matamu merem.|f=Kamu juga.|z+Berarti kompak.', 'f=Gayanya dua jari semua?|z=Empat. Tanganku dua.|f+Oh iya. Kamu curang.']],
  peluk: ['jogja-peluk', 'Malioboro, dipeluk', SORE, null, 'malioboro', ['n=Ibu yang motoin ikut senyum.|z~Kelamaan ga sih?|f+Fotonya udah dari tadi. Ini pelukannya yang belum.', 'z=Kakiku keangkat satu.|f+Kayak di film.|z~Itu refleks!']],
  cium: ['jogja-cium', 'Cium dikit', SORE, null, 'malioboro', ['z~Ini jangan dikirim ke Mamak.|f!Siapa juga yang mau ngirim?!|z+Nah. Aman.', 'f~..|z~..|n=Dua-duanya liat lampu jalan. Lampunya ga ngapa-ngapain.']],
  tugu: ['tugu-malam', 'Tugu, malam', MALAM, ['tuguj', 560], 'tugu', ['z=Emasnya nyala.|f=Kamu liat kamera dong.|z+Kamu aja ga liat kamera.', 'f=Tinggian mana, aku apa Tugu?|z=Tugu.|f=Aku apa kamu?|z~..Fotonya udah belum?']],
  tamansari: ['tamansari', 'Kolam Taman Sari', [5.5, 17.6], ['tamansr', 620], 'kolam', ['z=Yang di air senyumnya lebih lebar.|f+Yang di air ga kepanasan.']],
  batikc: ['batik-couple', 'Batik kembaran', null, ['bering', 430], 'batikb', ['f=Cerminnya jujur ga?|z=Jujur.|f+Berarti kita emang cocok.', 'z=Kita liat-liatan atau liat cermin?|f+Cermin. Di cermin ada kamu juga.']],
  yia: ['yia-ketemu', 'Ketemu di YIA', null, ['yia', 480], 'reuni'],
  becak: ['becak', 'Di atas becak', SORE, ['jogja', 1122]], andong: ['andong', 'Di atas andong', SORE, ['jogja', 1250]],
  gudeg: ['gudeg', 'Disuapin gudeg', MALAM, ['jogja', 985], 'gudeg'], jajan: ['jogja-jajan', 'Jajan berdua', SORE, ['angkrg', 420], 'angkring'], joss: ['angkringan', 'Kopi joss pertama', MALAM, ['angkrg', 860], 'joss'],
  batik: ['jogja-batik', 'Milih motif', SORE, ['jogja', 446]], bangku: ['jogja-bangku', 'Bangku Malioboro', SORE, ['jogja', 560]], warga: ['jogja-warga', 'Diajak ngobrol', SORE, ['jogja', 1250]],
  masangin: ['masangin', 'Merem, lurus', MALAM, ['alkid', 620], 'masangin'], mobkay: ['mobil-kayuh', 'Lampunya seribu', MALAM, ['alkid', 1310], 'mobkay'],
  kuda: ['kuda-pantai', 'Naik kuda', [14, 19], ['paris', 960], 'kuda'], senja: ['sunset-pantai', 'Parangtritis, 18.00', null, ['paris', 486], 'senjaj'],
  balkon: ['balkon-hotel', 'Jogja dari atas', [18, 5.3], ['hotelk', 472]], pamit: ['pamit-bandara', 'Janji kelingking', null, null, 'pisah'],
  nasigudeg: ['dekat-gudeg', 'Gudeg, dua porsi', null, ['jogja', 985]], kopijoss: ['dekat-kopijoss', 'Kopi joss', null, ['angkrg', 860]], oleh: ['dekat-oleholeh', 'Kembaran', null, ['jogja', 728]]
};
/* which drawing closes which activity, and which one comes with the plate */
const CG_A = { becak: 'becak', andong: 'andong', gudeg: 'gudeg', angkringan: 'jajan', joss: 'joss', batik: 'batik', masangin: 'masangin', mobkay: 'mobkay', kuda: 'kuda', senja: 'senja', oleh: 'oleh', tamansari: 'tamansari', coba: 'batikc' }, CG_M = { gudeg: 'nasigudeg', joss: 'kopijoss' }, CG_B = {}; /* CG_B: opens after something is bought */
const CG_X = { yia: 'Ratusan kilometer, terus tiba-tiba ga ada jaraknya.', warga: 'Baru turun, udah diajak cerita sama yang punya jalan.', bangku: 'Ga ngapa-ngapain. Lama. Enak.', balkon: 'Tehnya dua, lampunya ribuan.', pamit: 'Yang berikutnya jangan lama-lama. Udah janji.', nasigudeg: 'Yang satu pedes, yang satu buat "anak kecil".', kopijoss: 'Arangnya masuk ke punyaku duluan.' };
const kecilCG = id => `art/cg/t/${CG[id][0]}.webp`, lukis = s => typeof s === 'string' && s.startsWith('art/cg/'), pasJam = j => { if (!j) return true; const h = ((G.hour % 24) + 24) % 24; return j[0] <= j[1] ? h >= j[0] && h <= j[1] : h >= j[0] || h <= j[1]; };
const duaJ = () => withF() && (!G.jp || bdua() || !G.tunggu), cgBisa = id => !!CG[id] && duaJ() && pasJam(CG[id][2]) && (id !== 'batikc' || zila.outfit === 'batikz' && febri.baju === 'batikf');
const gambarCG = {}; function muatCG(id) { return gambarCG[id] ||= new Promise(r => { const i = new Image(), ok = () => r(i); i.onload = () => i.decode ? i.decode().then(ok, ok) : ok(); i.onerror = () => { delete gambarCG[id]; r(null); }; i.src = `art/cg/${CG[id][0]}.webp`; }); }
/* show one. false = it could not be loaded, so the caller falls back to the game's camera */
async function lihatCG(id, kilat, teks) {
  G.busy = true; box.hidden = true; zila.stop(); let i = null; const t = setTimeout(() => toast(kilat ? 'Bentar, fotonya dicetak..' : 'Bentar yaa..'), 700); i = await Promise.race([muatCG(id), wait(7000)]); clearTimeout(t); G.busy = true; if (!i) return false;
  const d = el('div', 'polaroid' + (kilat ? ' jepret' : '')), f = el('figure'), q = el('figcaption'), P = G.jp, x = teks || CG_X[id] || '', m = i.cloneNode(); m.alt = `${CG[id][1]}. Zila dan Febri.`; q.append(el('b', '', CG[id][1]), ...(x ? [el('span', '', x)] : []), el('small', '', `hari ke-${G.hd.hari} · ${jamK(G.hour)}`)); f.append(m, q); const b = closer('Simpan di album'); m.onclick = () => b.click(); d.append(f, b);
  if (kilat) { audio.click(); audio.tone(2100, audio.at(), .05, .05, 'square', .1, 900); } else audio.chime(); const p = panel(d, 'dim cg'); b.focus({ preventScroll: true }); await p; G.busy = true; if (P) (P.cg ||= {})[id] = 1; const k = CG[id][4]; if (k && (G.hd.album[k] || P)) fotoA[k] = kecilCG(id); simpanF(); return true;
}
function simpanF() { try { localStorage.setItem(KUNCI_F, JSON.stringify(fotoA)); } catch { } }
/* the drawing that belongs to an activity, once a trip. gives back the key of the picture for the album */
async function momenCG(k) { const id = CG_A[k], P = G.jp; if (!id || !P || P.cg?.[id] || !cgBisa(id) || !await lihatCG(id, false, ACARA[k]?.[2])) return; const f = `~j${(G.hd.trip | 0) + 1}_${k}`; fotoA[f] = kecilCG(id); simpanF(); return f; }
/* a moment that is not on the list of activities still gets its page */
async function sekaliCG(id, teks) { const P = G.jp; if (!P || P.cg?.[id] || !cgBisa(id) || !await lihatCG(id, false, teks)) return false; const f = `~j${(G.hd.trip | 0) + 1}_${id}`; fotoA[f] = kecilCG(id); (G.hd.jurnal ||= []).push({ k: P.t, n: (G.hd.trip | 0) + 1, h: G.hd.hari, j: +G.hour.toFixed(2), t: CG[id][1], x: teks || CG_X[id] || '', f, b: 1 }); rapiJ(); simpanF(); store(); return true; }
async function poseCG(L) {
  const d = el('div', 'card pose'), g = el('div', 'gaya'), N = { rangkul: 'Rangkulan', lucu: 'Gaya dua jari', peluk: 'Peluk', cium: 'Cium dikit' }; L.forEach((id, i) => { const b = el('button'), m = el('img'); ambilKecil(kecilCG(id)).then(u => m.src = u); m.alt = ''; const siap = cgBisa(id), nm = N[id.replace(/^[sp](?=rangkul|lucu|peluk|cium)/, '')]; b.append(m, el('span', '', siap ? nm : nm + ' · nanti sore')); b.disabled = !siap; b.onclick = () => { audio.chime(); muatCG(id); closeP?.(i); }; g.append(b); });
  const a = el('button', 'main', 'Gaya bebas'); a.onclick = () => { audio.blip(); closeP?.(-1); }; d.append(el('h2', '', 'Gayanya gimana?'), g, a); const r = await panel(d, 'dim'); G.busy = true; return r >= 0 ? L[r] : null;
}
/* which drawing fits a photo taken here and now */
async function pilihCG(id) {
  if (!G.jp || !duaJ()) return null; const k = id || { jogja: 'malioboro', tuguj: 'tugu' }[map.id]; if (KOTA_P[map.id] === 'sabang' && (k === 'km0' || map.id === 'kmnol' && Math.abs(zila.x - 620) < 170)) return cgBisa('skmnol') ? 'skmnol' : null; if (KOTA_P[map.id] === 'sabang') return ['iboih', 'tigas', 'hutans', 'rubiah'].includes(map.id) && cgBisa('srangkul') && !G.renang && !['penyu'].includes(k) ? poseCG(zila.outfit === 'pantaiz' && febri.baju === 'pantaif' ? ['prangkul', 'plucu', 'ppeluk'] : ['srangkul', 'slucu', 'speluk', 'scium']) : null;
  if (k === 'tugu' && cgBisa('tugu')) { muatCG('tugu'); return 'tugu'; } if (k === 'malioboro' && cgBisa('rangkul')) return poseCG(['rangkul', 'lucu', 'peluk', 'cium']); if (k === 'tugu' && cgBisa('rangkul')) return poseCG(['rangkul', 'lucu']);
  return k === 'kolam' && cgBisa('tamansari') ? 'tamansari' : k === 'batikc' && cgBisa('batikc') ? 'batikc' : null;
}
/* no photo without him. if he was told to wait somewhere, call him over first */
async function ajakF(kata) {
  if (bdua()) return true; if (!G.jp?.sama) { await drama(kata ? kata[0] : 'z=Fotonya nanti aja. Nunggu dia.'); return false; }
  await ceritaJ(kata ? kata.at(-1) : next('ajk', ['z=Fotonya kurang satu orang.', 'z=Foto sendiri? Ga mau. Harus berdua.'])); if (await menu('Febri lagi nunggu', ['Panggil Febri ke sini'], 'Nanti aja') < 0) return false; G.busy = true;
  await ceritaJ(next('ajk2', ['z!Sayangggg! Sini!|f+Iyaa, aku lari.', 'z=Kamu di mana? Sini dong.|f+Dari tadi nunggu dipanggil.'])); if (here(febri)) { if (febri.plane !== undefined) { const [x, y] = near(febri.x + 6, febri.y + 16); Object.assign(febri, { x, y, pose: 'idle', plane: undefined, lift: 0 }); } await Promise.race([febri.go(...near(zila.x + 34, zila.y + 4)), wait(5000)]); } else { await hitamkan(1); const [x, y] = near(zila.x + 34, zila.y + 4); Object.assign(febri, { vis: true, map: map.id, x, y, pose: 'idle', plane: undefined, lift: 0 }); febri.stop(); G.fading = false; await wait(400); }
  febri.follow = true; febri.hold = false; G.tunggu = 0; G.busy = true; return true;
}
/* the light is the other half of a photo: wait for it, or take it now */
async function tungguCahaya(jam, awal, apa) { const h = G.hour % 24; if (h < awal || h >= jam - .4 || !bdua()) return true; const r = await menu('Cahayanya masih siang', [`Tunggu ${apa}, sambil jajan`, 'Foto sekarang aja'], 'Ga jadi'); G.busy = true; if (r < 0) return false; if (!r) { await hitamkan(2); majuJam(jam - h); butuh('kenyang', 6); store(); G.fading = false; await wait(500); } return true; }
/* open a drawing from the album at full size */
function besarCG(src, j, x) { const d = el('button', 'besar'), m = el('img'); m.src = src.replace('/t/', '/'); m.alt = j; d.setAttribute('aria-label', `${j}. Tutup`); d.append(m, el('span', '', x ? `${j} · ${x}` : j)); d.onclick = () => { audio.blip(); d.remove(); }; $('panel').append(d); d.focus({ preventScroll: true }); audio.chime(); }
/* small drawings live eight on a sheet (kecil.py); an album cuts out the ones it shows. one that is not on a sheet shows the full drawing */
const KECIL = @@KECIL@@, potonganK = {}, lembarK = {};
function ambilKecil(src) { return potonganK[src] ||= (async () => { const n = KECIL.indexOf(src.split('/').pop().replace('.webp', '')), besar = src.replace('/t/', '/'); if (n < 0) return besar; try { const k = n >> 3, im = await (lembarK[k] ||= new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = `art/cg/k${k}.webp`; })), c = el('canvas'); c.width = 420; c.height = 280; c.getContext('2d').drawImage(im, n % 4 * 420, (n >> 2 & 1) * 280, 420, 280, 0, 0, 420, 280); const b = await new Promise(r => c.toBlob(r, 'image/webp', .9)); return b ? URL.createObjectURL(b) : besar; } catch { delete lembarK[n >> 3]; delete potonganK[src]; return besar; } })(); }
function kartuCG(src, j, x) { const i = el('img'); i.alt = x ? `${j}: ${x}` : j; if (!lukis(src)) { i.src = src; i.loading = 'lazy'; return i; } ambilKecil(src).then(u => i.src = u); const b = el('button', 'lbr'); b.setAttribute('aria-label', `Liat besar: ${j}`); b.append(i); b.onclick = () => besarCG(src, j, x); return b; }
/* fetch what is close by, so the picture is ready when the moment is */
let cgT = 0; function siapCG(dt) { if (!G.jp || (cgT -= dt) > 0) return; cgT = 1.2; if (navigator.connection?.saveData) return; for (const id in CG) { const d = CG[id][3]; if (d && d[0] === map.id && !gambarCG[id] && !G.jp.cg?.[id] && Math.abs(zila.x - d[1]) < 190 && pasJam(CG[id][2])) { muatCG(id); return; } } }
{ const s = SPOTS.jogja.find(s => s.id === 'bangku'), f = s.f; s.f = async () => { const r = await f(); if (await sekaliCG('bangku')) return endTalk(); return r; }; const k = CHAT.karso; CHAT.karso = async () => { if (map.id === 'jogja') await sekaliCG('warga'); return k(); }; const b = SPOTS.hotelk.find(s => s.id === 'balkon'), g = b.f; b.f = async () => { const r = await g(); if (await sekaliCG('balkon')) return endTalk(); return r; }; }
