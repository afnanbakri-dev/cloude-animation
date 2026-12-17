# Storyboard lakaran promo KKM kedua (masalah -> penyelesaian): Aisyah pemalu & tak berdikari.
# Guna helper lakaran dari EP5. Guna: python make.py <output.html>
import sys, os, html, math
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ep5-kem-khalifah-muda', 'lakaran', 'make.py'), encoding='utf-8').read()
exec(_src.split('# Watak:')[0])
E = html.escape
KID = dict(s=.8)
def table(x, y, w=200): return R(x, y - 50, w, 14, fill='#d8b88a', sw=2.5) + L((x + 12, y - 36), (x + 12, y), w=3) + L((x + w - 12, y - 36), (x + w - 12, y), w=3)
def plates(x, y, n=4): return ''.join(f'<ellipse cx="{x + i * 42}" cy="{y}" rx="15" ry="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' for i in range(n))
def mic(x, y): return R(x - 4, y, 8, 50, sw=2, fill='#555') + C(x, y - 6, 9, w=2, fill='#888')
def shake_lines(x, y): return ''.join(L((x + d, y - 8), (x + d + 6, y + 8), w=1.8) for d in (-30, -22, 22, 30))
def heart(x, y): return f'<path d="M{x},{y + 8} C{x - 14},{y - 4} {x - 6},{y - 14} {x},{y - 5} C{x + 6},{y - 14} {x + 14},{y - 4} {x},{y + 8} Z" fill="#e05a6a"/>'

P = [
 dict(t='Hook: “Saya? Ketua kelas?”', d=3, sec='MASALAH', vis='Ruang tamu. Mak Jah baca mesej cikgu kuat-kuat: Aisyah dipilih jadi ketua kelas tahun depan. Aisyah (14) terus tarik tudung tutup muka.',
      cam='Close-up skrin telefon Mak, whip pan ke muka Aisyah yang panik.',
      dl=[('MAK JAH', 'bangga', 'Aisyah! Cikgu pilih jadi ketua kelas tahun depan!'), ('AISYAH', 'panik', 'Tak nak! Malu lah Mak!')], txt='DAH 14 TAHUN... TAPI TAK BERANI?',
      svg=lambda: window(170, 50) + floor() + sofa(20, 420, 130) + fig(85, 405, legs='sit', hat='tudung', arms='fold', face='shock', **KID) + shake_lines(85, 300) + fig(210, 420, 1, hat='tudung', arms='phone', face='happy') + bubble(175, 190, 'Jadi ketua kelas!') + bubble(85, 245, 'Tak nak! Malu!')),
 dict(t='Semua Mak buat', d=4, sec='MASALAH', vis='Pagi sekolah. Mak Jah lipat telekung, kemas beg, sapu roti untuk Aisyah. Aisyah duduk mamai, tunggu disuap. Ameng lalu bawa cawan.',
      cam='Split-screen 3 panel laju: tangan Mak lipat, kemas, sapu. Lepas tu wide ke dapur.',
      dl=[('AMENG', 'usik', 'Dah besar panjang, Mak lagi yang kemas beg?'), ('AISYAH', 'merungut', 'Alaa... Mak buat lagi cepat.')], txt='',
      svg=lambda: floor() + table(25, 420, 220) + plates(60, 368, 3) + R(150, 335, 40, 32, fill='#7cc47c', sw=2.5, rx=6) + fig(70, 420, .8, hat='tudung', legs='sit', arms='down', face='sleep') + fig(200, 420, 1, hat='tudung', arms='hold', face='sad') + fig(250, 420, .9, hat='cap', arms='down', face='happy') + bubble(150, 200, 'Mak lagi yang kemas?') + bubble(80, 255, 'Mak buat cepat...')),
 dict(t='Kenduri: kaku depan orang', d=4, sec='MASALAH', vis='Kenduri keluarga. Tok Wan minta Aisyah baca doa makan. Semua pandang. Aisyah kaku, sorok belakang Mak Jah. Danish (adik, baju melayu) tengok kakak dia.',
      cam='Slow push-in ke Aisyah, bunyi latar jadi senyap (sound drop).',
      dl=[('MAK JAH', 'perlahan', 'Aisyah, baca doa makan...'), ('AISYAH', 'berbisik', 'Mak je la...')], txt='',
      svg=lambda: floor() + table(20, 420, 230) + plates(45, 368, 5) + ''.join(fig(40 + i * 45, 330, .55, hat=['kopiah', None, 'tudung', 'kopiah'][i], face='happy', legs='stand') for i in range(4)) + fig(190, 420, 1, hat='tudung', arms='hips') + fig(225, 420, .78, hat='tudung', arms='fold', face='sad') + fig(60, 420, .72, hat='kopiah', face='shock') + bubble(150, 195, 'Mak je la...')),
 dict(t='Problem statement (Mak Jah)', d=4, sec='MASALAH', vis='Malam. Mak Jah duduk, bercakap ke kamera, letih tapi sayang. Tiga kad masalah muncul satu-satu.',
      cam='Medium close-up Mak Jah ke kamera, latar kabur.',
      dl=[('MAK JAH', 'risau, lembut', 'Pandai kat sekolah... tapi tak berani bercakap, semua nak Mak buat.')], txt='Pemalu · Tak yakin · Tak berdikari',
      svg=lambda: window(180, 40, True) + floor() + sofa(40, 420, 190) + fig(135, 405, 1, hat='tudung', legs='sit', arms='fold', face='sad') + card(40, 'MASALAH', '#b5531b') + info_rows(95, ['1. Pemalu depan orang', '2. Tak yakin diri', '3. Tak berdikari'])),
 dict(t='Danish: “Dulu Danish pun macam tu”', d=4, sec='PENYELESAIAN', vis='Danish (yang dah berubah lepas KKM, EP5) duduk sebelah kakak, tunjuk gambar kem dalam telefon. Callback ke episod lepas.',
      cam='Two-shot atas sofa, insert gambar kenangan kem di skrin telefon.',
      dl=[('DANISH', 'yakin, ceria', 'Kak, Danish dulu pun teruk. Lepas pergi kem tu, lain terus!'), ('AISYAH', 'ragu', 'Kem apa?')], txt='',
      svg=lambda: floor() + sofa(30, 420, 210) + fig(90, 405, legs='sit', hat='kopiah', arms='phone', face='happy', s=.72) + fig(180, 405, legs='sit', hat='tudung', arms='fold', face='sad', s=.8) + R(70, 250, 60, 44, sw=2, fill='#d7ecff', rx=6) + T(100, 277, 'KKM', 12) + bubble(110, 190, 'Lepas kem, lain terus!') + bubble(185, 235, 'Kem apa?')),
 dict(t='Raja: Kem Khalifah Muda', d=4, sec='PENYELESAIAN', vis='Raja masuk bawa poster, logo KKM meletup masuk dengan confetti. Tagline di bawah.',
      cam='Zoom masuk ke poster di tangan Raja, terus jadi logo penuh skrin.',
      dl=[('RAJA', 'mesra', 'Kem Khalifah Muda! Lelaki perempuan boleh join. Kat situ dia belajar memimpin.')], txt='Taat kepada Allah, memimpin dengan amanah',
      svg=lambda: '<rect width="270" height="480" fill="#eaf3e6"/>' + logo(120) + fig(135, 440, .8, hat='kopiah', arms='up', face='happy') + ''.join(R(30 + (i * 37) % 210, [50, 80, 250, 280, 300][i % 5] + (i * 7) % 30, 8, 8, sw=0, fill=['#d9a21b', '#1f6a3a', '#b5531b'][i % 3], rx=1) for i in range(14))),
 dict(t='Asas Kepimpinan', d=3, sec='PENYELESAIAN', vis='Aisyah berdiri depan kumpulan, mula-mula gugup, kemudian bercakap guna mikrofon. Kawan-kawan tepuk tangan.',
      cam='Low angle, kamera naik perlahan ikut keyakinan dia.',
      dl=[('RAJA (VO)', 'upbeat', 'Belajar bercakap depan orang,')], txt='ASAS KEPIMPINAN',
      svg=lambda: card(20, 'ASAS KEPIMPINAN') + floor(430) + mic(75, 320) + fig(110, 420, .85, hat='tudung', arms='point', face='happy') + ''.join(fig(160 + i * 35, 425, .55, hat='tudung' if i != 1 else None, arms='up', face='happy') for i in range(3))),
 dict(t='Latihan Dalam Kumpulan', d=3, sec='PENYELESAIAN', vis='Kumpulan perempuan bina khemah sendiri. Aisyah beri arahan, pegang tiang.',
      cam='Time-lapse khemah naik, tutup dengan semua high-five.',
      dl=[('RAJA (VO)', 'upbeat', 'buat kerja sendiri sama-sama team,')], txt='LATIHAN DALAM KUMPULAN',
      svg=lambda: card(20, 'LATIHAN DALAM KUMPULAN', size=15) + floor() + L((60, 420), (135, 300), (210, 420), w=3, fill='#f3d9a6', close=True) + L((135, 300), (135, 420), w=2) + ''.join(fig(35 + i * 200, 420, .7, hat='tudung', arms='up', face='happy') for i in range(2)) + fig(135, 430, .65, hat='tudung', arms='point', face='happy')),
 dict(t='Asas Solat', d=3, sec='PENYELESAIAN', vis='Saf perempuan di surau. Aisyah jadi imam untuk kumpulan perempuan, tegak dan yakin.',
      cam='Wide simetri dari belakang saf, crane up perlahan.',
      dl=[('RAJA (VO)', 'upbeat', 'jadi imam kawan-kawan,')], txt='ASAS SOLAT',
      svg=lambda: card(20, 'ASAS SOLAT') + L((20, 120), (135, 75), (250, 120), w=3) + R(40, 120, 190, 300, sw=2.5, fill='#f6f1e4', rx=0) + fig(135, 290, .78, hat='tudung', arms='fold') + ''.join(fig(70 + i * 44, 410, .66, hat='tudung', arms='fold') for i in range(4)) + floor()),
 dict(t='Tadabbur Alam', d=3, sec='PENYELESAIAN', vis='Jalan hutan Al-Hijrah. Aisyah pimpin kawan seberang anak sungai, tunjuk jalan.',
      cam='Drone rendah dari belakang, pusing ke depan muka.',
      dl=[('RAJA (VO)', 'upbeat', 'dan kenal ciptaan Allah.')], txt='TADABBUR ALAM',
      svg=lambda: card(20, 'TADABBUR ALAM') + tree(45, 360, 1.2) + tree(230, 350, 1.0) + L((0, 400), (90, 385), (180, 405), (270, 390), w=8, c='#9fd0ef') + fig(110, 440, .72, hat='tudung', arms='point', face='happy') + fig(160, 445, .6, hat='tudung', face='happy') + fig(200, 448, .6, face='happy')),
 dict(t='Info kem', d=5, sec='PENYELESAIAN', vis='Raja dan Mak Jah, kad info pop masuk satu-satu ikut dialog.',
      cam='Medium two-shot, kad info muncul ikut dialog.',
      dl=[('MAK JAH', 'lega', 'Makan, tidur, semua dah sedia?'), ('RAJA', 'yakin', 'Tiga hari dua malam. Umur 10 hingga 16, RM280 je.')], txt='',
      svg=lambda: info_rows(40, ['25–27 Dis 2026 (Jumaat–Ahad)', 'Penginapan 3H2M', 'Makan disediakan', '10–16 tahun, lelaki & perempuan', 'Yuran RM280']) + floor() + fig(80, 420, .95, hat='tudung', arms='fold', face='happy') + fig(190, 420, .9, hat='kopiah', arms='point', face='happy')),
 dict(t='Selepas kem: kenduri lagi', d=5, sec='PENYELESAIAN', vis='Cermin babak 3. Kenduri lagi. Sebelum Tok Wan sempat minta, Aisyah sendiri angkat tangan dan baca doa makan dengan yakin. Mak Jah sebak, Ameng ternganga.',
      cam='Sama sudut babak 3, tapi kali ini push-in perlahan dengan muzik naik.',
      dl=[('AISYAH', 'yakin', 'Biar Aisyah baca doa.'), ('AMENG', 'terkejut', 'Eh... ni Aisyah ke?')], txt='',
      svg=lambda: floor() + table(20, 420, 230) + plates(45, 368, 5) + ''.join(fig(40 + i * 45, 330, .55, hat=['kopiah', None, 'tudung', 'kopiah'][i], face='happy') for i in range(4)) + fig(150, 420, .8, hat='tudung', arms='up', face='happy') + fig(215, 420, 1, hat='tudung', arms='fold', face='happy') + heart(215, 270) + fig(60, 420, .95, hat='cap', face='shock') + bubble(150, 195, 'Biar Aisyah baca doa!') + bubble(80, 245, 'Ni Aisyah ke?')),
 dict(t='CTA', d=6, sec='CTA', vis='Aisyah, Danish, Ameng dan Raja depan banner KKM di Perkampungan Al-Hijrah. Nombor WhatsApp besar, kad tarikh dan “Terhad 130”.',
      cam='Pull back + naik, nampak Perkampungan Al-Hijrah.',
      dl=[('AISYAH', 'yakin, ke kamera', 'Cuti ni, jom jadi Khalifah Muda!'), ('RAJA', 'mesra', 'Terhad 130 orang. WhatsApp 018-276 7116.')], txt='25–27 Dis 2026 · WhatsApp 018-276 7116 · Perkampungan Al-Hijrah, Lenggeng',
      svg=lambda: logo(30) + R(30, 140, 210, 50, sw=0, fill='#25b25a', rx=10) + T(135, 172, 'WhatsApp 018-276 7116', 15, c='#fff') + T(135, 214, 'Terhad 130 peserta!', 15, c='#b5531b') + floor() + fig(50, 420, .9, hat='cap', arms='wave', face='happy') + fig(105, 420, .8, hat='tudung', arms='up', face='happy') + fig(160, 420, .72, hat='kopiah', arms='up', face='happy') + fig(220, 420, .9, hat='kopiah', arms='wave', face='happy')),
]

def card_html(i, p, t0):
    m, s = divmod(int(t0), 60)
    dl = ''.join(f'<p class="dl"><b>{E(w)}</b> <i>[{E(tag)}]</i> {E(x)}</p>' for w, tag, x in p['dl'])
    txt = f'<p class="sfx"><b>Teks skrin:</b> {E(p["txt"])}</p>' if p['txt'] else ''
    svg = f'<svg viewBox="0 0 270 480" role="img" aria-label="Lakaran babak {i}"><rect width="270" height="480" fill="#fffdf7"/>{p["svg"]()}</svg>'
    return (f'<article class="{p["sec"].lower()}"><div class="sk">{svg}</div><div class="tx"><p class="sec">{p["sec"]}</p><h2><span>{i}</span>{E(p["t"])}</h2>'
            f'<p class="tm">{m}:{s:02d} · {p["d"]}s</p><p><b>Visual:</b> {E(p["vis"])}</p><p class="cam"><b>Kamera:</b> {E(p["cam"])}</p>{dl}{txt}</div></article>')
cards = []; t = 0
for i, p in enumerate(P, 1): cards.append(card_html(i, p, t)); t += p['d']
style = _src.split('<style>')[1].split('</style>')[0].replace('{{', '{').replace('}}', '}')
page = f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Storyboard Promo KKM 2: Aisyah Tak Berani?</title>
<meta name="claude:search" content="Storyboard lakaran 13 babak untuk video animasi pendek kedua yang mempromosi kem kepimpinan remaja. Format masalah ke penyelesaian: remaja perempuan pemalu dan tak berdikari, adiknya yang pernah ke kem mencadangkan kem, dan dia kembali yakin. Setiap babak ada lakaran, dialog Melayu santai, nota kamera dan teks skrin.">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>{style}</style></head><body>
<header><div><h1>Promo KKM 2: Aisyah Tak Berani?</h1>
<p>Storyboard draf 1, lakaran ringkas. Format <b>masalah → penyelesaian</b>, tanpa hadis. Sambungan EP5: kali ini <b>Aisyah</b> (14, kakak Danish) yang pemalu dan semua harap Mak. Danish yang dah berubah lepas kem cadangkan <b>Kem Khalifah Muda</b>. ±{t} saat.</p></div></header>
<section class="info">
<div><b>Masalah (babak 1–4)</b>Takut jadi ketua kelas, semua Mak buat, kaku depan orang masa kenduri</div>
<div><b>Penyelesaian (babak 5–12)</b>Danish kongsi pengalaman, Raja terangkan KKM, 4 aktiviti, info, Aisyah baca doa dengan yakin</div>
<div><b>CTA (babak 13)</b>25–27 Dis · Terhad 130 · WhatsApp 018-276 7116</div>
<div><b>Watak</b>Aisyah (baru, bertudung), Danish, Mak Jah, Ameng, Raja · low-poly seperti EP5</div>
</section>
<main>{"".join(cards)}</main>
</body></html>'''
open(sys.argv[1], 'w', encoding='utf-8').write(page); print('total', t)
