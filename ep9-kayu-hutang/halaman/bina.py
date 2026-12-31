# Bina index.html storyboard EP9. python3 bina.py
from html import escape as e
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# (bahagian, tajuk, saat, teks besar, label [(teks,kiri%,atas%)], sari kata, visual, kamera, dialog [(siapa, emosi, ayat)], bunyi)
B=[
("kisah","Lontaran di laut",4,"Bayar hutang guna<b>KAYU?!</b>",[],"Seribu dinar, masuk laut!","Lelaki berjubah berdiri dalam air berombak dan melontar sebatang kayu ke laut.","Rendah di paras air, bingkai senget. Kayu melintas dekat dengan kamera.",[("RAJA","terkejut","Dia campak seribu dinar ke laut... sebab nak bayar hutang!")],"Ombak pecah, muzik berhenti bila kayu terapung di udara"),
("kini","RM20 aku mana?",5,"",[],"Dah tiga minggu, Meng!","Raja hulur tangan minta duit di jeti kolam. Ameng pegang joran dan pandang tempat lain.","Dua orang dalam satu bingkai. Tolak masuk perlahan ke muka Ameng.",[("RAJA","menagih","Meng, dua puluh ringgit aku mana? Dah tiga minggu!"),("AMENG","selamba","Esok, esok.")],"Air kolam, burung, gelendong joran berputar"),
("kini","Seribu alasan",8,"",[],"Line slow lah...","Ameng angkat bahu dan bagi alasan. Raja peluk tangan, angkat sebelah kening.","Dekat ke Ameng, kemudian beralih fokus ke Raja.",[("AMENG","beralasan","Line slow lah. Lepas tu tak jumpa kau pulak."),("RAJA","misteri","Dulu ada orang, kapal pun takde. Dia tetap cari jalan nak bayar.")],"Muzik lucu, kemudian bertukar jadi bunyi ombak"),
("kisah","Pinjam seribu dinar",4,"",[],"Siapa saksi kau?","Di depan rumah, seorang lelaki minta pinjaman. Tuan rumah berfikir sambil pegang janggut.","Dua orang bertentangan, pintu di tengah sebagai garisan.",[("PEMINJAM","berharap","Boleh pinjamkan aku seribu dinar?"),("PEMBERI HUTANG","berhati-hati","Boleh. Siapa saksi kau?")],"Gambus lembut, angin kampung"),
("kisah","Cukuplah Allah",7,"",[],"Cukuplah Allah sebagai saksi","Peminjam bercakap dengan yakin. Pemberi hutang percaya, lalu serahkan uncang emas.","Dekat separas mata. Uncang emas masuk ke tengah bingkai pada ayat akhir.",[("PEMINJAM","yakin","Cukuplah Allah sebagai saksi."),("PEMBERI HUTANG","menguji","Penjamin?"),("PEMINJAM","tenang","Cukuplah Allah sebagai penjamin."),("PEMBERI HUTANG","percaya","Betul kata kau. Ambillah.")],"Muzik senyap seketika, syiling berdenting"),
("kisah","Belayar berniaga",4,"",[],"Dia belayar jauh","Perahu layar jingga putih membelah laut biru. Peminjam berdiri di haluan.","Kamera di paras air, bergerak seiring dengan perahu.",[("RAJA","rancak","Dia pun belayar, berniaga, sampai urusan dia selesai.")],"Layar menangkap angin, gendang laju"),
("kisah","Kapal takde!",5,"",[],"Tarikh bayar dah sampai","Senja di pantai. Peminjam pandang laut yang kosong dengan muka risau.","Luas dan statik. Laut kosong ambil dua pertiga bingkai.",[("PEMINJAM","risau","Tarikh bayar dah sampai. Tapi satu kapal pun takde!")],"Ombak perlahan, satu nota gambus tergantung"),
("kisah","Emas dalam kayu",7,"",[],"Seribu dinar dan sepucuk surat","Peminjam masukkan emas dan surat ke dalam kayu yang ditebuk, kemudian dia tutup rapat.","Dari atas tangan, kemudian naik ke muka yang tekun.",[("RAJA","kagum","Dia ambil kayu, tebuk, masukkan seribu dinar dengan sepucuk surat. Lepas tu dia tutup rapat.")],"Pahat mengetuk kayu, emas jatuh satu-satu"),
("kisah","Aku serahkan pada-Mu",9,"",[],"Ya Allah, aku serahkan pada-Mu","Peminjam pegang kayu di gigi air dan mendongak. Cahaya senja turun di belakangnya.","Dari bawah dada, tolak masuk sangat perlahan. Tiada potongan.",[("PEMINJAM","sebak, berdoa","Ya Allah, Engkau saksi dan penjamin aku. Aku dah cari kapal, tapi tak jumpa. Aku serahkan harta ini pada-Mu.")],"Semua muzik senyap, tinggal ombak dan suara"),
("kisah","Hanyut di bawah bulan",4,"",[],"Dia tetap cari kapal","Kayu terapung seorang diri di laut malam, di atas jalur cahaya bulan.","Kamera terapung naik turun bersama ombak.",[("RAJA","perlahan","Kayu tu hanyut. Dia pulak, tak berhenti cari kapal.")],"Laut malam, muzik lembut masuk semula"),
("kisah","Eh, ada kayu!",5,"",[],"Boleh buat kayu api","Pemberi hutang tunggu kapal di pantai seberang. Yang sampai cuma sebatang kayu.","Kayu besar di depan, dia masuk dari belakang dan tunduk.",[("PEMBERI HUTANG","hampa, kemudian tertarik","Kapal takde jugak... Eh, ada kayu! Boleh buat kayu api.")],"Camar, ombak kecil, muzik nakal"),
("kisah","Emas!",4,"",[],"Seribu dinar!","Kayu terbelah bila digergaji. Emas melimpah atas meja dan surat terselit di celahnya.","Tolak masuk laju ke emas, kemudian naik ke mukanya.",[("PEMBERI HUTANG","terkejut besar","Emas? Eh, ada surat! Ni duit aku!")],"Gergaji berhenti mengejut, emas melimpah"),
("kisah","Bawa balik emas kau",10,"",[],"Allah dah sampaikan!","Peminjam akhirnya sampai dan bawa seribu dinar lagi. Pemberi hutang angkat tangan menolak sambil senyum.","Sederhana dekat, bergilir muka. Berhenti pada uncang emas.",[("PEMINJAM","serba salah","Maaf, baru sekarang dapat kapal. Ini seribu dinar kau."),("PEMBERI HUTANG","terharu","Allah dah sampaikan duit yang kau hantar dalam kayu tu! Bawalah balik emas kau.")],"Muzik memuncak, hangat"),
("kini","DuitNow kan ada!",6,"",[],"DuitNow kan ada, Meng!","Ameng datang bawa kayu dengan RM20 terselit. Raja ketawa besar sambil tunjuk telefon.","Mula pada RM20, undur untuk dedahkan kayu, kemudian Raja.",[("AMENG","bangga","Raja! Nah, hutang aku. Siap dengan kayu!"),("RAJA","ketawa besar","DuitNow kan ada, Meng!")],"Muzik lucu, bunyi pop, ketawa"),
("kini","Hutang kau pula?",8,"Hutang kau,<b>BILA NAK BAYAR?</b>",[],"Bayar satu hari ni!","Raja pegang RM20, Ameng angkat jari. Dua-dua pandang penonton. Kad sumber hadis keluar sekejap.","Statik di depan, ruang di atas untuk teks.",[("RAJA","mesra","Ada hutang yang kau asyik cakap esok? Bayar hari ni."),("AMENG","usik","Tag kawan yang suka cakap esok. Follow Borak Hadis!")],"Muzik penutup"),
]
def tm(s): return f"{s//60}:{s%60:02d}"
UP={3,5,9,10,11,12,13,14}; t=0; out=[]
for i,(k,tj,s,big,lab,cap,vis,kam,dlg,sfx) in enumerate(B,1):
    o=(f'<p class="big">{big}</p>' if big else '')+''.join(f'<span class="lab" style="left:{x}%;top:{y}%">{e(l)}</span>' for l,x,y in lab)
    d=''.join(f'<p><b>{w}</b> <i>{m}</i><br>{e(q)}</p>' for w,m,q in dlg)
    fc='<figcaption'+(' class="up"' if i in UP else '')+f'>{e(cap)}</figcaption>'
    out.append(f'''<article class="{k}" id="babak-{i}"><figure><img src="gambar/s{i:02d}.jpg" width="810" height="1440" alt="{e(vis)}"{' loading="lazy"' if i>4 else ''}>{o}{fc}</figure>
<h3>{i}. {e(tj)}</h3><p class="t">{tm(t)} hingga {tm(t+s)}, {s} saat</p><div class="d">{d}</div><p>{e(vis)}</p><p><b>Kamera.</b> {e(kam)}</p><p><b>Bunyi.</b> {e(sfx)}</p></article>''')
    t+=s
def act(cls,h,p,a,b): return f'<section class="{cls}"><div class="w"><h2>{h}</h2><p class="lead">{p}</p><div class="grid">{"".join(out[a:b])}</div></div></section>'
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Storyboard Borak Hadis EP9</title>
<meta name="claude:search" content="Storyboard 15 babak untuk video animasi menegak Borak Hadis EP9, kisah hutang seribu dinar yang dihantar dalam sebatang kayu merentas laut. Setiap babak ada gambar 3D low-poly, dialog Melayu santai, arahan kamera, bunyi dan tempoh. Latar biru laut dan jingga senja.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--sky:light-dark(#9fdcdf,#0f3b46);--sand:light-dark(#ffcf9e,#4d2c1a);--leaf:light-dark(#d9d0f0,#2c2550);--ink:light-dark(#17303a,#f3f1e4);--soft:light-dark(#3d5358,#cdd3c6);--red:light-dark(#a8301c,#ffb39c)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--sky);color:var(--ink);font:16px/1.5 Nunito,system-ui,sans-serif;overflow-x:clip}}
.w{{max-width:1240px;margin:0 auto;padding:0 20px}}
h1,h2,h3,.big,figcaption,.lab{{font-family:"Baloo 2",Nunito,sans-serif;line-height:1.08;text-wrap:balance}}
header .w{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:36px;align-items:center;padding-block:32px}}
h1{{font-size:clamp(34px,6vw,52px);font-weight:800;margin:0 0 14px}}header p{{margin:0 0 14px;max-width:56ch;font-size:17px}}
header img{{width:100%;height:min(74vh,620px);object-fit:cover;object-position:50% 45%;border-radius:22px;display:block}}
a{{color:inherit;font-weight:800;text-underline-offset:3px}}
section{{padding:34px 0 40px}}.kini{{background:var(--sand)}}.kisah{{background:var(--sky)}}.akhir{{background:var(--leaf)}}
article{{background:none!important}}
h2{{font-size:34px;font-weight:800;margin:0 0 4px}}.lead{{margin:0 0 22px;max-width:62ch;font-size:17px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:32px 24px}}
@media(min-width:1100px){{.kisah .grid{{grid-template-columns:repeat(5,minmax(0,1fr))}}}}
@media(min-width:900px){{.kini .grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}.kini.empat .grid{{grid-template-columns:repeat(2,minmax(0,410px))}}}}
figure{{margin:0 0 12px;position:relative;border-radius:18px;overflow:hidden;container-type:inline-size;background:#29505c}}
figure img{{display:block;width:100%;height:auto}}
figcaption,.big{{position:absolute;left:5%;right:5%;margin:0;text-align:center;color:#fff;font-weight:800;-webkit-text-stroke:.055em #1b1410;paint-order:stroke fill;text-shadow:0 .08em .2em #0009}}
figcaption{{bottom:7%;font-size:8cqw}}figcaption.up{{bottom:auto;top:6%}}
.big{{top:7%;font-size:8cqw}}.big b{{display:block;color:#ffd23e;font-size:12cqw}}
.lab{{position:absolute;transform:translate(-50%,-50%);background:#fff6dd;color:#3a2010;font-weight:800;font-size:max(13px,5cqw);padding:.25em .55em;border-radius:.5em;white-space:nowrap}}
h3{{font-size:23px;font-weight:800;margin:0}}article p{{margin:8px 0}}.t{{color:var(--soft);font-weight:700;margin-top:2px}}
.d p{{font-size:17px;line-height:1.4}}.d b{{color:var(--red)}}.d i{{color:var(--soft);font-size:15px}}
.cols{{margin-top:18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px 36px}}.cols h3{{margin-bottom:4px}}.cols p{{margin:0 0 12px}}
@media(max-width:640px){{header .w{{grid-template-columns:minmax(0,1fr);gap:20px;padding-block:24px}}header img{{height:52vh;order:-1}}}}
</style></head><body>
<header><div class="w"><div><h1>Bayar Hutang Guna KAYU?!</h1>
<p>Borak Hadis EP9, storyboard draf 1. 15 babak, lebih kurang {t} saat, menegak.</p>
<p>Ameng dah tiga minggu tak bayar hutang RM20. Raja ceritakan tentang lelaki yang takde kapal, tapi tetap cari jalan untuk hantar hutangnya merentas laut.</p>
<p>Mesejnya mudah: kalau betul-betul niat nak bayar, usahalah, kemudian serahkan pada Allah.</p>
<p>Sumber: <a href="https://sunnah.com/bukhari:2291">Sahih al-Bukhari 2291</a>, daripada Abu Hurairah r.a.</p></div>
<img src="gambar/s06.jpg" alt="Perahu layar jingga putih di laut biru, seorang lelaki berjubah berdiri di haluan"></div></header>
{act("kini","Hook dan jeti Ameng","Mula dengan emas masuk laut, kemudian lompat ke hari ini.",0,3)}
{act("kisah","Kisah seribu dinar","Dari pintu rumah ke laut, dan balik semula. Warna langit ikut perjalanan kayu.",3,13)}
{act("kini empat","Balik ke jeti","Ameng bayar juga akhirnya, dengan cara dia sendiri.",13,15)}
<section class="akhir"><div class="w"><h2>Sebelum buat suara</h2><div class="cols">
<div><h3>Minta ustaz semak</h3><p>Ayat doa (babak 9). Ini ringkasan santai daripada doa dalam hadis, bukan terjemahan penuh.</p><p>Cara hantar duit (babak 8 hingga 13). Penonton patut faham dia dah usaha cari kapal, dan dia tetap datang bawa seribu dinar lagi.</p></div>
<div><h3>Olahan cerita</h3><p>Hadis tak sebut nama atau rupa dua lelaki ini. Raja, Ameng, RM20 dan gurauan DuitNow ialah rekaan untuk video. Ombak besar di babak 1 juga hiasan visual.</p></div>
<div><h3>Watak dan latar</h3><p>Raja dan Ameng sama macam EP7. Orang baharu: peminjam dan pemberi hutang. Latar baharu: jeti kolam, pantai siang dan senja, laut malam dan perahu layar.</p></div>
</div></div></section></body></html>'''
html=html.replace('\n\n<section','\n<section')
open('index.html','w').write(html); print(t)
