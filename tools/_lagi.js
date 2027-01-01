/* ================= more words for both versions =================
   one scene = "who mood text | who mood text"; who: z Zila, f Febri, c Febri's chat, m Mamak, o Oyen, n narration, p the person she talks to
   mood: + happy, - sad, ! wow, ~ blink, = plain */
const SIAPA = { z: 'zila', f: 'febri', c: 'fchat', m: 'mamak', o: 'oyen', n: '' }, RASA = { '+': 'happy', '-': 'sad', '!': 'wow', '~': 'blink', '=': 'open' };
const adegan = (s, p) => s.split('|').map(l => [l[0] === 'p' ? p : SIAPA[l[0]], l.slice(2), RASA[l[1]]]);
/* things: [with him, alone] */
const LAGI = {
  kamar: {
    bed: [['z+Aku rebahan bentar yaa. Kamu duduk di karpet, jagain Oyen.|f+Siap. Kalau ngorok kurekam.', 'z=Capek kali kakiku. Bentar aja.|f+Rebahan aja. Aku di sini.', 'f=Bantalnya tiga. Kepalanya satu.|z~Yang dua buat dipeluk.|f-Oh. Itu tugasku dong harusnya.', 'z-Kasurku berantakan, jangan diliat.|f+Udah keliatan. Selimutnya kayak ombak.|z!Sayangg😭'], ['z-Kasurnya kegedean kalau lagi kangen.', 'n=HP-nya bunyi pas Zila baru rebahan.|c+Udah rebahan? Jangan sambil main HP.|z~(ngetik sambil rebahan) Engga kok.', 'z=Guling, malam ini kamu jadi sayangg dulu yaa.|z~Jangan gerak.']],
    lamp: [['f=Lampunya kecil, tapi cukup yaa.|z+Cukup buat liat kamu senyum.|f!Eh. Siapa yang ngajarin gombal?|z~Kamu.', 'z=Kalau aku takut gelap gimana?|f+Ya nyalain. Atau pegang tanganku.|z+Dua-duanya aja.'], ['z+Nyala. Kode buat sayangg kalau aku belum tidur.|c=Aku ga bisa liat lampu kamu dari sini.|z-Ya pura-pura liat dong.', 'z-Kalau lampunya redup gini, kamarnya jadi kerasa sepi.']],
    window: [['f=Itu kubah meunasahnya yaa? Kecil dari sini.|z+Iyaa. Kalau azan, kacanya ikut getar dikit.', 'z+Coba napas ke kacanya. Terus gambar.|f+(gambar hati, miring)|z!Itu kentang.|f-Itu hati aku.'], ['z=Langit di tempat sayangg warnanya sama ga yaa.|c+Sama. Barusan aku liat juga.', 'z+(nulis "F" di kaca yang berembun)|z~..hapus hapus. Nanti diliat Mamak.']],
    desk: [['f=Buka apa? Skripsi?|z+Iya dong.|f~Itu kursornya ke arah galeri.|z!Pemanasan😭', 'z~Jangan ngintip.|f+Aku duduk sini aja, liatin yang ngetik.', 'f+Wallpaper-nya kok fotoku?|z!Itu.. bawaan laptopnya.|f+Laptop yang bagus.', 'f=Tab-nya ada tiga puluh.|z=Semuanya penting.|f~Yang ini resep seblak.|z+Apalagi yang itu.'], ['z-Biasanya ada yang duduk di sebelah, nanyain "udah sampai mana?"', 'c=Lagi ngerjain apa?|z=Skripsi.|c~Online-nya kok di game?|z!Ih, ngintip dari mana😭']],
    guitar: [['z=Ajarin satu kunci aja.|f=Jari ini di sini. Yang ini di sini. Tekan.|z!Sakit!|f+Nah. Itu kunci C.', 'f=Ini kenapa ada stiker bebeknya?|z+Biar lucu.|f+Jadi fals karena diketawain bebek rupanya.'], ['z=(metik satu senar) ..Ting.|z-Kalau sama sayangg bunyinya lagu. Sama aku bunyinya ting.', 'c=Gitarnya masih ada?|z+Ada. Dia kangen kamu.|c+Gitarnya apa kamunya?|z~Gitarnya. ..Sama aku.']],
    vanity: [['f=Aku boleh duduk sini liat?|z+Boleh. Jangan ngajak ketawa pas eyeliner.', 'f=Ini alatnya dua belas. Buat satu muka?|z~Muka ini proyek nasional.', 'z=Nilai yaa nanti. Jujur.|f+Sepuluh.|z~Belum mulai!'], ['z=Dandan padahal ga ke mana-mana. Biarin, buat aku sendiri.', 'c=Lagi apa?|z+Dandan.|c!Mau ke mana?|z+Ke cermin.']],
    ward: [['f=Aku bantu pilih yaa. Yang ini.|z~Itu gantungannya, sayangg.', 'z=Bajuku sedikit kali.|f!..Ini pintunya sampai ga bisa nutup.|z-Tapi ga ada yang bisa dipakai.'], ['z=Kalau sayangg di sini, pasti bilang bagus semua. Ga membantu.', 'z=Ini baju yang dipakai pas ketemu dia pertama.|z+..Simpan lagi. Jangan sampai luntur.']],
    mirror: [['f=Cerminnya dapet bagian enak. Tiap hari liat kamu.|z~Cemburu sama cermin?|f-Dikit.', 'z=Rambutku udah rapi belum?|f+Udah. Ada satu yang berdiri, tapi lucu. Biarin.', 'f+Boleh ikut ngaca? Mau liat kita cocok apa engga.|z+Cocok lah. Masih nanya.'], ['z=Kaca, kaca di dinding.. siapa yang lagi kangen?|z-..Iyaa, aku.', 'z+Hari ini cantik. Sayang ga ada saksinya.', 'z=Latihan dulu muka ngambeknya. Buat kalau sayangg telat bales.']],
    table: [['f=Lilinnya baru yaa?|z+Iyaa. Wanginya vanila. Kamu kan suka.', 'z=Duduk duluu. Tamu ga boleh berdiri.|f+Aku masih tamu?|z~Tamu tetap.'], ['z-Cangkirnya dua. Yang satu belum ada yang minum.', 'c=Jangan lupa minum anget yaa.|z+Ini lagi bikin teh. Kok tau?|c+Hafal jamnya.']],
    vinyl: [['f=Ini lagu yang waktu itu kan?|z+Yang kamu nyanyiin salah liriknya.|f+Versi aku lebih jujur.', 'n=Zila naikin volumenya sedikit, terus nyender ke bahu Febri.|f+Lagunya jangan habis dulu yaa.'], ['n=Zila goyang kanan kiri sendirian.|z+Kalau ada yang liat, aku lagi senam.', 'z=Lagu kita. Diputer sendiri juga boleh kan yaa.|z-Boleh. Tapi kurang.']],
    shelf: [['f=Bukunya disusun gimana sih? Warna?|z+Perasaan.|f=Maksudnya?|z~Yang sedih di bawah, biar susah diambil.', 'z+Tebak buku kesukaanku.|f=Yang ini. Sampulnya paling lecek.|z!Kok bener😭'], ['z=Pembatas bukunya struk es krim kita. Tulisannya udah pudar.|z+Ga mau kuganti.', 'z=Baca satu halaman, terus kirim ke sayangg kalimat yang bagus.|c+Aku tulis di catatan yaa.']],
    plant: [['f=Ini namanya siapa?|z+Si Ijo.|f=Kreatif.|z~Nama kamu di kontakku juga cuma satu kata.', 'f+Halo, Ijo. Jagain Zila yaa kalau aku ga ada.|n=Daunnya goyang kena kipas.|z!Dia ngangguk!'], ['z=Ijo, menurut kamu dia kangen juga ga?|n=Daunnya diam.|z-Ga usah jujur-jujur kali.', 'z+Tumbuh satu daun lagi. Kuhitung dari terakhir ketemu sayangg, udah tiga.']],
    door: [[], []]
  },
  rumah: {
    sofa: [['n=Sofa-nya bunyi lagi pas Febri duduk.|z+Dia lebih suka kamu. Bunyinya lebih panjang.', 'z=Kamu kalau duduk tegak kali. Santai aja.|f=Mamak kamu liatin dari dapur.|z~Oh. Iya, tegak aja.'], ['c=Lagi di mana?|z+Di sofa. Jadi penguasa remot.', 'z=Kalau sayangg nanti ke sini lagi, kusuruh duduk pojok situ. Pernya paling bagus.']],
    kue: [['f=Toplesnya kok ringan.|z~Ada yang nyuri.|f=Remahnya di pipi kamu.|z!..Oyen.', 'z=Aa dulu.|f+Aa.|z+(makan sendiri) Hehe.|f-Jahat kali.'], ['z=Sisain dua buat sayangg.|z=..Satu.|z~..Nanti beli lagi aja.', 'c=Kamu udah makan belum?|z+Udah. Nastar.|c~Itu bukan makan.']],
    wait: [['f=Ada motor lewat. Itu siapa?|z+Abang galon. Semua orang di sini lewatnya jam segitu.', 'z=Sekarang ga ada yang ditunggu lagi deh.|f+Kenapa?|z+Yang ditunggu udah di dalam.'], ['n=Ada motor lewat. Zila nengok.|z-..Bukan.', 'c=Coba liat jendela.|z!Hah?! Kamu di depan?!|c~Engga. Cuma pengen kamu liat langit, bagus.|z-Jantungku, sayangg😭']],
    foto: [['f=Mamak kamu dari dulu senyumnya sama yaa.|z+Iyaa. Aku juga kan?|f+Kamu lebih berisik.', 'm+Yang itu Zila umur lima. Ga mau difoto kalau ga dikasih permen.|f=Sekarang?|m+Sekarang minta es krim.'], ['z=Ada tempat kosong di bingkai sebelah.|z+Udah kutau mau diisi apa.', 'z=(motret foto lama) Liat, aku kecil.|c+Matanya udah galak dari dulu.']],
    tv: [['f=Ini ceritanya apa?|z=Dia suka dia, tapi dia suka yang lain.|f=Terus yang itu?|z+Itu iklan, sayangg.', 'z!Jangan ganti! Ini bagian serunya!|f=Kamu dari tadi tidur.|z~Telingaku nonton.'], ['z=Ga ada yang bisa diajak rebutan remot.|z-Menang sih. Tapi sepi.', 'c=Lagi nonton apa?|z=Sinetron.|c=Tokohnya kenapa?|z!Panjang. Aku telpon aja nanti😭']],
    mat: [['z=Sini, tikarnya masih lega.|f+Aku bagian pinggir aja. Kamu suka guling-guling.', 'f=Bantalnya cuma satu.|z+Bahu kamu dihitung satu.'], ['z=Nonton sendiri. Komentarnya kusimpan buat nanti malam.', 'c+Aku nonton juga. Kita mulai bareng yaa. Tiga, dua..|z!Tunggu, iklan😭']],
    pinto: [['z=Mamak bilang ini dikasih waktu nikah.|f=Bagus yaa.|z~Iya. ..Kok kamu liatinnya lama?|f+Lagi nyatet.'], ['z+Kilau dikit kalau sore. Kayak ada yang mau ngetuk.', 'c=Yang di dinding itu masih miring?|z!Kok kamu inget?|c+Aku inget semua yang di rumah kamu.']],
    jam: [['f=Detiknya kedengeran yaa kalau lagi diem.|z+Makanya jangan diem. Cerita dong.'], ['z=Dua jam lagi biasanya sayangg telpon.|z~Bukan kutungguin yaa. Cuma tau aja.', 'c=Kamu belum makan jam segini?|z!Kok tau😭']],
    kalender: [['m+Tanggal itu Mamak masak banyak, katanya ada tamu.|f=Tamunya siapa, Mak?|z+Kamu, polos kali.'], ['z=Kucoret satu hari. Berkurang satu.|z+Nah, makin deket.', 'z!Lho, minggu depan udah tanggal segitu?|c+Iya. Tiketnya udah kusimpan.|z!SERIUS?']],
    saji: [['f=Aku ambilin nasinya yaa.|z+Dikit aja.|f=Segini?|z~..Tambah dikit.|f=Segini?|z~Tambah dikit lagi.', 'm+Febri, tambah lauknya. Jangan malu.|f+Iyaa Mak. Enak kali ini.|z-Mamak ga pernah nawarin aku tambah.|m~Kamu ga pernah nunggu ditawarin.', 'z=Cuci tangan dulu.|f+Udah.|z=Cium.|f+Wangi sabun kan?|z+Lulus. Makan.'], ['c=Makan apa hari ini?|z+Ikan sama sayur.|c=Nasinya?|z~Dua. ..Centong.', 'z=Makan sendiri cepet kali habisnya. Ga ada yang ngajak ngobrol.']],
    kulkas: [['f=Ada tulisan "punya Zila" di sini.|z=Emang punyaku.|f~Ini telur.|z+Punyaku juga.', 'z=Kamu mau apa? Jangan liat rak atas.|f=Kenapa rak atas?|z~Ga kenapa-kenapa. (nyembunyiin coklat)'], ['z=Buka kulkas. Tutup. Buka lagi.|z~Siapa tau udah ada yang baru.', 'c=Coklat yang kutitip kemarin masih?|z!..Coklat yang mana yaa.']],
    kompor: [['m=Zila, aduk. Jangan berhenti.|z=Sayangg, gantian.|f+Sini.|m+Nah, Febri aduknya rata.|z!Mak, aku anak Mamak kan?'], ['z=Kalau bisa masak tiga macam aja, sayangg pasti kaget.|m+Mulai dari masak air dulu, Nak.', 'z=(motret panci) Mamak masak banyak. Kamu rugi.|c-Simpenin dikit.|z+Ga bisa dijamin.']],
    cuci: [['f=Busanya di hidung kamu.|z=Mana?|f+Ini. (nempelin lagi)|z!Kok malah ditambahin😭'], ['z=Nyuci sambil telponan enak. Tapi HP-ku pernah jatuh ke sini.|z-Jadi sekarang nyanyi aja.', 'm+Tumben rajin. Lagi seneng yaa?|z+Hehe.. tadi sayangg telpon lama.']],
    galon: [['z=Kamu minum juga.|f+Habis kamu.|z=Bareng. Tiga, dua, satu.|n=Glek. Glek. Glek.|z+Aku menang.'], ['c=Minum air putih yaa.|z+(motret gelas kosong) Laporan selesai.|c+Diterima. Makasih, Bu.', 'z=Delapan gelas. Ini yang kedua.|z~Yang penting niatnya.']],
    dapur: [['m=Febri, tangannya pas kali buat bungkus. Besar.|f+Makasih Mak.|z=Punyaku?|m~Punya Zila.. semangatnya bagus.'], ['z=Yang paling rapi kusisihin. Buat dikirim ke sayangg.|m+Yang rapi cuma satu, Nak.|z+Ya itu.']],
    jahit: [['z=Kamu kalau dibikinin baju mau warna apa?|f=Yang cocok sama rok maroon kamu.|z+..Mak. Mamak ada kain maroon lagi?'], ['z=Kalau bisa jahit, kubikinin sayangg sarung bantal. Ada bebeknya.|z~Mulai dari masukin benang dulu.']],
    oyenmkn: [['f=Porsinya banyak yaa.|z=Dia lagi masa pertumbuhan.|f~Ke samping.'], ['z=Oyen, kamu makan, sayangg makan, aku makan. Semua lapor.|o=Meow.|z+Diterima.']],
    sepatu: [['f=Sandalku kamu sembunyiin yaa?|z=Engga.|f=Terus kenapa ada di dalam lemari?|z~Biar kamu ga cepet pulang.'], ['z-Biasanya ada sepatu besar di pojok sini. Sekarang kosong.', 'z=Sandalnya dipasangin semua. Biar ga ada yang sendirian.']]
  },
  jalan: {
    teras: [['n=Febri nyapu daun di bangku dulu sebelum Zila duduk.|z+Gentle kali.|f+Ada semutnya tadi.|z!Semut?!'], ['z=Kalau ada yang nanya nunggu siapa, jawabnya nunggu angin.', 'c=Tetangga yang suka nyapa itu lewat ga?|z+Lewat. Nanyain kamu.|c!Aku terkenal?|z~Dikit.']],
    bugenvil: [['z=Aku mau foto sama bunganya.|f=Geser kanan. Dikit lagi. Stop.|z=Udah?|f+Udah dari tadi. Aku cuma seneng liat kamu geser-geser.'], ['z=Yang jatuh kukumpulin. Nanti kutempel di surat buat sayangg.', 'z=(ngirim foto bunga) Ini aku.|c+Iya, mirip. Duri-durinya juga.|z!HEH.']],
    mangga: [['f=Kata orang, kalau manggil buahnya tiga kali, jatuh.|z!Mangga! Mangga! Mangga!|n=Ga ada yang jatuh.|f+Itu aku yang ngarang tadi.|z~🙄'], ['c=Mangganya udah mateng?|z=Belum.|c=Kalau udah, tungguin aku yaa.|z~Kalau mangganya mau.', 'z=Duduk sini adem. Anginnya kayak dikipasin.|z-Dulu yang ngipasin sayangg.']],
    kursi: [['z=Aku yang traktir hari ini.|f!Wah. Ada apa?|z+Ga ada. Pengen gaya aja.', 'f=Dua sanger bang, satunya jangan terlalu manis.|z=Itu yang mana?|f+Yang duduk sama kamu. Udah manis soalnya.|z~Bang, tolong, dia begini terus.'], ['z=Ngopi sendiri keliatan dewasa yaa.|z~Padahal cuma ga ada temennya.', 'c=Di warkop sama siapa?|z+Sama sanger.|c=Salam buat sangernya.']],
    menu: [['z=Kalau kita buka warkop, menunya apa?|f=Sanger, timphan, sama kamu marah-marah.|z~Yang terakhir gratis.'], ['z+Sanger buat aku. Yang satunya.. nanti aja, kalau orangnya udah datang.']],
    meunasah: [['f+Anak-anaknya ramai kali.|z=Aku dulu yang paling berisik.|f~Dulu?'], ['z=Dulu doaku minta boneka. Sekarang doaku panjang kali.|z+Nama dia juga ada di situ.']],
    tebu: [['f=Jangan deket-deket paritnya.|z=Kenapa?|f=Nanti kamu nyemplung.|z!Itu sekali! Dan itu licin!', 'z+Bunganya kuselipin di kantong kamu yaa.|f=Nanti layu.|z+Ya berarti harus ketemu lagi, ganti yang baru.'], ['z=Satu bunga buat dia. Kusimpan di buku.|z+Bukunya udah kayak taman.']],
    eskrim: [['f=Kamu udah makan es tadi.|z=Itu tadi. Ini sekarang.|f+..Logikanya kuat.', 'z=Kamu yang buka kulkasnya. Dingin.|f+Terus kamu ngapain?|z+Milih. Itu kerjaan berat.'], ['c=Jangan kebanyakan es.|z!Kamu pasang kamera di mana sih😭', 'z=Kalau sama dia, biasanya beli dua terus tukeran.']],
    motor: [[], []]
  },
  utama: {
    fotokopi: [['f=Abangnya senyum liat kamu.|z-Langganan. Dia hafal judul skripsiku. Lebih hafal dari aku.'], ['z=(motret antrean) Aku nomor tujuh.|c+Aku temenin nunggunya. Cerita dong.', 'z=Halaman persembahannya udah kutulis duluan. Bab limanya belum.']],
    laundry: [['z=Bajuku sama bajumu kalau digabung nanti kelunturan ga yaa.|f=Warnanya apa?|z+Maroon. Semua nanti jadi pink.|f+Ya udah, pink.'], ['z=Jaket sayangg yang ketinggalan udah wangi. ..Wangi dianya jadi ilang.|z-Nyesel aku nyuci.', 'z=Mesin nomor tiga getarnya paling kencang. Aku dukung dia.']],
    atm: [['z=Hadap sana dulu.|f+Siap. Aku jadi tembok.|z+Tembok yang wangi.'], ['c=Uang jajannya cukup?|z+Cukup.|c=Beneran?|z~..Cukup buat hari ini.', 'z=Nabung dikit. Buat tiket kalau gantian aku yang ke sana.']],
    apotek: [['f=Kamu beli minyak angin lagi?|z=Buat Mamak.|f~Yang di tas kamu juga buat Mamak?|z+Itu buat kamu mabuk naik labi-labi.'], ['z=Sayangg kemarin suaranya serak. Beli permen pelega satu.|z+Nanti kukirim bareng surat.']],
    butik: [['z=Kamu kalau bosen bilang yaa.|f+Ga bosen. Dua jam lagi baru bosen.|z!Aku cuma lima belas menit!|f~Kemarin juga bilangnya gitu.'], ['z=(ngirim foto dua baju) Kiri apa kanan?|c+Kanan.|z=Kenapa bukan kiri?|c~..Kiri juga bagus.|z!Jadi yang mana😭', 'z=Maroon lagi. Lemari udah penuh maroon. Tapi ini maroon yang beda.']],
    kelapa: [['f=Aku yang bawa kelapanya. Berat.|z+Aku bawa sedotannya. Berat juga.'], ['z=Sedotannya kuambil satu aja. Yang satu lagi bikin inget.']],
    kolam: [['f=Kamu minta apa?|z~Kalau dibilang nanti ga jadi.|f=Aku minta supaya permintaan kamu jadi.|z!Ih. Curang, manis.', 'z=Sini, mukanya cipratin dikit biar seger.|f!Jangan. Jangan. ..ZILA.'], ['z=Koinnya satu, permintaannya tiga.|z~Semoga airnya ga ngitung.', 'z=Minta apa yaa.. yang itu-itu aja deh. Dia sehat, cepet ketemu.']],
    masjid: [['f+Dari sini keliatan kecil. Nanti kalau deket, aku pasti nganga.|z+Aku aja yang tiap minggu ke sana masih nganga.'], ['z=Lampunya udah mulai nyala. Cantik.|c=Kirim fotonya.|z+Nanti liat langsung aja. Sama aku.']],
    bangku: [['z=Main yuk. Tebak orang lewat mau ke mana.|f=Yang itu? Mau ke ATM.|z=Kok tau?|f+Mukanya optimis.', 'n=Ada anak kecil jatuhin balon. Febri ngambilin.|z+Cepet kali larinya.|f+Dia liatin aku kayak superhero.|z+Aku juga.'], ['z=Bangkunya kebagian dua orang. Aku duduk di tengah aja, biar ga keliatan kosong.']],
    bengkel: [['f=Anginnya kurang dikit yang belakang.|z!Ban-nya apa aku?|f+Ban-nya. Kamu anginnya kelebihan.'], ['c=Motornya udah diservis?|z=Udah.|c=Kapan?|z~..Bentar lagi.', 'z=Abangnya nanya "yang biasa nganter mana?"|z-Lagi jauh bang.']],
    kue: [['f=Ini yang kuning apa namanya?|z+Meuseukat. Manisnya ga main-main.|f~Kayak yang jelasin.'], ['z=Kalau kirim kue ke sana, sampainya masih enak ga yaa.|c+Kirim aja. Remahnya juga kumakan.']],
    halte: [['z=Kalau labi-labinya ga datang, kita jalan kaki?|f+Jalan. Pelan-pelan, biar lama.', 'f=Dulu aku turun di sini, pertama kali ke sini.|z+Aku ngumpet di belakang tiang.|f+Keliatan. Tiangnya kecil.'], ['z=Di sini dulu nunggu dia turun. Deg-degan sampai tiga labi-labi lewat.', 'z-Di sini juga nganter dia pulang. Bagian itu ga suka.']]
  },
  mart: {
    koran: [['f=Ada resep di halaman belakang. "Ayam tangkap mudah."|z=Mudahnya di tulisan doang.|f+Nanti kita coba. Mamak di sebelah, buat jaga-jaga.'], ['z=Zodiak sayangg: "Ada yang sedang memikirkan Anda."|z!Ih, bener juga koran ini.', 'z=TTS nomor lima mendatar, "jauh di mata".|z~Dekat di chat.']],
    dingin: [['f=Kamu pilih, aku yang megangin pintu kulkasnya.', 'z=Yang rasa apa yaa..|f+Aku siap nunggu. Udah bawa jaket.'], []],
    camilan: [['f+Lorong kamu nih.|z~Jangan keras-keras.', 'z=Yang pedas apa yang gurih?|f=Yang kamu mau bagi.|z~..Yang pedas. Kamu kan ga kuat.'], []],
    es: [['z+Liat! Ada rasa baru!|f=Kamu bilang gitu tiap minggu.|z+Karena tiap minggu aku lupa.'], []],
    dapur: [['f=Ini beda kecap manis sama kecap asin apa?|z~Yang satu kayak kamu. Yang satu kayak kamu lagi cemburu.|f!Aku ga pernah cemburu.|z+Nah, asin kan.'], []],
    roti: [['f+Sabun yang wangi itu yang mana? Yang kamu pakai.|z=Kenapa?|f+Mau kubeli. Buat di rumah.'], []]
  },
  mentai: {
    kukus: [['f=Panas kali di sini. Kamu kuat yaa.|z+Udah biasa. Poni doang yang nyerah.'], ['z=Kalau sayangg liat aku kerja gini, pasti nyuruh minum tiap lima menit.', 'c=Udah istirahat belum?|z+Ini lagi. Sambil liatin uap.']],
    kulkas: [['f=Siapa yang sering nyemilin?|z~Ada lah. Orangnya cantik.'], ['z=Ada catatan baru: "Zila, ini serius. Ttd, Dimas."']],
    cuci: [['f=Lagunya apa yang dinyanyiin dalam hati?|z+Rahasia. Ada nama kamunya.'], ['c=Jari kamu masih kena uap kemarin?|z+Udah sembuh. Kak Rani kasih salep.|c+Hati-hati yaa.']],
    etalase: [['f=Yang itu kok bentuknya hati?|z+Ga sengaja.|f=Ada tiga.|z~Ga sengaja tiga kali.'], ['z=Yang bentuk hati kusembunyiin di belakang. Bukan buat dijual.']],
    saus: [['z=Foto yang itu kamu kenal ga?|f=Itu.. aku?! Kok mulutku penuh?|z+Kak Rani yang milih. Aku cuma setuju.'], ['z=Foto dia yang mulutnya penuh masih ditempel. Tiap kerja liat itu, ketawa.']],
    papan: [['f=Gambar dimsumnya senyum.|z+Iyaa, aku yang gambar. Yang itu kamu. Yang kecil aku.'], ['z=Nambah gambar kecil di pojok. Huruf F. Ga ada yang nanya, aman.']],
    meja: [['f=Di sini pelanggan boleh minta dilayani Kak Zila?|z~Kak Zila lagi istirahat. Self service.', 'z+Kamu duduk situ. Dari dulu itu kursi kamu.|f+Masih ada namanya ga?|z+Ada. Di hati pegawainya. Hahaha'], ['z=Kursi depanku kosong. Tasku aja yang duduk.', 'c=Mentai-nya kirim dong.|z+(ngirim foto) Selamat makan.|c-Jahat.']],
    staf: [['f+Seragamnya cocok. Rapi.|z=Ini bajunya kena saus.|f+Saus-nya juga cocok.'], []]
  },
  mixue: {
    mesin: [['f=Bunyinya kayak lagi mikir.|z=Ya mikir lah. Dia disuruh bikin enam rasa.'], ['z=Kalau sama sayangg, pasti rebutan rasa terakhir.|z~Sekarang menang terus. Ga seru.']],
    maskot: [['z=Kamu peluk dia, aku foto.|f=Dingin!|z+Itu plastik, sayangg.', 'f=Dia lebih tinggi dari kamu.|z~Dia kan pakai topi.'], ['z=Halo lagi. Hari ini aku sendiri. Kamu juga yaa.|z+Ya udah, kita berdua.', 'z=(foto sama maskot) Ini gantiin kamu sementara.|c-Tolong jelasin ke dia, aku balik minggu depan.']],
    sofa: [['n=Zila nyender. Febri ga berani gerak.|z=Kamu napas ga?|f+Pelan-pelan.'], ['z=Sofa berdua. Tasku duduk sebelah, kukasih es krim. Ga dimakan.', 'c=Lagi makan es krim yaa?|z!Kok tau terus sih.|c+Ini jam es krim kamu.']],
    meja: [['z=Sendokmu mana?|f=Kamu pegang dua-duanya.|z+Oh iya. Efisien.'], ['z=Pesennya satu. Mbaknya tetep kasih dua sendok. Kebiasaan.']],
    meja2: [['f=Es krimnya netes ke tangan kamu.|z!Cepet, tisu! Tisu!|f+Ini. Udah dari tadi kupegang, nungguin.'], ['z=Dari sini keliatan parkiran tempat dia biasa nunggu.']]
  },
  studio: {
    rias: [['f=Ini lampunya kayak panggung.|z+Ya emang. Aku bintangnya, kamu penontonnya.'], ['z=Dandan di sini, terus difoto, terus dikirim. Urutannya gitu.']],
    klien: [['f+Aku duduk sana yaa. Jadi penonton.|z=Jangan ketawa kalau aku grogi.|f+Aku tepuk tangan dalam hati.'], ['c+Semangat kerjanya, Kak MUA.|z+Hehe.. doain alisnya simetris.']],
    kosmetik: [['f=Ini semua merah. Bedanya apa?|z=Yang ini merah marah. Yang ini merah malu.|f+Yang kamu sekarang merah yang mana?'], ['z=(coret lima warna di tangan, difoto) Pilih.|c=Itu.. sama semua kan?|z!PUTUS. ..Bercanda. Tapi PILIH.']],
    baju: [['f=Yang ini ada topinya.|z=Itu kap lampu, sayangg.'], ['z=Kak Intan, kalau yang ini dipakai ketemuan cocok ga?|n=Kak Intan acungin dua jempol dari meja.']],
    tirai: [['z=Jangan ngintip yaa.|f+Aku ngadep tembok. Temboknya bagus. Banyak.', 'f=Masih lama?|z=Resletingnya macet.|f=Panggil Kak Intan yaa.|z+Udah. Nih, tadaa.'], ['z=Keluar dari tirai gaya model. Yang nonton cuma cermin.|z+Cerminnya puas.']],
    foto: [['f=Aku harus senyum gimana?|z=Kayak biasa.|f=Biasa gimana?|z+Kayak pas liat aku bawa makanan.'], ['z=Fotonya kucetak dua. Yang satu buat dompet sayangg.']],
    sofa: [['z+Kamu ketiduran tadi yaa?|f=Engga.|z=Ada bekas majalah di pipi kamu.'], ['z=Duduk nunggu giliran. Baca zodiak. Bales chat. Ulang.', 'c=Nanti fotonya kirim ke aku duluan yaa.|z+Ada bayarannya. Satu es krim.']]
  },
  kampus: {
    gerbang: [['f=Jadi ini tempat kamu tiap pagi ngeluh.|z+Iyaa. Di gerbang sini mulainya.', 'z=Foto lagi di sini. Yang dulu kamu merem.|f+Yang sekarang aku melotot aja.'], ['z=Maba-nya masih pada foto di sini. Dulu aku juga. Pipiku bulat kali.', 'z=(foto gerbang) Nanti wisuda kamu berdiri di sebelah kanan yaa.|c+Kucatat. Sebelah kanan.']],
    mading: [['f=Ada lowongan asisten lab.|z=Syaratnya?|f=Rajin.|z~Lanjut, yang bawahnya.'], ['z=(foto jadwal sidang) Nama orang semua. Nanti ada namaku.|c+Nanti aku yang paling kencang tepuk tangannya.']],
    bangkut: [['z=Di sini dulu aku telponan sama kamu sambil nunggu dosen.|f+Dosennya datang, kamu matiin tanpa pamit.|z!Panik itu!'], ['z=Bangku telponan. Duduk sini otomatis pengen pencet namanya.', 'c=Dosennya udah datang?|z-Belum. Udah dua jam.|c+Aku nunggu sama kamu.']],
    bangkut2: [['f=Daunnya jatuh di rambut kamu.|z=Ambilin.|f+Biarin. Kayak jepit.'], ['z=Ada kucing kampus duduk di sebelah. Gantiin sayangg, tapi lebih cuek.']],
    balai: [['f=Ini tempat kamu belajar?|z=Iya.|f=Kok ada bekas kuah cilok?|z~Belajar butuh tenaga.'], ['z=Baca satu paragraf. Liat HP. Ga ada chat. Baca lagi.|c=Aku sengaja diem, biar kamu fokus.|z+Ih, ketauan.']],
    kolam: [['z=Yang oren gede itu Pak Dekan. Yang ngikut di belakangnya kita.|f+Kenapa kita?|z+Ke mana-mana berdua.', 'f=Mereka ga bosen muter terus?|z=Kamu bosen nemenin aku muter-muter Indomaret?|f+Engga.|z+Nah.'], ['z=Ikan, pernah kangen ga?|n=Ikannya muter.|z-Tiga detik juga lupa yaa. Enak.']],
    meja: [['f+Jadi ini makanan yang bikin kamu kuat empat tahun.|z+Buk Ida itu pembimbing ketigaku.'], ['z=Meja penuh orang, tapi yang kuceritain nanti malam tetep dia.', 'c=Makan siang apa?|z+Nasi gurih.|c=Difoto ga?|z~Udah habis.']],
    meja2: [['f=Mejanya goyang.|z=Ganjel tisu.|f+Tisunya ada tulisan. "Semangat". Kamu yaa?|z~Mungkin.'], ['z=Goyang dikit ga papa. Hidup juga gitu.|z!Wih. Masukin kata pengantar.']]
  },
  kelas: {
    papan: [['z=Ibu Guru Zila masuk. Febri, maju.|f+Salah saya apa, Bu?|z+Ga ada. Pengen liat dari deket.', 'n=Mereka main tic tac toe di pojok papan. Seri tiga kali.|z~Kamu ngalah yaa?|f=Engga.|z~Keliatan.'], ['z=(nulis "F + Z" kecil, hapus lagi)|z!Masih berbekas😭', 'z=Kapurnya tinggal secuil. Kayak semangatku. Tapi masih bisa nulis.']],
    layar: [['f=Slide berikutnya apa?|z=Cara baca jurnal sambil nangis.'], ['z=(foto layar) Aku butuh ini.|c+Kamu udah lewat bagian nangisnya. Tinggal bacanya.']],
    bangku: [['f=Aku boleh ikut kuliah?|z=Boleh. Jangan nanya.|f=Kenapa?|z-Nanti yang disuruh jawab aku.', 'z=Kamu duduk kiri. Aku kalau ngantuk miringnya ke kiri.'], ['z=Sebelah kosong. Tasku titip duduk situ, absen atas nama sayangg.']],
    rak: [['f=Ada surat cinta keselip.|z!Mana?! Bacain!|f="Tolong kembalikan buku ini."|z-Yah.'], ['z=Di dalamnya ada daun kering. Ada yang pernah nyimpen sesuatu di sini.']]
  },
  perpus: {
    metode: [['f=(bisik) Kuantitatif itu apa?|z=(bisik) Yang banyak angkanya.|f=(bisik) Kualitatif?|z-(bisik) Yang banyak nangisnya.'], ['z=Buku ini udah kupinjam empat kali. Harusnya dia udah kenal aku.']],
    jurnal: [['f=(bisik) Yang ini bahasa Inggris semua.|z=(bisik) Kamu terjemahin, aku ngangguk.'], ['c=Dapet jurnalnya?|z+Dapet tiga.|c+Keren. Istirahat dulu.|z~Baru lima menit😭']],
    skripsi: [['f=(bisik) Nanti skripsi kamu di rak ini juga?|z+(bisik) Iyaa. Sini, sebelah yang hijau.|f+(bisik) Aku kosongin tempatnya.'], ['z=Kugeser dikit dua buku ini. Tempat buat punyaku nanti.', 'z=Baca halaman terima kasih orang. Selalu ada satu nama yang ditulis paling akhir.|z+Punyaku juga gitu nanti.']],
    umum: [['f+(bisik) Ada "Merawat Kucing Gemuk".|z!(bisik) Pinjam. Oyen butuh.'], ['z=Ada "Seni Menunggu". Sampulnya kusut. Banyak yang butuh rupanya.']],
    cerita: [['z=(bisik) Kalau kita jadi novel, judulnya apa?|f=(bisik) "Lima Menit Lagi".|z=(bisik) Kenapa?|f+(bisik) Itu yang kamu bilang tiap mau berangkat.'], ['z=Puisi ini kufoto. Nanti malam kubacain ke dia.|z~Kalau ga malu.', 'c=Lagi di perpus?|z=Ssst.|c=Aku kan ngetik.|z~Tetep ssst.']],
    jendela: [['f+(bisik) Kamu baca, aku baca kamu.|z~(bisik) Halaman berapa?|f+(bisik) Baru kata pengantar.'], ['z=Duduk sini kalau sore cahayanya jatuh ke buku. Bacanya jadi lama. Bengongnya juga.']],
    meja: [['z=(bisik) Jangan ketuk-ketuk pulpen.|f=(bisik) Itu jantungku.|z!(bisik) Gombal di perpus itu dendanya dobel.'], ['z=Buka laptop. Buka buku. Buka chat.|z~Urutannya salah.']],
    meja2: [['f=(nulis di kertas, digeser) "Lapar ga?"|z+(nulis balik) "Banget."|f+"Sepuluh menit lagi yaa."'], ['z=Di meja ini ada yang ngukir "sabar". Makasih, siapa pun.']],
    meja3: [['f+(bisik) Catatan kamu banyak gambarnya.|z=(bisik) Itu peta konsep.|f~(bisik) Ini bebek.'], ['z=Catatanku isinya separuh teori, separuh bebek, satu baris nama dia.']],
    globe: [['z=(bisik) Kalau bisa ke satu tempat, ke mana?|f+(bisik) Yang ada kamunya.|z~(bisik) Itu bukan negara.|f+(bisik) Harusnya jadi.'], ['z=(ngukur pakai jari) Dari sini ke dia.. satu setengah ruas jari.|z-Kelihatannya deket.', 'z+Muter.. stop. Nah. Nanti ke sini berdua.']]
  },
  seminar: {
    layar: [['f=Kalau layarnya mati pas kamu presentasi?|z=Aku gambar di udara.|f+Aku yang jadi grafiknya.'], ['z=(foto namanya di layar) Liat.|c!Nama kamu gede kali. Bangga aku.']],
    penguji: [['z=Sekarang aku pengujinya. Saudara Febri.|f=Iya, Bu.|z=Kenapa kemarin lama bales?|f!Bu, itu revisi minor.'], ['z=Duduk di kursi penguji sebentar. ..Oh, dari sini yang presentasi keliatan kecil.|z+Pantes mereka baik-baik aja sebenernya.']],
    podium: [['f+Aku duduk paling depan. Kalau lupa, liat aku aja.|z=Kalau liat kamu malah lupa semua.'], ['c+Anggap aja aku duduk di baris depan.|z+Baris depan. Nomor tiga. Oke.']],
    snack: [['f=Kotaknya kurang satu.|z!Bukan aku.|f=Aku belum nuduh.|z~Cuma persiapan.'], ['z=Kuambil satu, kutulis di catatan: utang snack.']],
    kursi: [['f=Kursinya empuk. Pantes yang nonton pada tidur.|z!Kamu jangan tidur pas aku maju.|f+Aku melek paling lebar.'], ['z=Nyobain jadi penonton. Ngebayangin aku di depan sana.|z+Ga serem-serem kali. Kayaknya.']]
  },
  pantai: {
    huruf: [['z=Kamu berdiri di huruf U. Aku di huruf B.|f=Kenapa?|z+Ga ada artinya. Biar kamu mikir.', 'f=Hurufnya ada yang miring.|z+Abis didudukin orang foto. Termasuk kita.'], ['z=Foto sendiri di huruf-huruf ini. Minta tolong Dara, hasilnya jempol semua.']],
    layang: [['z=Kalau layangannya surat, kamu baca ga?|f=Kubaca. Kutarik pelan-pelan, biar ga sobek.'], ['z=Terbang dong. Bilangin ke yang jauh, aku di sini.']],
    pondok: [['f+Anginnya kencang. Pegang topimu.|z=Aku ga pakai topi.|f+Ya udah, pegang aku.'], ['z=Pondok buat enam orang, isinya aku sama rujak.', 'c=Bunyi ombaknya kedengeran?|z+(voice note: brushhh) Itu aku yang bunyiin.']],
    pondok2: [['z=Yang ini pondok kita.|f=Kata siapa?|z+Ada ukiran F-nya.|f=Itu kayaknya "Fauzan".|z~Ssst.'], ['z=Pondok kita masih ada. Aku cek dulu, buat laporan.']],
    nulis: [['f=Kamu tulis, aku jagain dari ombak.|z+Gimana caranya?|f=Kubilangin baik-baik.'], ['z=Nulis di pasir, difoto cepet-cepet. Kalah cepat dikit, tinggal hurufnya separuh.']],
    kayu: [['z=Duduk di atasnya yuk.|f=Kuat ga?|n=Krek.|z!..Berdiri. Berdiri pelan-pelan.'], ['z=Kayu, kamu dari mana? Ketemu orang Jawa ga di jalan?']],
    ban: [['f=Ini ban apa donat?|z+Donat.|f!Jangan digigit.'], ['z=Ban dua, nganggur dua-duanya. Yang satu harusnya buat dia.']],
    perahu: [['f+Kalau mabuk laut, kamu megangin aku yaa.|z=Kalau aku yang mabuk?|f=Kita jadi beban Apa Kaoy.'], ['z=Kalau sayangg ikut, pasti dia yang paling semangat, terus paling pucat.']],
    meja: [['z+Yang duri aku, yang daging kamu.|f=Kok baik?|z~Bercanda. Kebalik.'], ['z=Ikan bakar satu porsi buat sendiri. Mewah. ..Kebanyakan.']],
    meja2: [['f=Asapnya pindah ke kamu lagi.|z!Dia suka aku!|f+Siapa yang engga.'], ['z=Asapnya nempel di rambut. Nanti malam bantalku wangi ikan.']],
    tikar: [['f+Tikarnya kubersihin dulu dari pasir.|z=Percuma, ini pantai.|f+Ya usaha.', 'z=Kalau mataharinya turun, jangan ngomong dulu yaa.|f=Kenapa?|z+Biar inget warnanya.'], ['z=Senja sendirian. Mataharinya sama aja bagusnya. Cuma ga ada yang dicolek buat bilang "liat deh".']],
    istana: [['z=Kamarku yang di menara.|f=Kamarku?|z~Di pos satpam.|f-Turun pangkat.'], ['z=Kukasih dua orang dari ranting. Yang tinggi itu dia.']],
    ayunan: [['f=Pegangan.|z=Jangan kencang.|f=Segini?|z+..Kencang dikit.', 'z=Gantian, kamu yang duduk.|f=Kakiku nyeret pasir.|z+Panjang kali😭'], ['z=Ayun sendiri pakai kaki. Pelan. Ga ada yang dorong.', 'c=Lagi main ayunan yaa?|z!INI UDAH SEREM LHO.|c+Kedengeran krik krik-nya di voice note tadi.']],
    suar: [['f=Kalau kita kepisah di keramaian, aku berdiri di tempat tinggi aja yaa.|z+Aku ga perlu. Kepala kamu udah kayak suar.'], ['z=Lampunya muter. Tiga detik terang, tiga detik gelap. Kayak "sedang mengetik"-nya dia.']],
    bangku: [['n=Mereka duduk liatin laut tanpa ngomong.|f+Ini enak yaa.|z+Iyaa. Diemnya ga canggung.'], ['z=Laut, titip salam. Yang di seberang sana, orangnya tinggi, senyumnya lama.']]
  },
  semadu: {
    papan: [['f=Dari huruf S-nya kita foto.|z=Kamu jongkok. Ketinggian.'], ['z=Foto papan doang. Pulau ini nunggu kita berdua, aku cuma ngecek.']],
    parkir: [['z=Aku yang pegang karcis. Kamu suka ilangin.|f=Itu sekali.|z~Dua kali. Yang satu kamu makan.|f!Nempel di roti itu!'], ['z=Karcisnya kusimpan. Koleksi: pulau, tanpa sayangg, satu lembar.']],
    tengah: [['f=Jangan liat ke bawah kalau takut.|z=Aku ga takut.|f+Terus kenapa bajuku ditarik?|z~Biar KAMU ga takut.'], ['z=Di tengah jembatan. Ke kiri kota, ke kanan pulau. Sinyal satu bar.|c+Sampai kok satu barnya.']],
    buntal: [['z=Ikan buntal kalau marah gede. Kayak siapa yaa.|f=Aku ga bilang apa-apa.'], ['z=Plastikku kubawa pulang. Ikannya senyum. Kayaknya.']],
    hammock: [[], ['z=Ayunannya muat dua, tapi katanya jangan. Dulu tetep dicoba, terus jatuh.', 'c=Jangan ketiduran di situ, banyak nyamuk.|z!PLAK. ..Telat.']],
    api: [['f=Kayunya kutambah satu.|z=Jagungku jangan gosong.|f+Gosong dikit itu rasa.|z~Itu alasan.'], ['z=Apinya anget. Tapi beda angetnya.']],
    hati: [['z=Kamu kiri, aku kanan.|f=Kenapa?|z+Pose kemarin kebalik. Poniku ketutup.'], ['z=Duduk sendiri di bingkai hati. Yang lewat pada senyum kasian. Aku lagi nunggu kok!', 'z=(foto separuh bingkai) Separuhnya kamu isi sendiri dari sana.|c+(ngirim foto setengah hati pakai tangan) Nih.']],
    tikar: [['f=Aku bawain kacang.|z=Beli di mana?|f+Kantong kamu.'], ['z=Gelar tikar buat satu orang, lipat dikit biar ga keliatan kosong.']],
    bintang: [['z=Yang paling terang itu aku.|f=Itu lampu kapal.|z~Ya udah, yang sebelahnya.'], ['z=Bintang yang itu dari tadi ngikut. Kunamain. Lima huruf, depannya F.', 'c=Di sana keliatan bintang?|z+Banyak.|c+Di sini dikit. Bagi yaa.']],
    perahu: [['f=Namanya Putroe Laot. Putri laut.|z+Nah. Itu aku.|f+Pantes perahunya cerewet mesinnya.'], ['z=Pulang naik perahu sendirian, duduknya di tengah. Kata Apa biar seimbang.']]
  },
  islamic: {
    wudu: [['f=Aku di sebelah sana yaa. Nanti ketemu di depan.|z+Okayy. Jangan lama-lama nyisirnya.'], ['z=Airnya dingin. Seger. Ngantuknya ikut ilang.']],
    sandal: [['z=Kutaruh berdampingan yaa.|f+Kalau satu ilang, yang satu ikut sedih.'], ['z=Sandalku sendirian di rak. Jaga diri yaa.']],
    jadwal: [['z=Kamu setel alarm azannya sama kayak punyaku kan?|f+Sama. Beda kota aja.'], ['c=Udah salat?|z=Ini lagi liat jadwalnya.|c+Aku juga baru wudu.']],
    kolam: [['f+Bayangan kubahnya goyang.|z=Itu karena kamu nyentuh airnya.|f=Dikit.'], ['z=Duduk di tepi kolam. Di air ada masjid, ada langit, ada aku. Kurang satu.']],
    foto: [['z=Jaraknya segini cukup yaa. Di masjid.|f+Cukup. Yang penting satu bingkai.'], ['z=Foto sendiri dulu. Nanti yang berdua, pas momen besar. Aamiin.']],
    bangku: [['f=Di sini suaranya pelan semua.|z+Iyaa. Burung juga kayaknya ikut sopan.'], ['z=Angin sore di halaman masjid itu paling pas buat mikir yang baik-baik.']],
    mejaB: [['z=Tiup dulu. Panas.|f=Fuh. Fuh.|z+Punyaku juga sekalian.'], ['z=Bandrek satu. Angetnya sampai perut.|c=Malam-malam jangan pulang telat yaa.']],
    mejaK: [['f+Kacang buka kamu, aku buka aku, makannya kamu semua.|z+Kerja sama.'], ['z=Ngupas kacang sendiri. Lama. Biasanya ada tukang kupasnya.']],
    papan: [['z=Kalau malam hurufnya nyala.|f+Kita tunggu sampai nyala?|z+Boleh. Sambil bandrek.'], ['z=Lewat sini selalu baca papannya. Padahal udah hafal.']]
  }
};
/* people: [about him when he is here, asking where he is when he is not] */
const LAGI_ORANG = {
  mamak: [['m=Febri, kabar Ibu di rumah sehat?|f+Alhamdulillah sehat, Mak.|m+Salam yaa. Nanti Mamak titip timphan.'], ['m=Febri belum ke sini lagi?|z-Belum, Mak.|m+Nanti juga datang. Makan dulu.', 'm+Kamu senyum sendiri liat HP.|z!Engga, Mak.|m~Salam buat Febri.']],
  nisa: [['p=Febri, ini tester kerupuk baru. Jujur yaa.|f+Enak Kak.|z~Dia semua dibilang enak.'], ['p=Kok sendirian? Yang satu mana?|z-Lagi jauh Kak.|p+Nih, permen satu. Biar ga manyun.', 'p=Kemarin Febri nitip pesan: kamu jangan beli es dua.|z!KOK BISA NITIP?!']],
  bangji: [['p=Bang, tebakan skor nanti malam?|f=Dua satu, bang.|z=Kalian ngomongin apa sih?'], ['p=Satu aja hari ini?|z-Satu aja bang.|p+Kursinya kubiarin dua. Siapa tau.']],
  bukros: [['p+Febri, tolong angkatin pot ini sebentar.|f+Siap Buk.|z=Kalau aku yang angkat, biasanya pecah.'], ['p=Cowoknya mana, Neuk?|z-Lagi kerja, Buk. Jauh.|p+Yang jauh itu kalau pulang bawa rindu sekarung.']],
  pakrt: [['p=Febri, Minggu gotong royong. Ikut?|f+Ikut, Pak.|z!Dia bilang iya ke semua orang😭'], ['p=Tamu kamu yang tinggi itu sudah pulang?|z=Sudah Pak.|p=Bagus anaknya. Nyapunya bersih.']],
  putri: [['p=Kak Febri, main tebak-tebakan!|f=Ayo. Hewan apa yang paling manja?|p+Kak Zila!|z!Putri😭'], ['p=Kak Zila, Kak Febri kapan ke sini lagi?|z+Nanti. Kenapa?|p+Dia janji bikinin layangan.', 'p=Kakak kangen yaa?|z=Kok tau?|p+Kakak jalannya pelan.']],
  rara: [['p+Kak, yang ini lagi beli dua gratis satu.|f=Kita berdua, gratisannya buat siapa?|z+Aku.'], ['p=Ga sama abangnya kak?|z-Lagi jauh kak.|p+Es krimnya tetep satu atau dua?|z~..Dua.']],
  dimas: [['p=Bang, Zila kemarin pecahin piring satu.|z!KAK.|f+Nanti kuganti, Bang.|p+Bercanda. Dua.'], ['p=Kamu kerjanya cepet hari ini. Ditungguin telpon yaa?|z~..Ada lah Kak.']],
  rani: [['p=Kalian tuh kalau jalan, langkahnya sama.|z=Masa?|f+Aku yang pelanin.'], ['p=Mana Febri?|z-Jauh Kak.|p+Ya udah, bantuin aku lipat kotak. Ampuh ngusir kangen.']],
  lala: [['p=Fotoin aku dong, sekalian kalian kufotoin.|f+Siap.|z+Yang banyak yaa.'], ['p=Sendirian? Sini duduk. Cerita.|z+Hehe.. satu dimsum, satu cerita yaa.']],
  lia: [['p+Kakak berdua langganan paling lama mikirnya.|f=Dia yang mikir. Aku yang megangin dompet.'], ['p=Satu sendok?|z-Satu, kak.|p+Kukasih topping dikit. Gratis. Semangat yaa.']],
  apin: [['p=Bang, ini cabenya dua apa lima?|f=Dua bang.|z+Lima.|f-..Ikut dia bang.'], ['p=Biasanya dua porsi.|z=Satu aja bang. Yang satunya lagi di luar kota.|p+Kukasih porsi satu setengah.']],
  cutnur: [['p+Ganteng juga yaa, Neuk.|z!Buk, orangnya denger.|f+Makasih Buk. Kelapanya dua.'], ['p=Sedotannya satu apa dua?|z-Satu Buk.|p+Ibuk kasih dua. Yang satu simpan.']],
  naya: [['p=Kak Febri, Zila kalau di kampus ceritanya kamu terus.|z!NAYA.|f+Terus, terus?'], ['p=Muka kamu muka belum ditelpon.|z-Keliatan yaa?|p+Banget. Yuk jajan.']],
  rafi: [['p+Bang, kapan-kapan futsal.|f+Boleh bang.|z=Dia kipernya aja. Lebar.'], ['p=Bang Febri sehat?|z+Sehat bang. Kemarin nanyain mie juga.']],
  intan: [['p=Febri, sini. Duduk. Alisnya kurapiin.|f!Ga usah Kak.|z+Ayooo.'], ['p=Dandan cantik gini mau ketemu siapa?|z=Ga ketemu siapa-siapa Kak. Video call.|p+Nah. Itu juga ketemu.']],
  salma: [['p=Kartu pengunjungnya atas nama siapa?|f=Febri, Buk.|p~Keperluan: menemani. Saya tulis begitu.'], ['p=Tumben datang sendiri. Tenang.|z~Maksudnya biasanya berisik yaa Buk?|p=Saya tidak bilang begitu.']],
  ida: [['p=Nak Febri kurusan. Nambah yaa.|f+Ini udah piring kedua, Buk.|p+Ya ketiga.'], ['p=Yang biasa nemenin mana?|z-Balik dulu Buk.|p+Ya udah, Ibuk yang nemenin. Cerita.']],
  tika: [['p=Kak, kalian ketemunya gimana?|z=Panjang.|f+Pendeknya: aku beruntung.|p!AAAA.'], ['p=Kak, LDR itu berat ga?|z=Berat di kuota.|p+Di hati?|z-..Nah itu.']],
  fajar: [['p=Bang, motornya enak ga dipakai bonceng?|f+Yang dibonceng yang bikin enak.|z~Ampun.'], ['p=Sendirian kak? Mau bareng ke perpus?|z+Duluan aja. Aku nunggu telpon bentar.']],
  satpam: [['p=Mas, helmnya jangan lupa.|f+Siap Pak. Dua-duanya udah.'], ['p=Mas-nya yang "nganter" itu ga datang?|z-Lagi ga nganter, Pak.|p=Bukunya kosong satu baris hari ini.']],
  irfan: [['p=Febri, kalau dia bilang "sudah sembilan puluh persen", itu artinya?|f~Empat puluh, Pak.|p+Kamu paham.|z!Kalian kompak dari kapan?!'], ['p=Revisinya sendirian? Semangat. Yang jauh juga mendoakan.|z+..Bapak tau juga rupanya.']],
  maneh: [['p=Nak, ini mangga mudanya cicip dulu.|f!Asem!|z+Hahaha mukanya!'], ['p=Satu bungkus aja? Biasanya ada yang ikut minta.|z-Yang minta lagi jauh, Buk.']],
  wali: [['p=Bang, kelapanya mau dibelahin gaya apa?|f=Ada gaya apa aja?|p+Satu aja. Tapi kelihatan keren.'], ['p=Sendiri, Dek? Kelapanya yang kecil aja yaa, pas.|z+Yang besar aja bang. Aku lagi butuh.']],
  kaoy: [['p=Kalau berdua di laut, yang satu lihat depan, yang satu lihat ombak.|f=Aku lihat ombak, Apa.|z+Aku lihat depan.|p+Nah. Jadi.'], ['p=Nunggu siapa liat laut terus?|z=Ga nunggu, Apa. Kangen aja.|p+Laut itu paling sabar dengar orang kangen.']],
  dara: [['p=Kak Febri lari yuk! Sampai perahu!|f!Aku kalah duluan boleh ga?|z+Ayo sayangg, masa kalah sama Dara.'], ['p=Abang yang tinggi mana?|z-Lagi pulang.|p+Nih, kerang buat dia. Yang bolong, biar bisa dikalungin.']],
  din: [['p=Bang, kipasin aranya sebentar.|f+Siap.|z!Jangan kencang-kencang, abunya ke aku😭'], ['p=Ikannya separuh aja yaa, sendiri soalnya?|z~Bang. Aku sanggup utuh.']],
  yus: [['p=Kalian yang dulu jatuh dari hammock itu yaa?|z!Kak, itu rahasia.|f+Udah terkenal kita.'], ['p=Duduk aja, Zila. Sinyalnya bagus di kursi pojok.|z+Kak Yus ngerti kali.']],
  amin: [['p=Kalau sudah niat baik, jalannya dimudahkan, Nak.|f+Aamiin, Teungku.|z+Aamiin.'], ['p=Sendiri, Zila? Salam untuk Febri.|z+InsyaAllah disampaikan, Teungku.']],
  leman: [['p=Ini lampu kolam tadi saya bersihin. Bagus buat berdua duduk-duduk.|f+Makasih Pak Leman.'], ['p=Sandalnya cuma satu pasang hari ini.|z-Iyaa Pak. Yang besar lagi pulang.']],
  mun: [['p=Cangkirnya sepasang. Tinggal itu aja.|z+Pas.|f+Pas.'], ['p=Satu gelas? Tak kasih yang agak penuh.|z+Hehe.. makasih bang.']],
  mala: [['p=Ini kacangnya kubungkus dua, biar ga rebutan.|z~Nanti tetep kuambil punyanya.'], ['p=Ngupas sendiri dong hari ini.|z-Iyaa kak. Tukang kupasnya lagi jauh.']],
  belang: [['f=Dia ngikut kita dari tadi.|z+Dia ngira kamu bawa ikan.|f+Aku bawa kamu.'], ['z=Belang, kamu ada pacar ga?|z=..Dia ngedip. Ada rupanya.', 'z=(foto Belang) Dia nanyain kamu.|c=Nanya apa?|z+"Meow."']]
};
for (const m in LAGI) for (const id in LAGI[m]) { const [a, b] = LAGI[m][id].map(l => l.map(s => adegan(s))), T = DUO[m] ||= {}, K = KABAR[m] ||= {}; if (id === 'bed' || id === 'desk' || id === 'saji') T[id] = {}; if (a.length && id !== 'motor') { const D = T[id] ||= {}; if (!D.f) (D.L?.length ? D.L : D.E?.length ? D.E : D.B ||= []).push(...a); } if (K[id] && typeof K[id][0][0] === 'string') K[id] = [K[id]]; if (b.length) (K[id] ||= []).push(...b); }
for (const m in KABAR) for (const id in KABAR[m]) if (typeof KABAR[m][id][0][0] === 'string') KABAR[m][id] = [KABAR[m][id]];
const SENDIRI = {}; for (const k in LAGI_ORANG) { const [a, b] = LAGI_ORANG[k].map(l => l.map(s => adegan(s, k))); (EKOR[k] ||= []).push(...a); SENDIRI[k] = b; }
