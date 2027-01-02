/* ================= shopping: goods, the picture catalogue, and what happens when they are used ================= */
const PRODUK = @@PRODUK@@;
/* id: [name, price, description, what Zila says using it, what Febri says seeing it on the shelf] */
const BARANG = {
  es: {
    eskrim: ['Cone vanila', 6000, 'Putih, tinggi, yang paling klasik.', 'Brrr.. manis. Lumer duluan dikit😭', 'Yang klasik. Sama kayak kita.'],
    es_vc: ['Stik vanila lapis coklat', 7000, 'Coklatnya tipis, bunyinya krek.', 'Krek.. nah itu bunyi favoritku.', 'Gigitan pertamanya buat aku yaa.'],
    es_kc: ['Stik coklat kacang', 8000, 'Kacangnya nempel sampai ke ujung.', 'Kacangnya kriuk. Ini baru niat.', 'Ini enak. Aku mau juga satu.'],
    es_st: ['Stik stroberi susu', 5000, 'Pink, lembut, ada bijinya.', 'Pinkk.. lidahku ikut pink ga?', 'Udah kutebak kamu ambil yang pink.'],
    es_mg: ['Stik mangga', 4000, 'Asem dikit di belakang.', 'Seger kalii. Kayak mangga depan rumah, tapi sopan.', 'Mangga depan rumah kapan matangnya?'],
    es_sm: ['Stik semangka', 3000, 'Bentuknya segitiga, bijinya coklat.', 'Bijinya ternyata coklat. Boleh dimakan hehe', 'Bijinya jangan dibuang, itu coklat.'],
    es_kh: ['Stik kacang hijau', 3000, 'Rasa masa kecil.', 'Ini rasa pulang ngaji. Persis.', 'Ini jajanan SD-ku juga.'],
    es_tl: ['Stik talas', 5000, 'Ungunya kalem, manisnya juga.', 'Ungunya cantik. Rasanya kalem.', 'Warnanya lucu. Difoto dulu kan?'],
    es_pl: ['Stik pelangi', 4000, 'Empat warna, empat rasa.', 'Merah dulu.. kuning.. lidahku jadi lampu lalu lintas😭', 'Nanti lidah kamu empat warna.'],
    es_jr: ['Es lilin jeruk', 2000, 'Digigit ujungnya, disedot pelan.', 'Jeruknya asem manis. Abis dalam lima sedotan.', 'Dua ribu dapet bahagia. Hemat.'],
    es_ck: ['Cone coklat kacang', 9000, 'Ujung bawahnya penuh coklat.', 'Yang paling bawah itu hadiahnya.', 'Ujung bawahnya jangan dikasih ke aku. Eh, kasih.'],
    es_cs: ['Cone stroberi', 9000, 'Ada saus merah di ulirannya.', 'Sausnya asem dikit. Pas kali.', 'Hati-hati netes ke baju.'],
    es_cm: ['Cone matcha', 10000, 'Hijau, agak pahit di awal.', 'Pahit dikit, terus manis. Kayak bab dua.', 'Rasa rumput mahal. Aku tetep mau.'],
    es_cc: ['Cup coklat', 7000, 'Dua bola, ada serutannya.', 'Dua bola. Satu buat sekarang, satu buat sekarang juga.', 'Sendoknya minta dua yaa.'],
    es_cv: ['Cup vanila biskuit', 7000, 'Remah biskuitnya banyak.', 'Biskuitnya udah lembek. Justru itu enaknya.', 'Remahnya banyak. Adil kalau dibagi.'],
    es_cd: ['Cup durian', 8000, 'Wanginya keluar sebelum dibuka.', 'Duriannya kerasa kali. Satu toko tau aku makan ini.', 'Aku jaga jarak dulu yaa. Bercanda.'],
    es_mc: ['Mochi coklat', 8000, 'Isi dua, kulitnya kenyal.', 'Kenyal.. ini kayak nyubit pipi sendiri.', 'Isi dua. Pas.'],
    es_ms: ['Mochi stroberi', 8000, 'Isi dua, tengahnya merah.', 'Tengahnya asem. Kaget, tapi suka.', 'Satu kamu, satu aku. Ga ada tawar.'],
    es_md: ['Mochi durian', 9000, 'Isi dua, kuning lembut.', 'Lembut kali. Kayak selimut, tapi dimakan.', 'Kalau durian, kamu yang mulai.'],
    es_sw: ['Sandwich es krim', 6000, 'Biskuit coklat dua lapis.', 'Gigit pelan-pelan biar ga meleber dari samping😭', 'Ini makannya harus cepet. Kamu bisa?'],
    es_tub: ['Tub tiga rasa', 28000, 'Coklat, vanila, stroberi. Satu keluarga.', 'Satu sendok tiap rasa. Terus diulang. Terus diulang lagi.', 'Ini buat serumah, apa buat kamu?']
  },
  minum: {
    air: ['Air mineral', 4000, 'Dingin. Yang paling bener.', 'Glek.. glek.. seger.', 'Nah, ini dulu baru yang lain.'],
    air_b: ['Air mineral besar', 7000, 'Cukup buat seharian.', 'Setengah botol sekali tarik. Haus rupanya.', 'Aku yang bawain, ini berat.'],
    teh: ['Teh melati', 5000, 'Manisnya pas.', 'Mmm.. wangi melatinya.', 'Teh kamu banget ini.'],
    teh_a: ['Teh apel', 6000, 'Segar, ada asemnya.', 'Apelnya kerasa. Seger.', 'Apelnya beneran apa kenangan?'],
    teh_h: ['Teh hijau', 6000, 'Ga terlalu manis.', 'Ga manis-manis amat. Akunya udah cukup.', 'Lagi mode sehat yaa?'],
    teh_t: ['Teh tarik', 8000, 'Creamy, busanya tebal.', 'Creamy kali. Kumisku putih ga?', 'Busanya nanti nempel di bibir kamu.'],
    susu: ['Susu coklat', 7000, 'Ada sedotannya, harus ditusuk.', 'Sedotannya bengkok duluan. Tapi enak hehe', 'Sini aku yang tusuk sedotannya.'],
    susu_s: ['Susu stroberi', 7000, 'Pink di luar, pink di dalam.', 'Pinkk. Udah pasti enak.', 'Kotaknya aja udah kamu.'],
    susu_p: ['Susu pisang', 7000, 'Kuning lembut.', 'Pisangnya lembut. Habis duluan dari sedotannya.', 'Ini kesukaanku dari dulu.'],
    susu_v: ['Susu vanila', 7000, 'Kalem, cocok sebelum tidur.', 'Kalem rasanya. Jadi pengen selimutan.', 'Minum ini terus jangan begadang.'],
    kopi_s: ['Kopi susu gula aren', 12000, 'Teman nugas.', 'Nahh.. mata langsung kebuka. Skripsi, aku datang.', 'Satu buat aku. Biar melek nemenin kamu.'],
    kopi_h: ['Kopi hitam kaleng', 9000, 'Pahit. Jujur orangnya.', 'Pahitt😭 siapa yang nyuruh aku beli ini', 'Ini punyaku. Kamu nanti nyengir.'],
    jus_j: ['Jus jeruk', 9000, 'Ada bulirnya.', 'Bulirnya ikut keminum. Seger.', 'Vitamin C. Bagus, lanjutkan.'],
    jus_b: ['Jus jambu', 9000, 'Kental, warnanya cantik.', 'Kental kalii. Ini minum apa makan.', 'Katanya ini bagus buat kulit.'],
    soda_l: ['Soda lemon', 8000, 'Gelembungnya galak.', 'Ssshh.. nyengat hidung. Lagi.', 'Jangan dikocok. JANGAN.'],
    soda_s: ['Soda stroberi', 8000, 'Merah, rame di mulut.', 'Rame di mulut. Kayak pesta kecil.', 'Merahnya serius kali.'],
    soda_a: ['Soda anggur', 8000, 'Ungu, manis.', 'Lidahku pasti ungu. Yaudah.', 'Nanti kita ungu berdua.'],
    yog: ['Yogurt stroberi', 9000, 'Asem, kental, dingin.', 'Asem! Tapi perutku bilang makasih.', 'Muka asemnya keluar dikit tuh.'],
    iso: ['Minuman isotonik', 8000, 'Buat yang habis jalan jauh.', 'Langsung keisi lagi baterainya.', 'Habis muter seharian emang perlu ini.'],
    kel_k: ['Air kelapa kotak', 8000, 'Kalau ga sempat ke Cut Nur.', 'Seger. Tapi Cut Nur tetep juaranya.', 'Jangan sampai Cut Nur liat.'],
    teh_p: ['Es teh plastik', 3000, 'Diikat karet, ada es batunya.', 'Seger kali. Plastiknya kupegang dua tangan hehe', 'Ini yang paling enak. Ga ada lawan.'],
    sirup: ['Es sirup merah', 3000, 'Warnanya ga main-main.', 'Bibirku ga usah pakai lipstik lagi ini😭', 'Bibirnya jadi merah. Lucu.']
  },
  camilan: {
    keripik: ['Keripik kentang asin', 9000, 'Separuh isinya angin.', 'Krauk. Isinya dikit, bahagianya banyak.', 'Yang kamu beli itu anginnya.'],
    kr_b: ['Keripik balado', 9000, 'Merahnya nempel di jari.', 'Pedes dikit.. jariku merah semua.', 'Jari kamu nanti kubersihin tisu.'],
    kr_r: ['Keripik rumput laut', 10000, 'Tipis, gurih.', 'Gurih kali. Tangannya masuk terus sendiri.', 'Ini bahaya. Ga bisa berhenti.'],
    kr_k: ['Keripik keju', 10000, 'Bubuk kejunya niat.', 'Bubuknya di bibir semua ya? Biarin.', 'Bubuk kejunya nanti di pipi kamu.'],
    kr_s: ['Singkong pedas', 8000, 'Levelnya ditulis kecil-kecil.', 'Huahh.. levelnya harusnya ditulis besar😭', 'Kamu baca levelnya dulu ga?'],
    kr_j: ['Jajanan jagung', 2000, 'Jadul. Ada hadiah stikernya.', 'Dapet stiker kucing! Ini buat Oyen.', 'Stikernya buat siapa?'],
    pop: ['Popcorn karamel', 12000, 'Buat nonton TV di tikar.', 'Karamelnya nempel di gigi. Worth it.', 'Nanti nonton bareng yaa.'],
    coklat: ['Coklat susu', 12000, 'Buat hari yang agak berat.', 'Nahh.. mendingan dikit harinya.', 'Harinya berat yaa? Sini, cerita.'],
    ck_a: ['Coklat almond', 15000, 'Almondnya utuh.', 'Almondnya utuh, moodku juga.', 'Patahin dua. Yang besar buat kamu.'],
    ck_m: ['Coklat matcha', 15000, 'Hijau, mewah dikit.', 'Mewah kali rasanya. Aku pelan-pelan aja.', 'Hijau lagi, hijau lagi.'],
    waf: ['Wafer coklat', 6000, 'Berlapis-lapis.', 'Kubuka selapis-selapis. Emang gitu cara makannya.', 'Kamu pasti makannya selapis-selapis.'],
    waf_k: ['Wafer keju', 6000, 'Asin manis.', 'Kejunya asin manis. Nagih.', 'Yang ini aku suka.'],
    bis: ['Biskuit krim', 7000, 'Diputar, dijilat, dicelupin.', 'Diputar dulu. Krimnya ikut yang kanan hehe', 'Diputar dulu baru dimakan kan?'],
    stk: ['Stik coklat', 10000, 'Ujungnya ga ada coklatnya.', 'Tinggal ujung polosnya. Siapa yang mau?', 'Ujung polosnya buat aku. Aku tau kok.'],
    kct: ['Kacang kulit', 7000, 'Kulitnya lebih banyak dari isinya.', 'Satu.. satu lagi.. kok kulitnya segunung.', 'Aku yang ngupas, kamu yang makan.'],
    gummy: ['Permen kenyal anggur', 6000, 'Bentuknya beruang.', 'Maaf yaa beruang kecil. Kepalanya dulu.', 'Kamu tega makan beruangnya?'],
    permen: ['Permen jahe', 2000, 'Anget di tenggorokan.', 'Anget.. enak buat tenggorokan.', 'Ini buat aku kalau batuk kan?'],
    per_m: ['Permen mint', 2000, 'Dinginnya sampai hidung.', 'Dinginn.. napasku jadi kulkas.', 'Mau ketemu siapa pakai mint segala?'],
    per_s: ['Permen stroberi', 2000, 'Kecil, pink, cepet habis.', 'Dikunyah. Aku ga sabaran orangnya.', 'Diemut, jangan dikunyah.'],
    lol: ['Lolipop besar', 5000, 'Lebih besar dari mulut.', 'Ini habisnya besok kayaknya😭', 'Umur kamu berapa sih? Hehe.']
  },
  mi: {
    mi: ['Mi instan goreng', 3500, 'Dimasak di rumah aja.', 'Pakai telur, pakai cabe. Mamak pura-pura ga liat.', 'Nanti dimasakin dua yaa.'],
    mi_s: ['Mi kuah soto', 3500, 'Kuahnya kuning, cocok hujan-hujan.', 'Kuahnya diseruput sampai bunyi. Di rumah sendiri kok.', 'Simpan buat pas hujan.'],
    mi_k: ['Mi kuah kari', 3500, 'Wanginya sampai teras.', 'Oyen langsung bangun nyium wanginya.', 'Wangi kari bikin laper.'],
    mi_p: ['Mi pedas hitam', 15000, 'Yang bungkusnya udah galak.', 'PEDES. Susu mana susu😭', 'Kamu yakin? Terakhir kamu nangis.'],
    mi_a: ['Mi Aceh instan', 5000, 'Versi buru-buru.', 'Lumayan. Tapi jangan bilang Bang Apin.', 'Bang Apin sakit hati ga yaa.'],
    mi_c: ['Mi cup ayam', 8000, 'Tinggal tuang air panas.', 'Tiga menit itu lama kali kalau lapar.', 'Nunggu tiga menitnya bareng.'],
    mi_cs: ['Mi cup udang', 8000, 'Udangnya kecil, tapi ada.', 'Udangnya lima. Kuhitung.', 'Udangnya buat kamu semua.']
  },
  makan: {
    roti: ['Roti sobek coklat', 9000, 'Masih lembut.', 'Lembut kali. Disobek kecil-kecil biar lama abisnya.', 'Sobeknya jangan yang besar semua buat kamu.'],
    rt_k: ['Roti sobek keju', 9000, 'Atasnya keju parut.', 'Kejunya jatuh. Kupungutin. Kumakan.', 'Kejunya banyak. Bagus.'],
    rt_t: ['Roti tawar', 14000, 'Buat sarapan seminggu.', 'Selembar, dilipat, hap. Sarapan selesai.', 'Besok sarapannya jangan di-skip.'],
    sdw: ['Sandwich telur', 12000, 'Selada, telur, keju.', 'Kenyang. Seladanya kumakan juga, sehat kan.', 'Nah, ini makan. Bukan jajan.'],
    don: ['Donat gula warna', 7000, 'Lubangnya gratis.', 'Mesesnya nempel di pipi. Biarin lucu.', 'Meses di pipi kamu nanti kuambilin.'],
    oni: ['Nasi kepal ayam', 10000, 'Segitiga, ada rumput lautnya.', 'Nori-nya sobek, nasinya berantakan. Tapi enak😭', 'Bukanya dari angka satu, sayangg.'],
    sos: ['Sosis bakar', 9000, 'Hangat dari pemanas.', 'Sosnya netes. Selamat, bukan ke baju.', 'Aku gigit ujungnya yaa.'],
    tlr_r: ['Telur rebus', 4000, 'Kuningnya pas.', 'Kuningnya dulu. Putihnya belakangan.', 'Kuningnya kamu, putihnya aku?']
  },
  dapur: {
    minyak: ['Minyak goreng 1 L', 21000, 'Buat dapur Mamak.', '', 'Titipan Mamak jangan sampai lupa.'],
    gula: ['Gula pasir', 18000, 'Titipan Mamak. Jangan dicemilin.', '', 'Kamu udah manis, ngapain beli gula.'],
    garam: ['Garam', 3000, 'Yang halus.', '', 'Garam dikit, drama jangan.'],
    kecap: ['Kecap manis', 11000, 'Buat telur ceplok.', '', 'Telur ceplok pakai ini. Mantap.'],
    sambal: ['Saus sambal', 10000, 'Botolnya jangan dikocok kebalik.', '', 'Yang ini ga usah banyak-banyak.'],
    telur: ['Telur isi 6', 15000, 'Bawanya pelan-pelan.', '', 'Aku aja yang bawa. Aku ga lari-lari.'],
    tepung: ['Tepung terigu', 13000, 'Buat gorengan hujan-hujan.', '', 'Bau-baunya bakal ada bakwan.'],
    tehc: ['Teh celup', 9000, 'Isi dua puluh lima.', '', 'Stok teh kamar kamu udah mau abis kan?'],
    kopib: ['Kopi bubuk', 12000, 'Kopi Gayo, wanginya jujur.', '', 'Ini buat aku kalau main ke rumah?'],
    skm: ['Susu kental manis', 13000, 'Buat martabak, buat sanger.', '', 'Jangan diminum langsung dari kaleng.'],
    beras: ['Beras 2 kg', 30000, 'Mamak pasti senyum.', '', 'Sini, yang berat aku.']
  },
  rawat: {
    masker: ['Masker wajah mawar', 10000, 'Lima belas menit, jangan ketawa.', 'Lima belas menit ga boleh ketawa. Gagal di menit kedua😭', 'Jangan suruh aku pakai juga. Ya udah, satu.'],
    msk_a: ['Masker lidah buaya', 10000, 'Dingin di muka.', 'Dinginn. Mukaku kayak masuk kulkas.', 'Muka kamu udah kinclong gitu.'],
    tisu: ['Tisu', 6000, 'Jaga-jaga kalau nonton film sedih.', 'Buat lap tangan. Belum nangis kok hari ini.', 'Buat film sedih yang kemarin itu kan?'],
    tis_b: ['Tisu basah', 9000, 'Wangi bedak bayi.', 'Lap tangan, lap meja, lap spion. Serba guna.', 'Ini selalu kepake kalau sama kamu.'],
    sampo: ['Sampo melati', 18000, 'Busanya banyak.', 'Kusimpan buat nanti keramas. Wanginya enak kali.', 'Ohh.. jadi ini wangi rambut kamu.'],
    sabun: ['Sabun cair', 16000, 'Pompanya ga macet.', 'Cuci tangan dulu. Dua puluh detik.', 'Busanya jangan dimainin.'],
    odol: ['Pasta gigi', 9000, 'Mint, dinginnya pas.', 'Kusimpan. Nanti malam sikat gigi, janji.', 'Dipencet dari bawah yaa, jangan tengah.'],
    sunsc: ['Sunscreen', 35000, 'Buat ke Ujong Blang.', 'Dua jari, rata ke muka. Siap ke pantai.', 'Oles ulang tiap dua jam yaa.'],
    handc: ['Krim tangan', 22000, 'Wangi, ga lengket.', 'Tanganku lembut kali. Siapa mau pegang?', 'Coba sini tangannya.'],
    lipb: ['Lip balm', 18000, 'Pink tipis.', 'Nahh.. ga kering lagi. Senyum dulu.', 'Yang itu cocok. Ga usah tebal-tebal.'],
    mkp: ['Minyak kayu putih', 15000, 'Senjata semua Mamak.', 'Oles dikit di perut. Anget.. udah kayak Mamak.', 'Buat aku kalau masuk angin.'],
    ples: ['Plester lucu', 5000, 'Gambarnya hati.', 'Ga luka sih. Ditempel di jari aja, lucu.', 'Semoga ga kepake yaa.'],
    jepit: ['Pita rambut', 12000, 'Pink, polkadot.', 'Dipasang.. miring dikit.. nah. Cantik.', 'Pakai sekarang. Aku mau liat.'],
    jep_b: ['Jepit bunga', 10000, 'Isi dua, beda motif.', 'Satu kiri, satu kanan. Simetris.. hampir.', 'Yang stroberi lucu. Yang pakainya juga.']
  },
  kucing: {
    kuc: ['Makanan kucing', 14000, 'Oyen udah tau bunyinya.', '', 'Oyen makannya lebih terjamin dari aku.'],
    kuc_t: ['Snack tuna Oyen', 8000, 'Dipencet dari ujung, dijilat.', '', 'Nanti aku yang pegang, biar dia suka aku.']
  },
  rias: {
    lipstik: ['Lipstik maroon', 25000, 'Dari Beauty Studio. Dipakai dikit aja.', 'Maroon tua.. cantik kali warnanya.', 'Maroon. Udah kutebak dari pintu.'],
    lip_r: ['Lipstik rose', 25000, 'Merah mawar, kalem.', 'Rose-nya lembut. Ini buat sehari-hari.', 'Yang ini manis.'],
    lip_n: ['Lipstik nude', 25000, 'Kayak bibir sendiri, tapi lebih rapi.', 'Nude. Orang ga sadar aku pakai, tapi aku sadar.', 'Emang itu pakai? Oh, iya ya.'],
    blush: ['Blush on', 30000, 'Sekali sapu aja.', 'Sekali sapu.. dua kali.. stop. Stop, Zila.', 'Kamu ga pakai itu juga pipinya merah.'],
    parfum: ['Parfum melati', 30000, 'Wangi bunga, ga nusuk.', 'Semprot dikit. Nahh.. wangi.', 'Ini wangi yang kuingat.'],
    par_v: ['Parfum vanila', 30000, 'Manis, kayak kue.', 'Wangi kue. Aku jadi lapar sendiri😭', 'Wangi kue. Bahaya, nanti kugigit.']
  },
  kue: {
    timphan: ['Timphan', 3000, 'Masih anget, dibungkus daun pisang.', 'Mmm.. lembut kali. Srikayanya banyak.', 'Aku ga bisa nolak timphan.'],
    kerupuk: ['Kerupuk', 1000, 'Bunyinya ga bisa dirahasiain.', 'Krauk.. krauk.. satu lagi ah.', 'Kedengeran sampai ujung jalan.'],
    keuk: ['Keukarah', 5000, 'Kayak sarang burung, renyah.', 'Renyahnya ga main-main. Remahnya ke mana-mana.', 'Kayak sarang burung. Kok bisa yaa.'],
    bhoi: ['Bhoi ikan', 6000, 'Bolu kering bentuk ikan.', 'Ekornya dulu. Ikannya ga protes.', 'Oyen jangan sampai liat bentuknya.'],
    meus: ['Meuseukat', 15000, 'Putih, diukir bunga. Ada nanasnya.', 'Lembut, ada nanasnya. Ukirannya kumakan terakhir.', 'Biasanya ini ada di acara nikahan.'],
    dodol: ['Dodol Aceh', 8000, 'Lengket, manis, sabar ngaduknya.', 'Lengket di gigi. Diem dulu lima menit.', 'Kalau kamu makan ini, sunyi kita.'],
    seupet: ['Kue seupet', 6000, 'Tipis, dilipat kayak kipas.', 'Kress.. tipis kali. Tiga sekaligus boleh?', 'Lipatannya rapi. Kayak surat.']
  },
  mixue: {
    mx_c: ['Cone dua rasa', 10000, 'Coklat sama vanila, muter bareng.', 'Coklat, vanila, coklat, vanila. Ga usah milih.', 'Muter bareng. Ga ada yang duluan.'],
    sundae: ['O Choco Sundae', 16000, 'Coklatnya sampai dasar.', 'Coklatnya sampai dasar. Omayygaddd..', 'Sendoknya dua yaa kak.'],
    mx_s: ['Strawberry Sundae', 16000, 'Saus stroberinya banyak.', 'Stroberinya asem manis. Cantik lagi.', 'Pink. Ya udah, jelas.'],
    mx_m: ['Mango Sundae', 16000, 'Mangganya potongan beneran.', 'Mangganya beneran mangga. Terharu.', 'Yang ini aku mau nyicip.'],
    boba: ['Twin Topping Milk Tea', 20000, 'Boba sama pudding.', 'Bobanya nyangkut di sedotan. Perjuangan.', 'Bobanya buat kamu, puddingnya aku.'],
    bb_g: ['Brown Sugar Boba', 22000, 'Gula arennya ngalir di gelas.', 'Aduk dulu.. nahh. Manisnya ga kira-kira.', 'Cantik gelasnya. Difoto dulu kan.'],
    bb_t: ['Taro Milk Tea', 18000, 'Ungu, creamy.', 'Taronya lembut. Ungunya bikin senyum.', 'Ungu lagi favoritmu sekarang?'],
    lem: ['Es lemon segar', 10000, 'Lemonnya diperas depan kita.', 'Aseeem. Seger. Aseeem lagi.', 'Muka kamu pas asem itu lucu.'],
    tea_p: ['Peach Tea', 14000, 'Wangi, ringan.', 'Wangi kali. Kayak minum parfum, tapi boleh.', 'Ringan. Cocok buat ngobrol lama.'],
    mx_k: ['Es kopi krim', 15000, 'Krimnya dulu, kopinya nyusul.', 'Krimnya dulu.. terus kopinya ngagetin.', 'Ini aku. Satu.']
  },
  kantin: {
    gurih: ['Nasi gurih', 12000, 'Dari kantin Buk Ida. Sambalnya pisah.', 'Mmm.. gurihnya pas. Sambalnya dikit aja, trauma😭', 'Nah. Makan dulu, baru skripsi.'],
    bakso: ['Bakso', 15000, 'Tiga bulat, kuahnya bening.', 'Kuahnya dulu. Bulatnya belakangan. Yang besar terakhir.', 'Yang besar pasti kamu simpan terakhir.'],
    gorengan: ['Gorengan', 5000, 'Isi tiga. Cabenya ikut.', 'Tiga-tiganya abis. Ga sadar.', 'Isi tiga, orangnya dua. Gimana ini.'],
    piscok: ['Pisang coklat', 6000, 'Coklatnya meleleh.', 'Panas! Panas! Enak! Panas!', 'Tiup dulu, sayangg.'],
    timun: ['Es timun', 5000, 'Serutannya banyak.', 'Seger kalii. Langsung ga jadi ngantuk.', 'Seger. Dua yaa.'],
    esjr: ['Es jeruk peras', 6000, 'Diperas pas dipesan.', 'Jeruknya baru diperas. Kerasa bedanya.', 'Aku ini aja.'],
    sanger: ['Sanger', 8000, 'Kopi susu saring, banyak busanya.', 'Mmm.. busanya nempel di bibir hahaha', 'Sanger satu, obrolannya banyak.'],
    jagung: ['Jagung', 7000, 'Manis. Enaknya dibakar di api unggun.', 'Kriuk. Manisnya sampai gigi.', 'Bakarnya aku bantuin.']
  }
};
Object.assign(BARANG, {
  masak: { /* made at home, never sold */
    nasgor: ['Nasi goreng telur', 15000, 'Masakan sendiri. Kecapnya pas.', 'Enakk.. ini aku lho yang masak. AKU.', 'Ini enak beneran. Aku ga lagi sopan.'],
    telurd: ['Telur dadar', 8000, 'Pinggirnya garing.', 'Pinggirnya garing, tengahnya lembut. Waw.', 'Sederhana tapi nampar. Nasinya mana?'],
    panc: ['Pancake', 15000, 'Empuk, agak miring.', 'Empukk.. kayak bantal. Bantal manis.', 'Yang paling bulat buat kamu.'],
    don_r: ['Donat rumahan', 12000, 'Bolongnya ga di tengah. Ga papa.', 'Donat! Buatan sendiri! Bolongnya agak ke kiri.', 'Jadi.. mana donatnya? Oh. Ini donatnya.'],
    mi_r: ['Mi kuah telur', 10000, 'Telurnya masih setengah matang.', 'Kuahnya dulu.. aaahh. Jangan laporin ke siapa-siapa.', 'Mie lagi? Ya udah. Aku minta kuahnya.'],
    tehm: ['Teh manis anget', 5000, 'Dari termos dapur.', 'Anget.. langsung tenang.', 'Manisnya pas. Yang bikin juga.'],
    kopit: ['Kopi susu rumahan', 8000, 'Buat yang revisi.', 'Melek! ..Dikit.', 'Jangan dua gelas yaa. Nanti kita telponan sampai subuh lagi.']
  },
  kado: {
    gelangb: ['Gelang bunga', 15000, 'Bunga kecil-kecil, talinya bisa digeser.', 'Cantik ga si? Bunganya keciil kali 🤏🏻', 'Beli dua. Satu aku.'],
    bunga: ['Buket daisy', 25000, 'Putih kuning, dibungkus kertas cokelat.', 'Daisy! Mau semuanya sebenernya.', 'Aku yang beliin. Kamu pura-pura ga liat.'],
    topi: ['Topi pantai', 30000, 'Lebar, pitanya maroon.', 'Silau? Ga lagi. Kece? Iya.', 'Muka kamu jadi ga keliatan. Rugi aku.'],
    kaos: ['Kaos biru', 60000, 'Ukuran L. Entah buat siapa.', 'Ini buat.. ya ada lah orangnya.', 'Ukurannya kok pas di aku ya?'],
    ganci: ['Gantungan bebek', 10000, 'Bebek kecil dari karet.', 'Bunyi kalau dipencet! Ngik!', 'Sodaranya Paw Paw.'],
    pawpaw: ['Paw Paw', 0, 'Bebek kuning kesayangan. Gendut dikit.', 'Paw Paww, sini sama Mama.', 'Paw Paw lebih sering dipeluk dari aku.'],
    kado: ['Kado dari Febri', 0, 'Masih dibungkus. Agak berat sebelah.', 'Dari sayangg..', 'Bukanya pelan-pelan.'],
    kado_f: ['Kado buat Febri', 0, 'Udah dibungkus. Jangan sampai ketauan.', 'Sstt. Jangan bilang dia.', 'Itu apa?']
  },
  tulis: {
    notes: ['Notes kecil', 8000, 'Muat di saku. Halamannya polos.', 'Buat nyatet ide. Sama gambar kucing.', 'Halaman pertamanya jatahku.'],
    pulpen: ['Pulpen tiga warna', 7000, 'Merah, biru, hitam. Cetek cetek.', 'Cetek cetek cetek. Nagih bunyinya.', 'Cetek sekali lagi, kusita.'],
    stiker: ['Stiker lucu', 6000, 'Kucing, bebek, sama hati.', 'Lucu kaliii.. sayang mau ditempel.', 'Tempel satu di laptopku. Di tengah.']
  },
  obat: {
    vit: ['Vitamin C', 12000, 'Rasa jeruk. Satu hari satu.', 'Asem manis. Ini obat apa permen?', 'Satu aja. Aku hitung.'],
    angin: ['Minyak angin', 9000, 'Hangat di pelipis.', 'Nahh.. baunya kayak Nenek. Langsung sembuh.', 'Sini kuolesin. Merem, nanti pedih.'],
    madu: ['Madu sachet', 5000, 'Buat tenggorokan yang kebanyakan cerita.', 'Maniss.. tenggorokanku berterima kasih.', 'Suaranya dijaga. Itu lagu favoritku.']
  }
});
/* from out of town: kind of thing first */
const LUAR_KOTA = {
  kue: { jajan: ['Jajan pasar', 12000, 'Klepon, lapis, cenil. Di atas daun pisang.', 'Kleponnya meletus di mulut! Gula semua!', 'Hati-hati, yang hijau itu ada jebakannya.'], bakpia: ['Bakpia kacang hijau', 32000, 'Isi sepuluh, masih anget dari loyang.', 'Kulitnya tipis, isinya lembut. Sepuluh itu sedikit yaa.', 'Yang ini buat Mamak. Yang kita makan satunya lagi.'] },
  makan: { gudeg: ['Gudeg komplit', 24000, 'Nangka muda, telur, krecek pedas.', 'Manis! Nasinya manis, telurnya manis.. aku juga manis.', 'Sambal kreceknya punyaku. Kamu ga kuat.'], pecel: ['Pecel Mbok Nah', 14000, 'Sayur, bumbu kacang, kerupuk gendar.', 'Sayurnya banyak. Berarti ini sehat. Nambah ah.', 'Kamu makan sayur? Aku perlu foto.'], kucnas: ['Nasi kucing', 4000, 'Segenggam, sambal teri, dibungkus kertas.', 'Kecil. Ini dihitung camilan kan yaa.', 'Satu buat kamu, satu buat kamu lagi.'], rawon: ['Rawon', 28000, 'Kuah hitam, tauge pendek, telur asin.', 'Hitam, tapi enak kali. Kok bisa.', 'Ini rasa rumahku.'] },
  minum: { joss: ['Kopi joss', 8000, 'Kopi tubruk, dicelup arang merah.', 'JOSS! Kopinya marah, terus jadi lembut.', 'Kayak kamu pagi-pagi.'], ronde: ['Wedang ronde', 12000, 'Kuah jahe, bola-bola isi kacang.', 'Bola-bolanya lucu. Kumakan duluan biar ga diambil.', 'Aku cuma kebagian kuahnya yaa.'], jamu: ['Jamu beras kencur', 8000, 'Dari gendongan Mbah Darmi.', 'Ini yang ga pahit. Aku udah belajar dari pengalaman.', 'Sekali teguk. Jangan dipikirin.'], wedang: ['Wedang uwuh', 12000, 'Merah, ada daun dan kayunya.', 'Ini minuman apa halaman rumah? ..Tapi anget.', 'Daunnya jangan ikut dimakan.'] },
  kado: { blang: ['Blangkon', 45000, 'Batik coklat, ada mondolan di belakang.', 'Kamu jadi kayak pangeran. Yang suka gorengan.', 'Kepalaku jadi berwibawa. Dari belakang doang.'], wayang: ['Wayang kulit kecil', 55000, 'Arjuna. Gagangnya tanduk.', 'Ini Arjuna? Kurus yaa. Kayak kurang makan gudeg.', 'Arjunanya kamu taruh dekat Paw Paw. Biar akur.'], lurik: ['Tas lurik', 65000, 'Tenun garis, muat buku sama camilan.', 'Muat skripsi sama tiga roti. Pas.', 'Garisnya ga ada yang miring. Beda sama jalan kamu.'], bukut: ['Buku catatan tua', 28000, 'Sampulnya kain, halamannya masih kosong.', 'Bau buku tua. Kutulis pelan-pelan aja.', 'Halaman pertama jangan diisi dulu. Kita isi bareng.'], kitir: ['Kitiran', 7000, 'Baling-baling warna-warni.', 'Muter! Liat, muter! Aku umur berapa yaa.', 'Umur segini masih lari-lari bawa kitiran. Aku suka.'], andongm: ['Andong kayu mini', 38000, 'Roda sama pintunya bisa gerak.', 'Kudanya ga ikut. Ya udah, Oyen aja yang narik.', 'Oyen bakal tidur di dalamnya. Liat aja.'], batik: ['Kain batik kawung', 95000, 'Motifnya irisan buah kawung. Dicanting tangan.', 'Alus kali.. ini ga boleh dipotong, dipandang aja.', 'Motifnya buat orang yang hatinya bersih. Ya kamu.'], magnet: ['Magnet kulkas Jogja', 15000, 'Tugu sama gunung. Kecil.', 'Ditempel di kulkas Mamak, biar Mamak ikut jalan-jalan.', 'Kulkas kamu nanti penuh. Aku bantuin isi.'] }
};
Object.assign(BARANG.kucing, { sikat: ['Sikat bulu', 18000, 'Bulunya rontok, hatinya senang.', 'Yen, sini. Salon dibuka.', 'Bulunya bisa jadi satu kucing lagi.'], bola: ['Bola lonceng', 9000, 'Kricing kricing.', 'Kricing! Oyen langsung nengok.', 'Jangan dilempar jam dua pagi yaa.'], sampo_k: ['Sampo kucing', 16000, 'Wangi bedak bayi.', 'Oyen belum tau. Jangan bilang.', 'Semoga kita selamat.'] });
const JENIS = {}, INFO = {}; for (const c in BARANG) for (const k in BARANG[c]) { const b = INFO[k] = BARANG[c][k]; JENIS[k] = c === 'mixue' ? (['mx_c', 'sundae', 'mx_s', 'mx_m'].includes(k) ? 'es' : 'minum') : ['timun', 'esjr', 'sanger'].includes(k) ? 'minum' : c === 'kantin' || c === 'masak' && !k.startsWith('kopit') && k !== 'tehm' ? 'makan' : c === 'masak' ? 'minum' : c; ITEM[k] = [b[0], b[2]]; }
for (const c in LUAR_KOTA) for (const k in LUAR_KOTA[c]) { const q = INFO[k] = LUAR_KOTA[c][k]; JENIS[k] = c; ITEM[k] = [q[0], q[2]]; }
/* stall food that has an icon in the bag but no drawing in the big catalogue sheet */
Object.assign(INFO, { kelapa: ['Kelapa muda', 15000, 'Dibuka di depan mata. Sedotannya dua.', 'Seger kalii. Nanti dagingnya dikerok yaa.', 'Airnya kamu. Dagingnya aku.'], pisang: ['Pisang goreng', 8000, 'Baru diangkat, pinggirnya garing.', 'Panas! Tapi ga bisa nunggu.', 'Tiup dulu. Lidah kamu itu langganan kebakar.'], kacang: ['Kacang rebus', 8000, 'Masih ngebul, dibungkus kertas.', 'Kacang rebus itu ga bisa makan satu.', 'Kulitnya taruh di tanganku aja.'], kapas: ['Permen kapas', 12000, 'Besar di luar, angin di dalam.', 'Lengket! Jariku lengket semua!', 'Sobekin dikit. Bukan segitu dikitnya.'] }); ITEM.kapas ||= ['Permen kapas', 'Besar di luar, angin di dalam.']; JENIS.kapas ||= 'kue';
for (const [k, n, t] of [['charger', 'Charger', 'Kabelnya udah dilakban sekali.'], ['jaket', 'Jaket tebal', 'Buat kota yang dinginnya ga sopan.'], ['kamera', 'Kamera', 'Kecil. Isinya nanti kita.'], ['mukena', 'Mukena lipat', 'Muat di saku depan koper.']]) ITEM[k] = [n, t];
for (const k of ['pisang', 'dimsum', 'mieaceh', 'rujak', 'ikan', 'kacang']) JENIS[k] = 'makan'; JENIS.bandrek = JENIS.kelapa = 'minum';

const SEMUA = [...PRODUK, ...Object.keys(ITEM).filter(k => !PRODUK.includes(k))], ids = c => Object.keys(BARANG[c]), hargaOf = (k, H) => H?.[k] ?? INFO[k][1];
/* food that can be opened right now; story food is left alone until its moment */
const titipan = k => k === 'timphan' && G.q === 3 || k === 'bandrek' && G.q > 27 && G.q < 30 || ['rujak', 'kelapa'].includes(k) && G.q > 17 && G.q < 20;
const bekalTas = (dulu = []) => { const a = SEMUA.filter(k => G.bag[k] && ['es', 'minum', 'camilan', 'makan', 'kue'].includes(JENIS[k]) && !titipan(k)); return [...dulu.filter(k => a.includes(k)), ...a.filter(k => !dulu.includes(k))]; };
async function pilihBekal(F, dulu) { const a = bekalTas(dulu); if (!a.length) return null; if (a.length === 1) return await menu(`${ITEM[a[0]][0]}?`, [F ? `${JENIS[a[0]] === 'minum' ? 'Minum' : 'Makan'} berdua` : `${JENIS[a[0]] === 'minum' ? 'Minum' : 'Makan'} sekarang`], 'Nanti aja') < 0 ? null : a[0]; const b = a.slice(0, 8), r = await menu(F ? 'Buka yang mana, berdua?' : 'Buka yang mana?', b.map(k => `${ITEM[k][0]} ×${G.bag[k]}`), 'Nanti aja'); return r < 0 ? null : b[r]; }
/* ---- the same bite, three ways: alone, shared, or given away ---- */
const BERDUA = {
  es: [[['zila', 'Kamu dulu.'], ['febri', 'Kamu aja dulu.', 'happy'], ['zila', 'Keburu lumer. Barengan.', 'happy']], [['febri', 'Ada di hidung kamu.'], ['zila', 'Mana? Di sini?', 'wow'], ['febri', 'Bukan. Sini, diem.', 'happy']], [['zila', 'Katanya ga mau.', 'blink'], ['febri', 'Kan aku bilang ga mau beli. Bukan ga mau nyicip.', 'happy'], ['zila', 'Liciknyaa🙄', 'blink']], [['febri', 'Gigitan kamu besar kali.'], ['zila', 'Mulutku kecil kok. Es krimnya yang minggir sendiri.', 'happy']]],
  minum: [[['zila', 'Sedotannya satu.'], ['febri', 'Ya udah, gantian.', 'happy'], ['zila', 'Jangan dihabisin yaa. Aku hitung.', 'blink']], [['febri', 'Haaah. Seger.', 'happy'], ['zila', 'Itu setengah botol sekali minum😭', 'wow'], ['febri', 'Setengahnya lagi punya kamu. Adil.', 'happy']], [['zila', 'Cheers.', 'happy'], ['febri', 'Buat apa?'], ['zila', 'Buat ga ngapa-ngapain berdua.', 'happy']]],
  camilan: [[['zila', 'Satu kamu, dua aku.'], ['febri', 'Kok gitu hitungannya?'], ['zila', 'Aku kan yang buka bungkusnya.', 'happy']], [['febri', 'Tangan kita masuk barengan.'], ['zila', 'Nyangkut😭 kamu duluan keluar', 'wow']], [['zila', 'Tinggal satu.'], ['febri', 'Buat kamu.', 'happy'], ['zila', 'Dibelah dua dong.', 'happy']]],
  makan: [[['zila', 'Aaa.. buka mulutnya.', 'happy'], ['febri', 'Aaa.. mmm. Enak. Lagi.', 'happy'], ['zila', 'Katanya ga lapar🙄', 'blink']], [['febri', 'Kamu makan pelan-pelan dong. Ga ada yang ngejar.'], ['zila', 'Kamu yang ngejar. Itu sendoknya udah siap😭', 'wow']], [['febri', 'Yang enak dikasih ke kamu, sisanya aku.'], ['zila', 'Semuanya enak.'], ['febri', 'Nah, berarti aku aman.', 'happy']]],
  kue: [[['zila', 'Ini resep orang dulu lho.'], ['febri', 'Pantes enaknya sabar.', 'happy']], [['febri', 'Aku baru tau yang ini.'], ['zila', 'Makanya sering-sering main ke Aceh. Ke aku.', 'happy'], ['febri', 'Kan aku di sini.', 'happy']]]
}, DIKASIH = {
  es: [['febri', 'Loh, buat aku? Makasih sayangg.', 'happy'], ['zila', 'Sama-sama. Gigit dikit boleh kan?', 'happy'], ['febri', 'Baru juga dikasih😭', 'sad']], minum: [['febri', 'Pas kali, lagi haus.', 'happy'], ['zila', 'Kan aku perhatian hehe', 'happy']], camilan: [['febri', 'Kamu yakin ga mau?', 'happy'], ['zila', 'Yakin. ..satu aja deh.', 'blink']], makan: [['febri', 'Makasih sayangg. Kamu udah makan belum?', 'happy'], ['zila', 'Udah. Liat kamu makan aja aku kenyang.', 'happy']], kue: [['febri', 'Wah. Ini bakal kuhabisin sekarang.', 'happy'], ['zila', 'Sisain buat Oyen. Bercanda.', 'happy']]
}, FAV = ['es_kc', 'susu_p', 'waf_k', 'kopi_s', 'kopi_h', 'mx_k', 'timphan', 'sanger', 'mx_m', 'permen'];
async function kunyah(x, y, k, n = 3) { G.busy = true; for (let i = 0; i < n; i++) { audio.blip(430 + i * 50); await wait(240); } burst(x, y, 8, k); }
async function pakai(k) {
  const P = PAKAI[k] || PAKAI['@' + JENIS[k]]; if (P) return P(k);
  const J = JENIS[k], F = withF(), H = BARANG[J] && INFO[k];
  if (J === 'dapur') { if (map.id !== 'rumah') { await talk([['zila', F ? 'Ini buat dapur. Pegangin dulu yaa syg, sampai rumah.' : 'Ini buat dapur. Kubawa pulang dulu.']]); return; } { const r = await menu(H[0], ['Simpan di dapur', 'Kasih ke Mamak'], 'Nanti aja'); if (r < 0) return 1; if (!r) { pindahin(k, G.bag, G.hd.simpan[TEMPAT.kulkas[1](k) ? 'kulkas' : 'dapur']); toast(H[0] + ' masuk dapur'); return 1; } } give(k, -1); burst(mamak.x, mamak.y, 8, 0); G.uang += Math.round(H[1] * .5 / 500) * 500; store(); await talk(next('dpr', [[['zila', `Makk.. ini ${H[0].toLowerCase()}. Tadi sekalian belanja.`, 'happy'], ['mamak', 'Ya Allah, anak gadis Mamak udah pinter belanja.', 'happy'], ['mamak', 'Ini buat ganti jajannya. Jangan ditolak.', 'happy']], [['mamak', 'Pas kali, baru mau abis.', 'happy'], ['zila', 'Feeling seorang anak hehe', 'happy'], ['mamak', 'Feeling apa struk belanjanya Mamak yang titip?', 'blink']]]).concat(bareng(['mamak', 'Febri yang bawain yaa? Duduk dulu, Nak. Mamak bikinin teh.', 'happy'], ['febri', 'Hehe.. ga berat kok Buk.', 'happy']))); return; }
  if (J === 'kucing') { const c = here(oyen) ? oyen : here(belang) ? belang : null, n = c === oyen ? 'Oyen' : 'Belang'; if (!c) { await talk([['zila', F ? 'Ini buat Oyen. Jangan kamu cicip yaa.' : 'Ini buat Oyen. Nanti di rumah.', 'happy'], ...bareng(['febri', 'Kelihatannya enak sih.', 'happy'])]); return; } give(k, -1); if (c === oyen) { G.hd.oy.ke = 100; G.hd.oy.ha = Math.min(100, G.hd.oy.ha + 12); jejak('oyen'); } audio.meow(); c.pose = 'sit'; await say(c.kind, 'Meoww! Meoww!'); await kunyah(c.x, c.y + 8, 1, 4); audio.purr(); await talk(F ? [['febri', `${n} jilatin jariku terus.`, 'happy'], ['zila', 'Dia suka kamu itu. Sama aku aja dulu butuh seminggu.', 'happy'], ['febri', 'Dia suka tunanya.', 'blink']] : [['zila', next('kcg', [`Pelan-pelan, ${n}. Ga ada yang ngambil.`, `${n} kalau gini baru inget aku siapa😭`]), 'happy']]); return; }
  if (J === 'mi') { const cup = k.startsWith('mi_c'); if (map.id !== 'rumah' && !(cup && map.id === 'mart')) { await talk([['zila', cup ? 'Air panasnya ada di rumah sama di Indomaret.' : 'Masaknya di rumah dong. Masa dikrauk di sini😭', 'happy']]); return; } if (await menu(ITEM[k][0], [F ? 'Masak berdua' : cup ? 'Seduh' : 'Masak'], 'Simpan lagi') < 0) return 1; give(k, -1); audio.pour(); await kunyah(zila.x, zila.y, F ? 1 : 0, 5); await talk(F ? next('mif', [[['febri', 'Airnya jangan kebanyakan.'], ['zila', 'Aku udah pro. Liat aja.', 'happy'], ['febri', 'Itu telurnya ikut kulitnya.', 'wow'], ['zila', '..tekstur.', 'blink']], [['zila', 'Satu mangkuk, dua garpu.'], ['febri', 'Mienya ketarik ke sana terus.', 'happy'], ['zila', 'Siapa cepat dia dapat wkwk', 'happy']]]) : [['zila', H[3], 'happy']]); return; }
  if (J === 'rias' || ['rawat'].includes(J)) {
    const W = { lipstik: ['lip', '#8b2c46'], lip_r: ['lip', SHADE.lip.find(s => s[0] === 'Rose')?.[1]], lip_n: ['lip', SHADE.lip.find(s => s[0] === 'Nude')?.[1]], blush: ['blush', SHADE.blush[0][1]] }[k];
    if (W?.[1]) { G.look[W[0]] = W[1]; applyLook(); store(); audio.chime(); burst(zila.x, zila.y, 8, 1); await talk([['zila', H[3], 'happy'], ...bareng(...next('lpf', [[['febri', 'Senyum dikit. Nah. Itu dia.', 'happy']], [['febri', 'Cantik. Aku ga ngerti warnanya, tapi cantik.', 'happy'], ['zila', 'Itu jawaban aman yaa🙄', 'blink']]]))]); return; }
    if (k === 'parfum' || k === 'par_v') { audio.pour(); burst(zila.x, zila.y, 12, 1); await talk([['zila', H[3], 'happy'], ...bareng(['febri', 'Siapa nih wangi kali.', 'happy'], ['zila', 'Hehe..', 'happy'])]); return; }
    const o = ['Pakai']; if (F && !['jepit', 'jep_b', 'tisu'].includes(k)) o.push('Kasih Febri'); const r = await menu(ITEM[k][0], o, 'Simpan lagi'); if (r < 0) return 1; give(k, -1); await kunyah(r ? febri.x : zila.x, r ? febri.y : zila.y, 1);
    await talk(r ? k.startsWith('ma') || k === 'msk_a' ? [['febri', 'Aku? Maskeran?', 'wow'], ['zila', 'Diem. Jangan ketawa, nanti retak wkwk', 'happy']] : k === 'sunsc' ? [['zila', 'Sini mukanya. Diem.'], ['febri', 'Kamu kayak lagi nyemen tembok.', 'happy'], ['zila', 'Biar ga gosong! Ratain😭', 'happy']] : [['febri', 'Buat aku? Oke, kupakai tiap hari.', 'happy'], ['zila', 'Janji yaa. Nanti kucek.', 'blink']] : [['zila', H[3], 'happy'], ...bareng(...({ jepit: [['febri', 'Cantik. Miringnya juga.', 'happy'], ['zila', 'Itu sengaja🙄', 'blink']], jep_b: [['febri', 'Sini kubenerin yang kiri.', 'happy'], ['zila', 'Pelan, rambutku nyangkut', 'happy']], handc: [['febri', '(megang tangannya) Iya, lembut.', 'happy'], ['zila', '..udah ah, malu.', 'blink']], sunsc: [['febri', 'Masih putih di hidung.', 'happy'], ['zila', 'Ratainn😭', 'wow']], tisu: [['febri', 'Minta satu. Kacamataku.. eh aku ga pakai kacamata.', 'happy'], ['zila', 'Terus buat apa😭', 'happy']] }[k] || [['febri', 'Perhatian kali sama diri sendiri. Bagus.', 'happy']]))]); return;
  }
  /* food and drink */
  const v = J === 'minum' ? 'Minum' : 'Makan', o = F ? [`${v} sendiri`, `${v} berdua`, 'Kasih Febri'] : [v], r = await menu(ITEM[k][0], o, 'Simpan lagi'); if (r < 0) return 1; if (titipan(k) && G.bag[k] < 2 && k === 'timphan') { await talk([['zila', 'Eh jangan. Ini buat Buk Ros😭', 'wow']]); return; }
  give(k, -1); await kunyah(r === 2 ? febri.x : r ? (zila.x + febri.x) / 2 : zila.x, zila.y, r ? 1 : 0);
  if (r && k === 'dimsum' && G.q === 9) { await talk(KEJUTAN); step(10); return; }
  if (r === 1) return talk(next('bd' + J, BERDUA[J] || BERDUA.makan)); if (r === 2) return talk(FAV.includes(k) ? [['febri', 'Kamu inget aku suka ini?', 'wow'], ['zila', 'Inget lah. Kamu bilangnya sekali, aku nyimpennya lama.', 'happy'], ['febri', 'Makasih yaa sayangg.', 'happy']] : DIKASIH[J] || DIKASIH.makan);
  await talk([['zila', H?.[3] || KATA[k] || 'Mmm.. enak.', 'happy'], ...bareng(...next('sdr', [[['febri', 'Aku ga ditawarin?', 'sad'], ['zila', 'Udah abis. Hehe.', 'blink']], [['febri', J === 'minum' ? 'Pelan-pelan minumnya.' : 'Liat kamu makan aja aku seneng.', 'happy']], []]))]);
}
const KATA = { dimsum: 'Mmm... mentainya creamy banget!', mieaceh: 'Masih pedes walaupun udah dibungkus😭', pisang: 'Masih renyah. Enakk.', rujak: 'Asem.. manis.. pedes.. PEDES. Air mana air😭', ikan: 'Mmm.. dagingnya manis, kuahnya asem. Pas kali.', kelapa: 'Seger kalii. Kelapanya dikerok sampai abis.', bandrek: 'Hah.. anget. Jahenya nendang dikit.', kacang: 'Satu.. satu lagi.. eh kok habis.' };
const KEJUTAN = [['febri', 'Loh, ini buat aku?', 'wow'], ['zila', 'Iyaa. Mamak yang nyuruh traktir. Tapi yang milih aku hehe', 'happy'], ['febri', 'Dimsum mentai.. kamu inget aja. Makasih yaa sayangg.', 'happy'], ['zila', 'Satu buat aku tapi.', 'blink'], ['febri', 'Dua juga boleh.', 'happy']];
/* ---- the catalogue: tabs, pictures, a basket, and someone to comment on it ---- */
const ZIL = { es: ['Dingin-dingin gini siapa yang nolak.', 'Satu aja. Satu rasa tiap hari, maksudnya.', 'Yang itu juga lucu bungkusnya..'], minum: ['Haus apa pengen nih aku.', 'Yang dingin di belakang, aku tau triknya.'], camilan: ['Ini buat stok. Stok hari ini.', 'Lorong paling bahaya.'], mi: ['Jangan tiap hari, kata Mamak.', 'Buat jaga-jaga kalau begadang.'], makan: ['Nah, yang ini makan beneran.', 'Lapar mata apa lapar perut?'], dapur: ['Mamak pasti nanya harganya.', 'Ini belanja orang dewasa.'], rawat: ['Perlu. Ini perlu. Kayaknya.', 'Wanginya boleh dicoba ga yaa.'], kucing: ['Oyen pasti tau dari bunyi plastiknya.', 'Dia makannya lebih mahal dari aku😭'], rias: ['Tanganku udah gatal.', 'Warna ini belum punya. Mirip sih.'], kue: ['Kue kampung itu ga pernah salah.', 'Bawa pulang buat Mamak juga ahh.'] };
async function katalog(judul, tabs, { cart = {}, buka = 0, H, habis = [], tombol = t => `Bayar ${rp(t)}`, tutup = 'Liat-liat aja', bayar: byr = true, mau } = {}) {
  const F = withF() && febri.follow, d = el('div', 'card kat'), head = el('div', 'kat-h'), uang = el('span', 'uang'), tb = el('div', 'tabs'), g = el('div', 'rakk'), sisi = el('div', 'sisi'), gb = el('div', 'besarr'), nm = el('b', 'nm'), ds = el('p', 'ds'), hg = el('span', 'hg'), st = el('div', 'step'), min = el('button', '', '−'), jm = el('b'), plus = el('button', '', '+'), km = el('div', 'komen'), fc = el('canvas'), kt = el('p'), kaki = el('div', 'kaki'), ok = el('button', 'main ok'), no = el('button', 'main no', tutup);
  let tab = clamp(buka, 0, tabs.length - 1), sel = null, titip = F && mau || null; if (F && !titip) { const all = tabs.flatMap(t => t[1]).filter(k => !habis.includes(k) && !['dapur', 'rias', 'kucing', 'rawat'].includes(JENIS[k])); const fav = all.filter(k => FAV.includes(k)), A = fav.length && Math.random() < .6 ? fav : all; titip = A[Math.random() * A.length | 0]; }
  const tot = () => Object.entries(cart).reduce((a, [k, n]) => a + hargaOf(k, H) * n, 0), isi = () => Object.values(cart).reduce((a, b) => a + b, 0), besar = k => { const c = el('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(icon(k), 0, 0, 64, 64); return c; };
  fc.width = 180; fc.height = 156; const bicara = (w, t, mood = 'happy') => { face(w, mood, fc); kt.textContent = t; km.className = 'komen ' + w; };
  const segar = () => { uang.textContent = `Uang ${rp(G.uang)}`; const t = tot(), n = isi(); ok.textContent = n ? tombol(t, n) : 'Keranjang kosong'; ok.disabled = !n; no.textContent = n && byr ? 'Ga jadi' : tutup; if (sel) { jm.textContent = cart[sel] || 0; min.disabled = !cart[sel]; plus.disabled = habis.includes(sel); } for (const b of g.children) { const k = b.dataset.k; b.classList.toggle('sel', k === sel); b.querySelector('.n').textContent = cart[k] ? '×' + cart[k] : ''; } };
  let sentuh = false; const pilih = (k, diam) => { sel = k; sentuh = !diam; gb.replaceChildren(besar(k)); nm.textContent = INFO[k][0]; ds.textContent = habis.includes(k) ? 'Lagi habis.' : INFO[k][2]; hg.textContent = rp(hargaOf(k, H)); if (!diam) { if (F) k === titip ? bicara('febri', 'Nah, yang itu. Titip satu buat aku yaa.') : bicara('febri', INFO[k][4]); else bicara('zila', next('zk' + JENIS[k], ZIL[JENIS[k]] || ZIL.makan)); audio.blip(620); } segar(); };
  const tambah = n => { if (!sel || habis.includes(sel)) return; const a = (cart[sel] || 0) + n; if (a < 0 || a > 20) return; if (a) cart[sel] = a; else delete cart[sel]; audio.blip(n > 0 ? 760 + 20 * isi() : 380); const t = tot(); if (n > 0 && t > G.uang) bicara(F ? 'febri' : 'zila', F ? `Uang kamu ${rp(G.uang)}. Kurang dikit tuh.` : 'Uangku ga nyampe segini😭 kurangin satu dulu.', F ? 'open' : 'sad'); else if (n > 0 && F && sel === titip) bicara('febri', 'Yess. Makasih sayangg.'); else if (n > 0 && a === 3) bicara(F ? 'febri' : 'zila', F ? 'Tiga? Kita kan berdua.' : 'Tiga.. buat besok juga. Iya, besok.', 'blink'); segar(); };
  const isiTab = () => { [...tb.children].forEach((b, i) => { b.classList.toggle('sel', i === tab); b.setAttribute('aria-pressed', i === tab); }); g.replaceChildren(...tabs[tab][1].map(k => { const b = el('button', habis.includes(k) ? 'habis' : ''); b.dataset.k = k; b.append(besar(k), el('b', '', INFO[k][0]), el('span', 'h', habis.includes(k) ? 'Habis' : rp(hargaOf(k, H))), el('i', 'n')); if (k === titip) b.append(el('i', 'tt', '♥')); b.onclick = () => sel === k && sentuh ? tambah(1) : pilih(k); return b; })); g.scrollTop = 0; pilih(tabs[tab][1][0], true); };
  tabs.forEach(([t], i) => { const b = el('button', '', t); b.onclick = () => { tab = i; audio.click(); isiTab(); b.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }; tb.append(b); }); tb.hidden = tabs.length < 2;
  min.setAttribute('aria-label', 'Kurangi'); plus.setAttribute('aria-label', 'Tambah'); min.onclick = () => tambah(-1); plus.onclick = () => tambah(1); st.append(min, jm, plus); km.append(fc, kt); const info = el('div', 'info'); info.append(nm, ds, hg); const atas = el('div', 'atas'); atas.append(gb, info, st); ok.onclick = () => { if (byr && tot() > G.uang) { audio.buzz(); bicara(F ? 'febri' : 'zila', F ? 'Kurang sayangg. Kurangin satu, apa aku yang bayar?' : 'Uangnya kurang.. ada yang harus ngalah😭', F ? 'open' : 'sad'); if (F) tr.hidden = false; return; } closeP('ok'); }; no.onclick = () => { audio.blip(); closeP(); };
  const tr = el('button', 'main tr', 'Dibayarin Febri'); tr.hidden = !(F && byr && traktirBisa()); tr.onclick = () => { if (!isi()) return; closeP('febri'); }; kaki.append(ok, ...(byr ? [tr] : []), no); sisi.append(atas, km, kaki); head.append(el('h2', '', judul), uang); d.append(head, tb, g, sisi); isiTab(); if (F) titip ? bicara('febri', next('kb', ['Pilih aja. Aku titip yang ada hatinya.', 'Aku mau yang itu. Yang ada hatinya.', 'Kamu dulu yang milih. Punyaku yang hati itu.'])) : bicara('febri', 'Pilih pelan-pelan aja.'); else bicara('zila', next('zk0', ['Liat dulu semuanya. Baru bingung.', 'Kalau ada sayangg, pasti dia bilang "ambil aja".', 'Hmm.. mulai dari mana yaa.'])); segar();
  const r = await panel(d, 'dim full'); G.busy = true; return { ok: r === 'ok' || r === 'febri', febri: r === 'febri', cart, total: tot(), n: isi(), titip: titip && cart[titip] ? titip : null, mau: titip, F };
}
const traktirBisa = () => !(G.traktir > G.time);
/* pay and pack; true when the goods are in the bag */
function bungkus(r, H) { if (!r.ok || !r.n) return false; if (r.febri) { G.traktir = G.time + 240; audio.chime(); } else if (!pay(r.total)) return false; for (const k in r.cart) G.bag[k] = (G.bag[k] || 0) + r.cart[k]; store(); audio.chime(); burst(zila.x, zila.y, 8, r.F ? 1 : 0); toast(r.n > 1 ? `${r.n} barang masuk tas` : `${ITEM[Object.keys(r.cart)[0]][0]} masuk tas`); return true; }
/* what the two of them say on the way from the till */
function habisBayar(r) { const L = []; if (r.febri) L.push(...next('trk', [[['febri', 'Aku aja yang bayar.', 'happy'], ['zila', 'Nanti gantian aku yaa. Beneran.', 'happy']], [['zila', 'Kamu kapan ngeluarin dompetnya?', 'wow'], ['febri', 'Pas kamu lagi milih. Lama kali milihnya.', 'happy']]])); if (r.titip) { give(r.titip, -1); L.push(['zila', `Nih, titipan kamu. ${ITEM[r.titip][0]}.`, 'happy'], ['febri', next('ttp', ['Inget aja. Makasih sayangg.', 'Yess. Punya orang lain emang lebih enak, apalagi dibeliin.', 'Kamu terbaik.']), 'happy']); } else if (r.F && !r.febri) L.push(...next('tps', [[['febri', 'Sini tasnya aku yang bawa.', 'happy'], ['zila', 'Hehe.. makasih sayangg', 'happy']], [['febri', 'Titipanku kelupaan yaa.', 'sad'], ['zila', 'Astaga. Nanti punyaku dibagi dua😭', 'wow']], []])); else if (!r.F && next('sdb', [0, 1, 0])) L.push(['zila', 'Satunya buat sayangg. Kusimpan dulu, nanti dikasih kalau ketemu.', 'happy']); return L; }
async function belanja(judul, tabs, o = {}) { const r = await katalog(judul, tabs, o); return bungkus(r) ? r : null; }
/* Kak Nisa's kiosk: cheaper, smaller, and the cooking oil is always out */
const WARUNG = [['Kue & jajan', ['kerupuk', 'timphan', 'permen', 'per_s', 'lol', 'kr_j', 'kr_s', 'kct', 'waf', 'gummy']], ['Es krim', ['es_jr', 'es_kh', 'es_sm', 'es_mg', 'es_pl', 'es_st', 'es_tl', 'es_vc', 'es_cc', 'es_sw', 'eskrim']], ['Minuman', ['teh_p', 'sirup', 'air', 'teh', 'susu', 'susu_s', 'soda_s']], ['Dapur', ['mi', 'mi_s', 'mi_k', 'telur', 'gula', 'garam', 'kecap', 'kopib', 'tehc', 'tepung', 'minyak']], ['Harian', ['tisu', 'sabun', 'odol', 'sampo', 'mkp', 'ples']], ['Buat Oyen', ['kuc']]], MURAH = { permen: 1000, per_s: 1000, lol: 3000, kr_s: 6000, kct: 5000, waf: 4000, gummy: 4000, es_vc: 6000, eskrim: 5000, sabun: 12000, sampo: 12000, kuc: 12000 };
async function warung(buka = 0) {
  const r = await belanja('Kedai Kak Nisa', WARUNG, { buka, H: MURAH, habis: ['minyak'] }); if (!r) return buka ? endTalk() : talk([['nisa', 'Liat aja gapapa. Besok datang lagi, dek.', 'happy']]); const c = r.cart, ada = k => c[k];
  return talk([...(ada('permen') ? [['nisa', 'Permen jahe? Buat Mamak apa buat kamu? Hahaha', 'happy']] : ada('timphan') ? [['nisa', 'Lah, Mamak kamu kan jagonya timphan.'], ['zila', 'Yang di rumah dihitung terus sama Mamak😭']] : ada('kerupuk') ? [['nisa', 'Kerupuknya jangan dimakan di jalan. Bunyinya sampai rumah.', 'happy']] : Object.keys(c).some(k => JENIS[k] === 'es') ? [['nisa', next('nse', ['Esnya cepetan dimakan, dek. Panas kali ini.', 'Stiknya jangan dibuang, kumpulin. Anak-anak suka buat mainan.']), 'happy']] : ada('gula') ? [['nisa', 'Gula lagi? Mamak bikin timphan terus yaa.', 'happy']] : [['nisa', next('nsl', ['Ini kembaliannya, dek. Eh, pas yaa.', 'Makasih yaa. Salam buat Mamak.']), 'happy']]), ...habisBayar(r)]);
}
