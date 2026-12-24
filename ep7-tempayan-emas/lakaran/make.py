# Storyboard lakaran Borak Hadis EP7: Gaduh Sebab TAK NAK Emas? (Bukhari 3472)
# Guna: python make.py <output.html>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sketch import *

SAND, STONE, GOLD, RED = '#f3dfb4', '#cfc6b8', '#f5c431', '#b0522a'

def man(x, y, s=1.0, arms='down', legs='stand', face=None, robe=True):
    """Lelaki dalam kisah: jubah + serban, orang biasa."""
    h = 120 * s; hr = 15 * s; hy = y - h + hr
    r = L((x - 6 * s, y - 88 * s), (x + 6 * s, y - 88 * s), (x + 17 * s, y - 14 * s), (x - 17 * s, y - 14 * s), fill='#d9b98c', w=2.5, close=True) if robe else ''
    turban = f'<ellipse cx="{x}" cy="{hy - hr * .92}" rx="{hr * 1.15}" ry="{hr * .55}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + L((x + hr, hy - hr * .6), (x + hr * 1.5, hy + hr * .9), w=3)
    return r + fig(x, y, s, arms=arms, legs=legs, face=face) + turban

def jar(x, y, s=1.0, glow=False):
    """Tempayan emas, (x,y) = tapak tengah."""
    o = ''.join(L((46 * math.cos(a), -42 + 46 * math.sin(a)), (58 * math.cos(a), -42 + 58 * math.sin(a)), w=2.5, c=GOLD) for a in [math.pi * k / 6 for k in range(6, 13)]) if glow else ''
    o += ''.join(C(a, b, 7, w=2, fill=GOLD) for a, b in ((-12, -53), (0, -57), (12, -53), (-6, -49), (7, -49)))
    o += f'<path d="M-17,-48 L17,-48 L15,-41 Q32,-20 14,0 L-14,0 Q-32,-20 -15,-41 Z" fill="#c0703d" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' + L((-22, -24), (-11, -19), (0, -24), (11, -19), (22, -24), w=2, c='#f3dfb4')
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'

def note(x, y, s=1.0, rot=-8):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + R(-22, -12, 44, 24, sw=2, fill='#7fd1b0', rx=2) + T(0, 5, 'RM50', 12) + '</g>'

def land(y=400):
    return ('<rect width="270" height="480" fill="#fdf3dc"/>' + L((0, y - 30), (70, y - 75), (150, y - 35), (215, y - 65), (270, y - 40), (270, y), (0, y), fill='#d9cf96', w=2, c='#a59a5e')
            + f'<rect y="{y}" width="270" height="{480 - y}" fill="{SAND}"/>' + L((0, y), (270, y), w=2, c='#b9985c'))

def house(x, y, w=80, h=70):
    return R(x, y - h, w, h, sw=2.5, fill='#e6cfa3', rx=1) + R(x + w / 2 - 11, y - 42, 22, 42, sw=2, fill='#8a5f36', rx=1) + R(x - 5, y - h - 9, w + 10, 10, sw=2.5, fill='#cdb07c', rx=1)

def cafe(sign=True):
    """Kafe Kampong Kito: bumbung, papan tanda, lantai."""
    roof = L((0, 92), (0, 55), (270, 55), (270, 92), fill=RED, w=2.5, close=True) + ''.join(L((k, 55), (k, 92), w=1.5) for k in range(27, 270, 27))
    return '<rect width="270" height="480" fill="#fff6e6"/>' + roof + (R(45, 100, 180, 28, sw=2, fill='#1f6a3a') + T(135, 119, 'Kafe Kampong Kito', 14, c='#fff') if sign else '') + '<rect y="420" width="270" height="60" fill="#e3c79d"/>' + floor()

def table(x, y, w=90):
    return L((x, y - 44), (x, y), w=4) + L((x - 18, y), (x + 18, y), w=3) + R(x - w / 2, y - 52, w, 8, sw=2.5, fill='#d8b88a', rx=2)

def cup(x, y): return R(x - 7, y - 16, 14, 16, sw=2, fill='#d99a5b', rx=2) + L((x + 7, y - 12), (x + 12, y - 10), (x + 7, y - 4), w=2)
def jacket(x, y, s=1.0):
    """Jaket bundle dipakai atas badan fig."""
    return L((x - 9 * s, y - 88 * s), (x + 9 * s, y - 88 * s), (x + 13 * s, y - 48 * s), (x - 13 * s, y - 48 * s), fill='#5b7fa6', w=2.5, close=True) + L((x, y - 88 * s), (x, y - 48 * s), w=1.5)
def arrow(x0, y0, x1, y1, c=RED):
    a = math.atan2(y1 - y0, x1 - x0); h = [(x1 - 12 * math.cos(a + k), y1 - 12 * math.sin(a + k)) for k in (.6, -.6)]
    return L((x0, y0), (x1, y1), w=3.5, c=c) + L(h[0], (x1, y1), h[1], w=3.5, c=c)
def amg(x, y, s=1.0, **k): return fig(x, y, s, hat='cap', **k) + jacket(x, y, s)
def raja(x, y, s=1.0, **k): return fig(x, y, s, hat='kopiah', **k)

P = [
 dict(t='Hook: gaduh pasal emas', d=4, sec='KISAH',
      vis='Terus masuk aksi. Dua lelaki berjubah bertolak-tolak satu tempayan penuh emas. Peliknya, masing-masing menolak tempayan tu KEPADA lawan. Syiling melantun keluar.',
      cam='Handheld rapat di paras tempayan, whip pan kiri kanan ikut tolakan.',
      dl=[('PEMBELI', 'geram', 'Ambil emas kau ni!'), ('PENJUAL', 'geram', 'Tak nak! Kau punya!')], txt='GADUH SEBAB TAK NAK EMAS?',
      svg=lambda: land() + card(30, 'TAK NAK EMAS?!', RED) + man(58, 430, 1.1, arms='hold', face='shock') + man(212, 430, 1.1, arms='hold', face='shock') + jar(135, 372, 1.15) + arrow(118, 392, 92, 392) + arrow(152, 392, 178, 392) + C(100, 270, 6, w=2, fill=GOLD) + C(168, 262, 6, w=2, fill=GOLD) + bubble(80, 190, 'Ambil emas kau!') + bubble(195, 235, 'Tak nak!')),
 dict(t='RM50 dalam poket jaket', d=6, sec='SEKARANG',
      vis='Kafe Kampong Kito, Al-Hijrah. Ameng bergaya dengan jaket bundle yang dia baru beli dari Raja. Dia seluk poket, keluar RM50. Mata dia bersinar.',
      cam='Establishing pendek kafe, kemudian snap zoom ke duit di tangan Ameng.',
      dl=[('AMENG', 'teruja', 'Raja! Jaket yang aku beli dari kau ni... ada lima puluh ringgit! Rezeki aku!')], txt='',
      svg=lambda: cafe() + raja(65, 420, 1, arms='phone', face='happy') + amg(180, 420, 1.1, arms='wave', face='happy') + note(222, 262, 1.3) + ''.join(L(a, b, w=2.5, c=GOLD) for a, b in (((186, 248), (176, 241)), ((218, 236), (216, 224)), ((250, 238), (259, 230)))) + bubble(135, 185, 'RM50! Rezeki aku!')),
 dict(t='Rezeki kau, atau hak orang?', d=8, sec='SEKARANG',
      vis='Raja angkat kening, letak cawan perlahan-lahan. Ameng peluk duit tu ke dada. Raja senyum, macam ada cerita.',
      cam='Two-shot di meja. Push-in ke Raja, cawan jadi bulatan yang bertukar menjadi lubang tanah.',
      dl=[('RAJA', 'usik', 'Rezeki kau, ke duit aku tertinggal?'), ('AMENG', 'defensif', 'Alaa, jaket ni aku dah beli kan?'), ('RAJA', 'misteri', 'Dulu ada orang beli tanah... jumpa emas.')], txt='',
      svg=lambda: cafe(False) + raja(62, 420, 1.1, arms='point', face='happy') + amg(212, 420, 1.1, arms='fold', face='sad') + note(212, 345, .8) + table(135, 420, 76) + cup(120, 368) + cup(152, 368) + bubble(105, 170, 'Rezeki, ke duit aku?') + bubble(185, 225, 'Aku dah beli kan?')),
 dict(t='Beli tanah, jumpa tempayan', d=6, sec='KISAH',
      vis='Seorang lelaki mencangkul tanah yang baru dibeli. TOK! Cangkul terkena sesuatu. Dia kuis tanah, nampak tempayan penuh emas.',
      cam='Tanah dipotong rentas: kamera turun ikut mata cangkul sampai ke tempayan.',
      dl=[('RAJA (VO)', 'bercerita', 'Nabi cerita, seorang lelaki beli tanah. Sekali, dalam tanah tu... satu tempayan emas!')], txt='TOK!',
      svg=lambda: land(330) + '<rect y="330" width="270" height="150" fill="#b98a55"/>' + L((95, 330), (112, 395), (112, 440), (208, 440), (208, 395), (225, 330), fill='#8f6539', w=2.5) + jar(160, 436, 1.1, True) + man(65, 330, 1.05, arms='hold', face='shock') + L((92, 246), (140, 366), w=5, c='#8a5f36') + L((133, 368), (150, 362), (147, 378), (138, 382), fill='#8c96a0', w=2, close=True) + sun(225, 60) + T(205, 300, 'TOK!', 26, c=RED, wgt=800)),
 dict(t='“Kaya lah dia!”', d=4, sec='KISAH',
      vis='Cahaya emas memantul di muka lelaki tu. Kita sangka dia akan simpan. Tapi dia tutup tempayan, angkat, dan terus berjalan laju.',
      cam='Close-up muka dari dalam tempayan. Muzik kaya-raya, tiba-tiba berhenti.',
      dl=[('AMENG (VO)', 'teruja', 'Fuh, kaya lah dia!'), ('RAJA (VO)', 'tenang', 'Tapi dia tak simpan pun.')], txt='',
      svg=lambda: '<rect width="270" height="480" fill="#fdf3dc"/><circle cx="135" cy="400" r="230" fill="#ffe9a6" opacity=".7"/><circle cx="135" cy="420" r="150" fill="#ffdf7a" opacity=".8"/>' + man(135, 480, 2.4, arms='down', face='shock') + '<ellipse cx="135" cy="440" rx="125" ry="42" fill="#c0703d" stroke="#2b2b2b" stroke-width="3"/>' + ''.join(C(a, b, 15, w=2.5, fill=GOLD) for a, b in ((55, 432), (85, 420), (118, 414), (152, 414), (185, 420), (215, 432), (70, 446), (102, 440), (135, 438), (168, 440), (200, 446), (120, 460), (152, 460))) + bubble(135, 60, 'Kaya lah dia!')),
 dict(t='Pulangkan kepada penjual', d=5, sec='KISAH',
      vis='Dia sampai termengah-mengah di rumah penjual tanah, letak tempayan depan pintu. Penjual buka pintu, terpinga-pinga.',
      cam='Tracking laju dari sisi ikut dia berjalan, berhenti mengejut di pintu.',
      dl=[('PEMBELI', 'jujur, termengah', 'Ambil emas kau. Aku beli tanah je, bukan emas!')], txt='“AKU BELI TANAH, BUKAN EMAS”',
      svg=lambda: land(410) + house(168, 412, 96, 170) + man(216, 425, 1.0, arms='down', face='shock') + man(72, 435, 1.1, arms='point', face='happy') + jar(142, 440, .95) + ''.join(L((8, k), (34, k), w=2.5, c='#b9985c') for k in (345, 365, 385)) + bubble(118, 175, 'Aku beli tanah je,') + bubble(118, 209, 'bukan emas!')),
 dict(t='Penjual pun tak nak!', d=6, sec='KISAH',
      vis='Penjual geleng laju, tolak balik tempayan tu. Pembeli tolak semula. Kita sampai balik ke babak hook, dan sekarang kita faham kenapa.',
      cam='Statik wide, tempayan meluncur kiri, kanan, kiri. Setiap tolakan satu bunyi “sreeet”.',
      dl=[('PENJUAL', 'tegas', 'Aku jual tanah tu dengan isi dia sekali!'), ('PEMBELI', 'merayu', 'Kau lah ambil!'), ('PENJUAL', 'geram', 'Kau lah!')], txt='',
      svg=lambda: land() + man(48, 430, 1.1, arms='hold', face='sad') + man(222, 430, 1.1, arms='hold', face='shock') + ''.join(f'<g opacity="{o}">{jar(x, 438, .95)}</g>' for x, o in ((100, .3), (168, .3), (134, 1))) + arrow(118, 462, 72, 462) + arrow(150, 462, 198, 462) + bubble(165, 170, 'Jual dengan isi sekali!') + bubble(65, 225, 'Kau lah!') + bubble(205, 260, 'Kau lah!')),
 dict(t='Ameng tak boleh terima', d=4, sec='SEKARANG',
      vis='Potong ke kafe. Teh tarik tersembur dari mulut Ameng. Raja tenang lap muka. Ameng jeling RM50 di tangan dia.',
      cam='Smash cut close-up Ameng, kemudian tilt turun ke duit.',
      dl=[('AMENG', 'tak percaya', 'Kejap. Dua-dua tak nak EMAS?!'), ('RAJA', 'lembut', 'Dua-dua takut ambil hak orang.')], txt='',
      svg=lambda: cafe(False) + amg(85, 440, 1.6, arms='wave', face='shock') + note(138, 236, 1.0) + ''.join(C(x, y, r, w=1.5, fill='#d99a5b') for x, y, r in ((128, 280, 4), (142, 272, 5), (156, 284, 4), (150, 262, 3), (168, 274, 4))) + raja(218, 440, 1.25, arms='down', face='sleep') + bubble(135, 170, 'Dua-dua tak nak EMAS?!')),
 dict(t='Jumpa orang yang menghakimi', d=5, sec='KISAH',
      vis='Mereka bawa hal ni kepada seorang hakim. Hakim hanya nampak bayang dari belakang, muka tak ditunjukkan. Dua lelaki berdiri di depan dengan tempayan di tengah.',
      cam='Over-the-shoulder dari belakang hakim. Cut ke dua-dua muka masa mereka jawab.',
      dl=[('HAKIM', 'bijak, tenang', 'Kau orang ada anak?'), ('PEMBELI', 'pelik', 'Ada, anak lelaki.'), ('PENJUAL', 'pelik', 'Saya, anak perempuan.')], txt='',
      svg=lambda: land(330) + man(72, 375, .95, arms='down', face='shock') + man(198, 375, .95, arms='down', face='shock') + jar(135, 385, .85) + '<path d="M55,480 Q60,410 112,398 L112,372 Q135,340 158,372 L158,398 Q210,410 215,480 Z" fill="#3a3530"/><ellipse cx="135" cy="366" rx="33" ry="15" fill="#4b453f"/>' + bubble(135, 130, 'Kau orang ada anak?') + bubble(68, 205, 'Anak lelaki') + bubble(200, 205, 'Anak perempuan')),
 dict(t='Penyelesaian paling bijak', d=6, sec='KISAH',
      vis='Majlis nikah ringkas di atas tanah yang sama. Dua keluarga tersenyum. Emas dibahagi: untuk pengantin, dan untuk orang yang memerlukan.',
      cam='Crane naik perlahan dari tempayan ke majlis, cahaya petang. Teks sumber masuk di bawah.',
      dl=[('RAJA (VO)', 'hangat', 'Hakim kata, kahwinkan anak kau orang. Belanja emas tu untuk mereka, dan sedekah.')], txt='Riwayat al-Bukhari 3472 · Muslim 1721',
      svg=lambda: land(390) + '<circle cx="135" cy="90" r="120" fill="#ffe9a6" opacity=".6"/>' + L((18, 385), (18, 190), (252, 190), (252, 385), w=4, c='#8a5f36') + ''.join(L((k, 190), (k + 13, 208), (k + 26, 190), fill=f, w=2) for k, f in zip(range(18, 252, 26), ['#e98a7a', GOLD, '#7cc47c'] * 3)) + man(110, 415, 1.0, face='happy') + fig(162, 415, 1, hat='tudung', face='happy') + man(45, 400, .85, arms='up', face='happy') + man(228, 400, .85, arms='up', face='happy') + jar(136, 452, .7) + arrow(112, 440, 72, 440) + arrow(160, 440, 198, 440) + T(38, 446, 'nafkah', 13) + T(233, 446, 'sedekah', 13)),
 dict(t='Ameng pulangkan RM50', d=6, sec='SEKARANG',
      vis='Balik ke kafe. Ameng pandang duit tu lama-lama, lepas tu hulur pada Raja. Raja senyum, tolak balik.',
      cam='Insert dua tangan dan RM50, ulang komposisi tempayan di babak 7.',
      dl=[('AMENG', 'insaf', 'Nah. Aku beli jaket je, bukan duit.'), ('RAJA', 'usik', 'Eh, aku jual dengan isi poket sekali!')], txt='',
      svg=lambda: cafe(False) + amg(65, 420, 1.15, arms='point', face='sad') + raja(208, 420, 1.15, arms='hold', face='happy') + note(137, 325, 1.35, 0) + arrow(125, 352, 165, 352) + arrow(150, 298, 110, 298) + bubble(108, 170, 'Aku beli jaket je...') + bubble(170, 222, 'Dengan isi sekali!')),
 dict(t='Twist: Mak Nab jadi hakim', d=7, sec='SEKARANG',
      vis='“Kau lah!” “Kau lah!” Pelanggan lain pusing tengok. Mak Nab, tuan kedai, rampas RM50 tu dan tunjuk tabung masjid di kaunter. Ameng lega.',
      cam='Tolak-menolak laju, tangan Mak Nab masuk frame tiba-tiba. Freeze sekejap.',
      dl=[('MAK NAB', 'garang, kelakar', 'Dah! Bayar teh tarik ni. Baki, masuk tabung masjid!'), ('AMENG', 'lega', 'Nasib baik tak suruh kahwin...')], txt='',
      svg=lambda: cafe(False) + amg(45, 420, 1.0, arms='hold', face='shock') + raja(125, 420, 1.0, arms='hold', face='shock') + fig(205, 420, 1.2, hat='tudung', arms='wave', face='sad') + note(240, 270, 1.05) + R(185, 368, 85, 52, sw=2.5, fill='#d8b88a') + R(228, 336, 34, 32, sw=2.5, fill='#1f6a3a') + L((238, 342), (252, 342), w=3, c='#fff') + T(245, 360, 'TABUNG', 8, c='#fff') + bubble(150, 150, 'Dah! Bayar teh tarik ni.') + bubble(95, 205, 'Nasib tak suruh kahwin')),
 dict(t='CTA', d=6, sec='CTA',
      vis='Raja dan Ameng pandang kamera dengan teh tarik. Mak Nab di belakang masih jeling. Pengunjung lain makan dan berbual.',
      cam='Pull back dari meja, naik melepasi bumbung kafe, nampak Al-Hijrah.',
      dl=[('AMENG', 'ke kamera', 'Kalau kau jumpa duit dalam jaket, kau pulang tak? Komen!'), ('RAJA', 'mesra', 'Follow Borak Hadis!')], txt='PULANG ATAU SIMPAN? Komen · Follow Borak Hadis',
      svg=lambda: cafe() + card(145, 'PULANG ATAU SIMPAN?', RED) + card(192, 'Follow Borak Hadis') + fig(135, 400, .7, hat='tudung', arms='hips', face='sad') + raja(65, 430, 1.1, arms='wave', face='happy') + amg(205, 430, 1.1, arms='up', face='happy') + table(135, 440, 76) + cup(120, 388) + cup(152, 388)),
]

HERE = os.path.dirname(os.path.abspath(__file__))
def block(i, p, t0):
    dl = ''.join(f'<p class="dl"><b>{E(w)}</b> <i>[{E(g)}]</i> {E(x)}</p>' for w, g, x in p['dl'])
    txt = f'<p class="sfx"><b>Teks skrin:</b> {E(p["txt"])}</p>' if p['txt'] else ''
    return (f'<article class="{p["sec"].lower()}"><div class="sk"><svg viewBox="0 0 270 480" role="img" aria-label="Lakaran babak {i}"><rect width="270" height="480" fill="#fffdf7"/>{p["svg"]()}</svg></div>'
            f'<div class="tx"><p class="sec">{p["sec"]}</p><h2><span>{i}</span>{E(p["t"])}</h2><p class="tm">{t0 // 60}:{t0 % 60:02d} · {p["d"]}s</p>'
            f'<p><b>Visual:</b> {E(p["vis"])}</p><p class="cam"><b>Kamera:</b> {E(p["cam"])}</p>{dl}{txt}</div></article>')
t = 0; out = []
for i, p in enumerate(P, 1): out.append(block(i, p, t)); t += p['d']
page = f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Storyboard Borak Hadis EP7</title>
<meta name="claude:search" content="Storyboard lakaran {len(P)} babak untuk video animasi pendek menegak siri Borak Hadis. Kisah dua lelaki yang masing-masing menolak tempayan emas kerana takut mengambil hak orang. Setiap babak ada lakaran ringkas, dialog Melayu santai, nota kamera, tempoh dan teks skrin.">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>{open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()}</style></head><body>
<header><div><h1>Borak Hadis EP7: Gaduh Sebab TAK NAK Emas?</h1>
<p>Storyboard draf 1, lakaran ringkas. Ameng jumpa RM50 dalam jaket yang dia beli dari Raja. Raja ceritakan kisah <b>dua lelaki dan satu tempayan emas</b> yang dua-dua tak nak ambil. ±{t} saat.</p></div></header>
<section class="info">
<div><b>Mesej</b>Jujur dengan hak orang, walaupun tak ada siapa yang nampak.</div>
<div><b>Sumber</b>Sahih al-Bukhari 3472, Muslim 1721, daripada Abu Hurairah r.a. Dialog ialah olahan santai, bukan terjemahan penuh.</div>
<div><b>Watak dan lokasi</b>Raja, Ameng, Mak Nab (baru, tuan kedai), pembeli, penjual. Hakim nampak bayang sahaja. Nabi ﷺ tak digambarkan. Latar: Kafe Kampong Kito, model GLB v2.</div>
<div><b>Semak dengan ustaz</b>Olahan dialog hakim (babak 9 dan 10), dan contoh RM50 dalam jaket. Hukum barang jumpaan ada perincian sendiri.</div>
</section>
<main>{"".join(out)}</main>
</body></html>'''
open(sys.argv[1], 'w', encoding='utf-8').write(page); print(len(P), 'babak', t, 's')
