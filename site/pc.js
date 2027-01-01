'use strict';
/* Zila's laptop: a small desktop that opens the copied letters in a frame. */
const PC = {
  apps: [
    ['tahun-baru-2027', 'Surat Tahun Baru', 'to my favorite person ♡'], ['sayang-os', 'SAYANG OS', 'games · buka kalau · memories'], ['for-you-on-the-heavy-days', 'LETTERS', 'for the heavy days'],
    ['special-delivery', 'SPECIAL DELIVERY', 'a tiny surprise'], ['aku-ada-di-sini', 'AKU ADA DI SINI', 'a letter, just for you'], ['a-random-note-for-you', 'A RANDOM NOTE', 'a little note for Zila'],
    ['dengan-pace-kamu-sendiri', 'Pace Kamu Sendiri', 'semangat & big hug'], ['sepagi-ini-aku-sayang-kamu', 'Surat Pagi', 'sepagi ini, aku sudah sayang kamu'], ['kangen-dari-febri', 'Kangen dari Febri', 'surat kangen · bahasa Aceh'],
    ['dear-zila', 'Dear Zila', 'you are allowed to just be'], ['good-morning-sayang', 'Good Morning', 'surat pagi · sunrise'], ['sayang-os', 'GAME CENTER', 'inside SAYANG OS'],
    ['', 'ARCHIVE', 'masih kosong', 'archive masih punya banyak ruang buat kejutan berikutnya 👀'], ['', 'DO_NOT_OPEN.txt', 'definitely suspicious', 'nice try 😭 file ini pura-pura rahasia.']],
  /* ui: { el, icons, view, clock, toast, blip, hush, seen, see, close } */
  build(ui) {
    const { el } = ui, pc = el('section', 'pc'), bar = el('header'), title = el('b', '', '♡ ZILA-PC'), clock = el('span', 'jam', ui.clock), back = el('button', '', 'Desktop'), out = el('button', '', 'Tutup'), body = el('div', 'layar'); pc.setAttribute('aria-label', 'Laptop Zila');
    bar.append(title, clock, back, out); pc.append(bar, body); let frame = null, late = 0;
    const desktop = () => {
      clearTimeout(late); frame = null; ui.hush(false); back.hidden = true; title.textContent = '♡ ZILA-PC'; const g = el('div', 'ikon'); body.replaceChildren();
      if (ui.view) { const w = el('canvas', 'wall'); w.width = ui.view.width; w.height = ui.view.height; w.getContext('2d').drawImage(ui.view, 0, 0); body.append(w); }
      PC.apps.forEach(([file, name, note, msg], i) => { const b = el('button'), c = el('canvas'); c.width = c.height = 32; c.getContext('2d').drawImage(ui.icons, i * 32, 0, 32, 32, 0, 0, 32, 32); const n = el('strong', '', name); b.append(c, n, el('small', '', note)); if (file && !ui.seen(name)) b.append(el('i', 'baru')); b.onclick = () => { ui.blip(); ui.see(name); if (!file) { b.querySelector('.baru')?.remove(); return ui.toast(msg); } open(file, name); }; g.append(b); });
      body.append(g, el('p', 'status', '♡ little archive / 14 items · ZILA-PC'));
    };
    const open = (file, name) => {
      back.hidden = false; title.textContent = name; ui.hush(true); const f = frame = document.createElement('iframe'), w = el('p', 'tunggu', 'Bentar, lagi dibuka..'); f.title = name; f.allow = 'autoplay; fullscreen'; f.src = `surat/${file}.html`; body.replaceChildren(w, f); back.focus({ preventScroll: true });
      late = setTimeout(() => { const a = el('a', '', 'Buka di tab sendiri'); a.href = f.src; a.target = '_blank'; a.rel = 'noopener'; w.replaceChildren('Suratnya lama kebukanya. ', a); w.classList.add('lama'); }, 12000);
    };
    const hear = e => { if (!frame || e.source !== frame.contentWindow) return; if (e.data === 'zila-pc:ready') { clearTimeout(late); body.querySelector('.tunggu')?.remove(); } if (e.data === 'zila-pc:close') desktop(); };
    addEventListener('message', hear); back.onclick = () => { ui.blip(); desktop(); }; out.onclick = () => { ui.blip(); ui.close(); };
    pc.escape = () => frame ? desktop() : ui.close(); pc.end = () => { clearTimeout(late); removeEventListener('message', hear); body.replaceChildren(); ui.hush(false); }; desktop(); return pc;
  }
};
