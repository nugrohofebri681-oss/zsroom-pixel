/* ================= with Febri or without him: every thing and every person answers differently =================
   L = whole scene for two (replaces the solo one); E = lines added to the end; D = seats [zila walk, febri walk, zila seat, febri seat]; pra = what the hands do first */
const DUO = {
  kamar: {
    lamp: { pra: () => { audio.click(); G.lamps = !G.lamps; store(); }, L: [[['febri', 'Kenapa dimatiin-nyalain?'], ['zila', 'Nyari yang pas buat muka kamu.', 'happy'], ['febri', 'Terus yang pas yang mana?'], ['zila', 'Yang agak gelap hehe', 'blink']], [['zila', 'Gini enak kan? Ga silau.', 'happy'], ['febri', 'Enak. Kamarnya jadi kayak pelukan.', 'happy']]] },
    window: { L: [[['febri', 'Jadi ini pemandangan kamu tiap telponan sama aku.'], ['zila', 'Iyaa. Kalau kamu lama balesnya, aku itungin lampu di sana.'], ['febri', 'Ada berapa?'], ['zila', 'Empat puluh tujuh. Jangan lama-lama makanya🙄', 'blink']], [['zila', 'Liat, langitnya.', 'happy'], ['febri', 'Liat. Bagus.', 'happy'], ['zila', 'Kamu liatnya ke aku.', 'blink'], ['febri', 'Iya. Bagus.', 'happy']]] },
    desk: { pra: () => talk(next('ddk', [[['febri', 'Buka apa? Skripsi?'], ['zila', 'Iya dong.'], ['febri', 'Itu kursornya ke arah galeri.', 'happy'], ['zila', 'Pemanasan😭', 'wow']], [['zila', 'Jangan ngintip.', 'blink'], ['febri', 'Aku duduk sini aja, liatin yang ngetik.', 'happy']]])), lanjut: 1 },
    guitar: { pra: async () => { for (const c of [[196, 247, 294, 392], [165, 196, 247, 330], [131, 196, 262, 330], [147, 220, 294, 370]]) { c.forEach((f, i) => audio.tone(f, audio.at() + i * .09, 1.9, .08, 'triangle', .7)); burst(febri.x, febri.y, 2, 1); await wait(720); } }, L: [[['', 'Febri nyetel senarnya sebentar, terus metik pelan-pelan.'], ['zila', 'Kok di tangan kamu bunyinya nurut.', 'wow'], ['febri', 'Dia cuma malu sama kamu.', 'happy'], ['zila', 'Sekali lagi. Yang tadi.', 'happy']], [['zila', 'Main lagu yang aku suka.', 'happy'], ['febri', 'Aku baru hafal reff-nya.'], ['zila', 'Ya udah, reff-nya aja diulang terus.', 'happy'], ['febri', 'Siap. Konser satu lagu.', 'happy']]] },
    mem: { f: async () => { await sebelah(spot('mem')); await memories(); await talk(next('dmm', KEDIP)); febri.follow = true; } },
    _mem: { E: [[['febri', 'Yang itu aku kedip.'], ['zila', 'Emang. Makanya kupajang.', 'happy']], [['febri', 'Masih ada tempat kosong di pojok.'], ['zila', 'Itu buat foto wisuda. Jangan diisi dulu.', 'happy']]] },
    ward: { B: [[['febri', 'Aku nunggu sini. Balik badan nih.', 'happy']], [['febri', 'Yang mana aja. Beneran.', 'happy'], ['zila', 'Jawaban itu dilarang.', 'blink']]], _E: [[['febri', 'Yang itu. Udah, ga usah ganti lagi.', 'happy'], ['zila', 'Tadi yang sebelumnya juga kamu bilang gitu.', 'blink'], ['febri', 'Dua-duanya bener.', 'happy']], [['febri', 'Wah.', 'wow'], ['zila', 'Wah aja?', 'blink'], ['febri', 'Kata-katanya lagi loading.', 'happy']]] },
    vinyl: { pra: async () => { audio.beat = 0; zila.mood = febri.mood = 'happy'; for (const k of [1, 2, 1, 0, 7, 6, 7, 0]) { zila.dir = k; febri.dir = (k + 4) % 8; burst((zila.x + febri.x) / 2, zila.y, 1, 1); await wait(330); } }, L: [[['', 'Mereka muter pelan di sebelah piringan hitam.'], ['febri', 'Aku ga bisa nari.'], ['zila', 'Ini bukan nari. Ini goyang kanan kiri.', 'happy'], ['febri', 'Kalau gini aku bisa seharian.', 'happy']], [['zila', 'Kaki kamu nginjek kakiku.', 'wow'], ['febri', 'Itu bagian dari koreografinya.', 'happy']]] },
    shelf: { L: [[['febri', 'Ini udah dibaca semua?'], ['zila', 'Separuh. Separuhnya dibaca sampulnya.', 'blink'], ['febri', 'Nanti kita baca bareng. Kamu yang bacain.', 'happy'], ['zila', 'Terus kamu ketiduran di halaman tiga.', 'happy']], [['febri', 'Yang ini ada tulisan namaku di belakangnya.', 'wow'], ['zila', 'JANGAN DIBUKA😭', 'wow'], ['febri', 'Ada hatinya tiga.', 'happy']]] },
    plant: { L: [[['febri', 'Dia lebih tinggi dari terakhir aku ke sini.'], ['zila', 'Tiap hari kuajak ngobrol.', 'happy'], ['febri', 'Ngobrolin apa?'], ['zila', 'Kamu.', 'blink']], [['zila', 'Kamu yang nyiram hari ini.', 'happy'], ['febri', 'Segini cukup?'], ['zila', 'Itu tanamannya berenang😭', 'wow']]] },
    bed: { pra: () => talk([['zila', next('dbd', ['Aku rebahan bentar yaa. Kamu duduk di karpet, jagain Oyen.', 'Capek kali kakiku. Bentar aja.']), 'happy'], ['febri', next('dbf', ['Siap. Kalau ngorok kurekam.', 'Rebahan aja. Aku di sini.']), 'happy']]), lanjut: 1 }
  },
  rumah: {
    sofa: { D: [[84, 60], [146, 60], { x: 92, y: 40, plane: 56, lift: 9, dir: 1 }, { x: 134, y: 40, plane: 56, lift: 11, dir: 7 }], L: [[['febri', 'Sofanya bunyi.'], ['zila', 'Dari aku kecil emang gitu. Dia nyapa.', 'happy'], ['febri', 'Halo juga, sofa.', 'happy']], [['zila', 'Geser dikit. Aku mau naikin kaki.'], ['febri', 'Ke sini aja kakinya.', 'happy'], ['zila', 'Ga ah. Kamu nanti gelitikin.', 'blink']], [['febri', 'Kalau lebaran aku boleh duduk sini?'], ['zila', 'Boleh. Tapi rebutan dulu sama sepupuku dua belas.', 'happy']]] },
    kue: { L: [[['zila', 'Mau nastar?', 'happy'], ['febri', 'Boleh?'], ['mamak', 'Boleh, Febri. Ambil yang banyak.', 'happy'], ['zila', 'Kalau aku yang ambil kok dimarahin😭', 'wow'], ['mamak', 'Kamu ambilnya setoples.', 'blink']], [['febri', 'Ini buatan kamu?', 'wow'], ['zila', 'Iya. ..Yang nempelin cengkehnya.', 'blink'], ['febri', 'Cengkehnya enak.', 'happy']]] },
    wait: { L: [[['febri', 'Kamu kalau nunggu aku berdiri di sini yaa?'], ['zila', 'Engga.'], ['febri', 'Ada bekas dahi di kacanya.', 'happy'], ['zila', '..itu Oyen.', 'blink']], [['zila', 'Dari sini keliatan kamu pas belok.', 'happy'], ['febri', 'Makanya pintunya udah kebuka duluan terus.', 'happy']]] },
    foto: { L: [[['febri', 'Yang ini kamu? Yang giginya ompong?', 'wow'], ['zila', 'Itu sepupuku.', 'blink'], ['mamak', 'Itu kamu, Nak.', 'happy'], ['zila', 'Makk😭', 'wow']], [['febri', 'Tahun depan aku ikut foto ga?'], ['zila', '..ya kamu maunya gimana.', 'blink'], ['febri', 'Maunya ikut.', 'happy']]] },
    tv: { pra: () => { audio.click(); G.tv = true; store(); }, L: [[['zila', 'Kamu mau nonton apa?'], ['febri', 'Terserah kamu.', 'happy'], ['zila', 'Kartun.'], ['febri', 'Selain itu.'], ['zila', 'Kan tadi terserah🙄', 'blink']], [['febri', 'Remotnya mana?'], ['zila', 'Dari tadi kamu dudukin.', 'happy']]] },
    pinto: { L: [[['febri', 'Ini gambar bunga yaa?'], ['zila', 'Pinto Aceh. Pintu. Aku dulu juga kira bunga.', 'happy'], ['febri', 'Pintu ke mana?'], ['zila', 'Ke rumah orang yang kamu sayang.', 'happy'], ['febri', 'Oh. Berarti aku udah lewat.', 'happy']]] },
    jam: { L: [[['zila', 'Jam di sini dicepetin Mamak sepuluh menit.'], ['febri', 'Pantesan aku diusir pulangnya cepet.', 'sad'], ['zila', 'Diusir? Tadi kamu dibungkusin timphan lima.', 'happy']], [['febri', 'Jamnya kok cepet kali kalau di sini.'], ['zila', 'Kalau di telpon kamu juga bilang gitu.', 'happy']]] },
    kalender: { L: [[['febri', 'Ini yang dilingkari merah apa?'], ['zila', 'Kepo.', 'blink'], ['febri', 'Itu kan hari aku datang.', 'wow'], ['zila', 'Kebetulan. Merahnya abis di situ.', 'blink']], [['zila', 'Kosong semua sih bulan ini.'], ['febri', 'Sini spidolnya. Ini, ini, sama ini. Aku ke sini.', 'happy'], ['zila', 'Kamu lingkari sebulan😭', 'wow']]] },
    saji: { pra: () => toast('Febri ambilin piringnya'), lanjut: 1 },
    kompor: { L: [[['zila', 'Mau aku masakin ga?', 'happy'], ['febri', 'Mau. Kamu bisa apa?'], ['zila', 'Telur.'], ['febri', 'Terus?'], ['zila', 'Telur yang lain.', 'blink']], [['febri', 'Wanginya enak kali. Ini kuah apa?'], ['mamak', 'Kuah pliek u. Nanti Febri makan di sini yaa.', 'happy'], ['zila', 'Mamak ga nanya aku?', 'wow'], ['mamak', 'Kamu kan pasti makan.', 'happy']]] },
    cuci: { pra: async () => { audio.pour(); await wait(700); }, L: [[['zila', 'Aku nyuci, kamu ngelap.', 'happy'], ['febri', 'Ini piringnya masih ada sabunnya.'], ['zila', 'Itu kilau.', 'blink'], ['febri', 'Kilaunya berbusa.', 'happy']], [['zila', 'Ciprat dikit ahh', 'happy'], ['febri', 'Jangan mulai yaa.', 'blink'], ['zila', 'Udah mulai hehe', 'happy'], ['mamak', 'Lantai dapur Mamak jangan jadi kolam!', 'wow']]] },
    galon: { pra: async () => { audio.pour(); await wait(700); }, L: [[['febri', 'Udah minum berapa gelas hari ini?'], ['zila', 'Delapan.', 'happy'], ['febri', 'Sanger ga dihitung.'], ['zila', '..satu.', 'blink'], ['febri', 'Nih. Habisin.', 'happy']]] },
    dapur: { E: [[['febri', 'Aku boleh bantu bungkus?'], ['zila', 'Boleh. Daunnya dilap dulu, jangan kebalik.', 'happy'], ['febri', 'Ini bungkusan apa amplop.', 'happy']], [['zila', 'Ini resep nenekku. Takarannya "secukupnya" semua.', 'happy'], ['febri', 'Pantesan ga ada yang bisa nyontek.', 'happy']]] },
    jahit: { L: [[['febri', 'Kancing bajuku copot satu.'], ['zila', 'Sini. Aku bisa jahit kancing.', 'happy'], ['febri', 'Beneran?', 'wow'], ['zila', 'Kemarin nonton videonya.', 'blink'], ['febri', '..biar Mamak aja yaa.', 'happy']]] },
    oyenmkn: { L: [[['febri', 'Oyen. Oyen. Sini.'], ['oyen', 'Meow.'], ['zila', 'Kok dateng?! Aku panggil tiga kali ga digubris😭', 'wow'], ['febri', 'Aku bawa bungkusnya.', 'happy']], [['zila', 'Kamu yang isi. Biar dia hafal sama kamu.', 'happy'], ['febri', 'Dia ngendus sepatuku.'], ['zila', 'Itu artinya kamu lulus.', 'happy']]] },
    sepatu: { L: [[['zila', 'Sepatu kamu besar kali. Kayak perahu.', 'happy'], ['febri', 'Sandal kamu kayak buat boneka.', 'happy'], ['zila', 'Kalau dijejerin lucu yaa.'], ['febri', 'Biarin jejer gitu.', 'happy']]] }
  },
  jalan: {
    teras: { D: [[562, 82], [628, 86], { x: 586, y: 74, plane: 90, lift: 17, dir: 1 }, { x: 608, y: 74, plane: 90, lift: 19, dir: 7 }], L: [[['febri', 'Jalannya sepi kali.'], ['zila', 'Enak kan. Sepi yang ada kamunya.', 'happy']], [['zila', 'Kalau ada yang lewat, senyum. Besok udah jadi berita.', 'blink'], ['febri', 'Beritanya apa?'], ['zila', '"Zila duduk berdua." Halaman depan.', 'happy']], [['febri', 'Kita nanti punya teras kayak gini juga ga?'], ['zila', 'Kecil aja. Yang penting bangkunya dua.', 'happy']]] },
    bugenvil: { E: [[['febri', 'Ini, yang jatuh satu. Di telinga kamu.', 'happy'], ['zila', 'Ihh.. tahan dulu, jangan gerak. Foto.', 'happy']], [['febri', 'Kamu rajin kali nyiramnya.'], ['zila', 'Kadang hujan yang kerja. Aku yang dipuji.', 'happy']]] },
    mangga: { D: [[722, 126], [766, 126], { x: 727, y: 106, plane: 122, lift: 9, dir: 1 }, { x: 757, y: 106, plane: 122, lift: 11, dir: 7 }], L: [[['zila', 'Itu, yang di atas. Udah kuning dikit.', 'happy'], ['febri', 'Mau kuambilin?'], ['zila', 'Kamu bisa manjat?', 'wow'], ['febri', 'Bisa naik. Turunnya belum tau.', 'happy']], [['febri', 'Kalau jatuh satu, buat siapa?'], ['zila', 'Yang kena kepalanya duluan.', 'happy']]] },
    menu: { L: [[['febri', 'Menunya tiga.'], ['zila', 'Kamu tetep bakal mikir sepuluh menit.', 'blink'], ['febri', '..sanger deh.', 'happy'], ['zila', 'Tuh kan. Sama terus.', 'happy']]] },
    meunasah: { L: [[['zila', 'Aku kecilnya ngaji di sini.'], ['febri', 'Rajin?'], ['zila', 'Rajin datang. Paling depan pas pembagian kue.', 'happy']], [['febri', 'Kalau azan dari sini kedengeran sampai kamar kamu yaa?'], ['zila', 'Iyaa. Kamu sering denger juga kan, pas telponan.', 'happy'], ['febri', 'Iya. Makanya aku hafal suaranya.', 'happy']]] },
    tebu: { L: [[['zila', 'Ssst. Liat.', 'happy'], ['febri', 'Apa?'], ['zila', 'Ga ada. Pengen kamu deketan aja hehe', 'blink']], [['febri', 'Ini bunga apa?'], ['zila', 'Bunga liar. Ga ada yang nanam.'], ['febri', 'Tetep mekar yaa.', 'happy']]] }
  },
  utama: {
    fotokopi: { L: [[['febri', 'Skripsi kamu nanti dijilid warna apa?'], ['zila', 'Biru. Hurufnya emas.', 'happy'], ['febri', 'Aku minta satu. Yang ada tanda tangan penulisnya.', 'happy'], ['zila', 'Fotokopi aja, yang asli mahal wkwk', 'happy']], [['zila', 'Di kata pengantar ada nama kamu lho.'], ['febri', 'Halaman berapa?', 'wow'], ['zila', 'Cari sendiri. Kecil.', 'blink']]] },
    laundry: { L: [[['febri', 'Kita ngapain berdiri di sini?'], ['zila', 'Nonton mesin cuci.', 'happy'], ['febri', 'Seru?'], ['zila', 'Tungguin. Bentar lagi kaos kaki merahnya lewat.', 'happy'], ['febri', 'Itu dia!', 'wow']]] },
    atm: { E: [[['febri', 'Jangan liat saldoku.'], ['zila', 'Aku juga ga mau kamu liat saldoku.', 'blink'], ['febri', 'Ya udah, kita sama-sama ga tau.', 'happy']], [['febri', 'Pinnya ketutup tangan kan?', 'blink'], ['zila', 'Ketutup. Kamu balik badan.', 'happy']]] },
    apotek: { L: [[['zila', 'Kamu batuk tadi.'], ['febri', 'Sekali.'], ['zila', 'Sekali itu awalnya. Nih, vitamin.', 'blink'], ['febri', 'Iyaa, Bu Dokter.', 'happy']], [['febri', 'Kamu udah ada plester di tas?'], ['zila', 'Ada. Buat kamu, yang suka kesandung.', 'happy']]] },
    butik: { B: [[['febri', 'Yang itu kayaknya kamu banget.', 'happy']], [['febri', 'Masuk aja. Aku tukang pegang tas.', 'happy']]] },
    masjid: { L: [[['febri', 'Itu yang kubahnya besar?'], ['zila', 'Iyaa. Nanti sore kita ke sana yaa.', 'happy'], ['febri', 'Yuk. Sekalian magrib.', 'happy']]] },
    bangku: { f: () => taman() },
    bengkel: { E: [[['febri', 'Rantainya udah bagus. Kemarin kucek juga.'], ['zila', 'Kapan?', 'wow'], ['febri', 'Pas kamu lama milih helm.', 'happy']], [['zila', 'Kamu ngerti ga itu apa aja?'], ['febri', 'Ngerti. Yang itu mur, yang itu.. juga mur.', 'happy']]] },
    halte: { D: [[1862, 106], [1906, 106], { x: 1864, y: 86, plane: 102, lift: 9, dir: 1 }, { x: 1896, y: 86, plane: 102, lift: 11, dir: 7 }], L: [], E: [[['febri', 'Labi-labi-nya ga datang-datang.'], ['zila', 'Gapapa. Ada temen nunggunya.', 'happy']]] },
    mie: { E: [] }
  },
  mart: {
    koran: { L: [[['zila', 'Zodiak kamu apa?'], ['febri', 'Bacain aja yang bagus.', 'happy'], ['zila', '"Hari ini Anda akan membelikan es krim."', 'happy'], ['febri', 'Itu ada tulisannya?', 'wow'], ['zila', 'Kecil. Di bawah.', 'blink']], [['febri', 'Ada teka-teki silangnya.'], ['zila', 'Tujuh huruf, "yang bikin kangen".'], ['febri', 'Namaku lima huruf.', 'sad'], ['zila', '"Febriii." Nah, tujuh.', 'happy']]] }
  },
  mentai: {
    etalase: { L: [[['febri', 'Ini semua kamu yang nyusun?', 'wow'], ['zila', 'Barisan kedua aku. Yang lurus Kak Rani.', 'blink'], ['febri', 'Yang miring lebih berkarakter.', 'happy']], [['zila', 'Kamu pilih. Yang oren apa yang kuning?'], ['febri', 'Yang dijagain kamu.', 'happy'], ['zila', 'Itu ga dijual kak.', 'blink']]] },
    saus: { L: [[['febri', 'Dikit aja yaa.'], ['zila', 'Dikit.'], ['febri', 'ITU BUKAN DIKIT.', 'wow'], ['zila', 'Tanganku kepeleset wkwk', 'happy']]] },
    papan: { L: [[['febri', 'Tulisan kamu kan ini? Huruf a-nya bulat.', 'happy'], ['zila', 'Kok hafal😭', 'wow'], ['febri', 'Surat kamu kubaca berkali-kali.', 'happy']]] },
    kukus: { E: [[['febri', 'Aku ga boleh masuk dapur yaa?'], ['zila', 'Boleh liat. Ga boleh pegang.', 'happy']]] }
  },
  mixue: {
    mesin: { L: [[['zila', 'Kalau kita rasa, aku stroberi, kamu apa?', 'happy'], ['febri', 'Vanila.'], ['zila', 'Kenapa?'], ['febri', 'Biar cocok sama apa aja. Terutama stroberi.', 'happy']], [['febri', 'Kamu jangan pencet.'], ['zila', 'Siapa yang mau pencet.', 'blink'], ['febri', 'Jari kamu udah di situ.', 'happy']]] },
    sofa: { D: [[500, 40], [548, 40], { x: 506, y: 24, plane: 34, lift: 9, dir: 1 }, { x: 538, y: 24, plane: 34, lift: 11, dir: 7 }], L: [[['zila', 'Dingin.'], ['febri', 'Kamu baru habis es krim dua.', 'happy'], ['zila', 'Ya makanya. Jaketnya mana.', 'happy']], [['febri', 'Sofanya empuk. Kita bisa ketiduran.'], ['zila', 'Nanti difoto Kak Lia, ditempel di dinding.', 'happy']]] }
  },
  studio: {
    baju: { B: [[['febri', 'Coba yang ada pitanya.', 'happy']], [['zila', 'Kamu pilihin.', 'blink'], ['febri', 'Kalau salah?', 'wow'], ['zila', 'Ya kupakai juga.', 'happy']]], E: [[['febri', 'Setuju sama Kak Intan.', 'happy'], ['zila', 'Kamu setuju sama semua orang.', 'blink']]] },
    kosmetik: { E: [] },
    sofa: { D: [[74, 224], [112, 224], { x: 76, y: 204, plane: 216, lift: 8, dir: 1 }, { x: 108, y: 204, plane: 216, lift: 10, dir: 7 }], L: [[['febri', 'Majalahnya ada kuisnya. "Seberapa cocok kalian?"'], ['zila', 'Isi. Jujur.', 'happy'], ['febri', 'Hasilnya: kebanyakan bercanda.'], ['zila', 'Akurat.', 'happy']], [['zila', 'Kamu bosen ga nungguin aku?'], ['febri', 'Engga. Di sini wangi semua.', 'happy']]] }
  },
  kampus: {
    mading: { E: [[['febri', '"Lomba pasangan paling kompak." Ikut?'], ['zila', 'Kita rebutan es krim aja belum kelar.', 'happy']], [['zila', 'Namaku pernah di sini lho. Juara tiga.', 'happy'], ['febri', 'Lomba apa?'], ['zila', 'Makan kerupuk.', 'blink']]] }
  },
  kelas: {
    papan: { L: [[['febri', '(nulis kecil di pojok papan)'], ['zila', 'Kamu nulis apa?', 'wow'], ['febri', '"Zila pasti lulus." Jangan dihapus.', 'happy'], ['zila', '..aku foto dulu.', 'happy']], [['zila', 'Coba kamu jelasin grafik ini.'], ['febri', 'Ini naik, terus turun, terus naik lagi. Kayak mood kamu.', 'happy'], ['zila', 'Nilai: D.', 'blink']]] },
    layar: { L: [[['febri', '"Cara baca jurnal tanpa nangis." Ini ditujukan ke kamu?', 'happy'], ['zila', 'Ke seluruh umat manusia.', 'sad']]] },
    rak: { L: [[['febri', 'Buku ini tahunnya lebih tua dari kita.'], ['zila', 'Masih ada yang nyoret "semangat" di halaman satu.', 'happy'], ['febri', 'Kita tambahin di halaman dua.', 'happy']]] }
  },
  perpus: {
    umum: { L: [[['febri', '(bisik) Kamu cari apa?'], ['zila', '(bisik) Ga tau. Yang sampulnya lucu.', 'happy'], ['febri', '(bisik) Itu kriteria ilmiah?'], ['zila', '(bisik) Ssst.', 'blink']]] },
    cerita: { L: [[['febri', '(bisik) Bacain satu kalimat.'], ['zila', '(bisik) "Yang jauh itu cuma jaraknya."'], ['febri', '(bisik) Itu ada di buku?', 'wow'], ['zila', '(bisik) Sekarang ada. Kutulis di pembatasnya.', 'happy']], [['zila', '(bisik) Ini novel yang bikin aku nangis di angkot.', 'sad'], ['febri', '(bisik) Pinjam. Biar aku tau kenapa.', 'happy']]] },
    globe: { pra: () => audio.blip(500), L: [[['zila', 'Tutup mata. Tunjuk.', 'happy'], ['febri', '..sini.'], ['zila', 'Laut. Kamu ngajak aku ke tengah laut.', 'blink'], ['febri', 'Naik kapal dong. Masa berenang.', 'happy']], [['febri', 'Aku di sini, kamu di sini.'], ['zila', 'Di bola dunia cuma sejengkal.', 'happy'], ['febri', 'Makanya jangan kebanyakan kangen.', 'happy'], ['zila', 'Sejengkal juga jauh.', 'sad']]] },
    jurnal: { B: [[['febri', 'Yang kamu cari tahun berapa?'], ['zila', 'Yang lima tahun terakhir. Yang lama biarin istirahat.', 'happy']], [['febri', 'Rak atas biar aku.', 'happy'], ['zila', 'Hehe.. makasih, tangga.', 'blink']]] }
  },
  seminar: {
    layar: { E: [[['febri', 'Nama kamu besar kali di layar. Cocok.', 'happy']], [['febri', 'Nanti pas sidang fontnya minta dibesarin lagi.', 'happy'], ['zila', 'Jangan😭', 'wow']]] },
    penguji: { L: [[['febri', 'Coba aku jadi penguji. Saudari Zila.'], ['zila', 'Iya, Pak.', 'happy'], ['febri', 'Kenapa Saudari cantik sekali?'], ['zila', 'Pak, itu di luar rumusan masalah.', 'blink']]] }
  },
  pantai: {
    layang: { E: [[['febri', 'Tarik pelan. Jangan disentak.'], ['zila', 'Aku udah pro.', 'happy'], ['febri', 'Talinya kebelit di kaki kamu.', 'wow']], [['febri', 'Kalau putus gimana?'], ['zila', 'Ya kamu lari ngejar.', 'happy'], ['febri', 'Udah kuduga.', 'blink']]] },
    kayu: { L: [[['febri', 'Ini bisa jadi bangku.'], ['zila', 'Bisa jadi naga.', 'happy'], ['febri', '..dari sebelah mana?'], ['zila', 'Dari sebelah aku.', 'blink']]] },
    ban: { L: [[['febri', 'Mau coba masuk?'], ['zila', 'Kalau nyangkut kamu tarik?'], ['febri', 'Foto dulu, baru tarik.', 'happy'], ['zila', 'Jahat😭', 'wow']]] },
    istana: { E: [[['febri', 'Ini parit buat apa?'], ['zila', 'Biar skripsi ga bisa masuk.', 'happy']], [['febri', 'Menaranya kupegangin. Kamu hias.', 'happy'], ['zila', 'Kerang di sini, di sini.. cantik.', 'happy']]] },
    suar: { L: [[['zila', 'Lampu itu muter terus yaa, walaupun ga ada yang liat.'], ['febri', 'Ada. Yang di laut.'], ['zila', 'Kayak kamu kalau nungguin aku online.', 'happy'], ['febri', 'Nah. Persis.', 'happy']]] }
  },
  semadu: {
    parkir: { L: [[['zila', '"Hati-hati, kayunya licin." Pegangan yaa.', 'blink'], ['febri', 'Kamu yang pegangan apa aku?'], ['zila', 'Dua-duanya. Biar kalau jatuh kompak.', 'happy']]] },
    buntal: { L: [[['febri', 'Plastik es kamu mana?'], ['zila', 'Di kantong kamu hehe', 'blink'], ['febri', 'Pantesan basah.', 'wow']]] },
    hammock: { f: async () => { const s = spot('hammock'); G.busy = true; febri.follow = false; const a = febri.go(...near(946, 100)); await zila.go(896, 100); await a; G.busy = true; sit(zila, { x: 897, y: 88, plane: 92, lift: 12, dir: 0 }); febri.dir = 6; for (let i = 0; i < 8; i++) { zila.lift = 12 + (i % 2) * 2; if (i % 2) audio.tone(300, audio.at(), .14, .02, 'triangle', .2, 240); await wait(260); } await talk(next('dhm', [[['zila', 'Pelan. PELAN.', 'wow'], ['febri', 'Ini cuma angin.', 'happy'], ['zila', 'Anginnya punya tangan.', 'blink']], [['febri', 'Merem aja. Aku jagain.', 'happy'], ['zila', 'Kalau aku ketiduran?'], ['febri', 'Ya kutungguin. Ga ke mana-mana juga.', 'happy']]])); stand(...s.at, 0); febri.follow = true; } }
  },
  islamic: {
    sandal: { E: [[['febri', 'Sandalku sebelah punya kamu yaa. Biar ga nyasar.', 'happy']]] },
    jadwal: { E: [[['febri', 'Masih sempat duduk sebentar.'], ['zila', 'Iyaa. Di tepi kolam yaa.', 'happy']]] },
    papan: { L: [[['febri', 'Besar juga yaa.'], ['zila', 'Dulu aku kira ini istana.', 'happy'], ['febri', 'Ga salah-salah amat.', 'happy']]] }
  }
};
/* people notice who is standing next to her */
const EKOR = {
  belang: [[['febri', 'Dia galak ga?'], ['zila', 'Engga. Cuma ke yang ga bawa kerupuk.', 'happy']]],
  apin: [[['apin', 'Abangnya kuat pedas?'], ['febri', 'Kuat bang.', 'happy'], ['zila', 'Bohong bang. Kasih yang biasa.', 'blink']], [['febri', 'Porsinya kok punya dia lebih banyak, bang?', 'blink'], ['apin', 'Langganan, bang.', 'happy'], ['zila', 'Hehe. Nanti kubagi.', 'happy']]],
  naya: [[['naya', 'Ini Kak Febri yaa? Yang sering difoto punggungnya itu?', 'wow'], ['zila', 'Nayaa😭', 'wow'], ['febri', 'Punggungku difoto?', 'happy']], [['naya', 'Kalian lucu. Aku jalan duluan yaa, silau.', 'happy']]],
  rafi: [[['rafi', 'Abangnya orang sini?'], ['febri', 'Bukan bang. Tapi lama-lama hafal jalannya.', 'happy'], ['zila', 'Hafal jalan ke warung mie doang.', 'blink']], [['febri', 'Hati-hati di jalan bang.', 'happy'], ['rafi', 'Siap. Kalian juga, pelan-pelan aja.', 'happy']]],
  pakrt: [[['pakrt', 'Ini siapa, Zila? Sudah lapor belum?', 'blink'], ['febri', 'Febri, Pak. Siap ikut gotong royong.', 'happy'], ['pakrt', 'Nah. Ini baru tamu.', 'happy']], [['pakrt', 'Duduk di teras aja yaa, jangan jauh-jauh.', 'happy'], ['febri', 'Siap, Pak.', 'happy']]],
  dimas: [[['dimas', 'Bang Febri, kalau mau bantu cuci panci boleh lho.', 'happy'], ['febri', 'Hehe.. saya bagian ngabisin aja, Bang.', 'happy']], [['dimas', 'Zila kalau ada Bang Febri, kerjanya senyum terus.', 'happy'], ['febri', 'Masa sih?', 'wow'], ['zila', 'Itu melayani pelanggan namanya, Bang.', 'blink']]],
  rani: [[['rani', 'Oh, pantes Zila hari ini poninya rapi kali.', 'happy'], ['zila', 'Kak Raniii😭', 'wow']], [['febri', 'Dia kalau kerja galak ga Kak?'], ['rani', 'Galak. Ke kompor.', 'happy'], ['zila', 'Kompornya duluan.', 'blink']]],
  lala: [[['lala', 'Kalian rebutan yang terakhir ga?'], ['febri', 'Ga pernah. Aku kalah terus.', 'happy']], [['lala', 'Kalian pesennya sama terus yaa?', 'happy'], ['zila', 'Dia ngikut aku.', 'happy'], ['febri', 'Biar bisa nyicip dua kali.', 'blink']]],
  yoga: [[['febri', 'Dia beneran khusyuk.', 'wow'], ['zila', 'Ssst. Jangan diganggu.', 'happy']]],
  intan: [[['intan', 'Ini yang bikin Zila rajin dandan?', 'happy'], ['zila', 'Aku dandan buat aku sendiri Kak.', 'blink'], ['intan', 'Bagus. Dia dapet bonusnya.', 'happy']], [['febri', 'Kak, yang bikin dia makin cantik itu yang mana?'], ['intan', 'Cerminnya udah bersih aja.', 'happy'], ['zila', 'Udah ih, kalian😭', 'wow']]],
  lia: [[['lia', 'Sendoknya dua kan kak?', 'happy'], ['zila', 'Satu. Biar dia ga minta.', 'blink'], ['febri', 'Dua kak. Tolong.', 'sad']], [['febri', 'Yang dia suka yang mana, kak?'], ['lia', 'Semua, kak.', 'happy'], ['zila', 'Kak Lia jangan jujur kali😭', 'wow']]],
  cutnur: [[['cutnur', 'Yang ini yang jauh itu, Neuk? Udah ga jauh lagi dia.', 'happy'], ['zila', 'Hehe.. iyaa Buk.', 'happy']], [['febri', 'Sedotannya satu aja Buk, ga papa.', 'happy'], ['cutnur', 'Ih. Anak muda.', 'blink'], ['zila', 'Dua Buk. DUA.', 'wow']]],
  salma: [[['salma', 'Yang berdua, duduknya boleh. Bisik-bisiknya jangan.', 'blink'], ['febri', '(ngangguk)', 'happy']], [['febri', '(bisik) Aku boleh duduk?'], ['zila', '(bisik) Boleh. Tapi jangan bikin aku ketawa.', 'blink'], ['salma', '(batuk kecil)', 'blink']]],
  tika: [[['tika', 'KAK. Ini orangnya?!', 'wow'], ['zila', 'Tika, suaranya.', 'blink'], ['tika', 'Maaf. Halo kak. Kakak tinggi.', 'happy'], ['febri', 'Hehe.. halo Tika.', 'happy']], [['tika', 'Kak, aku juga mau dianterin gitu ke kampus.', 'sad'], ['zila', 'Kelarin dulu bab satunya.', 'happy']]],
  fajar: [[['fajar', 'Bang, resepnya apa bisa nemenin orang skripsian?'], ['febri', 'Bawa makanan. Jangan tanya "udah sampai mana".', 'happy'], ['fajar', 'Dicatat bang.', 'happy']], [['fajar', 'Enak yaa kak, ada yang bawain tas.', 'sad'], ['febri', 'Isinya batu kayaknya ini.', 'blink'], ['zila', 'Isinya referensi.', 'happy']]],
  satpam: [[['satpam', 'Mas-nya tamu yaa? Isi buku dulu.', 'happy'], ['febri', 'Keperluannya ditulis apa, Pak?'], ['satpam', 'Biasanya sih "nganter".', 'happy']], [['satpam', 'Mas-nya lagi. Bukunya udah hafal nama Mas.', 'happy'], ['febri', 'Hehe.. masih sama Pak, nganter.', 'happy']]],
  irfan: [[['irfan', 'Ini pendukungnya? Bagus. Ingatkan dia revisi.', 'happy'], ['febri', 'Siap, Pak.', 'happy'], ['zila', 'Aduh. Sekarang dua orang yang ngingetin.', 'sad']], [['febri', 'Dia rajin kan, Pak?'], ['irfan', 'Rajin. Rajin minta waktu tambahan.', 'happy'], ['zila', 'Pak😭', 'sad']]],
  kaoy: [[['kaoy', 'Kamu bisa bawa perahu, Nak?'], ['febri', 'Belum bisa, Apa.'], ['kaoy', 'Bagus. Yang jujur ga gampang tenggelam.', 'happy']], [['febri', 'Ombaknya aman hari ini, Apa?'], ['kaoy', 'Aman. Yang bawa pacar biasanya doanya lebih panjang.', 'happy']]],
  dara: [[['dara', 'Abang, kakak ini kalau nyari kerang sambil nyanyi lho.', 'happy'], ['zila', 'Dara!', 'wow'], ['febri', 'Lagunya apa?', 'happy']], [['febri', 'Dara dapet berapa kerang?'], ['dara', 'Sepuluh! Yang satu buat Abang.', 'happy'], ['zila', 'Kok aku ga dikasih?', 'sad']]],
  din: [[['din', 'Nah, bawa temen. Ikannya yang besar berarti.', 'happy'], ['febri', 'Yang duri dikit ada bang?', 'happy'], ['zila', 'Nanti kupisahin durinya.', 'happy']], [['febri', 'Bang, ajarin milih ikan seger.'], ['din', 'Liat matanya. Bening, berarti jujur.', 'happy'], ['zila', 'Kayak milih orang yaa.', 'happy']]],
  yus: [[['yus', 'Kursinya dua, gelasnya dua. Nah, baru pas.', 'happy']], [['febri', 'Tempatnya enak kak. Bisa lama ini.', 'happy'], ['yus', 'Lama juga boleh. Yang penting pulangnya inget.', 'happy']]],
  amin: [[['amin', 'Ini siapa, Zila?'], ['febri', 'Febri, Teungku.'], ['amin', 'Nah. Ajak ke sini terus yaa, Nak.', 'happy']], [['amin', 'Nah, datang lagi. Jaga Zila baik-baik yaa.', 'happy'], ['febri', 'InsyaAllah, Teungku.', 'happy']]],
  leman: [[['leman', 'Sepatu Mas-nya taruh sebelah sini. Besar kali.', 'happy'], ['febri', 'Hehe.. makasih Pak.', 'happy']], [['febri', 'Sandalnya saya bantu rapiin yaa, Pak.', 'happy'], ['leman', 'Wah. Zila, yang ini bagus.', 'happy'], ['zila', 'Hehe.. iyaa Pak.', 'happy']]],
  mun: [[['mun', 'Abangnya manis apa biasa?'], ['zila', 'Biasa bang. Dianya udah kebanyakan gombal.', 'blink']], [['febri', 'Dua bang. Yang satu jangan terlalu pedas jahenya.'], ['zila', 'Kok inget?', 'happy'], ['febri', 'Kemarin kamu batuk sampai nangis.', 'blink']]],
  ida: [[['ida', 'Ini yang sering diceritain itu yaa?', 'happy'], ['febri', 'Diceritain apa, Buk?', 'wow'], ['zila', 'Ga ada. Makan aja.', 'blink']], [['febri', 'Porsi Zila dibanyakin yaa Buk. Nasinya.', 'happy'], ['ida', 'Udah dari tadi.', 'happy']]],
  mamak: [[['mamak', 'Nak Febri udah makan?'], ['febri', 'Udah Mak, hehe.', 'happy'], ['mamak', 'Makan lagi.', 'happy']], [['febri', 'Ada yang bisa dibantu, Mak?', 'happy'], ['mamak', 'Duduk aja. Zila yang Mamak suruh.', 'blink'], ['zila', 'Lhoo😭', 'wow']]],
  nisa: [[['nisa', 'Eh, sama Febri. Pantes jajannya lama milihnya.', 'happy'], ['febri', 'Saya cuma megangin plastik, Kak.', 'happy']], [['febri', 'Kak, Zila ngutang ga di sini?', 'blink'], ['nisa', 'Rahasia pelanggan.', 'happy'], ['zila', 'Ga pernah!', 'wow']]],
  bangji: [[['bangji', 'Dua kursi yaa? Meja yang itu, adem.', 'happy'], ['febri', 'Makasih bang.', 'happy']], [['bangji', 'Abang kopinya pahit apa manis?'], ['febri', 'Pahit bang. Yang manis udah ada.', 'happy'], ['zila', 'Ih. Di depan orang.', 'blink']]],
  bukros: [[['bukros', 'Wah, berdua. Kapan nih kabar baiknya?', 'happy'], ['zila', 'Buk😭', 'wow'], ['febri', 'Doain aja yaa Buk.', 'happy']], [['febri', 'Bunganya bagus, Buk.', 'happy'], ['bukros', 'Petik satu. Buat yang di sebelah itu.', 'happy']]],
  rara: [[['rara', 'Mau satu kantong atau dipisah, kak?'], ['febri', 'Satu aja kak. Saya yang bawa.', 'happy']], [['febri', 'Dia kalau ke sini lama ga kak?'], ['rara', 'Di rak es krim, lama.', 'happy'], ['zila', 'Itu namanya teliti.', 'blink']]],
  maneh: [[['maneh', 'Kalau dia kepedasan, kamu yang tanggung jawab yaa.', 'blink'], ['febri', 'Air minumnya udah siap, Buk.', 'happy']], [['maneh', 'Kalau berdua, makannya di pondok sana. Anginnya bagus.', 'happy'], ['febri', 'Siap Buk.', 'happy']]],
  wali: [[['wali', 'Berdua ke sini? Jangan berenang jauh-jauh yaa.'], ['febri', 'Siap Bang. Dia kupegangin.', 'happy']], [['febri', 'Ramai hari ini, Bang?'], ['wali', 'Lumayan. Yang pacaran duduknya selalu yang paling ujung.', 'happy'], ['zila', 'Kami di tengah kok!', 'wow']]],
  mala: [[['mala', 'Kacangnya sebungkus berdua yaa? Jangan rebutan.', 'happy'], ['febri', 'Aku bagian ngupas kak.', 'happy'], ['zila', 'Aku bagian makan.', 'blink']], [['febri', 'Kulitnya masuk kantongku aja.', 'happy'], ['mala', 'Nah. Contoh yang baik.', 'happy']]]
};
/* alone, she sometimes sends him a message instead */
const KABAR = {
  kamar: { window: [['', 'Zila motret langitnya, terus dikirim.'], ['fchat', 'Cantik. Aku juga lagi liat ke atas.', 'happy'], ['zila', '(senyum sendiri)', 'happy']], guitar: [['zila', '(ngirim voice note, tiga nada, fals semua)', 'blink'], ['fchat', 'Lagu baru yaa? Judulnya apa?', 'happy'], ['zila', '"Cepetan ke sini, senarnya kendor."', 'happy']], shelf: [['fchat', 'Lagi baca apa?'], ['zila', 'Chat kamu.', 'blink']], plant: [['zila', '(ngirim foto daun baru)', 'happy'], ['fchat', 'Dia tumbuh, aku kangen. Sama-sama nambah.', 'happy']], vinyl: [['zila', 'Kalau ada sayangg, udah kuajak muter nih.', 'sad']], lamp: [['fchat', 'Udah mau tidur?'], ['zila', 'Belum. Nunggu kamu telpon.', 'blink']] },
  rumah: { sofa: [['zila', 'Sebelah sini kosong. Biasanya ada yang ngabisin tempat.', 'sad']], kalender: [['zila', 'Tinggal berapa hari lagi yaa.. satu, dua..', 'happy'], ['fchat', 'Aku juga lagi ngitung.', 'happy'], ['zila', 'Kok bisa pas?!', 'wow']], tv: [['zila', '(ngirim foto TV) Ini episode yang kemarin kita bahas.'], ['fchat', 'Jangan dilanjutin dulu. Tungguin aku.', 'sad']], kompor: [['fchat', 'Udah makan?'], ['zila', 'Ini lagi di depan kompor.'], ['fchat', 'Di depan kompor itu belum makan namanya.', 'blink']], wait: [['zila', 'Sepi. Ga ada yang belok ke sini.', 'sad']] },
  jalan: { teras: [['zila', '(ngirim foto jalan depan rumah)'], ['fchat', 'Bangkunya masih muat dua?', 'happy'], ['zila', 'Muat. Dari tadi kosong sebelah.', 'sad']], mangga: [['zila', 'Kalau sayangg di sini, udah kusuruh manjat.', 'happy']], tebu: [['zila', '(ngirim video kunang-kunang. Gelap semua.)', 'blink'], ['fchat', 'Aku percaya aja itu kunang-kunang.', 'happy']] },
  utama: { bangku: [['fchat', 'Lagi di mana?'], ['zila', 'Taman. Duduk sendiri, tapi tasnya kutaruh di sebelah. Kayak ada orang.', 'sad'], ['fchat', 'Salam buat tasnya.', 'happy']], apotek: [['zila', '"Kamu masih batuk?"'], ['fchat', 'Udah engga. Abis kamu marahin sembuh.', 'happy']], laundry: [['zila', '(ngirim video mesin cuci tiga menit)', 'happy'], ['fchat', 'Kutonton sampai habis.', 'happy']] },
  mixue: { sofa: [['zila', '(foto sofa kosong sebelah) "Booking buat kamu."', 'happy'], ['fchat', 'Jangan dikasih orang.', 'happy']], mesin: [['zila', '"Kamu vanila apa coklat?"'], ['fchat', 'Yang nanti kamu sisain.', 'happy']] },
  studio: { sofa: [['fchat', 'Lama yaa nunggunya?'], ['zila', 'Engga. Chat sama kamu cepet kok waktunya.', 'happy']] },
  mart: { koran: [['zila', '"Zodiak kamu katanya lagi kangen seseorang."'], ['fchat', 'Korannya akurat.', 'happy']] },
  kampus: { mading: [['zila', '(ngirim foto jadwal wisuda)'], ['fchat', 'Aku udah siapin bajunya.', 'happy'], ['zila', 'Skripsinya aja belum kelar😭', 'wow']] },
  perpus: { cerita: [['zila', '(ngirim foto satu kalimat yang digarisbawahi orang)'], ['fchat', 'Itu kita.', 'happy']], globe: [['zila', 'Aku di sini.. kamu di sini. Satu putaran jari.', 'sad']] },
  pantai: { suar: [['zila', '(voice note suara ombak)'], ['fchat', 'Kudengerin sampai tidur.', 'happy']], kayu: [['zila', 'Kayaknya enak duduk di sini berdua.', 'sad']] },
  semadu: { hammock: [['zila', '(foto kaki sama langit)'], ['fchat', 'Itu ayunannya muat dua ga?', 'happy'], ['zila', 'Muat. Putus tapi.', 'blink']] }
};
/*@@LAGI@@*/
/* Febri walks up beside her and looks where she looks */
async function sebelah(s) { const k = febri.x < zila.x ? -1 : 1, c = [k, -k].map(q => near(zila.x + q * 30, zila.y + 3)), ok = c.filter(p => Math.abs(p[0] - zila.x) > 20 && Math.hypot(p[0] - zila.x, p[1] - zila.y) < 54), [x, y] = ok[0] || c[0]; febri.follow = false; G.busy = true; await Promise.race([febri.go(x, y), wait(2600)]); febri.stop(); G.busy = true; febri.dir = Math.hypot(febri.x - zila.x, febri.y - zila.y) < 70 ? s.d ?? 0 : dirOf(zila.x - febri.x, zila.y - febri.y); }
const DUO_BARU = (m, s, D, lama) => async () => {
  const F = withF() && febri.follow && !G.ride; G.ekor = null;
  try {
    if (F && D) {
      if (D.f) return await D.f();
      if (D.B) { await sebelah(s); await talk(next(`b_${m}_${s.id}`, D.B)); G.busy = true; febri.follow = true; }
      const L = D.L?.length ? next(`d_${m}_${s.id}`, D.L) : null;
      if (D.D && L) { await berdua(...D.D); await talk(L); return; }
      if (L || D.lanjut) { await sebelah(s); if (D.pra) await D.pra(); G.busy = true; if (!L) { febri.follow = true; return await lama(); } await talk(L); febri.follow = true; return; }
      if (D.E?.length) G.ekor = next(`e_${m}_${s.id}`, D.E);
    } else if (!F && !febri.vis && KABAR[m]?.[s.id]?.length && next(`k_${m}_${s.id}`, [1, 1, 0])) G.ekor = next(`kb_${m}_${s.id}`, KABAR[m][s.id]);
    const r = await lama(); if (G.ekor && !febri.vis && map.id === m && !G.ride && !G.fading && $('panel').hidden) { const e = G.ekor; G.ekor = null; await talk(e); } return r;
  } finally { G.ekor = null; }
};
for (const m in SPOTS) for (const s of SPOTS[m]) { const D = DUO[m]?.[s.id]; if (s.baru || !D && !KABAR[m]?.[s.id]) continue; s.f = DUO_BARU(m, s, D, s.f); }
for (const k in EKOR) if (CHAT[k]) { const lama = CHAT[k]; CHAT[k] = async (...a) => { if (withF() && febri.follow && map.id !== 'masjid' && !(k === 'rani' && G.q === 8)) G.ekor = next('o_' + k, EKOR[k]); else if (!febri.vis && SENDIRI[k]?.length && next('s2_' + k, [1, 0, 1])) G.ekor = next('s_' + k, SENDIRI[k]); if (G.ekor && withF() && Math.hypot(febri.x - zila.x, febri.y - zila.y) > 58) febri.go(...near(zila.x + (febri.x < zila.x ? -36 : 36), zila.y + 6)); try { const r = await lama(...a); if (G.ekor && !G.ride && !G.fading) { const e = G.ekor; G.ekor = null; await talk(e); } return r; } finally { G.ekor = null; } }; }
const KEDIP = DUO.kamar._mem.E; delete DUO.kamar._mem;
WHO.fchat = ['Febri · chat', 0, 330];
