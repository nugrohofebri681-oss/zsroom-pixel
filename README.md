# ZsRoom Pixel: Lhokseumawe, Zila's World

Game jalan-jalan pixel art. Semua aset digambar lewat kode Python, lalu cahayanya dihitung per piksel di WebGL2.
Kotanya terinspirasi Lhokseumawe, bukan peta asli. Rumah dan jalan lingkungannya fiktif.

**Main langsung:** https://nugrohofebri681-oss.github.io/zsroom-pixel/

## Yang bisa dilakukan

- **Masuk bangunan:** rumah dan kamar mandi, rumah Buk Ros, meunasah, minimarket, D'Mentai, Mixue, studio, butik, laundry, apotek, fotokopi, toko kue, bengkel, kampus, perpustakaan, gedung seminar, dan Islamic Center.
- **Barang:** beli, bawa di tas, pakai, makan, masak, kasih ke orang, atau simpan di kulkas, lemari dapur, dan kamar.
- **Keseharian:** masak dan makan, mandi, tidur sampai besok pagi, ganti baju, kuliah, skripsi, kerja di D'Mentai, merawat Oyen, naik motor. Lapar, ngantuk, dan mood cuma memengaruhi celetukan, ga ada kalah.
- **Perjalanan jauh:** buka HP, pilih tujuan, ditelpon Febri, beresin koper, pamit, lalu berangkat lewat Bandara Malikussaleh. Terbang ke Bandara Juanda (Surabaya) atau YIA (Yogyakarta), atau gantian menjemput Febri di Malikussaleh. Ke Sabang, Zila lewat darat dan Febri terbang, lalu ketemu di Bandara Sultan Iskandar Muda dan menyeberang bareng. Ke Bromo, Febri menjemput di Juanda, lalu roadtrip berdua ke Cemoro Lawang. Bali sudah ada di HP, petanya belum.
- **Yogyakarta:** Malioboro, Tugu, Pasar Beringharjo, Taman Sari, angkringan, Alun-Alun Kidul, Parangtritis, dan hotel yang bisa ditinggali. Pindah tempat lewat Peta Jogja: mobil, andong, becak, atau jalan kaki kalau dekat.
  Bisa coba dan beli batik, cari oleh-oleh, makan gudeg, minum kopi joss, gowes mobil lampu, main masangin, naik kuda, nunggu sunset, dan menginap.
- **Sabang:** Pelabuhan Ulee Lheue, dek feri, Balohan, jalan puncak dan hutan, Iboih, Pulau Rubiah, taman laut, Tugu Kilometer Nol, Sumur Tiga, bungalow di atas air, dan restoran seafood.
  Beli tiket dan naik feri, sewa motor, naik perahu, berenang, snorkeling, kumpulin 10 Kartu Laut, bikin istana pasir, piknik, makan seafood, nunggu sunset di Km 0, dan bangun pagi buat sunrise. Pulangnya gantian: Zila yang mengantar Febri ke bandara.
- **Bromo:** jalan pegunungan, Cemoro Lawang, cabin Pondok Kabut, warung Bu Tumi, kemah, Penanjakan, kaki gunung dan bibir kawah, Pasir Berbisik, savana dan Bukit Teletubbies.
  Pilih jaket, syal, dan kupluk, sewa jeep, bangun jam tiga buat sunrise, naik kuda dan 250 anak tangga, makan rawon, minum wedang jahe, piknik, mendirikan tenda, nyalain api unggun, cari rasi bintang, dan nunggu meteor. Suhu, kabut, dan langitnya berubah mengikuti jam.
- **Album perjalanan:** kegiatan di tiap kota tersimpan dengan foto, tempat, hari, dan jam di dalam game.
- **Zila dan Febri:** jalan bersebelahan, ngobrol sesuai tempat dan kejadian hari itu, saling kasih kado, kegiatan berdua, dan album kenangan yang terisi dari kejadian di game.

- **Foto dan momen penting:** waktu jalan-jalan berdua di Jogja dan Sabang, hasil fotonya terbuka sebagai ilustrasi detail dalam bingkai polaroid, lalu balik ke pixel art. Ilustrasinya ikut masuk album dan bisa dibuka besar.

Simpanan game dan foto album ada di browser masing-masing, tidak dikirim ke mana-mana.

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
  `_ruang.js` = ruangan dalam bangunan, `_hidup.js` = keseharian (makan, mandi, tidur, simpan barang, Oyen), `_kita.js` = Febri, kado, kegiatan berdua, album.
  `_perjalanan.js` = mesin perjalanan (kota, bandara, rute, tujuan, telepon, koper, pertemuan, pulang), `_film.js` = pemutar animasi mobil, jeep, pesawat, kereta, kapal, dan peta rute.
  `_bandara.js` dan `_terminal.js` = isi bandara, `_jogja.js` = isi tiap tempat di Yogyakarta.
  `_keliling.js` = dalam kota: peta, kendaraan, hotel, daftar kegiatan, album perjalanan.
  `_laut.js` = feri, perahu, berenang, bawah laut, motor sewaan, kegiatan pantai, dan ganti baju. Dipakai bersama oleh semua tujuan. `_sabang.js` = isi tiap tempat di Sabang.
  `_gunung.js` = suhu dan baju hangat, jeep, kemah, bintang, kabut, tanjakan, sunrise, minuman hangat, dan foto pose gunung. Dipakai bersama oleh semua tujuan. `_bromo1.js` dan `_bromo2.js` = isi Bromo.
  `_foto.js` = ilustrasi momen: tabel `CG` (gambar, jam yang cocok, tempat, kenangan), polaroid, pilihan gaya.
- `tools/*.py` : pelukis peta, orang, dan barang.
  `produk.py` = gambar semua barang di katalog.
- `site/render.js`, `site/talks.js`, `site/pc.js` : diedit langsung.

## Menambah tujuan baru

HP, telepon, koper, film, dan pertemuan dipakai bersama oleh semua tujuan. Yang perlu ditambah cuma:

1. `_perjalanan.js`: kota di `KOTA`, bandara di `BANDARA` (kalau belum ada), sambungan darat atau laut di `LANJUT`, dan satu entri `TUJUAN` dengan `buka: 1`.
2. Percakapan ajakannya di kolom `ajak` pada entri itu. Salam, mood, dan penutup telepon diambil dari `KATA_J`, dipakai bersama.
3. Peta kotanya (`bandaluar.py` bisa jadi contoh), daftarkan di `_bandara.js`, lalu isi tempatnya seperti `_jogja.js`.
4. Supaya ada peta kota dan album: petanya di `KOTA_P`, tempat parkirnya di `PARKIR_J`, letaknya di `KOTA_J`, dan kegiatannya di `ACARA` (`_keliling.js`).

5. Kalau ada lautnya, tambah baris di tabel `_laut.js`: `GARIS` (bentuk garis pantai), `RENANG` (area berenang dan isinya), `KAPAL` (feri), `PERAHU` (perahu kecil), `WARGA_L` (ikan di bawah laut). Penyeberangan disambungkan lewat `laut` di entri `TUJUAN`.
6. Kalau tempatnya dingin atau bergunung, isi tabel `_gunung.js`: `SUHU` (suhu siang dan malam), `VISTA` (gunung di latar), `KEMAH` (petak tenda dan api), `PARKIR_G` (parkir jeep).
7. Peta kota sendiri dan cara pindah tempatnya: isi `gambar` dan `ke` di `KOTA_J`.

Siapa menjemput siapa, bandara mana, dan naik apa dihitung `rencana()` dari posisi Zila dan Febri. `node rute.js` mencetak hasilnya untuk semua tujuan.

Bandara dan kota di game ini adaptasi, bukan denah asli.

Ilustrasi tujuan baru: taruh `nama.webp` di `site/art/cg/` dan versi kecilnya (420 x 280) di `hd/kecil/`, jalankan `python3 kecil.py` (versi kecil digabung delapan per lembar), lalu tambah satu baris di `CG` dan sambungkan ke kegiatannya lewat `CG_A` (`_foto.js`), atau `CG_B` untuk gambar yang muncul setelah membeli sesuatu. Arahan gambar ada di `acuan/sabang/ARAHAN.md` dan `acuan/bromo/ARAHAN.md`. Foto hanya ada kalau mereka berdua. Di luar jam yang cocok, atau kalau gambarnya gagal dimuat, kamera game yang dipakai.

## Membangun ulang

Butuh Python 3 dengan `numpy` dan `Pillow`, font DejaVu Sans, dan Node untuk tes. Jalankan dari folder `tools`.

```bash
mkdir -p ../out
python3 bake_map.py islamic     # gambar ulang satu peta (nama modul, mis. street, mainst, kampus, pantai)
python3 bake_map.py ruang butik   # gambar ulang satu ruangan kecil
python3 people5.py gamis        # gambar ulang satu orang
python3 barang.py               # ikon tas
python3 bake_map.py bromoluar penanj  # gambar ulang satu tempat di Bromo (bromodalam untuk ruangannya)
python3 hangat.py duo           # baju hangat dan pose berdua (duo, wajah, baju z, baju f)
python3 build_game.py           # gabung kode jadi site/game.js
                                # dan semua art/*_h.webp jadi site/tinggi.js, jalankan lagi tiap habis gambar peta
```

## Tes

Skripnya memakai Playwright, dan alamat foldernya masih tertulis tetap `/home/user/zsroom-pixel`. Ganti dulu kalau foldernya beda.

```bash
bash srv.sh 'node kota.js desk masjid'
```

Mode layar: `desk`, `port`, `land`.

Perjalanan: `terbang.js` (satu perjalanan utuh), `fase.js` (tutup dan buka lagi di tiap tahap), `rute.js` (titik temu), `capai.js` (semua tempat bisa dicapai), `duo.js` (tiap benda, berdua atau sendiri), `LIBUR=0-11 node terbang.js ...` (liburan di Jogja), `albumj.js` (foto album), `kai.js` (kereta dan jalan kaki antartempat), `hotelp.js` (pulang dari hotel).

Ilustrasi: `cg.js` (kegiatan mana membuka gambar apa, berdua, sendiri, atau Febri lagi nunggu), `cgputus.js` (jaringan putus dan album lama), `esc.js`.

Sabang: `LIBUR=0-50 node terbang.js desk sabang Mobil 0 0` (semua kegiatan), `potong.sh` (dipecah jadi beberapa bagian), `adegs.js` (potret adegan), `warung.js` (semua barang jualan punya data).

Bromo: `LIBUR=0-45 node terbang.js desk bromo Mobil 0 0` (semua kegiatan, bisa dipotong), `gunung.js` (semua benda dan orang, tiap pilihan, tambah `sendiri` di ujung buat tanpa Febri), `hari.js` (pergantian hari), `mb.js` (simpan dan muat di tengah kemah), `dobel.js` (nama ganda di kode).

## Kredit

Tulisan aksara Jawa di papan nama memakai Noto Sans Javanese (SIL Open Font License, lihat `tools/font/OFL.txt`).

Ilustrasi di `site/art/cg/` dibuat dengan Codex.
