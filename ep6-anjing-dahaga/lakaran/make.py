# Storyboard lakaran Borak Hadis EP6: Bagi Anjing Minum, Dosa Diampunkan? (Bukhari 2363)
# Guna: python make.py <output.html>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sketch import *

SAND, STONE = '#f3dfb4', '#cfc6b8'

def dog(x, y, s=1.0, d=1, head='up', tongue=True, tail=True):
    """(x,y) = tapak kaki tengah. d: 1 pandang kanan, -1 kiri. head: up/down."""
    f = '#c99a62'
    o = [''.join(L((k, -26), (k, 0), w=4) for k in (-22, -14, 14, 22)),
         f'<ellipse cx="0" cy="-32" rx="30" ry="12" fill="{f}" stroke="{INK}" stroke-width="2.5"/>',
         ''.join(L((k, -38), (k + 2, -27), w=1.5) for k in (-8, 0, 8))]
    if tail: o.append(L((-29, -36), (-40, -30), (-42, -20), w=3))
    hx, hy = (38, -50) if head == 'up' else (42, -14)
    o.append(L((26, -36), (hx - 4, hy), w=9, c=f))
    o.append(L((hx - 9, hy - 6), (hx - 13, hy + 8), (hx - 4, hy + 2), fill='#8a5f36', w=2))
    o.append(C(hx, hy, 10, w=2.5, fill=f) + R(hx + 6, hy - 2, 15, 9, sw=2.5, fill=f) + C(hx + 20, hy, 2, fill=INK, w=1) + C(hx + 1, hy - 3, 1.5, fill=INK, w=1))
    if tongue: o.append(f'<path d="M{hx + 12},{hy + 7} q-1,12 4,12 q5,0 3,-12 Z" fill="#e8798a" stroke="{INK}" stroke-width="1.5"/>')
    return f'<g transform="translate({x},{y}) scale({s * d},{s})">{"".join(o)}</g>'

def goat(x, y, s=1.0, d=1):
    o = (''.join(L((k, -22), (k, 0), w=3.5) for k in (-18, -10, 10, 18)) + f'<ellipse cx="0" cy="-30" rx="26" ry="14" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
         + L((20, -36), (30, -50), w=9, c='#fff') + L((16, -40), (25, -54), w=2) + C(33, -52, 9, w=2.5, fill='#fff') + R(37, -53, 12, 8, sw=2, fill='#fff')
         + L((30, -60), (24, -72), w=3) + L((35, -60), (32, -73), w=3) + L((42, -45), (40, -36), w=2) + C(35, -54, 1.5, w=1, fill=INK) + L((-25, -34), (-33, -42), w=3))
    return f'<g transform="translate({x},{y}) scale({s * d},{s})">{o}</g>'

def man(x, y, s=1.0, arms='down', legs='stand', face=None, robe=True):
    """Lelaki dalam kisah: jubah + serban, orang biasa."""
    h = 120 * s; hr = 15 * s; hy = y - h + hr
    r = L((x - 6 * s, y - 88 * s), (x + 6 * s, y - 88 * s), (x + 17 * s, y - 14 * s), (x - 17 * s, y - 14 * s), fill='#d9b98c', w=2.5, close=True) if robe else ''
    turban = f'<ellipse cx="{x}" cy="{hy - hr * .7}" rx="{hr * 1.15}" ry="{hr * .55}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + L((x + hr, hy - hr * .6), (x + hr * 1.5, hy + hr * .9), w=3)
    return r + fig(x, y, s, arms=arms, legs=legs, face=face) + turban

def khuff(x, y, s=1.0, water=False):
    o = L((-8, -26), (8, -26), (9, -6), (24, -3), (24, 5), (-8, 5), fill='#8a5a36', w=2.5, close=True)
    if water: o += L((-7, -26), (7, -26), w=4, c='#5bb4e5') + ''.join(L((k, 9), (k - 1, 15), w=2.5, c='#5bb4e5') for k in (-4, 8, 18))
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'

def desert(y=400, hill=True):
    return ('<rect width="270" height="480" fill="#fdf3dc"/>' + (L((0, y - 30), (70, y - 75), (150, y - 35), (215, y - 65), (270, y - 40), (270, y), (0, y), fill='#ecd09a', w=2, c='#b9985c') if hill else '')
            + f'<rect y="{y}" width="270" height="{480 - y}" fill="{SAND}"/>' + L((0, y), (270, y), w=2, c='#b9985c'))

def shaft(top=150, bottom=440, x0=85, x1=185, water=400):
    """Telaga dipotong rentas."""
    rows = ''.join(L((x, y), (x, y + 18), w=1.5, c='#8d8376') for i, y in enumerate(range(top, bottom, 18)) for x in ((x0 - 9,) if i % 2 else (x1 + 9,)))
    return (f'<rect width="270" height="{top}" fill="#fdf3dc"/><rect y="{top}" width="270" height="{480 - top}" fill="#d9b67a"/>'
            + R(x0 - 18, top - 22, x1 - x0 + 36, bottom - top + 22, sw=2.5, fill=STONE, rx=2) + R(x0, top - 24, x1 - x0, bottom - top + 24, sw=2, fill='#4c4a50', rx=0) + rows
            + f'<rect x="{x0 + 1}" y="{water}" width="{x1 - x0 - 2}" height="{bottom - water}" fill="#5bb4e5"/>' + L((x0 + 8, water + 8), (x0 + 28, water + 8), w=2, c='#fff') + L((x1 - 34, water + 14), (x1 - 14, water + 14), w=2, c='#fff'))

def gate(): return R(178, 250, 14, 170, sw=2.5, fill='#b98a57', rx=1) + R(250, 250, 14, 170, sw=2.5, fill='#b98a57', rx=1) + R(168, 225, 104, 32, sw=2.5, fill='#1f6a3a') + T(220, 246, 'AL-HIJRAH', 14, c='#fff')
def bowl(x, y): return L((x - 20, y - 12), (x + 20, y - 12), (x + 14, y), (x - 14, y), fill='#e25b4a', w=2.5, close=True) + L((x - 17, y - 12), (x + 17, y - 12), w=4, c='#5bb4e5')
def bucket(x, y, full=False): return L((x - 17, y - 30), (x + 17, y - 30), (x + 13, y), (x - 13, y), fill='#8fb6d8', w=2.5, close=True) + (L((x - 15, y - 28), (x + 15, y - 28), w=5, c='#2f8fd0') if full else '')
def bottle(x, y): return R(x - 5, y - 24, 10, 24, sw=2, fill='#bfe6fa', rx=3) + R(x - 3, y - 30, 6, 6, sw=2, fill='#2f8fd0', rx=1)
def fence(y=420): return ''.join(R(x, y - 60, 7, 60, sw=2, fill='#d8b88a', rx=1) for x in range(8, 270, 42)) + L((0, y - 48), (270, y - 48), w=5, c='#b98a57') + L((0, y - 24), (270, y - 24), w=5, c='#b98a57')
def sweat(x, y): return ''.join(L((x + a, y + b), (x + a - 2, y + b + 7), w=2.5, c='#5bb4e5') for a, b in ((-24, 0), (24, 4), (-28, 14)))

P = [
 dict(t='Hook: “Syuh! Pergi sana!”', d=3, sec='SEKARANG',
      vis='Tengah hari terik di tepi jalan, depan pintu gerbang Al-Hijrah. Seekor anjing kurus terjelir lidah, merenung botol air di tangan Ameng. Ameng kibas tangan nak halau.',
      cam='Low angle dari paras anjing, botol air besar di depan. Whip pan ke muka Ameng.',
      dl=[('AMENG', 'cemas', 'Syuh! Syuh! Pergi sana!')], txt='',
      svg=lambda: sun(50, 60) + gate() + floor() + dog(75, 420, 1.0) + fig(185, 420, 1, hat='cap', arms='up', face='shock') + bottle(210, 312) + bubble(150, 190, 'Syuh! Pergi sana!')),
 dict(t='Raja tahan Ameng', d=5, sec='SEKARANG',
      vis='Raja sampai, pegang bahu Ameng. Anjing duduk termengah-mengah di belakang mereka. Ameng ternganga, tak percaya.',
      cam='Two-shot, push-in laju ke muka Ameng masa dia terkejut. Potong terus ke padang pasir.',
      dl=[('RAJA', 'tenang, misteri', 'Eh Meng, jangan! Ada orang, dosa dia diampunkan... sebab seekor anjing.'), ('AMENG', 'terkejut', 'Hah? Anjing?!')], txt='DOSA DIAMPUNKAN SEBAB ANJING?',
      svg=lambda: card(30, 'DOSA DIAMPUNKAN?', '#b0522a') + floor() + fig(80, 420, 1, hat='kopiah', arms='point', face='happy') + fig(150, 420, 1, hat='cap', arms='down', face='shock') + bottle(133, 366) + dog(228, 420, .75, d=-1) + bubble(110, 200, 'Sebab seekor anjing...') + bubble(180, 250, 'Hah? Anjing?!')),
 dict(t='Lelaki yang dahaga', d=6, sec='KISAH',
      vis='Padang pasir terik. Seorang lelaki berjubah berjalan terhuyung-hayang. Dia nampak telaga, turun ke dalam, dan minum dengan lega.',
      cam='Wide, haba beralun. Match cut ke dalam telaga: kamera turun ikut dia sampai ke air.',
      dl=[('RAJA (VO)', 'bercerita', 'Nabi cerita, ada seorang lelaki tengah berjalan. Dahaga sangat. Jumpa telaga, dia turun, terus minum.')], txt='',
      svg=lambda: desert(390) + sun(215, 60) + man(75, 420, 1, legs='walk', arms='down', face='sad') + sweat(75, 312) + R(165, 385, 80, 38, sw=2.5, fill=STONE) + f'<ellipse cx="205" cy="385" rx="40" ry="10" fill="#4c4a50" stroke="{INK}" stroke-width="2.5"/>' + L((110, 355), (150, 355), w=3, c='#b0522a') + L((142, 348), (150, 355), (142, 362), w=3, c='#b0522a')),
 dict(t='Seekor anjing jilat tanah', d=5, sec='KISAH',
      vis='Lelaki tu keluar dari telaga. Di tepi, seekor anjing termengah-mengah, menjilat tanah yang basah sebab terlalu haus.',
      cam='Kamera di paras tanah, lidah anjing dan tanah lembap jelas di depan, lelaki kabur di belakang.',
      dl=[('RAJA (VO)', 'sayu', 'Naik je, dia nampak seekor anjing. Haus sangat, sampai jilat tanah basah.')], txt='',
      svg=lambda: desert(360) + R(20, 325, 90, 45, sw=2.5, fill=STONE) + f'<ellipse cx="65" cy="325" rx="45" ry="10" fill="#4c4a50" stroke="{INK}" stroke-width="2.5"/>' + man(130, 372, .75, face='shock') + '<ellipse cx="222" cy="446" rx="38" ry="10" fill="#a8834a"/>' + dog(140, 445, 1.45, head='down')),
 dict(t='“Dia haus macam aku tadi”', d=4, sec='KISAH',
      vis='Muka lelaki tu berubah, daripada lega kepada kesian. Dalam gelembung fikiran, dia teringat diri sendiri yang kehausan tadi.',
      cam='Close-up muka, push-in perlahan. Muzik jatuh, tinggal bunyi angin.',
      dl=[('RAJA (VO)', 'lembut', 'Dia kata, “Anjing ni haus, macam aku tadi.”')], txt='',
      svg=lambda: desert(420, False) + man(95, 560, 2.3, face='sad') + ''.join(C(x, y, r, w=2, fill='#fff') for x, y, r in ((150, 262, 5), (165, 240, 8))) + f'<ellipse cx="185" cy="150" rx="72" ry="74" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + man(150, 200, .72, face='sad') + dog(200, 200, .7) + T(185, 105, 'sama haus', 14)),
 dict(t='Turun balik ke telaga', d=4, sec='KISAH',
      vis='Tanpa fikir panjang, dia turun semula, tanggalkan kasut kulit dan isi dengan air sampai penuh.',
      cam='Telaga dipotong rentas. Kamera jatuh laju ikut dia ke bawah, insert kasut masuk air.',
      dl=[('RAJA (VO)', 'laju, semangat', 'Dia turun balik! Tanggal kasut, isi air.')], txt='',
      svg=lambda: shaft() + dog(42, 126, .7) + man(120, 418, .95, arms='hold', face='happy') + khuff(158, 392, 1.1, True) + L((215, 200), (215, 300), w=3, c='#b0522a') + L((207, 290), (215, 300), (223, 290), w=3, c='#b0522a')),
 dict(t='Gigit kasut, panjat naik', d=4, sec='KISAH',
      vis='Dua tangan kena panjat, jadi kasut penuh air digigit dengan mulut. Air menitis. Anjing menjenguk dari atas.',
      cam='Dari atas telaga pandang ke bawah, tangan lelaki naik menuju kamera.',
      dl=[('RAJA (VO)', 'kagum', 'Kasut tu dia gigit, lepas tu panjat naik!'), ('AMENG (VO)', 'geli hati', 'Gigit kasut?!')], txt='GIGIT KASUT!',
      svg=lambda: shaft() + dog(42, 126, .7, head='down') + man(135, 335, 1, arms='up', legs='walk', face=None) + C(129, 226, 1.5, fill=INK) + C(141, 226, 1.5, fill=INK) + khuff(136, 262, 1.0, True) + L((215, 300), (215, 200), w=3, c='#b0522a') + L((207, 210), (215, 200), (223, 210), w=3, c='#b0522a') + card(425, 'GIGIT KASUT!', '#b0522a')),
 dict(t='Anjing minum, dosa diampunkan', d=6, sec='KISAH',
      vis='Lelaki tu tunduk, hulur kasut. Anjing minum sampai puas, ekor bergoyang. Cahaya lembut memenuhi skrin.',
      cam='Orbit perlahan keliling dua-dua, kemudian naik ke langit yang makin cerah.',
      dl=[('RAJA (VO)', 'perlahan, sebak', 'Anjing tu minum sampai puas. Allah terima amalan dia... dan ampunkan dosa dia.')], txt='Riwayat al-Bukhari 2363 · Muslim 2244',
      svg=lambda: desert(390) + '<circle cx="135" cy="70" r="150" fill="#ffe9a6" opacity=".45"/><circle cx="135" cy="70" r="85" fill="#fff6d2" opacity=".9"/>' + dog(72, 420, 1.1, head='down', tongue=False) + khuff(148, 440, 1.2) + L((141, 409), (155, 409), w=4, c='#5bb4e5') + man(195, 435, 1.05, arms='hold', face='happy')),
 dict(t='Ameng tanya soalan semua orang', d=7, sec='SEKARANG',
      vis='Balik ke tepi jalan. Ameng garu kepala, pandang anjing tu dari jauh. Raja senyum dan jawab ringkas.',
      cam='Shot-reverse-shot laju, setiap ayat satu potongan.',
      dl=[('AMENG', 'keliru', 'Tapi... anjing kan kita tak boleh sentuh sembarangan?'), ('RAJA', 'mesra', 'Hukum sentuh, bab lain. Kesian kat dia, tetap berpahala.')], txt='',
      svg=lambda: sun(225, 50) + floor() + dog(45, 420, .7) + fig(125, 420, 1, hat='cap', arms='hips', face='sad') + fig(215, 420, 1, hat='kopiah', arms='wave', face='happy') + bubble(120, 180, 'Tapi... anjing kan?') + bubble(165, 235, 'Kesian, tetap berpahala')),
 dict(t='Sabda Nabi ﷺ', d=7, sec='SEKARANG',
      vis='Raja bercakap terus pada Ameng. Teks hadis naik di atas mereka, ikon anjing, kambing dan burung timbul satu-satu.',
      cam='Medium close-up Raja, push-in sangat perlahan. Teks Arab masuk ikut suara.',
      dl=[('RAJA', 'yakin', 'Sahabat tanya, buat baik kat haiwan pun dapat pahala? Nabi jawab: pada setiap yang bernyawa, ada pahala.')], txt='“Pada setiap yang bernyawa ada pahala.” · al-Bukhari 2363',
      svg=lambda: R(16, 30, 238, 120, sw=0, fill='#1f6a3a', rx=14) + '<text x="135" y="82" font-size="27" text-anchor="middle" fill="#ffd84a" direction="rtl" font-family="Amiri,serif">فِي كُلِّ كَبِدٍ رَطْبَةٍ أَجْرٌ</text>' + T(135, 115, 'Pada setiap yang bernyawa', 14, c='#fff') + T(135, 134, 'ada pahala', 14, c='#fff') + dog(55, 225, .65) + goat(135, 225, .75) + L((192, 212), (180, 204), (182, 218), fill='#5bb4e5', w=2) + '<ellipse cx="208" cy="208" rx="18" ry="11" fill="#5bb4e5" stroke="#2b2b2b" stroke-width="2.5"/>' + C(226, 198, 8, w=2.5, fill='#5bb4e5') + L((233, 196), (241, 199), (233, 202), fill='#ffd84a', w=2) + C(228, 196, 1.5, w=1, fill=INK) + L((202, 206), (212, 214), (216, 205), w=2) + L((205, 219), (205, 226), w=2) + L((212, 219), (212, 226), w=2) + floor() + fig(90, 420, 1.1, hat='kopiah', arms='point', face='happy') + fig(200, 420, 1.05, hat='cap', arms='fold', face='happy')),
 dict(t='Ameng letak air', d=4, sec='SEKARANG',
      vis='Ameng tuang botol airnya ke dalam bekas, letak di bawah pokok, dan undur beberapa langkah. Anjing tadi datang minum. Ameng senyum.',
      cam='Cermin babak 1: sudut rendah yang sama, tapi kali ini bekas air di depan.',
      dl=[('AMENG', 'lembut', 'Nah, minum. Haus kan?')], txt='',
      svg=lambda: tree(50, 420, 1.6) + floor() + dog(75, 440, 1.05, head='down', tongue=False) + bowl(135, 445) + fig(215, 420, 1, hat='cap', arms='wave', face='happy') + bubble(190, 230, 'Nah, minum.')),
 dict(t='Twist: semua haus!', d=5, sec='SEKARANG',
      vis='Di kandang Al-Hijrah, Ameng bersemangat isi satu baldi air. Serentak semua kambing meluru ke arah dia, cap pun kena gigit. Raja ketawa di luar pagar.',
      cam='Wide statik, kambing masuk frame dari semua arah. Zoom lawak ke muka Ameng.',
      dl=[('AMENG', 'panik, kelakar', 'Woi, beratur! Sorang-sorang!'), ('RAJA', 'ketawa', 'Banyak pahala kau hari ni, Meng!')], txt='',
      svg=lambda: fig(242, 385, .85, hat='kopiah', arms='up', face='happy') + fence(400) + floor(440) + fig(135, 435, 1, hat='cap', arms='up', face='shock') + bucket(135, 455, True) + goat(50, 445, .95) + goat(222, 445, .95, d=-1) + goat(75, 390, .8) + goat(200, 390, .8, d=-1) + bubble(110, 215, 'Woi, beratur!')),
 dict(t='CTA', d=5, sec='CTA',
      vis='Raja dan Ameng (cap herot, basah kuyup) di tepi kandang, kambing masih kunyah hujung hoodie Ameng. Pengunjung beri makan haiwan di belakang.',
      cam='Pull back dan naik, nampak zoo mini dan Perkampungan Al-Hijrah.',
      dl=[('RAJA', 'mesra, ke kamera', 'Hari ni, siapa kau dah tolong? Follow Borak Hadis!'), ('AMENG', 'ceria', 'Jumpa kitorang kat Al-Hijrah!')], txt='Follow Borak Hadis · Perkampungan Al-Hijrah, buka 9 pagi – 6 petang',
      svg=lambda: card(30, 'Follow Borak Hadis') + card(80, 'Al-Hijrah · 9 pagi – 6 petang', '#d9a21b', '#2b2b2b', size=15) + fence(400) + floor() + fig(75, 430, 1.05, hat='kopiah', arms='wave', face='happy') + fig(155, 430, 1.05, hat='cap', arms='up', face='happy') + goat(222, 430, .95, d=-1)),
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
<title>Storyboard Borak Hadis EP6</title>
<meta name="claude:search" content="Storyboard lakaran {len(P)} babak untuk video animasi pendek menegak siri Borak Hadis. Kisah lelaki yang memberi minum anjing kehausan. Setiap babak ada lakaran ringkas, dialog Melayu santai, nota kamera, tempoh dan teks skrin.">
<link href="https://fonts.googleapis.com/css2?family=Amiri&family=Baloo+2:wght@600;800&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>{open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()}</style></head><body>
<header><div><h1>Borak Hadis EP6: Bagi Anjing Minum, Dosa Diampunkan?</h1>
<p>Storyboard draf 1, lakaran ringkas. Ameng nak halau anjing yang kehausan. Raja ceritakan kisah <b>lelaki, telaga dan kasut penuh air</b>. Laju, ±{t} saat.</p></div></header>
<section class="info">
<div><b>Mesej</b>Belas pada mana-mana makhluk ada pahala. Mula dengan benda kecil: seteguk air.</div>
<div><b>Sumber</b>Sahih al-Bukhari 2363, Muslim 2244, daripada Abu Hurairah r.a. Dialog ialah olahan santai, bukan terjemahan penuh.</div>
<div><b>Watak</b>Raja, Ameng, lelaki dalam kisah (orang biasa, berjubah), anjing, kambing Al-Hijrah. Nabi ﷺ tak digambarkan.</div>
<div><b>Semak dengan ustaz</b>Jawapan Raja di babak 9 tentang sentuh anjing, dan terjemahan di babak 10.</div>
</section>
<main>{"".join(out)}</main>
</body></html>'''
open(sys.argv[1], 'w', encoding='utf-8').write(page); print(len(P), 'babak', t, 's')
