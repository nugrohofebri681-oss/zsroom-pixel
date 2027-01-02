t=open('_game_tpl.js').read();assert t.count('@@EXPLORE@@')==1
t=t.replace('@@EXPLORE@@\n',open('_explore.js').read()+open('_luar.js').read()+open('_belanja.js').read().replace('@@PRODUK@@',open('_produk.json').read())+open('_kota.js').read()+open('_toko.js').read()+open('_kampus.js').read()+open('_pantai.js').read()+open('_masjid.js').read()+open('_ruang.js').read()+open('_duo.js').read().replace('/*@@LAGI@@*/',open('_lagi.js').read())+open('_ramai.js').read()+open('_hidup.js').read()+open('_kita.js').read()+open('_film.js').read()+open('_bandara.js').read()+open('_perjalanan.js').read()+open('_terminal.js').read()+open('_jogja.js').read()+open('_keliling.js').read()+open('_foto.js').read().replace('@@KECIL@@',open('_kecil.json').read())+open('_laut.js').read()+open('_sabang.js').read()+open('_gunung.js').read().replace('@@WARNA@@',open('_warna.json').read()).replace('@@TINGGI@@',open('_tinggi.json').read())+open('_bromo1.js').read()+open('_bromo2.js').read()).replace('@@MAPS@@\n',open('_maps.js').read())
for k in('utama','mart','mentai','mixue','studio','kampus','pantai','semadu','islamic','masjid','kelas','perpus','seminar','mandi','butik','laundry','apotek','fotokopi','kue','bengkel','meunasah','rumahros','lsw','lswin','lswap','sub','subin','subar','yia','jogja','tuguj','angkrg','alkid','tamansr','paris','bering','hotell','hotelk','sumur','btj','btjin','ulee','feri','baloh','hutans','iboih','rubiah','karang','kmnol','tigas','resto','bungal','penanj','jalanb','cemoro','kemah','kawah','bibirk','pasirb','savana','kabin','warungb'): t=t.replace('@@W'+k.upper()+'@@',open('_wall_'+k+'.json').read())
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
rep("if (febri.follow && !febri.moving &&","if (febri.follow && !febri.hold && !febri.moving &&")
import re as _r
assert not _r.search(r'@@W[A-Z]+@@',t)
open('../site/game.js','w').write(t)
# the height maps (and the small glow maps) are tiny but there is one for every place: one file for all of them (an artifact holds 512 files at most)
import glob as _gl,base64 as _b6,json as _js,os as _os
open('../site/tinggi.js','w').write('window.TINGGI = '+_js.dumps({_os.path.basename(f)[:-5]:_b6.b64encode(open(f,'rb').read()).decode() for f in sorted(_gl.glob('../site/art/*_[hge].webp')) if f.endswith('_h.webp') or _os.path.getsize(f)<32000},indent=0)+';\n')
