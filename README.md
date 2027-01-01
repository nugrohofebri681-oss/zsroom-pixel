# ZsRoom Pixel: Lhokseumawe, Zila's World

Game jalan-jalan pixel art. Semua aset digambar lewat kode Python, lalu cahayanya dihitung per piksel di WebGL2.
Kotanya terinspirasi Lhokseumawe, bukan peta asli. Rumah dan jalan lingkungannya fiktif.

**Main langsung:** https://nugrohofebri681-oss.github.io/zsroom-pixel/

## Main di komputer sendiri

```bash
cd site && python3 -m http.server 8123
```

Lalu buka http://localhost:8123 (butuh browser dengan WebGL2).

## Isi folder

- `index.html` : pintu depan GitHub Pages, langsung mengarah ke `site/`.
- `site/` : gamenya, siap dijalankan. `art/` gambar hasil bake, `surat/` halaman dan video di dalam laptop Zila.
- `tools/_*.js` : sumber kode game. Digabung jadi `site/game.js`, jadi jangan edit `game.js` langsung.
  `_belanja.js` = katalog belanja (nama, harga, komentar tiap barang), `_duo.js` = percakapan kalau Febri lagi ada.
  `_lagi.js` = tambahan percakapan tiap benda dan orang (berdua / sendirian), `_ramai.js` = gelembung celetukan dan kegiatan kamar (Oyen, cermin, kasur, rias).
- `tools/*.py` : pelukis peta, orang, dan barang.
  `produk.py` = gambar semua barang di katalog.
- `site/render.js`, `site/talks.js`, `site/pc.js` : diedit langsung.

## Membangun ulang

Butuh Python 3 dengan `numpy` dan `Pillow`, font DejaVu Sans, dan Node untuk tes. Jalankan dari folder `tools`.

```bash
mkdir -p ../out
python3 bake_map.py islamic     # gambar ulang satu peta (nama modul, mis. street, mainst, kampus, pantai)
python3 people5.py gamis        # gambar ulang satu orang
python3 barang.py               # ikon tas
python3 build_game.py           # gabung kode jadi site/game.js
```

## Tes

Skripnya memakai Playwright, dan alamat foldernya masih tertulis tetap `/home/user/zsroom-pixel`. Ganti dulu kalau foldernya beda.

```bash
bash srv.sh 'node kota.js desk masjid'
```

Mode layar: `desk`, `port`, `land`.
