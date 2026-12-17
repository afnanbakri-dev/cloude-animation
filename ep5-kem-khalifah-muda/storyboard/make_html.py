# Jana index.html storyboard EP5 daripada senarai babak. Guna: python make_html.py <folder output dengan sNN.jpg>
import sys, os, html
OUT = sys.argv[1]
E = html.escape
S = [
 ('Pembukaan: pagi di Al-Hijrah', 3, 'Drone turun ke Mini Zoo. Pengunjung lalu-lalang, kambing dalam kandang. Ameng di bangku dengan tiga adik sepupu (Aisyah, Danish, Umar).',
  'Wide establishing, crane turun &amp; tolak perlahan ke arah bangku.', [], 'Kicau burung, mbek kambing jauh, rebana ringan masuk.'),
 ('Hook: "Jaga budak? Senang je!"', 4, 'Ameng angkat telefon, sengih. Adik-adik keliling dia, Danish dah mula tunjuk ke kandang kambing.',
  'Low angle depan Ameng, adik-adik di tepi bingkai. Latar kabur sikit.',
  [('AMENG', 'confident, smug', 'Jaga budak? Senang je. Korang duduk diam-diam, abang main game kejap.')], 'Bunyi game "pew pew".'),
 ('Huru-hara', 4, 'Ameng tunduk main telefon. Umar panjat pagar kambing, Danish lari ke taman permainan, Aisyah menangis. Seekor kambing terlepas.',
  'High angle wide (nampak semua kekacauan), whip pan laju ke Ameng.',
  [('AMENG', 'panicked', 'Eh, eh! Umar! Danish! Mana korang pergi ni?!')], 'Mbek!, budak ketawa, tangisan kecil, "whoosh".'),
 ('Raja masuk', 5, 'Raja datang pimpin Umar dan Danish balik. Ameng terkejut, telefon masih di tangan.',
  'Over-the-shoulder dari belakang Ameng ke Raja, rack focus ke muka Raja.',
  [('RAJA', 'amused, gentle', 'Meng, kau kan ketua tadi.'), ('AMENG', 'defensive', 'Ketua apa? Aku jaga budak je lah.')], 'Muzik berhenti sekejap.'),
 ('Kad tajuk', 2.5, 'Close-up kambing di kandang pandang kamera. Tajuk "KAU KETUA, MENG!" pop masuk.',
  'Close-up 3/4, latar kabur, zoom kecil masuk bila tajuk keluar.',
  [('RAJA (VO)', 'warm', 'Itulah ketua namanya.')], '"Dum" + mbek lucu.'),
 ('Sabda Nabi ﷺ', 8, 'Raja dan Ameng di pagar kandang kambing. Raja cerita, Umar tengok kambing.',
  'Two-shot medium, dolly perlahan ke kanan sambil Raja bercakap. Teks Arab &amp; sumber muncul.',
  [('RAJA', 'sincere', 'Nabi ﷺ sabda: Kullukum ra\'in, wa kullukum mas\'ulun \'an ra\'iyyatih. Setiap kamu pemimpin, dan setiap kamu akan ditanya tentang orang bawah jagaan kamu.')],
  'Muzik lembut. Teks: كُلُّكُمْ رَاعٍ وَكُلُّكُمْ مَسْئُولٌ عَنْ رَعِيَّتِهِ · HR. Bukhari 893, Muslim 1829.'),
 ('Ra\'in = penggembala', 6, 'Penjaga zoo bawa balik kambing yang terlepas ke kandang, kira kambing satu-satu.',
  'Low angle di paras kambing, ikut (track) kambing masuk balik.',
  [('RAJA (VO)', 'explaining', 'Ra\'in tu asalnya penggembala. Kambing dia, dia kira satu-satu. Hilang sekor pun dia cari.')], 'Mbek, tapak kaki kambing, pagar ditutup "klak".'),
 ('Semua orang pemimpin', 6, 'Montaj pantas pengunjung: atuk pimpin cucu, ayah dukung anak, ibu pegang tangan anak.',
  'Tiga cut laju 2 saat, setiap satu push-in kecil.',
  [('RAJA (VO)', 'warm, steady', 'Pemimpin negara, ayah dalam keluarga, ibu dalam rumah, pekerja jaga harta majikan. Semua akan ditanya.')], 'Muzik naik perlahan.'),
 ('Ameng tersedar', 6, 'Close-up Ameng, muka serba salah, pandang adik-adik.',
  'Push-in perlahan ke muka Ameng, latar kabur.',
  [('AMENG', 'realising, softer', 'Maksudnya... adik-adik aku ni pun aku kena jawab nanti?'), ('RAJA', 'gentle', 'Ha. Diri kau sendiri pun amanah, Meng. Solat kau, masa kau.')], 'Muzik senyap sekejap.'),
 ('Ameng pimpin', 4, 'Ameng simpan telefon, pegang tangan Aisyah dan Umar, Danish ikut. Jalan ke arah Masjid Al-Hijrah.',
  'Tracking dari belakang, masjid di hujung laluan. Crane naik sikit di hujung.',
  [('AMENG', 'cheerful, proud', 'Okey geng, pegang tangan abang. Jom solat Zohor dulu!')], 'Langkah kaki, muzik ceria.'),
 ('Pivot ke promo', 3.5, 'Raja pusing pandang kamera (pecah dinding keempat), Ameng dan adik-adik jalan di belakang.',
  'Medium close-up, Raja masuk bingkai dan tunjuk ke kamera.',
  [('RAJA', 'to camera, friendly', 'Jadi pemimpin ni kena belajar, tau. Tak datang sendiri.')], '"Whoosh" peralihan.'),
 ('Kem Khalifah Muda', 9, 'Padang depan Pusat Islam Al-Hijrah. Banner "KEM KHALIFAH MUDA". Peserta berbaju hijau dalam kumpulan, ustaz pimpin, bendera kumpulan. Ikon aktiviti pop masuk: Asas Kepimpinan, Latihan Dalam Kumpulan, Asas Solat, Tadabbur Alam.',
  'Wide 3/4, crane perlahan dari sisi ke depan kumpulan.',
  [('RAJA (VO)', 'upbeat', 'Kem Khalifah Muda! 25 hingga 27 Disember ni, kat Perkampungan Al-Hijrah. Umur 10 hingga 16 tahun, lelaki dan perempuan. RM280 je, siap makan dan penginapan 3 hari 2 malam.'),
   ('AMENG', 'excited', 'Tempat terhad, 130 orang je!')],
  'Muzik naik penuh. Teks: 25–27 Dis 2026 (Jumaat–Ahad) · RM280 · 10–16 tahun · 3H2M · Makan disediakan.'),
 ('Penutup + CTA', 6, 'Petang keemasan. Raja, Ameng, adik-adik dan peserta KKM lambai depan banner.',
  'Drone tarik ke belakang &amp; naik sampai nampak Pusat Islam dan masjid.',
  [('AMENG', 'excited', 'Daftar sekarang! WhatsApp kosong satu lapan, dua tujuh enam, tujuh satu satu enam.'), ('RAJA', 'warm', 'Taat kepada Allah, memimpin dengan amanah.')],
  'Teks besar: WhatsApp 018-276 7116 · Lot 1131, Jalan Lenggeng-Pantai, Seremban. "Ting" penutup.'),
]
cards = []; t = 0.0
for i, (title, dur, vis, cam, lines, sfx) in enumerate(S, 1):
    m, s = divmod(int(t), 60)
    dl = ''.join(f'<p class="dl"><b>{E(w)}</b> <i>[{E(tag)}]</i> {E(x)}</p>' for w, tag, x in lines)
    cards.append(f'<article id="s{i:02d}"><img src="s{i:02d}.jpg" alt="Babak {i}: {E(title)}" loading="lazy" width="540" height="960">'
                 f'<div class="tx"><h2><span>{i}</span>{E(title)}</h2><p class="tm">{m}:{s:02d} · {dur:g}s</p>'
                 f'<p><b>Visual:</b> {vis}</p><p class="cam"><b>Kamera:</b> {cam}</p>{dl}<p class="sfx"><b>Bunyi &amp; teks:</b> {E(sfx)}</p></div></article>')
    t += dur
TOTAL = t
page = f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Storyboard Borak Hadis EP5</title>
<meta name="claude:search" content="Storyboard 13 babak untuk animasi pendek Borak Hadis episod 5, Kau Ketua Meng, yang mempromosi program kem kepimpinan remaja. Gaya 3D low-poly, watak Raja dan Ameng, kandang kambing dan padang kem. Setiap babak ada gambar render, dialog Melayu santai, bunyi dan gerak kamera.">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f4f7ee,#0f1a12);--card:light-dark(#fff,#1a2a1e);--ink:light-dark(#16261a,#e8f2e6);--mute:light-dark(#566b5a,#a9bfaa);--acc:#d9a21b;--green:#1f6a3a}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--green);color:#fff;padding:34px 16px 26px}}header>div,main,.info{{max-width:1240px;margin:0 auto}}
h1{{font:800 clamp(32px,6vw,50px)/1.05 "Baloo 2",sans-serif;margin:0 0 8px}}header p{{margin:4px 0;max-width:72ch}}header b{{color:#ffd84a}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px;padding:18px 16px}}
.info div{{background:var(--card);border-radius:14px;padding:12px 14px;font-size:15px}}.info b{{display:block;color:var(--green)}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px;padding:8px 16px 40px}}
article{{background:var(--card);border-radius:16px;overflow:hidden}}article img{{width:100%;height:auto;display:block;aspect-ratio:9/16;object-fit:cover;cursor:zoom-in}}
.tx{{padding:12px 15px 16px}}.tx p{{margin:6px 0;font-size:15px}}h2{{font:800 21px/1.15 "Baloo 2",sans-serif;margin:0;display:flex;gap:8px;align-items:center}}
h2 span{{background:var(--green);color:#fff;border-radius:50%;width:28px;height:28px;display:grid;place-items:center;font-size:14px;flex:none}}
.tm{{color:var(--mute);font-weight:700}}.cam{{background:light-dark(#eaf3e6,#203826);border-radius:10px;padding:8px 10px}}.cam b{{color:var(--green)}}
.dl b{{color:#b5531b}}.dl i{{color:var(--mute)}}.sfx{{color:var(--mute)}}
dialog{{border:0;padding:0;background:transparent}}dialog img{{max-height:94vh;max-width:94vw;border-radius:12px;display:block}}dialog::backdrop{{background:#000c}}
</style></head><body>
<header><div><h1>Borak Hadis EP5: Kau Ketua, Meng!</h1>
<p>Storyboard draf 1, gaya <b>3D low-poly</b> sama macam EP4. Ameng ingat jaga adik-adik sepupu tu senang, sampai semua bersepah. Raja ajar hadis "kullukum ra'in": setiap kita pemimpin. Hujung video ajak daftar <b>Kem Khalifah Muda</b>.</p>
<p>Gambar ialah still Blender (Eevee). Kapsyen, teks hadis dan maklumat kem ditindih masa render video.</p></div></header>
<section class="info">
<div><b>Format</b>1080×1920 menegak, ±{TOTAL:.0f} saat, 13 babak</div>
<div><b>Suara</b>Raja: Narator Al Hijrah · Ameng: Ashraf (sama macam EP4)</div>
<div><b>Sumber hadis</b>HR. Bukhari 893 &amp; Muslim 1829, daripada Ibnu Umar (sahih)</div>
<div><b>Info kem (poster)</b>25–27 Dis 2026 · RM280 · 10–16 tahun · 130 tempat · WhatsApp 018-276 7116</div>
</section>
<main>{"".join(cards)}</main>
<dialog id="d"><img id="b" alt=""></dialog>
<script>{{const d=document.getElementById('d'),b=document.getElementById('b');document.querySelectorAll('article img').forEach(i=>i.addEventListener('click',()=>{{b.src=i.src;b.alt=i.alt;d.showModal()}}));d.addEventListener('click',()=>d.close());}}</script>
</body></html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(page)
print('total', TOTAL)
