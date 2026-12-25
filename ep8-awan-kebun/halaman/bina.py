# Bina index.html storyboard EP8. python3 bina.py
from html import escape as e
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# (bahagian, tajuk, saat, teks besar, label [(teks,kiri%,atas%)], sari kata, visual, kamera, dialog [(siapa, emosi, ayat)], bunyi)
B=[
("kisah","Awan yang bersuara",4,"Awan sebut<b>NAMA DIA?!</b>",[],"Siram kebun si fulan!","Musafir di tanah lapang terkejut dan mendongak. Awan besar menyala di belakangnya, cahaya turun macam tirai.","Rendah dari tanah, menengadah. Tolak masuk laju ke muka.",[("RAJA","suara latar, bergema","“Siram kebun si fulan!”"),("MUSAFIR","terkejut","Hah? Siapa tu?")],"Angin mati tiba-tiba, satu dentum rendah"),
("kini","Untung RM90!",5,"",[],"Semua aku punya!","Gerai goreng pisang Ameng. Ameng kipas muka dengan duit RM10, mata bersinar.","Dekat separas mata. Duit masuk bingkai dulu, baru muka.",[("AMENG","teruja","Raja! Untung hari ni sembilan puluh ringgit! Semua aku punya!")],"Minyak menggoreng, duit dikibas"),
("kini","Semua? Betul ke semua?",7,"",[],"Takde bahagian orang lain?","Raja datang ambil sekeping goreng pisang dan angkat kening. Ameng peluk tangan ke dada.","Dua orang dalam satu bingkai. Gerak perlahan ke Raja, langit di belakangnya jadi langit kisah.",[("RAJA","usik","Semua? Takde bahagian orang lain langsung?"),("AMENG","defensif","Eh, aku yang penat goreng!"),("RAJA","misteri","Dulu ada seorang pekebun, nama dia disebut dari awan.")],"Rangup gigitan, muzik kisah masuk"),
("kisah","Suara di tanah lapang",6,"",[],"Dia dengar suara dari awan","Musafir nampak kecil di bawah awan yang besar. Dia seorang diri, tak ada siapa di sekeliling.","Luas dari belakang musafir. Kamera naik perlahan mengikut pandangannya.",[("RAJA","bercerita","Seorang lelaki tengah berjalan di tanah lapang. Tiba-tiba dia dengar suara dari awan, suruh siram kebun seseorang.")],"Angin gurun, gema lembut"),
("kisah","Ikut awan tu!",5,"",[],"Awan tu bergerak!","Awan meluncur pergi. Musafir berlari anak mengejar, hujung serban berkibar.","Kamera berlari sekali dari sisi, bingkai senget sikit.",[("RAJA","rancak","Awan tu terus bergerak. Dia pun ikut!")],"Tapak kaki di pasir, gendang laju"),
("kisah","Hujan di tanah batu hitam",6,"",[],"Semua air masuk satu alur","Hujan turun lebat atas tanah berbatu hitam. Air dari semua arah berkumpul masuk ke satu alur.","Tinggi dan luas, kemudian turun menyusur permukaan air.",[("RAJA","kagum","Hujan turun atas tanah berbatu hitam. Peliknya, semua air tu masuk ke satu alur.")],"Hujan lebat, air mengalir makin kuat"),
("kisah","Alur menuju ke kebun",5,"",[],"Sampai ke sebuah kebun","Warna bertukar dari kelabu ke hijau. Alur air membelah kebun yang subur, seorang pekebun sedang bekerja di dalamnya.","Kren dari belakang musafir, naik sampai seluruh kebun nampak.",[("RAJA","lembut","Dia ikut air tu, sampai ke sebuah kebun.")],"Burung, hujan reda, muzik terbuka"),
("kisah","Siapa nama tuan?",7,"",[],"Nama yang sama!","Pekebun mengubah arah air dengan cangkulnya. Musafir bertanya dari seberang alur. Nama pekebun tak disebut, angin menutup bunyinya.","Dua orang dengan alur air di tengah sebagai garisan.",[("MUSAFIR","tertanya-tanya","Wahai hamba Allah, siapa nama tuan?"),("PEKEBUN","mesra","Nama saya si fulan. Kenapa tanya?")],"Angin menutup nama, loceng kecil"),
("kisah","Nama tuan disebut dari awan",6,"",[],"Apa tuan buat dengan kebun ni?","Musafir tunjuk ke telinga, mata bulat. Dia baru sedar kebun inilah yang dimaksudkan.","Dekat muka, tolak masuk perlahan. Latar kebun kabur.",[("MUSAFIR","terkejut","Saya dengar nama tuan disebut dari awan! Apa yang tuan buat dengan kebun ni?")],"Muzik berhenti seketika"),
("kisah","Rahsia satu pertiga",9,"",[("Sedekah",22,83.5),("Keluarga",50,86),("Kebun",78,83.5)],"Satu pertiga saya sedekah","Pekebun buka tangan di depan tiga bakul hasil kebun. Setiap bakul menyala bila disebut.","Tengah dan simetri. Berhenti sekejap pada setiap bakul.",[("PEKEBUN","tenang","Saya tengok hasilnya. Satu pertiga saya sedekah. Satu pertiga saya makan dengan keluarga. Satu pertiga saya pulangkan pada kebun.")],"Satu petikan gambus bagi setiap bakul"),
("kini","RM90 bahagi tiga",7,"",[("RM30 sedekah",22,72),("RM30 makan",51,79.5),("RM30 modal",79,72)],"Sembilan puluh bahagi tiga...","Ameng letak duit jadi tiga longgok di atas meja gerai. Raja tengok sambil senyum.","Dari atas meja, kemudian naik ke muka Ameng.",[("AMENG","mengira","Sembilan puluh bahagi tiga... Tiga puluh sedekah, tiga puluh makan, tiga puluh modal!"),("RAJA","bangga","Haa, macam tu.")],"Duit diletak, tik tik tik"),
("kini","Ramainya kawan kau!",8,"",[],"Kawan saya pun boleh?","Ameng belanja seorang budak. Tiba-tiba tiga lagi kawan dia beratur di belakang. Raja ketawa besar.","Mula dekat, kemudian undur untuk dedahkan barisan budak.",[("AMENG","murah hati","Nah dik, abang belanja!"),("BUDAK","ceria","Kawan saya pun boleh?"),("AMENG","panik","Eh, ramainya kawan kau!"),("RAJA","ketawa","Haa, sedekah kau dah jalan!")],"Sorakan budak, muzik lucu"),
("kini","Kau pula macam mana?",6,"RM90<b>KAU BAGI BERAPA?</b>",[],"Komen dekat bawah!","Raja dan Ameng pandang terus ke penonton di depan gerai. Kad sumber hadis keluar sekejap.","Statik di depan, sedia untuk naik ke kad infaq.",[("AMENG","ajak","Kalau kau untung RM90, berapa kau bagi? Komen!"),("RAJA","usik","Yang sedekah tu, dah tahu nak bagi ke mana?")],"Muzik jadi lembut"),
("infaq","Jom infaq",10,"",[],"","Kad infaq turun dari atas dan kekal penuh 8 saat supaya sempat diimbas atau di-screenshot. Raja dan Ameng tunjuk ke arah kad.","Statik. Tak ada gerakan di belakang QR.",[("AMENG","ceria","Tiga puluh ringgit sedekah aku, aku infaq ke Perkampungan Al-Hijrah!"),("RAJA","mesra","Jom infaq sekali. Imbas QR ni, atau screenshot dulu. Follow Borak Hadis!")],"Muzik penutup, satu bunyi pop bila kad keluar"),
]
def tm(s): return f"{s//60}:{s%60:02d}"
t=0; cards={0:[]}; out=[]
for i,(k,tj,s,big,lab,cap,vis,kam,dlg,sfx) in enumerate(B,1):
    o=(f'<p class="big">{big}</p>' if big else '')+''.join(f'<span class="lab" style="left:{x}%;top:{y}%">{e(l)}</span>' for l,x,y in lab)
    if k=='infaq': o='''<div class="kad"><b class="j">Jom infaq</b><span>Perkampungan Al-Hijrah</span><img src="gambar/qr-infaq.png" width="848" height="848" alt="QR DuitNow Yayasan Al Hijrah"><span>DuitNow QR atau Maybank</span><b class="n">5551 2654 2117</b><span>YAYASAN AL HIJRAH</span></div>'''
    d=''.join(f'<p><b>{w}</b> <i>{m}</i><br>{e(q)}</p>' for w,m,q in dlg)
    fc='' if k=='infaq' else '<figcaption'+(' class="up"' if lab or i==3 else '')+f'>{e(cap)}</figcaption>'
    out.append(f'''<article class="{k}" id="babak-{i}"><figure><img src="gambar/s{i:02d}.jpg" width="810" height="1440" alt="{e(vis)}"{' loading="lazy"' if i>4 else ''}>{o}{fc}</figure>
<h3>{i}. {e(tj)}</h3><p class="t">{tm(t)} hingga {tm(t+s)}, {s} saat</p><div class="d">{d}</div><p>{e(vis)}</p><p><b>Kamera.</b> {e(kam)}</p><p><b>Bunyi.</b> {e(sfx)}</p></article>''')
    t+=s
def act(cls,h,p,a,b): return f'<section class="{cls}"><div class="w"><h2>{h}</h2><p class="lead">{p}</p><div class="grid">{"".join(out[a:b])}</div></div></section>'
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Storyboard Borak Hadis EP8</title>
<meta name="claude:search" content="Storyboard 14 babak untuk video animasi menegak Borak Hadis EP8, kisah awan yang disuruh menyiram kebun seseorang. Setiap babak ada gambar 3D low-poly, dialog Melayu santai, arahan kamera, bunyi dan tempoh. Babak akhir ada kad infaq dengan QR DuitNow dan nombor akaun. Latar biru langit dan kuning pasir.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--sky:light-dark(#a9d8e6,#123a4a);--sand:light-dark(#f7dc9c,#4a3718);--leaf:light-dark(#cfe59a,#24401a);--ink:light-dark(#17303a,#f3f1e4);--soft:light-dark(#3d5358,#cdd3c6);--red:light-dark(#a8301c,#ffb39c)}}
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
@media(min-width:900px){{.kini .grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}.kini.empat .grid{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
figure{{margin:0 0 12px;position:relative;border-radius:18px;overflow:hidden;container-type:inline-size;background:#29505c}}
figure img{{display:block;width:100%;height:auto}}
figcaption,.big{{position:absolute;left:5%;right:5%;margin:0;text-align:center;color:#fff;font-weight:800;-webkit-text-stroke:.055em #1b1410;paint-order:stroke fill;text-shadow:0 .08em .2em #0009}}
figcaption{{bottom:7%;font-size:8cqw}}figcaption.up{{bottom:auto;top:6%}}
.big{{top:7%;font-size:8cqw}}.big b{{display:block;color:#ffd23e;font-size:12cqw}}
.lab{{position:absolute;transform:translate(-50%,-50%);background:#fff6dd;color:#3a2010;font-weight:800;font-size:max(13px,5cqw);padding:.25em .55em;border-radius:.5em;white-space:nowrap}}
.kad{{position:absolute;left:14%;right:14%;top:3.5%;background:#fff;color:#1b1410;border-radius:5cqw;padding:2.6cqw 3cqw 3cqw;text-align:center;font:700 4.3cqw/1.2 Nunito,sans-serif;box-shadow:0 1.5cqw 5cqw #0006}}
.kad>*{{display:block}}.kad b{{font-family:"Baloo 2",sans-serif;font-weight:800;line-height:1.05;white-space:nowrap}}.kad .j{{font-size:10cqw;color:#1f6a3a}}.kad .n{{font-size:8.6cqw}}.kad img{{width:88%;margin:0 auto}}
h3{{font-size:23px;font-weight:800;margin:0}}article p{{margin:8px 0}}.t{{color:var(--soft);font-weight:700;margin-top:2px}}
.d p{{font-size:17px;line-height:1.4}}.d b{{color:var(--red)}}.d i{{color:var(--soft);font-size:15px}}
.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px 36px}}.cols h3{{margin-bottom:4px}}.cols p{{margin:0 0 12px}}
@media(max-width:640px){{header .w{{grid-template-columns:minmax(0,1fr);gap:20px;padding-block:24px}}header img{{height:52vh;order:-1}}}}
</style></head><body>
<header><div class="w"><div><h1>Awan Sebut NAMA Dia?!</h1>
<p>Borak Hadis EP8, storyboard draf 1. 14 babak, lebih kurang {t} saat, menegak.</p>
<p>Ameng untung RM90 dan nak simpan semua. Raja ceritakan tentang pekebun yang namanya disebut dari awan, dan apa yang dia buat dengan hasil kebunnya.</p>
<p>Mesejnya mudah: bila dapat rezeki, asingkan bahagian orang lain.</p>
<p>Sumber: <a href="https://sunnah.com/muslim:2984a">Sahih Muslim 2984</a>, daripada Abu Hurairah r.a.</p></div>
<img src="gambar/s07.jpg" alt="Musafir berdiri di tepi alur air yang mengalir masuk ke kebun hijau"></div></header>
{act("kini","Hook dan gerai Ameng","Mula dengan awan yang bersuara, kemudian lompat ke hari ini.",0,3)}
{act("kisah","Kisah pekebun","Dari tanah kering, ke hujan, ke kebun yang subur. Warna berubah ikut perjalanan air.",3,10)}
{act("kini empat","Balik ke gerai","Ameng terus cuba apa yang dia baru dengar, dan ajak penonton buat sekali.",10,14)}
<section class="akhir"><div class="w"><h2>Sebelum buat suara</h2><div class="cols">
<div><h3>Minta ustaz semak</h3><p>Suara dari awan (babak 1 dan 4). Dalam draf ini Raja yang menceritakannya, tak ada watak atau rupa untuk suara tu.</p><p>Bahagian satu pertiga (babak 10 dan 11). Ini amalan pekebun dalam hadis. Video tak patut nampak macam kadar yang wajib.</p></div>
<div><h3>Olahan cerita</h3><p>Dialog ialah olahan santai, bukan terjemahan penuh. Nama pekebun kekal “si fulan”. Ameng, Raja, gerai dan RM90 ialah rekaan untuk video.</p></div>
<div><h3>Butiran infaq</h3><p>Maybank 5551 2654 2117, Yayasan Al Hijrah. QR DuitNow dan nombor ini diambil daripada poster rasmi yayasan.</p></div>
<div><h3>Watak dan latar</h3><p>Raja dan Ameng sama macam EP7. Orang baharu: musafir, pekebun dan empat budak. Latar baharu: gerai goreng pisang, tanah lapang, tanah batu hitam dan kebun.</p></div>
</div></div></section></body></html>'''
html=html.replace('\n\n<section','\n<section')
open('index.html','w').write(html); print(t)
