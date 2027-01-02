/* ================= small talk over their heads: he notices what she does, she thinks of him when he is away =================
   every entry: [with him, alone]; runs only while she is free to walk */
const A_ = l => l.map(s => adegan(s)), UL = o => Object.fromEntries(Object.entries(o).map(([k, [a, b]]) => [k, [A_(a), A_(b)]]));
const ULAH = UL({
  diam: [['f=Kamu mikirin apa?|z=Ga ada.|f~Mukanya ada.', 'f+Bengongnya lucu.|z~Jangan diliatin.', 'f=Mau ke mana kita?|z=Bentar, lagi loading.', 'z=Syg.|f+Dalemm.|z+Ga papa. Ngecek aja.', 'f=Capek?|z=Engga. Enak aja diem gini.|f+Ya udah, aku ikut diem.', 'f=Ada bulu mata di pipi kamu.|z=Mana?|f+Udah. Kutiup.', 'z=Kamu kok liatin aku terus.|f+Yang lain kurang menarik.', 'f=(ngitung) ..tujuh, delapan.|z=Ngitung apa?|f+Kedipan kamu.', 'z=Kalau diem gini, kamu bosen ga?|f+Diem sama kamu itu beda.'],
    ['z=Mmm.. telpon sayangg aja kali yaa.', 'z-Sepi yaa..', 'c=Lagi apa?|z=Berdiri.|c=Terus?|z+Berdiri lagi.', 'z=Kalau dia di sini, pasti udah nanya "mikirin apa?"', 'z~(buka chat) (tutup chat) (buka lagi)', 'c+Cuma mau bilang hai.|z+Hai juga.', 'z=Enaknya ngapain yaa..', 'c=Udah makan?|z~Nanti.|c=Sekarang.|z+Iyaa iyaa.', 'z+Hehe.. keinget yang kemarin dia kesandung.', 'z=Lima menit lagi kalau dia ga chat, aku yang chat.|c+Hai.|z!Empat menit!']],
  mondar: [['f=Kamu mondar-mandir nyari apa?|z=Nyari.. lupa.', 'f!Pusing aku liatnya.|z+Olahraga.', 'f+Setrikaan kalah ini.|z~Biarin, biar licin.', 'f=Kiri, kanan, kiri.. aku ikut yang mana?|z+Yang kanan!'], ['z=Mondar-mandir. Kalau diem malah kangen.', 'z=Tadi aku mau ngambil apa yaa..', 'z+Jalan di tempat sambil nunggu chat. Sehat.']],
  lari: [['f!Tungguuu!|z+Ayo, lambat kali!', 'f=Dikejar siapa sih?|z+Dikejar kamu!', 'z+Yang sampai duluan, ditraktir!|f!Kamu curi start!', 'f-Kakiku panjang, napasku pendek.|z+Hahaha'], ['z+Lari dikit. Ga ada yang nyuruh pelan-pelan.', 'z-Hah.. hah.. ga ada yang bisa kusalahin kalau capek.', 'z=Kalau sama dia, pasti udah ada yang teriak "tungguuu".']],
  dempet: [['f=Permisi, ini kaki aku.|z+Oh. Kirain lantai.', 'f+Deket kali.|z~Kenapa? Ga boleh?|f+Boleh. Banget.', 'z+(nyenggol bahu Febri)|f+(nyenggol balik, pelan)', 'z=Kamu wangi.|f=Sabun biasa.|z+Ya tetep.'], []],
  jauh: [['z=Sayangg, sini dong, jauh kali.', 'f+Aku di sini kok. Kamu jalan aja dulu.', 'z=Kamu jagain situ yaa!|f+Siap, Kapten.'], []],
  hujan: [['f=Hujan. Sini, deketan.|z+Payungnya satu aja yaa.', 'z+Hujaaan!|f!Jangan hujan-hujanan. Nanti pilek.|z~Dikit.'], ['z=Hujan. Kalau ada dia, payungnya pasti miring ke aku.', 'c=Di sana hujan?|z=Iyaa.|c=Neduh dulu yaa.']],
  reda: [['f+Udah reda. Bau tanahnya enak.|z+Iyaa. Yuk lanjut.'], ['z+Udah reda. Langitnya kayak abis dicuci.']],
  senja: [['z+Liat langitnya..|f+Liat. Aku foto kamu yaa, langitnya bonus.', 'f=Jingga semua. Muka kamu juga.|z~Itu karena kamu liatin.'], ['c+Liat langit sekarang.|z+Udah. Kita kompak.', 'z=Senja.. jam segini biasanya kami telponan.']],
  malam: [['f=Udah gelap. Pegangan yaa.|z+Modus.|f+Iya.', 'z=Bulannya ngikutin kita.|f+Dia juga pengen ikut jalan.'], ['c=Udah di rumah?|z=Bentar lagi.|c=Kabarin kalau udah yaa.', 'z=Malam gini suaranya jangkrik semua. Sama suara kangen.']],
  pagi: [['f+Pagi, cantik.|z~Belum mandi.|f+Tetep.'], ['c+Pagi sayangg. Udah bangun?|z+Udah. Dari tadi. ..Lima menit.', 'z=Pagi. Chat pertama siapa yaa hari ini..']],
  motor: [['f=Pelan-pelan yaa.|z=Ini udah pelan.|f!Itu ayam!', 'z+Pegangan!|f+Udah dari tadi.', 'f=(teriak) KAMU NGOMONG APA?|z!(teriak) GA DENGER!', 'f+Kalau gini aku bisa liat poni kamu terbang.', 'z=Kamu ketiduran yaa di belakang?|f=Engga. Lagi menikmati hidup.'], ['z+Ngeeeng..', 'z-Jok belakangnya kosong. Motornya jadi enteng kali.', 'z=Helm satu lagi digantung aja dulu. Nanti juga ada yang pakai.', 'z=Biasanya ada yang bawel, "pelan-pelan, pelan-pelan".|z+..Ya udah, pelan-pelan.']],
  oyen: [['f+Oyen ngikut kita.|z=Dia ngikut kamu. Kamu bau ikan.|f!Kapan?!', 'o=Meow.|f=Katanya apa?|z+"Kenapa kalian ga duduk, biar aku dipangku."', 'f=(jongkok) Pus, pus.|o=..|z+Ditolak. Hahaha'], ['o=Meow.|z=Iyaa, aku juga nungguin dia.', 'z=Oyen, kamu temenku satu-satunya hari ini.|o=Meow.|z+Jangan GR.', 'z=Kamu ngikut aku apa nyari Febri?|o=(nengok ke pintu)|z-..Sama.']],
  dompet: [['f=Uangnya tinggal dikit yaa?|z~Ssst. Jangan keras-keras.|f+Nanti aku yang jajanin.'], ['z-Dompetku tipis kali. Kerja dulu kayaknya.', 'z=Uang segini.. cukup buat satu es krim. Prioritas.']],
  baju: [['f+Bajunya bagus.|z=Yang ini?|f+Yang makai.', 'f=Aku belum bilang yaa? Cantik hari ini.|z~Udah. Tiga kali.|f+Empat.'], ['z=Kalau dia liat baju ini, komentarnya pasti "bagus". Titik. Ga kreatif.']],
  dandan: [['f=Kamu abis dandan yaa? Ada yang beda.|z=Apanya?|f!..Semuanya. Jawabanku aman kan?', 'f+Pipinya pink. Itu blush apa aku?|z~Blush. ..Dua-duanya.'], ['z=Sayang kali udah dandan. Foto dulu, kirim.|c!WAH.|z+Hehe.']]
});
/* where they just arrived */
const TIBA = UL({
  kamar: [['f=Kamar kamu wangi.|z+Abis disemprot pas kamu di tangga.|f=Rumah kamu ga ada tangganya.|z~Ya pokoknya itu.', 'z+Balik ke markas.|f+Aku duduk mana?|z=Di mana aja. Asal jangan di Oyen.'], ['z=Nahh.. kamar. Sepi, tapi punyaku.', 'z=Masuk kamar, yang pertama diliat foto dia. Kebiasaan.']],
  rumah: [['f+Assalamualaikum, Mak.|m+Waalaikumsalam. Masuk, Febri.|z=Aku ga disambut?', 'f=Wangi masakan.|z+Kita datang di jam yang tepat.'], ['z+Assalamualaikuum.|m=Waalaikumsalam. Sendiri aja?|z-Sendiri Mak.', 'm=Zila, sandalnya dirapiin.|z~Baru juga masuk😭']],
  jalan: [['f+Udaranya enak. Jalan kaki aja yaa.|z+Iyaa. Biar lama.', 'z=Kita ke mana dulu?|f+Ikut kamu.|z~Jawaban kamu itu terus.'], ['z=Keluar sendiri dulu. Cari angin.', 'z=Jalan sendirian, langkahnya jadi cepet. Ga ada yang ditungguin.']],
  utama: [['f=Ramai. Sini tangannya.|z+Takut aku ilang?|f+Takut aku yang ilang.', 'z=Kita cuma beli satu barang yaa.|f~Aku bawa tas kosong dua, buat jaga-jaga.'], ['z=Rame gini malah kerasa sendiriannya.|z+Ya udah, jajan.', 'c=Lagi di kota?|z!Serius, kamu pasang GPS yaa😭']],
  mart: [['f=Daftar belanjanya mana?|z=Di kepala.|f~Berarti kita pulang bawa es krim.', 'z+Brrr. AC-nya.|f+Nih, tanganku anget.'], ['z=Masuk mau beli satu. Kita liat keluarnya berapa.', 'c=Beli apa?|z=Sabun.|c~Sama?|z+..Es krim.']],
  mentai: [['f+Permisi, mau pesan senyumnya satu.|z~Habis kak.|f=Itu masih ada.'], ['z+Wangi mentai. Semangat kerja!', 'z=Foto dia yang di dinding masih senyum. Oke, mulai kerja.']],
  mixue: [['z+Aku dua rasa!|f+Aku ngabisin sisa kamu.|z~Ga bakal ada sisa.'], ['z=Meja biasa kosong. Aku sendiri dulu yaa, meja.']],
  studio: [['f=Di sini aku paling kusam yaa.|z+Ga papa, kamu dasarnya udah bagus.|f!Dipuji!'], ['z+Lampunya selalu bikin semangat.', 'c=Semangat kerjanya.|z+Siap. Nanti kukirim hasilnya.']],
  kampus: [['f+Aku anter sampai mana?|z+Sampai lulus.', 'z=Kalau ketemu dosenku, senyum.|f=Terus?|z~Terus kita belok.'], ['z=Kampus. Langsung inget revisi.', 'c+Semangat kampusnya!|z-Kirim semangatnya yang banyak.']],
  kelas: [['f=Papannya penuh.|z=Jangan dibaca. Nanti ikut pusing.'], ['z=Kursi biasa. Sebelahnya kosong, kayak biasa.']],
  perpus: [['f=(bisik) Kenapa kita jinjit?|z+(bisik) Ga tau. Otomatis.'], ['z=(bisik) Halo, buku-buku.']],
  seminar: [['f+Nanti aku duduk situ. Udah kupilih.|z=Kenapa situ?|f+Paling deket sama kamu.'], ['z=Ruangannya kosong aja udah bikin deg-degan.']],
  pantai: [['z+LAUUUT!|f+Tiap ke sini teriaknya sama.|z+Lautnya juga sama!', 'f=Sandalnya dibawain sini.|z+Hehe.. makasih. Pasirnya anget.'], ['z=Laut. Aku datang sendiri dulu yaa hari ini.', 'z=Anginnya kencang. Kangennya ikut keterbangan dikit.']],
  semadu: [['f=Sampai. Kita doang ini?|z+Kita, cemara, sama Kak Yus.'], ['z=Nyebrang sendirian. Jembatannya jadi panjang kali.']],
  islamic: [['f+Adem yaa.|z+Iyaa. Ngomongnya pelan-pelan.'], ['z=Duduk bentar di sini. Biasanya pikiran ikut rapi.']]
});
/* walking past or standing by something, without touching it */
const LEWAT = {};
const LEWAT_K = {
  kamar: {
    bed: [['f=Kasurnya manggil kamu tuh.|z~Aku kuat. ..Lima menit lagi engga.', 'f+Bonekanya bertambah satu.|z+Namanya Febri Junior.'], ['z=Kasur.. jangan natap aku gitu.', 'z=Boneka bebeknya kupeluk dulu bentar.']],
    desk: [['f=Laptopnya masih nyala.|z=Biar keliatan rajin.', 'f+Ada catatan kecil di meja. "Semangat, calon sarjana".|z+Itu tulisan kamu!'], ['z-Laptop, jangan liat aku. Aku tau.', 'z=Catatan kecil dari dia masih nempel. Lemnya kuat. Kayak orangnya.']],
    guitar: [['f=Gitarnya kupinjem bentar boleh?|z+Boleh. Asal lagunya buat aku.'], ['z=Gitarnya berdebu dikit. Nunggu yang bisa main.']],
    vanity: [['f=Botolnya makin banyak.|z=Itu keluarga.'], ['z=Lipstiknya nengok ke aku semua.']],
    ward: [['f=Ini pintunya ganjel apa?|z~Jangan dibuka. Longsor.'], ['z=Jaketnya ketinggalan di dalam sini. Masih wangi dia dikit.']],
    mirror: [['f=Kamu ngelirik kaca lagi.|z!Engga!|f+Barusan. Dua kali.', 'f+Di kaca ada dua orang. Yang kiri cantik.|z+Yang kanan juga lumayan.'], ['z=(ngelirik kaca) ..Oke juga.', 'z=Kaca ini biasanya isinya dua orang.']],
    table: [['f=Ada remah timphan.|z~Itu dekorasi.'], ['z=Cangkir dia kutaruh di situ terus. Biar siap.']],
    window: [['f+Gordennya kebuka. Langitnya masuk.|z+Cantik yaa.'], ['z=Di luar sana.. arahnya ke mana yaa kota dia.']],
    mem: [['f=Foto yang di Sabang miring.|z+Biarin. Kamunya juga miring.'], ['z+(benerin foto yang miring) Nah. Senyum kamu ga ketutup lagi.']],
    vinyl: [['f+Lagunya masih yang itu.|z+Selama-lamanya.'], ['z=Lagu ini kalau didengerin sendiri panjang kali.']],
    plant: [['f=Ijo tambah gemuk.|z!Jangan dibilang gemuk, nanti layu.'], ['z=Ijo, kamu jaga rumah. Aku jaga hati.|z~..Apaan sih aku.']],
    shelf: [['f=Ada buku yang kebalik.|z=Itu sengaja. Yang itu lagi kuhukum. Endingnya sedih.'], ['z=Harusnya baca. Harusnya.']],
    lamp: [['f=Lampunya kedip.|z+Dia ngasih kode kamu disuruh pulang. Bercanda.'], ['z=Lampu kecil, temenin yaa.']]
  },
  rumah: {
    kue: [['f=Kamu ngelewatin toples tapi jalannya pelan.|z~Kebetulan.'], ['z=Lewat doang. Lewat.. ..satu aja.']],
    kulkas: [['f=Kulkasnya dengung.|z+Dia manggil aku.'], ['z=Ada apa yaa di kulkas.. padahal baru buka.']],
    kompor: [['f+Mamak masak apa ini, wangi kali.|m+Rahasia. Nanti Febri cobain.'], ['m=Jangan berdiri situ, Zila, kena cipratan.|z=Iyaa Mak.']],
    sofa: [['f+Sofanya ngajak duduk.|z+Duduk yuk.'], ['z=Sofa kosong satu sisi. Selalu sisi yang itu.']],
    tv: [['z=Sinetronnya udah mulai!|f=Yang kemarin nangis itu?|z+Sekarang giliran ibunya.'], ['z=TV-nya ngomong sendiri. Kayak aku.']],
    wait: [['f=Dari luar jendela ini keliatan kamu lho.|z!Jadi selama ini keliatan aku ngintip?!'], ['z=Ngecek jendela. Ga nunggu siapa-siapa kok.']],
    foto: [['f+Kamu senyumnya sama kayak Mamak.|m+Nah, pinter Febri.'], ['z=Foto keluarga. Sebentar lagi ganti yang baru.. bareng dia.']],
    saji: [['f=Aku ga laper kok.|n=Kruyuk.|z+Perut kamu ga bisa bohong.'], ['z=Tudung saji. Kotak misteri paling enak di rumah.']],
    sepatu: [['f=Sandalku mana yaa?|z~Ga tau. (senyum)'], ['z=Sandal tamu kosong. Kapan keisi lagi yaa.']],
    kalender: [['f=Lingkaran merahnya nambah.|z~Kamu ngitungin?'], ['z=Berapa hari lagi yaa.. udah kutau sih. Ngecek aja.']]
  },
  jalan: {
    mangga: [['f=Mangganya goyang. Nanti jatuh.|z+Diri di bawahnya, kamu yang nangkep.'], ['z=Mangga jatuh jam berapa biasanya yaa.']],
    eskrim: [['f=Kaki kamu belok sendiri ke kulkas es.|z!Ini kakinya, bukan aku.'], ['z=Kulkas es krim.. kita ketemu lagi.']],
    teras: [['f+Terasnya adem.|z+Nanti sore duduk situ yaa.'], ['z=Bangku teras. Tempat nunggu resmi.']],
    bugenvil: [['f+Bunganya senada sama baju kamu.|z+Aku emang janjian sama dia.'], ['z=Bunganya rontok satu. Kusimpan.']],
    tebu: [['f=Hati-hati, parit.|z=Iyaa, Pak.'], ['z=Hati-hati, parit.|z~..Aku ngomong sendiri gaya dia.']],
    meunasah: [['f=Suara ngajinya bagus.|z+Itu Putri sama temen-temennya.'], ['z=Meunasah jam segini tenang.']],
    kursi: [['f=Wangi kopi.|z+Mampir?|f+Kamu yang ngajak lho yaa.'], ['z=Warkop. Kursi dia kosong satu.']]
  },
  utama: {
    mie: [['f!Wangi mie-nya!|z+Kamu baru makan.|f=Itu tadi.'], ['z=Wangi mie Aceh. Aku lemah.']],
    butik: [['f=Kamu melambat di depan butik.|z~Angin.'], ['z=Yang maroon masih dipajang. Jangan laku dulu yaa.']],
    kolam: [['f=Percikannya dingin.|z+Seger kan.'], ['z=Air mancur. Ada koinku yang kemarin di situ.']],
    bangku: [['f=Duduk bentar?|z+Kamu yang capek yaa?|f~Nemenin kamu capek.'], ['z=Bangku taman. Bangku kami. Ada bekas es krimnya.']],
    atm: [['f=Mau ambil uang?|z-Mau ngambil harapan.'], ['z-ATM, tolong kasih kabar baik.']],
    laundry: [['f+Mesinnya muter, kamunya ikut muter kepalanya.|z+Hipnotis.'], ['z=Selimut orang warnanya lucu-lucu.']],
    halte: [['f=Kita naik yang mana?|z+Ga naik. Duduk doang.'], ['z=Tiap labi-labi berhenti, tetep aja nengok.']],
    dimsum: [['f=Itu tempat kerja kamu. Keren.|z+Kan ada aku.'], ['z=D\'Mentai. Nanti shift, sekarang lewat.']],
    mixue: [['f+Dua cup?|z!KAMU BACA PIKIRANKU.'], ['z=Mixue. Lagunya udah nyangkut dari sini.']],
    beauty: [['f=Nanti ada tulisan "Zila Beauty Studio".|z+Aamiin paling kencang.'], ['z=Suatu hari papan namanya punyaku.']]
  },
  mart: {
    es: [['f=Kamu udah di depan kulkas es sebelum pintunya nutup.|z+Efisien.'], ['z=Es krim dulu apa sabun dulu. Pertanyaan berat.']],
    camilan: [['f=Jangan liat kanan. Ada diskon.|z!MANA?'], ['z=Keripik. Kita ga kenal yaa.']],
    koran: [['f=Kamu baca zodiak lagi?|z=Ngecek nasib kita.'], ['z=Ada majalah. Ada gosip. Ada waktu.']],
    dingin: [['f=Kacanya berembun. Gambar aja.|z+(gambar bebek)'], ['z=Kopi dia yang kaleng itu masih ada. Kebiasaan nyariin.']]
  },
  kampus: {
    kantin: [['f=Buk Ida senyum ke kita.|z+Ke dompet kamu.'], ['z=Wangi gorengan. Fokus. ..Ga bisa.']],
    balai: [['f=Mau belajar apa mau rebahan?|z+Belajar rebahan.'], ['z=Balai Baca sepi. Cocok buat nangis revisi.']],
    kolam: [['f=Ikannya nyamperin.|z+Mereka tau aku bawa roti.'], ['z=Halo ikan. Hari ini ga bawa roti, bawa keluhan.']],
    mading: [['f=Aku cari nama kamu dulu.|z=Ga ada. Belum.'], ['z=Mading. Cek dikit, siapa tau ada keajaiban.']]
  },
  pantai: {
    ayunan: [['f=Ayunannya kosong.|z!Lari!'], ['z=Ayunan kosong dua. Kayak nunggu kami.']],
    istana: [['f=Jangan diinjek, itu istana kamu.|z+Istana KITA.'], ['z=Istananya masih berdiri. Ombaknya baik hari ini.']],
    perahu: [['f=Itu perahu Apa Kaoy?|z+Iyaa. Catnya baru.'], ['z=Perahunya goyang-goyang. Ngajak.']],
    nulis: [['f=Tulisan kita yang dulu udah ilang yaa.|z+Tulis lagi.'], ['z=Pasirnya halus. Enak buat nulis nama.']],
    warung: [['f=Asapnya wangi.|z+Perut, tahan.'], ['z=Bang Din bakar apa itu.. wanginya jahat.']]
  },
  semadu: {
    hati: [['f=Foto lagi?|z+Setiap ke sini harus.'], ['z=Bingkai hatinya kosong separuh.']],
    api: [['f+Anget.|z+Sini, tangannya.'], ['z=Duduk deket api. Angetnya sebelah doang.']],
    hammock: [['f=Mau naik?|z=Kamu jangan goyang kencang yaa.'], ['z=Hammock. Terakhir ke sini kami jatuh berdua.']],
    bintang: [['f=Nanti malam kita duduk situ.|z+Aku bawa kacang.'], ['z=Bangku ujung pulau. Paling deket sama langit.']]
  },
  islamic: {
    kolam: [['f=Airnya kayak kaca.|z+Jangan dilempar apa-apa yaa.'], ['z=Kubahnya ada dua. Satu di atas, satu di air.']],
    foto: [['f+Dari sini pas kali.|z+Nanti foto yaa.'], ['z=Spot foto keluarga. Nanti.']]
  }
};
for (const m in LEWAT_K) LEWAT[m] = UL(LEWAT_K[m]);
/* right after she finished with something */
const ABIS = {
  kamar: UL({
    desk: [['f=Gimana, dapet berapa kata?|z=Dua belas.|f+Dua belas kata yang hebat.', 'f=Tadi itu skripsi apa game?|z~Riset.'], ['z=Udah. Nutup laptop rasanya kayak nutup masalah.', 'c=Udah selesai nugasnya?|z+Udah istirahat duluan.']],
    vanity: [['f!Wih.|z=Apa?|f+Engga. Wih aja.', 'f=Kamu masuk cantik, keluar lebih cantik. Curang.|z+Hehe.'], ['z+Cantik gini, sayang kalau ga difoto.|c!Simpan. Jadiin wallpaper.']],
    mirror: [['f+Cerminnya pasti kangen sekarang.|z+Besok aku balik lagi.'], ['z=Udah ngaca. Udah cantik. Tinggal nunggu yang liat.']],
    bed: [['f=Udah enakan kakinya?|z+Udah. Kamu ga kesemutan nungguin?|f+Dikit.'], ['z=Rebahan doang, yang dipikirin satu orang.']],
    ward: [['f+Muter dong.|z+(muter)|f+Lagi.'], ['z=Ganti baju biar semangat. Lumayan.']],
    mem: [['f=Nanti kita tambah foto lagi yaa.|z+Dindingnya masih luas.'], ['z=Liat foto-foto malah makin kangen. Salah strategi.']],
    oyen: [['f=Oyen udah kenyang dielus. Aku belum.|z~Antre.', 'f=Tangan kamu penuh bulu.|z+Kenang-kenangan.'], ['z=Bulunya nempel di baju. Ya udah, kita kembaran.', 'z=Kamu enak Yen, kalau kangen tinggal tidur.']],
    table: [['f+Tehnya enak. Yang bikin juga.|z~Mulai.'], ['z=Teh abis. Kangennya belum.']]
  }),
  rumah: UL({ kulkas: [['f=Kamu buka kulkas berapa kali hari ini?|z=Ga dihitung. Ga sopan.'], ['z=Tadi mau ngambil apa yaa di kulkas.']], saji: [['f+Kenyang. Mamak kamu hebat.|z+Aku yang nyendokin lho.'], ['z=Kenyang. Ngantuk. Siklus.']], mat: [['f=Kakiku kesemutan.|z+(mencet)|f!Jangan!'], ['z=Nonton sendirian, ketawanya jadi pelan.']] }),
  utama: UL({ kolam: [['f=Kamu minta apa tadi?|z~Ra-ha-si-a.'], ['z=Semoga koinnya nyampe.']], atm: [['f+Yang penting cukup buat es krim.|z+Prioritas.'], ['z=Hemat. Mulai besok.']] }),
  mixue: UL({ maskot: [['f=Kamu sama maskotnya mirip.|z=Cantiknya?|f~Dinginnya.|z!HEH'], ['z=Dadah, es krim besar.']] }),
  studio: UL({ foto: [['f=Yang tadi aku merem ga?|z+Merem. Tapi manis.'], ['z=Fotonya bagus. Kukirim yang paling bagus. ..Semuanya deh.']], klien: [['f!Hasilnya keren kali. Kamu beneran jago.|z+Hehe.. deg-degan tadi.'], ['z+Kliennya senyum. Capeknya ilang.']] }),
  pantai: UL({ nulis: [['f=Ombaknya baca dulu sebelum dihapus.|z+Sopan yaa.'], ['z=Dihapus ombak. Ga papa, udah kufoto.']], ayunan: [['f=Kamu teriaknya sampai kedengeran Bang Din.|z!Kamu dorongnya kencang!'], ['z=Pusing dikit. Seneng dikit.']], istana: [['f+Arsiteknya belepotan pasir.|z+Seniman.'], ['z=Nambah satu kamar. Buat tamu jauh.']] })
};
/* the same thing again and again */
const LAGI_LAGI = UL({
  mirror: [['f=Ini udah yang ketiga kamu ngaca.|z+Memastikan.|f+Masih cantik. Aku yang jamin.'], ['z~Ngaca lagi. Ga ada yang ngitung, aman.']],
  kulkas: [['f=Isinya masih sama kayak dua menit lalu.|z~Siapa tau.'], ['m=Zila, kulkasnya jangan dibuka tutup.|z=Iyaa Maaak.']],
  kue: [['f=Toplesnya trauma liat kamu.|z+Dia sayang aku.'], ['m~Zila. Mamak dengar.|z!Ga ngapa-ngapain!']],
  ward: [['f=Tiga baju dalam lima menit.|z=Ini baru pemanasan.'], ['z=Ganti lagi. Ga ada yang protes nungguin. Enak.. apa sepi yaa.']],
  oyen: [['f=Oyen udah kayak bantal, dipeluk terus.|z+Dia suka.|o~..'], ['z=Oyen lagi, Oyen lagi. Kamu sabar yaa.']],
  bed: [['f=Bolak-balik kasur. Mau tidur aja?|z~Ga. Nanti ketinggalan kamu.'], ['z=Kasur lagi. Gravitasi kamar ini kuat.']],
  desk: [['f+Rajin kali, bolak-balik laptop.|z~Iyaa. Rajin. Anggap aja gitu.'], ['z=Buka laptop lagi. Kali ini beneran.']],
  guitar: [['f=Senarnya minta ampun.|z+Dia minta tambah.'], ['z=Ting. Ting. Ting. Konser solo.']],
  lamp: [['f=Nyala, mati, nyala. Kita kirim kode ke siapa?|z+Ke alien.'], ['z=Kode morse: K-A-N-G-E-N.']]
});
const LANGKAH = UL({
  kamar: [['f=Kamarnya kecil tapi kamu bisa muter terus yaa.|z+Keliling dunia.'], ['z=Keliling kamar dulu. Jalan-jalan hemat.']],
  rumah: [['f=Lantainya adem.|z+Lepas kaus kaki, biar kerasa.'], ['z=Rumah kalau sore wanginya macem-macem.']],
  jalan: [['f+Langkah kamu kecil-kecil. Lucu.|z~Langkah kamu aja yang besar.', 'z=Injek garis, kalah.|f!Aku udah kalah dari tadi.', 'f=Kiri dikit, ada lubang.|z+Makasih, Google Maps.'], ['z=Injek garis, kalah. Main sendiri juga bisa.', 'z=Jalan kaki gini dulu sering kami bahas di telpon.']],
  utama: [['f=Kamu jalan di sebelah dalam yaa.|z+Ih, gentle.', 'z=Ada berapa toko yang mau kita masukin?|f~Semuanya kan?'], ['z=Jalan di pinggir, dia selalu nyuruh gitu.', 'z=Banyak yang berdua hari ini. ..Kenapa jadi ngitung.']],
  kampus: [['f=Kampusnya luas. Kamu tiap hari gini?|z+Makanya betisku kuat.'], ['z=Dari gerbang ke kantin: lancar. Dari bab tiga ke bab empat: macet.']],
  pantai: [['z+Liat, jejak kaki kita.|f=Punyaku dua kalinya.|z+Jejak dinosaurus.', 'f=Jalannya pelan-pelan, pasirnya dalam.|z+Gendong?|f!..Boleh coba.|z+Bercanda😭'], ['z=Jejak kakinya cuma satu pasang.', 'z=Jalan nyeker di pasir. Lebih murah dari spa.']],
  semadu: [['f=Dengerin. Cemaranya bisik-bisik.|z+Ngomongin kita.'], ['z=Keliling pulau sendirian, lima menit selesai. Kalau berdua, sejam.']],
  islamic: [['z=(pelan) Jalannya jangan nyeret.|f+(pelan) Siap.'], ['z=Lantainya bersih kali sampai kelihatan bayangan.']],
  mart: [['f=Kita udah lewat rak ini.|z=Dari arah sebaliknya belum.'], ['z=Muter dua kali. Barangnya sama. Keinginannya nambah.']]
});
/* ---- the bubble ---- */
const cel = { q: null, i: 0, t: 0, jeda: 7, cd: {}, ev: [], diam: 0, jalan: 0, lari: 0, balik: [], sx: 0, dekat: '', dt: 0, kali: {}, px: 0, map: '', jam: 0 };
const ulah = (k, tunda = 1, umur = 10) => { cel.ev = cel.ev.filter(e => e.k !== k); cel.ev.push({ k, mulai: G.time + tunda, sampai: G.time + umur }); };
const duo_ = () => withF() && map.id !== 'masjid', solo_ = () => !febri.vis;
const pilihC = (T, key) => { const l = T && (duo_() ? T[0] : solo_() ? T[1] : null); return l?.length ? next('c_' + key + (duo_() ? 'f' : 's'), l) : null; };
const boleh = (k, n) => { if ((cel.cd[k] || 0) > G.time) return false; cel.cd[k] = G.time + n; return true; };
function bubar() { cel.q = null; $('seru').hidden = true; if (febri.main) { febri.main = 0; } }
function ucap(l, jeda) { if (!l) return false; cel.q = l; cel.i = -1; cel.t = 0; cel.jeda = jeda ?? 6 + Math.random() * 5; return true; }
/* called when she leaves an object */
function abis(m, id) { if (map.id !== m || G.ride) return; const k = m + '/' + id, n = cel.kali[k] = (cel.kali[k] || 0) + 1; cel.jeda = Math.max(cel.jeda, 3); cel.abis = id; if (n % 3 === 0 && LAGI_LAGI[id]) ulah('lagi:' + id, .8, 6); else if (ABIS[m]?.[id]) ulah('abis:' + id, .8, 6); cel.cd['lewat:' + k] = G.time + 60; }
const isi = k => { const [a, b] = k.split(':'); return a === 'abis' ? ABIS[map.id]?.[b] : a === 'lagi' ? LAGI_LAGI[b] : a === 'tiba' ? TIBA[map.id] : ULAH[a]; };
/* now and then he wanders off to look at something by himself */
function keliling() {
  const L = LEWAT[map.id]; if (!L || G.ride || !febri.follow || febri.moving || febri.pose !== 'idle' || febri.plane !== undefined) return false;
  const far = map.out ? 210 : 190, S = SPOT.filter(s => L[s.id]?.[0].length && s.at && Math.hypot(s.at[0] - zila.x, s.at[1] - zila.y) > 34 && Math.hypot(s.at[0] - zila.x, s.at[1] - zila.y) < far && !(cel.cd['lewat:' + map.id + '/' + s.id] > G.time)); if (!S.length) return false;
  const s = S[Math.random() * S.length | 0], [x, y] = near(...s.at), m = map.id; febri.main = G.time + 16; cel.jeda = 12; cel.cd['lewat:' + m + '/' + s.id] = G.time + 120;
  febri.go(x, y).then(ok => { if (!ok || !febri.main || G.busy || map.id !== m) return; febri.dir = s.d ?? 4; cel.liat = G.time + 1.1; setTimeout(() => { if (febri.main && !G.busy && map.id === m) { ucap(pilihC(L[s.id], m + s.id), 9); febri.main = G.time + 7; } }, 500); }); return true;
}
function celetuk(dt) {
  const e = $('seru'), sb = !box.hidden || !$('panel').hidden; if (sb !== cel.sb) document.body.classList.toggle('sibuk', cel.sb = sb); if (map.id !== cel.map) { cel.map = map.id; cel.ev = []; cel.dekat = ''; cel.balik = []; if (G.on && !G.ride) ulah('tiba:' + map.id, 2.6, 14); }
  if (!G.on || G.busy || G.fading || !box.hidden || !$('panel').hidden) { if (cel.q || !e.hidden || febri.main) bubar(); cel.diam = 0; return; }
  const gerak = zila.moving, D = duo_();
  /* watch what she does */
  cel.diam = gerak ? 0 : cel.diam + dt; cel.jalan = gerak ? cel.jalan + dt : Math.max(0, cel.jalan - dt * 2); cel.lari = gerak && !G.ride && (keys.shift || zila.speed > 100) ? cel.lari + dt : Math.max(0, cel.lari - dt);
  { const v = zila.x - cel.px, s = Math.abs(v) > .15 ? Math.sign(v) : 0; cel.px = zila.x; if (s && cel.sx && s !== cel.sx) cel.balik.push(G.time); if (s) cel.sx = s; cel.balik = cel.balik.filter(t => G.time - t < 10); }
  if (gerak && febri.main) { febri.main = 0; }
  if (zila.outfit !== cel.baju) { if (cel.baju && !['kerja', 'gamis'].includes(zila.outfit)) ulah('baju', 6, 30); cel.baju = zila.outfit; } const lk = Object.keys(G.look).length; if (lk !== cel.lk) { if (cel.lk !== undefined && lk > 2) ulah('dandan', 14, 60); cel.lk = lk; }
  if (map.out && G.hujan !== cel.hj) { if (cel.hj !== undefined) ulah(G.hujan ? 'hujan' : 'reda', 2.5, 14); } cel.hj = G.hujan;
  { const w = G.hour < 4.8 ? 3 : G.hour < 11 ? 0 : G.hour < 17.2 ? 1 : G.hour < 18.9 ? 2 : 3; if (cel.w !== undefined && w !== cel.w && w !== 1) ulah(['pagi', , 'senja', 'malam'][w], 3, 20); cel.w = w; }
  if (!map.out) for (const a of ['hujan', 'reda']) cel.ev = cel.ev.filter(v => v.k !== a);
  const near_ = gerak && !G.ride ? null : SPOT.find(s => s.at && Math.hypot(s.at[0] - zila.x, s.at[1] - zila.y) < 20); if (near_?.id !== cel.dekat) { cel.dekat = near_?.id; cel.dt = 0; } else if (near_) cel.dt += dt;
  /* say it, one line after another */
  if (cel.q) {
    if ((cel.t -= dt) <= 0) { const l = cel.q[++cel.i], a = l && ACT.find(a => a.kind === (l[0] === 'fchat' ? 'zila' : l[0])); if (!l || a && !here(a)) { cel.q = null; e.hidden = true; if (zila.mood !== 'open') zila.mood = 'open'; if (D) febri.mood = 'open'; } else { const [w, t, r] = l; cel.t = 1.25 + t.length * .058; cel.siapa = a || zila; e.className = w || 'narasi'; e.textContent = t; audio.blip((WHO[w]?.[2] || 440) * 1.3); if (w === 'fchat') audio.tone(1240, audio.at(), .12, .03, 'sine', .3); if (a) { for (const b of [zila, febri]) b.mood = 'open'; if (a === zila || a === febri) a.mood = r === 'happy' ? 'happy' : 'open'; } if (D && !G.ride) { if (febri.pose === 'idle' && !febri.moving && !(w === 'febri' && febri.main && cel.i === 0)) febri.dir = dirOf(zila.x - febri.x, zila.y - febri.y); if (w === 'zila' && !zila.moving && zila.pose === 'idle' && zila.plane === undefined && Math.hypot(febri.x - zila.x, febri.y - zila.y) < 220) zila.dir = dirOf(febri.x - zila.x, febri.y - zila.y); } if (w === 'zila' || w === 'febri') { if (r === 'happy' && D && Math.random() < .22) burst(a.x, a.y, 2, 1); } } }
    if (cel.q) { const a = cel.siapa, b = cv.getBoundingClientRect(), q = R.scale * b.width / cv.width, w2 = e.offsetWidth / 2 + 8; e.hidden = false; const X = ((a.x + OX) * 2 - G.cam[0]) * q, Y = ((a.y - (a.cat ? 26 : 64) - (a.lift || 0) - (G.ride ? 16 : 0) + OY) * 2 - G.cam[1]) * q; e.style.transform = `translate(${clamp(X, w2, b.width - w2)}px,${clamp(Y, 64 + e.offsetHeight, b.height - 10)}px) translate(-50%,-100%)`; e.style.setProperty('--ekor', clamp(X - clamp(X, w2, b.width - w2), -w2 + 24, w2 - 24) + 'px'); } return;
  }
  cel.jeda -= dt; if (G.think && G.time < G.think[1]) return;
  cel.ev = cel.ev.filter(v => v.sampai > G.time); const v = cel.ev.find(v => v.mulai < G.time); if (v && cel.jeda < 9) { cel.ev = cel.ev.filter(o => o !== v); if (ucap(pilihC(isi(v.k), v.k))) return; }
  if (cel.jeda > 0) return;
  if (G.ride) { if ((!withF() || G.duo) && cel.jalan > 3 && boleh('motor', 22)) ucap(pilihC(ULAH.motor, 'motor')); return; }
  if (cel.balik.length > 4 && boleh('mondar', 45)) { cel.balik = []; return ucap(pilihC(ULAH.mondar, 'mondar')); }
  if (cel.lari > 3.2 && boleh('lari', 50)) return ucap(pilihC(ULAH.lari, 'lari'));
  if (near_ && cel.dt > 1.1 && LEWAT[map.id]?.[near_.id] && cel.abis !== near_.id && boleh('lewat:' + map.id + '/' + near_.id, 80)) { const l = pilihC(LEWAT[map.id][near_.id], map.id + near_.id); if (l) return ucap(l); } if (gerak) cel.abis = '';
  if (here(oyen) && !gerak && oyen.pose !== 'sleep' && Math.hypot(oyen.x - zila.x, oyen.y - zila.y) < 42 && cel.diam > 2 && boleh('oyen', 55)) return ucap(pilihC(ULAH.oyen, 'oyen'));
  if (D && febri.follow && !febri.moving && !gerak && Math.hypot(febri.x - zila.x, febri.y - zila.y) < 24 && boleh('dempet', 70)) return ucap(pilihC(ULAH.dempet, 'dempet'));
  if (D && !febri.follow && febri.pose === 'idle' && Math.hypot(febri.x - zila.x, febri.y - zila.y) > 190 && boleh('jauh', 70)) return ucap(pilihC(ULAH.jauh, 'jauh'));
  if (cel.jalan > 6 && LANGKAH[map.id] && boleh('langkah', 34)) return ucap(pilihC(LANGKAH[map.id], 'l' + map.id));
  if (G.uang < 5000 && boleh('dompet', 240)) return ucap(pilihC(ULAH.dompet, 'dompet'));
  if (cel.diam > 7) { if (D && boleh('keliling', 26) && keliling()) return; if (boleh('diam', 15)) { if (next('dq', [0, 1, 0]) || !D && !solo_() || map.id === 'masjid') { const T = THINK[map.id] || THINK.jalan; ucap([['zila', T[Math.random() * T.length | 0], 'open']]); } else ucap(pilihC(ULAH.diam, 'diam')); } }
}
/* ================= her room, twice: once for two, once for one ================= */
const BAJU = UL({
  pink: [['f+Pink. Kayak permen yang bisa ngomel.|z!Heh.', 'f+Ini yang paling kamu.|z+Iyaa kan.'], ['z=(foto) Pink lagi.|c+Pink selalu menang.']],
  maroon: [['f!Maroon.. bentar, aku minum dulu.|z+Hahaha kenapa?|f+Cantik kali.', 'f+Ini warna favoritku.|z=Katanya biru?|f+Sejak barusan.'], ['z=(foto) Maroon. Gimana?|c!Kamu sengaja yaa.|z+Hehe.']],
  blue: [['f+Biru. Kita samaan, kemejaku juga biru.|z+Kembaran ga sengaja.', 'f+Bunganya kecil-kecil. Cocok buat ke pantai.|z+Ayo ke pantai!'], ['z=(foto) Yang biru.|c+Kayak langit pagi.|z~Tumben puitis.']],
  cream: [['f+Kalem kali. Kayak orang yang ga suka marah-marah.|z~Maksudnya?', 'f+Roknya ngembang. Muter dong.|z+(muter)'], ['z=(foto) Krem.|c+Kayak latte.|z+Kamu laper yaa?']],
  brown: [['f+Daster. Berarti hari ini ga ke mana-mana.|z+Pinter.', 'f=Kamu pakai daster aja aku tetep deg-degan.|z~Ini kelemahan kamu.'], ['z=(foto daster) Seragam resmi.|c+Cantik. Jangan lupa makan, Bu.']],
  black: [['f!Hitam. Aku jadi grogi.|z+Bagus. Pertahankan.', 'f=Kita mau ke acara apa ini?|z+Acara ke warung.'], ['z=(foto) Hitam.|c!Mau ke mana cantik-cantik gitu?|z~Ke dapur.']],
  white: [['f=Putih. Aku pegangin tisu yaa, buat jaga-jaga.|z!Jangan didoain kotor😭', 'f=Kayak gaun yang.. ga jadi.|z=Yang apa?|f+Nanti aja. Beberapa tahun lagi.'], ['z=(foto) Putih. Doain ga kena saos.|c+Kamu kayak awan. Awan yang laper.']],
  casual: [['f+Santai, enak diliat. Siap lari?|z+Siap rebahan.', 'f+Kaosnya kebesaran. Lucu.|z~Ini kaos kamu, sayangg.|f!OH.'], ['z=(foto) Kaos kamu yang ketinggalan.|c!Pantesan kucari.|z+Ga kubalikin yaa.']]
});
const sesudahBaju = k => { const l = BAJU[k]; if (!l) return; if (withF() && febri.follow) G.ekor = next('bjf' + k, l[0]); else if (!febri.vis) G.ekor = next('bjs' + k, l[1]); };
/* lines under the make-up mirror, [start, done] per tool */
const RIAS = { skin: ['Aku kira ini udah selesai.', 'Kilau. Aku bisa ngaca di pipi kamu.'], cushion: ['Tap tap. Bunyinya nenangin.', 'Rata. Kayak aspal baru. Eh, pujian itu.'], concealer: ['Begadang yaa semalam? Nelpon siapa coba.', 'Mata pandanya pindah ke aku semua.'], powder: ['Jangan bersin.', 'Aman. Ga ada tepung di udara.'], blush: ['Ga usah pakai itu. Aku gombalin aja, merah sendiri.', 'Nah. Merahnya sama kayak pas aku puji.'], shadow: ['Mau warna apa? Jangan tanya aku. ..Yang itu.', 'Matanya jadi kayak senja.'], liner: ['Aku tahan napas. Lanjut.', 'Dua-duanya sama panjang. Tepuk tangan.'], mascara: ['Kenapa mulutnya ikut kebuka?', 'Kedip sekali lagi. Buat aku.'], lip: ['Yang mana aja. Yang penting senyumnya.', 'Oke. Aku butuh waktu sebentar.'], brush: ['Sini, yang belakang aku bantu pegangin.', 'Rapi. Padahal nanti kena angin juga.'], spray: ['Merem! Aku juga ikut merem.', 'Terkunci. Cantiknya ga bisa keluar.'], remove: ['Mau balik ke awal?', 'Ini juga cantik. Ini yang paling kukenal.'] };
const RIAS_S = { skin: 'Kalau ada sayangg, pasti dia nanya "itu apa lagi".', blush: 'Merah dikit. Kayak abis dibaca chatnya.', liner: 'Ga ada yang ngajak ketawa. Lancar. ..Sepi.', lip: 'Warna ini dia pernah bilang suka. Sekali. Kuinget terus.', mascara: 'Jangan nangis yaa nanti. Kalau telponan suka kangen.', spray: 'Foto, kirim, tunggu reaksinya.', brush: 'Dia pernah coba nyisirin. Malah jadi sarang burung.', shadow: 'Kalau ditanya ini warna apa, dia jawabnya "cokelat" semua.' };
const komenRias = (k, usai) => withF() ? ['febri', RIAS[k]?.[usai ? 1 : 0]] : RIAS_S[k] && !febri.vis ? ['zila', RIAS_S[k]] : null;
const USAI_RIAS = UL({ x: [['f+Iyaa sayangg.. cantik kali.', 'f!Bentar. Kamu siapa? Zila mana?|z+Ini Zilaa!|f+Oh. Pantes cantik.', 'f+Nilainya sebelas.|z=Dari sepuluh?|f+Dari sepuluh.', 'f=Mau ke mana cantik gini?|z=Ga ke mana-mana. Buat duduk sama kamu.|f!..Aku harus ganti baju dulu.'], ['n=Zila foto tiga puluh kali, kirim satu.|c!CANTIK. Yang dua puluh sembilan lagi mana?|z!Kok tau😭', 'z=(kirim foto)|n=Sedang mengetik.. sedang mengetik.. sedang mengetik..|c=Wow.|z+Lama-lama ngetiknya "wow" doang?', 'z=Ga ada yang muji langsung. Ya udah. Zila, kamu cantik.|z+Makasih, Zila.']] }).x;
const CAPSI = [['Aku inget, kamu ga mau pulang dari airnya.', 'Nanti ke sana lagi.'], ['Aku kedip gara-gara kamu kelitikin.', 'Foto paling sering kuliat.'], ['Kamu pakai jaketku dua lapis.', 'Dingin sama dia beda.'], ['Itu es krim KETIGA kamu.', 'Hari itu aku kenyang kali.'], ['Sendal kamu putus, aku gendong tasnya.', 'Pengen ngulang pelan-pelannya.']];
/* mirror */
const miring = UL({ x: [['f+Kiri cantik, kanan juga. Bingung aku.', 'f=Miringnya jangan lama-lama, nanti aku ikut miring.|z+Hahaha', 'z+Dari samping gimana?|f+Kayak di foto yang kusimpan.'], ['z+Coba miring dikit.. ishh cantik kali.', 'z=Sisi kiriku lebih bagus. Kata dia sih dua-duanya.', 'z+Gini nih angle-nya kalau video call.']] }).x;
const muter = UL({ x: [['f+Roknya ikut terbang. Lagi dong.|z!Pusing😭', 'f!Hati-hati, nanti oleng.|z+Kan ada kamu yang nangkep.', 'z=Gimana?|f+Aku lupa napas. Jadi, bagus.'], ['z+Bagus kan yg ini? hehe', 'n=Zila muter, rambutnya nyangkut di pipi sendiri.|z~Ga usah diliat itu.', 'z=Muter sendiri. Yang tepuk tangan juga sendiri.']] }).x;
const liatin = UL({ x: [['z+Sayangg.. liat dongg. Bagus kan yg ini? hehe|f+Iyaa sayangg.. aku liat dari tadi hehe', 'z=Cantikan mana, aku apa yang di cermin?|f=Yang di cermin.|z!HAH?|f+Kan itu juga kamu. Jadi aku dapet dua.', 'z=Jujur, ada yang kurang ga?|f=Ada.|z!Apa?|f+Aku di sebelahnya.'], ['z=(foto di cermin, kirim)|c!Wah.|c!WAH.|z+Dua kali wah. Cukup.', 'z=(foto di cermin) Gimana?|c+Cerminnya kotor dikit.|z!YANG DILIAT CERMINNYA?!|c~Orangnya udah ga perlu dikomentarin. Cantik.', 'z=(kirim foto) Udah diliat belum..|n=Centang dua. Biru.|c+Maaf lama. Tadi kupandangin dulu.']] }).x;
const DUABERDUA = A_(['n=Mereka berdiri sebelahan di depan cermin.|z=Kamu tinggi kali. Kepalamu kepotong.|f=(nunduk) Gini?|z+Nah. Masuk semua.', 'f=Coba senyum bareng. Tiga, dua..|n=Dua-duanya malah melet.|z+Hahaha kompak.', 'z=Kalau diliat-liat, mata kita mirip yaa.|f=Masa?|z+Sama-sama ngantuk.', 'f+Cerminnya harus kita bawa nanti kalau pindah rumah.|z!Pindah ke mana?|f~..Nanti. Rumah kita.']), RAPIIN = A_(['z=Kerah kamu miring. Sini.|n=Zila benerin kerah Febri, ditepuk dua kali.|f!Deket kali.|z~Ya emang harus deket.', 'z=Rambut kamu berdiri sebelah.|f=Biarin.|z+(dirapihin pakai jari) Nah. Ganteng.|f+Aku mau berantakan tiap hari.']), SENYUM = A_(['z=Latihan. Senyum biasa. ..Kaku.|z+Bayangin dia bilang "sayangg". ..Nah. Itu baru.', 'z=Halo sayangg, apa kabar. ..Engga, terlalu formal.|z=Sayanggg! ..Terlalu semangat.|z+Hai. ..Oke yang itu.', 'z=Nanti pas dia datang, aku pura-pura biasa aja.|n=Zila latihan muka biasa aja. Gagal. Senyum terus.']);
async function ngaca() {
  const F = withF() && map.id !== 'masjid', ikut = febri.follow; zila.mood = 'happy'; if (ikut && F) await sebelah({ d: 4 }); G.busy = true; zila.dir = 4;
  await say('zila', F ? next('ng0f', ['omayygaddd.. hehe.. im so prettyyy.. oh maygaddd..', 'Sini, temenin aku ngaca.', 'Cek dulu. Ada yang berubah ga dari tadi pagi.']) : next('ng0s', ['omayygaddd.. hehe.. im so prettyyy.. oh maygaddd..', 'Halo, yang di dalam. Sendirian juga yaa.', 'Ngaca dulu. Biar ada temennya.']), 'happy'); if (F) await say('febri', next('ng1', ['Tiap ngaca intronya itu terus.', 'Aku berdiri sini, jadi bingkai.', 'Ada. Makin cantik. Gitu terus tiap hari.']), 'happy');
  const M = F ? ['Miring dikit', 'Muter pelan', 'Sayangg.. liat dongg', 'Ngaca berdua', 'Benerin kerah sayangg'] : ['Miring dikit', 'Muter pelan', 'Fotoin buat sayangg', 'Latihan senyum'], K = F ? 'f' : 's', j = F ? 0 : 1;
  for (;;) {
    box.hidden = true; zila.dir = 4; const r = await menu(F ? 'Ngaca berdua' : 'Ngaca dulu', M, 'Udahh'); if (r < 0) break; let l;
    if (r === 0) { zila.dir = 3; await wait(300); l = next('mir' + K, miring[j]); } else if (r === 1) { for (const k of [5, 6, 7, 0, 1, 2, 3, 4]) { zila.dir = k; await wait(170); } l = next('mut' + K, muter[j]); } else if (r === 2) { zila.dir = 4; burst(zila.x, zila.y, 8, 1); if (!F) { G.kilat = .6; audio.click(); } l = next('lia' + K, liatin[j]); } else if (r === 3) { if (F) { febri.dir = zila.dir = 4; febri.mood = 'happy'; burst((zila.x + febri.x) / 2, zila.y, 6, 1); await wait(450); } l = next('dua' + K, F ? DUABERDUA : SENYUM); } else { zila.dir = dirOf(febri.x - zila.x, febri.y - zila.y); febri.dir = (zila.dir + 4) % 8; await wait(300); l = next('krh', RAPIIN); }
    for (const q of l) await say(...q);
  }
  febri.mood = 'open'; if (F) febri.follow = ikut; await talk(F ? next('ngxf', A_(['z=Udahh.. nanti malah ngaca terus aku.|f+Aku sih ga keberatan.', 'f=Udah? Baru dua puluh menit.|z~Lebay. Sepuluh.'])) : next('ngxs', A_(['z+Udahh.. nanti malah ngaca terus aku', 'z=Cukup. Kalau kelamaan, yang di cermin minta ikut keluar.'])));
}
/* Oyen */
const KUCING = {
  tidur: UL({ x: [['o=Zzz.. purrrr..|f=(bisik) Dia tidur lagi?|z+(bisik) Dia tidur terus. Cita-citanya itu.', 'o=Zzz..|f+(bisik) Kakinya gerak. Mimpi lari.|z+(bisik) Mimpi dikejar mandi.', 'o=Purrr..|z=(bisik) Mirip kamu kalau ketiduran di telpon.|f!(bisik) Aku ngorok?|z+(bisik) Halus. Kayak gini.'], ['o=Zzz... purrrr...|z+Hehe... yang ini masih tidur. Mendengkur aja dari tadi.', 'o=Zzz..|z-Enak yaa bisa tidur. Aku nunggu telpon aja dari tadi.', 'o=Purrr..|z=(rekam suara Oyen) Kukirim ke sayangg. Judulnya "lagu tidur".|c+Kuputer lima kali.']] }).x,
  buka: UL({ x: [['z+Meongg.. sini duluu.|o=Meow~|f+Dia jawab! Aku juga mau dipanggil gitu.|z~Febriii.. sini duluu.', 'f+Dia naik ke pangkuanku kemarin.|z=Terus kamu ga bisa gerak dua jam kan?|f+Kakiku kesemutan. Tapi terhormat.', 'z=Oyen, pilih. Aku apa Febri?|o=Meow.|f+Dia jalan ke aku. Maaf yaa.|z!Pengkhianat berbulu😭', 'f=Dia makin berat yaa?|z=Itu bulu.|f=Bulunya dua kilo?|z~Tebal.'], ['z+Meongg.. sini duluu. Mau dielus yaa? hehe|o=Meow~', 'z=Mau apa, Oyen? Mau makan? Mm?|o=Meow.|z=Mau sayangg?|o=Meow!|z-Sama.', 'z=Yen, kita berdua lagi hari ini.|o=Meow.|z+Iyaa. Kamu yang pegang kendali.']] }).x,
  elus: UL({ x: [['z+Ihh.. lembut kali. Sini, tangan kamu juga.|f+Kepala dia pas segenggaman.', 'n=Zila ngelus kepala Oyen. Febri ngelus kepala Zila.|z~..Aku juga dihitung kucing?|f+Kucing yang satunya.', 'f=Jangan di perutnya, dia ga suka.|z=Kok kamu tau?|f=(nunjukin bekas cakar) Ilmu mahal.'], ['z+Ihh.. lembut kali😭 sini sini', 'z+Purrr.. hehe.. udah nyaman dia', 'z~Jangan gigit tanganku yaa', 'z=Gini nih enaknya kamu. Dielus, langsung tenang. Aku kalau kangen ga bisa gitu.']] }).x,
  main: UL({ x: [['z!Hap! Tangkap!|f!Ke kanan! Dia ke kanan!|z+Kamu tim siapa sih!', 'f=Aku jadi tiangnya, kalian muter.|o=Meow!|z+Dia manjat celana kamu!|f!Aduh.', 'z=Lomba. Siapa yang didatengin Oyen duluan.|n=Oyen lewat di tengah, duduk ngadep tembok.|f+Seri.'], ['z!Hap! Tangkap tanganku.. eh jangan dicakar', 'z+Lari, Yen! Kalori!|o=..|z~Lari sepuluh senti doang.', 'z=Kalau sayangg yang ajak main, kamu semangat. Kalau aku kok males.']] }).x,
  cerita: UL({ x: [['z=Yen, menurut kamu Febri gimana?|o=Meong.|f=Artinya?|z+"Lumayan. Bawain ikan."', 'f=Oyen, kalau Zila nangis, kabarin aku yaa.|o=Meow.|z!Kalian bikin perjanjian apa?!', 'z=Bajuku bagus ga, Yen?|o=Meong.|f+Dia bilang bagus. Aku juga bilang bagus. Dua suara.'], ['z=Kamu hari ini ngapain aja? Tidur lagi yaa.|o=Meong.|z+Jawabannya pendek kali wkwk', 'z=Aku cape dikit nih, Yen. Kamu enak ya tidur terus.|o=Meong.', 'z=Yen, kalau dia lama bales, itu sibuk apa lupa?|o=(nguap)|z+Oke. Sibuk. Makasih.']] }).x,
  dengar: UL({ x: [['o=Meooww..|f=Meooww.|o=Meow?|z!Kalian NGOBROL?!', 'o=Mrrrp.|z=Itu artinya "peluk".|f=Ke siapa?|z+Ke yang paling deket. ..Aku geser dulu.'], ['o=Meooww..|z+Meooww.. apa? Aku ga ngerti bahasa kamu hahaha', 'o=Mrrrp.|z=Iyaa.|o=Mrrrp mrrp.|z+Iyaa, aku juga bilang gitu ke dia.', 'n=Zila telpon voice note, HP-nya dideketin ke Oyen.|o=Meow.|c+Bilangin, aku juga kangen.']] }).x,
  lebih: [A_(['f+Sini Oyen.. nah. Dia nempel.|z!Dia PURRING sama kamu?|f+Kami punya ikatan.', 'f=(ngelus pelan) Gini?|o=Purrr..|z-Aku butuh setahun buat dapet purr yang itu.', 'n=Oyen naik ke pangkuan Febri, muter dua kali, duduk.|f=Aku ga bisa berdiri lagi.|z+Selamat. Kamu sekarang kursi.']), A_(['n=Cekrek. Tiga muka: satu senyum, satu kedip, satu ngadep belakang.|z=Yang ngadep belakang malah Oyen.|f+Dia paling estetik.', 'n=Cekrek.|f=Oyen liat kamera, kita liat Oyen.|z+Bagus. Dia bintangnya.'])],
  sendiri: [A_(['z=Yen, dia itu kalau telpon bilangnya "uaann". Lucu kan?|o=Meow.|z+Kamu ga cemburu kan?', 'z-Yen, dia jauh kali yaa..|n=Oyen naik ke pangkuan Zila, duduk diam.|z+..Makasih. Kamu ngerti rupanya.', 'z=Kemarin dia ketiduran pas telponan. Aku dengerin napasnya aja lima belas menit.|o=(ngedip pelan)|z~Jangan bilang siapa-siapa.']), A_(['n=Cekrek.|z=(kirim foto Oyen) Anak kita nanyain.|c+Bilangin, Ayah pulang bawa ikan.|z!AYAH?!', 'n=Cekrek. Oyen merem.|c=Dia tidur?|z=Dia kedip. Bakat dari kamu.'])]
};
async function cat() {
  const F = withF() && map.id !== 'masjid', j = F ? 0 : 1, K = F ? 'f' : 's', side = zila.x < oyen.x ? -1 : 1, ikut = febri.follow; let duduk_f = false; oyen.stop(); oyen.hold = 90; zila.dir = side < 0 ? 2 : 6; zila.pose = 'kneel';
  const omong = async (T, k) => { for (const l of next('kc' + k + K, T[j])) await say(...l); }, samping = async s => { if (!F) return; febri.main = 0; febri.follow = false; const [x, y] = near(oyen.x - s * 30, oyen.y + 4); await Promise.race([febri.go(x, y), wait(3000)]); febri.stop(); G.busy = true; febri.dir = febri.x < oyen.x ? 1 : 7; if (Math.hypot(febri.x - oyen.x, febri.y - oyen.y) < 60 && Math.hypot(febri.x - zila.x, febri.y - zila.y) > 26) { febri.pose = 'cross'; duduk_f = true; } };
  const rest = () => { zila.pose = 'idle'; oyen.mood = 'open'; oyen.hold = 2; if (F) { febri.pose = 'idle'; febri.mood = 'open'; febri.follow = ikut; } };
  if (oyen.pose === 'sleep') { audio.purr(); await omong(KUCING.tidur, 'td'); box.hidden = true; if (await menu('Oyen lagi tidur', ['Bangunin pelan-pelan'], 'Biarin tidur') < 0) { rest(); endTalk(); return; } audio.meow(); Object.assign(oyen, { pose: 'sit', lift: 0, x: 478, y: 190, dir: 0 }); zila.pose = 'idle'; await zila.go(478 - 24, 192); zila.dir = 2; zila.pose = 'kneel'; await samping(-1); } else await samping(side);
  oyen.pose = 'sit'; oyen.dir = zila.x < oyen.x ? 7 : 1; audio.meow(); await omong(KUCING.buka, 'bk'); box.hidden = true;
  const M = ['Elus kepalanya', 'Ajak main', 'Ngobrol biasa', 'Dengerin meongnya', ...(F ? ['Suruh sayangg elus', 'Foto bertiga'] : ['Curhat soal sayangg', 'Fotoin buat sayangg']), 'Rawat Oyen'];
  for (;;) {
    const r = await menu(F ? 'Oyen, Zila, Febri' : 'Oyen', M, 'Udah dulu, Oyen'); if (r < 0) break; if (r === 6) { await rawatOyen(); G.busy = true; continue; } oyen.mood = 'happy';
    if (r === 0) { audio.purr(); burst(oyen.x, oyen.y + 8, 7, 1); await wait(900); await omong(KUCING.elus, 'el'); }
    else if (r === 1) { await omong(KUCING.main, 'mn'); box.hidden = true; oyen.speed = 120; for (let i = 0; i < 3; i++) { const c = F && i === 1 ? febri : zila, a = Math.random() * TAU; await oyen.go(...near(c.x + Math.cos(a) * 44, c.y + Math.sin(a) * 26)); audio.tone(900 + i * 120, audio.at(), .1, .04); } await oyen.go(...near(zila.x + (side < 0 ? 24 : -24), zila.y)); oyen.speed = 46; oyen.pose = 'sit'; oyen.dir = side < 0 ? 7 : 1; zila.dir = side < 0 ? 2 : 6; burst(oyen.x, oyen.y, 5, 0); }
    else if (r === 2) { audio.meow(); await omong(KUCING.cerita, 'cr'); } else if (r === 3) { audio.meow(); await omong(KUCING.dengar, 'dg'); }
    else if (r === 4) { if (F) { audio.purr(); febri.mood = 'happy'; oyen.dir = febri.x < oyen.x ? 7 : 1; burst(oyen.x, oyen.y + 8, 7, 1); await wait(700); } for (const l of next('kc4' + K, (F ? KUCING.lebih : KUCING.sendiri)[0])) await say(...l); }
    else { G.kilat = .8; audio.click(); await wait(350); for (const l of next('kc5' + K, (F ? KUCING.lebih : KUCING.sendiri)[1])) await say(...l); }
    box.hidden = true; oyen.mood = 'open'; zila.pose = 'kneel';
  }
  rest(); endTalk();
}
/* bed */
const KASUR = { scroll: UL({ x: [['z=Satu video lagi dehh.. satu aja.|f=Liat dong.|n=Zila miringin HP-nya. Kucing jatuh dari meja.|f+Lagi.|z+Kan. Nagih.', 'z=Ini lucu, liat.|f=Itu kan yang kamu kirim ke aku kemarin.|z=Ya liat lagi.', 'f=Katanya mau tidur.|z~Ini pemanasan mata.'], ['z=Satu video lagi dehh.. satu aja😭|z+Eh ini lucuu.. bentar lagi yaa|z-Is.. malah ga ngantuk aku😭', 'n=Zila kirim video kucing. Yang kedua puluh hari ini.|c+Yang ini mirip Oyen.|z+Semua kubilang mirip Oyen.', 'z=Scroll.. scroll.. ada yang lagi jalan berdua. Scroll cepet.']] }).x, tidur: UL({ x: [['z~Merem dulu..|f=(diem)|z~Kamu liatin yaa.|f+Kok tau?|z~Kerasa.', 'z=Kalau aku ketiduran, kamu pulang?|f=Aku tunggu sampai kamu bangun. Atau sampai Mamak manggil makan.', 'z~Nyanyiin dong.|f=(nyanyi pelan, fals)|z!Malah melek aku.'], ['z~Merem dulu.. ayo tidur dongg..|z~Udah merem.. kok masi mikir aja|z-Huhu.. ga bisa tidur jugaa..', 'z=Hitung domba. Satu. Dua. Tiga. Yang keempat mukanya mirip dia.|z!Bubar, domba.', 'z~Selimut, bantal, guling. Lengkap.|z-Ga lengkap.']] }).x, cerita: A_(['f=Pada suatu hari, ada putri yang ga mau tidur.|z=Terus?|f=Terus pangerannya ngantuk duluan.|z!Jelek ceritanya😭 Lanjut.|f+Putrinya dikasih es krim. Tamat.', 'f=Ada kelinci, rumahnya di bulan.|z=Kelincinya sendirian?|f+Engga. Ada temennya, jauh, di bumi. Tiap malam dadah-dadahan.|z-..Itu kita yaa.|f+Bedanya kelincinya sekarang udah turun.', 'f=Ada bebek kuning..|z+Cantik?|f=Cantik, cerewet, suka jajan.|z~Aku tau ini arahnya ke mana.']), chat: A_(['n=Zila scroll chat sampai yang paling atas.|c=Halo, ini Zila kan?|z=Iya, siapa?|z+..Dulu formal kali kita hahaha', 'n=Chat setahun lalu.|c=Udah sampai rumah?|z=Udah. Kamu?|c=Aku masih di jalan. Nunggu kamu sampai dulu.|z-Ih.. kok aku baru sadar sekarang.', 'n=Stiker bebek, stiker bebek, stiker bebek, "maaf".|z+Ini pas kami berantem. Damainya pakai bebek.']) };
async function bed() {
  const F = withF(), j = F ? 0 : 1, K = F ? 'f' : 's', ikut = febri.follow; if (F) { febri.main = 0; febri.follow = false; const a = febri.go(146, 112); await Promise.race([a, wait(5000)]); febri.stop(); G.busy = true; if (Math.hypot(febri.x - 146, febri.y - 112) < 12) Object.assign(febri, { pose: 'cross', dir: 6 }); }
  Object.assign(zila, seat.bed); if (F) for (const l of next('ksr', A_(['z+Nahh.. empuk.|f+Aku jaga di bawah sini. Karpetnya juga empuk.', 'f=Ngantuk?|z=Engga. Cuma mau posisi tidur.']))) await say(...l); else await say('zila', next('ksrs', ['Aaghhhh... ga bisa tidur 😭', 'Rebahan dulu. Lima menit yang panjang.', 'Langit-langit kamar, kita ketemu lagi.']), 'sad'); box.hidden = true;
  for (;;) {
    const r = await menu(F ? 'Rebahan, ditemenin Febri' : 'Ga bisa tidur..', ['Scroll HP dulu', 'Coba tidur', ...(F ? ['Minta diceritain'] : ['Telpon sayangg aja', 'Baca chat lama']), 'Tidur beneran'], 'Kembali dulu..'); if (r < 0) break; if (r === (F ? 3 : 4)) { await tidurPagi(); G.busy = true; break; }
    if (r === 2 && !F) { await say('zila', 'Mmm.. telpon sayangg aja kali yaa📞', 'happy'); box.hidden = true; await call(); G.busy = true; break; }
    if (r === 0) audio.click(); else zila.mood = 'happy'; const l = r === 0 ? next('sc' + K, KASUR.scroll[j]) : r === 1 ? next('td' + K, KASUR.tidur[j]) : r === 2 ? next('crt', KASUR.cerita) : next('cht', KASUR.chat); for (const q of l) await say(...q); box.hidden = true;
  }
  if (F && febri.vis) { febri.pose = 'idle'; febri.follow = ikut; } if (zila.plane !== undefined) stand(106, 84, 1); endTalk();
}
/* tea, stretching, tidying, breathing */
const TEH = UL({ x: [['z=Ini tehnya. Sama timphan. Tadi aku makan satu duluan, maaf.|f=Satu apa tiga?|z~...tiga.|f+Hahaha. Gapapa sayangg. Sini, duduk aja dulu.', 'z=Gulanya satu apa dua?|f=Satu. Kamunya udah di sini.|z~Itu gombal paling tua di dunia.|f+Tapi kamu senyum.', 'f=Aku yang nuang yaa.|z=Pelan.|n=Tumpah dikit.|z+Itu buat meja. Dia juga haus.', 'z=Cangkirmu yang retak dikit itu. Yang bagus buat tamu.|f=Aku bukan tamu?|z+Bukan. Kamu orang sini.'], ['z+Timphannya satu buat aku sekarang. Ngetes rasa.', 'z=Kutuang dua cangkir. Kebiasaan.|z-..Ya udah, dua-duanya aku.', 'z=(foto teh) Jam teh.|c+(foto kopi) Jam kopi. Cheers.|z+Cheers.']] }).x;
const GERAK = { regang: A_(['z=Ikutin aku. Tangan ke atas.|f=Gini?|z+Hahaha kamu nyentuh lampu!', 'f=Pinggangku bunyi.|z!Krek?|f-Krek.|z+Kita udah tua.']), beres: A_(['f=Yang ini ditaruh mana?|z=Situ.|f=Ini?|z=Situ juga.|f+Semuanya "situ". Oke.', 'f=Nemu struk bulan lalu. Dua puluh es krim?|z!Buang! Buang!']), napas: A_(['f+Aku ikut napas bareng. Enak juga.|z+Kamu napasnya kepanjangan, aku jadi ketawa.', 'f=Udah enakan?|z+Udah. Kayak ada yang ngangkat batu kecil dari dada.']) };
