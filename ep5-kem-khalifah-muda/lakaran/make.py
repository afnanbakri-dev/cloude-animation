# Storyboard lakaran EP5 draf 2 (masalah -> penyelesaian). Lakaran SVG ringkas, satu fail HTML.
# Guna: python make.py <output.html>
import sys, html, math
E = html.escape
INK = '#2b2b2b'

def L(*pts, w=3, c=INK, fill='none', close=False):
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + (' Z' if close else '')
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x, y, r, w=3, fill='none', c=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{fill}"/>'
def T(x, y, s, size=16, anchor='middle', c=INK, wgt=700):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" font-weight="{wgt}">{E(s)}</text>'
def R(x, y, w, h, sw=3, fill='none', rx=4, c=INK): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" stroke="{c}" stroke-width="{sw}" fill="{fill}"/>'

def fig(x, y, s=1.0, hat=None, arms='down', legs='stand', face=None, label=None, tag=None):
    """Orang lidi: (x,y) = tapak kaki. hat: cap/kopiah/tudung. arms: down/up/wave/phone/point/hold/hips/fold."""
    h = 120 * s; hr = 15 * s; top = y - h; hy = top + hr; neck = hy + hr; hip = y - 50 * s
    o = [C(x, hy, hr, fill='#fff')]
    if hat == 'cap': o.append(L((x - hr, hy - 4 * s), (x - hr * .7, hy - hr), (x + hr * .7, hy - hr), (x + hr, hy - 4 * s), (x + hr * 1.6, hy - 4 * s), fill='#555'))
    if hat == 'kopiah': o.append(R(x - hr * .85, hy - hr * 1.35, hr * 1.7, hr * .7, sw=2.5, fill='#fff'))
    if hat == 'tudung': o.append(L((x - hr * 1.1, hy + hr * 1.5), (x - hr * 1.15, hy - hr * .3), (x, hy - hr * 1.2), (x + hr * 1.15, hy - hr * .3), (x + hr * 1.1, hy + hr * 1.5), fill='#ddd', w=2.5)); o.append(C(x, hy + 1, hr * .72, w=2, fill='#fff'))
    if face == 'happy': o.append(L((x - 6 * s, hy + 4 * s), (x, hy + 8 * s), (x + 6 * s, hy + 4 * s), w=2))
    elif face == 'sad': o.append(L((x - 6 * s, hy + 8 * s), (x, hy + 4 * s), (x + 6 * s, hy + 8 * s), w=2))
    elif face == 'shock': o.append(C(x, hy + 6 * s, 3.5 * s, w=2))
    elif face == 'sleep': o.append(L((x - 7 * s, hy - 1), (x - 2 * s, hy - 1), w=2) + L((x + 2 * s, hy - 1), (x + 7 * s, hy - 1), w=2))
    if face and face != 'sleep': o.append(C(x - 5 * s, hy - 2 * s, 1.5, w=2, fill=INK) + C(x + 5 * s, hy - 2 * s, 1.5, w=2, fill=INK))
    o.append(L((x, neck), (x, hip), w=3.5))
    sh = neck + 10 * s; a = 34 * s
    A = {'down': [(-a * .5, a), (a * .5, a)], 'up': [(-a * .7, -a), (a * .7, -a)], 'wave': [(-a * .5, a), (a * .6, -a)],
         'phone': [(-a * .2, a * .55), (a * .2, a * .55)], 'point': [(-a * .5, a), (a * 1.1, -a * .1)], 'hold': [(-a * .9, a * .1), (a * .9, a * .1)],
         'hips': [(-a * .6, a * .5), (a * .6, a * .5)], 'fold': [(-a * .1, a * .35), (a * .1, a * .35)], 'flag': [(-a * .5, a), (a * .6, -a * .6)]}[arms]
    for dx, dy in A:
        mid = (x + dx * .5 + (8 * s if arms in ('hips', 'fold') else 0) * (1 if dx > 0 else -1), sh + dy * .45 + (10 * s if arms in ('hips', 'phone', 'fold') else 0))
        o.append(L((x, sh), mid, (x + dx, sh + dy), w=3))
    if arms == 'phone': o.append(R(x - 7 * s, sh + a * .3, 14 * s, 20 * s, sw=2, fill='#9fd8ff'))
    if arms == 'flag':
        px, py = x + a * .6, sh - a * .6
        o.append(L((px, py + 40 * s), (px, py - 50 * s), w=2.5) + L((px, py - 50 * s), (px + 34 * s, py - 40 * s), (px, py - 28 * s), fill='#7cc47c', w=2))
    lg = 26 * s
    if legs == 'stand': o.append(L((x - lg * .5, y), (x, hip), (x + lg * .5, y), w=3.5))
    elif legs == 'walk': o.append(L((x - lg * .8, y), (x, hip), (x + lg * .7, y - 4), w=3.5))
    elif legs == 'sit': o.append(L((x - lg, hip), (x, hip), w=3.5) + L((x - lg, hip), (x - lg, y), w=3.5) + L((x + 4, hip), (x + lg * .8, hip + 2), (x + lg * .8, y), w=3.5))
    if label: o.append(T(x, y + 18, label, 12, wgt=400))
    if tag: o.append(R(x - 13 * s, sh + 8 * s, 26 * s, 12 * s, sw=1.5, fill='#ffe066', rx=2))
    return ''.join(o)

def bubble(x, y, s, w=None, up=False):
    w = w or max(70, len(s) * 7.2 + 20)
    return (f'<rect x="{x - w / 2:.0f}" y="{y - 16}" width="{w:.0f}" height="30" rx="14" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(x, y + 5, s, 13))
def card(y, s, bg='#1f6a3a', fg='#fff', size=17, h=40):
    return f'<rect x="14" y="{y}" width="242" height="{h}" rx="8" fill="{bg}"/>' + T(135, y + h / 2 + 6, s, size, c=fg)
def floor(y=420): return L((0, y), (270, y), w=2, c='#888')
def clock(x, y, t):
    return C(x, y, 20, w=2.5, fill='#fff') + L((x, y), (x, y - 13), w=2.5) + L((x, y), (x + 10, y + 4), w=2.5) + T(x, y + 38, t, 13)
def sofa(x, y, w=150): return R(x, y - 45, w, 45, fill='#e8ddd0', sw=2.5) + R(x - 10, y - 60, 20, 60, fill='#e8ddd0', sw=2.5) + R(x + w - 10, y - 60, 20, 60, fill='#e8ddd0', sw=2.5)
def tree(x, y, s=1): return L((x, y), (x, y - 70 * s), w=4) + C(x, y - 90 * s, 32 * s, fill='#cfe8c4', w=2.5)
def sun(x, y): return C(x, y, 18, fill='#ffe9a6', w=2) + ''.join(L((x + 26 * math.cos(a), y + 26 * math.sin(a)), (x + 34 * math.cos(a), y + 34 * math.sin(a)), w=2) for a in [i * math.pi / 4 for i in range(8)])
def moon(x, y): return C(x, y, 16, fill='#f3f0d0', w=2)
def window(x, y, night=False): return R(x, y, 70, 60, sw=2.5, fill='#2a3550' if night else '#d7ecff') + L((x + 35, y), (x + 35, y + 60), w=2) + (moon(x + 18, y + 18).replace('r="16"', 'r="8"') if night else '')
def logo(y):
    return (f'<rect x="30" y="{y}" width="210" height="96" rx="20" fill="#1f6a3a" stroke="#d9a21b" stroke-width="5"/>' +
            T(135, y + 32, 'Kem', 20, c='#fff') + T(135, y + 62, 'Khalifah Muda', 26, c='#ffd84a') + T(135, y + 84, 'Taat kepada Allah, memimpin dengan amanah', 9.5, c='#fff', wgt=400))
def info_rows(y, rows):
    return ''.join(f'<rect x="20" y="{y + i * 38}" width="230" height="32" rx="8" fill="#fff" stroke="#1f6a3a" stroke-width="2"/>' + T(32, y + i * 38 + 21, r, 13.5, anchor='start') for i, r in enumerate(rows))

# Watak: Ameng (cap), Raja (kopiah), Danish adik Ameng (12 thn), Mak.
DAN = dict(s=.75)
P = [
 dict(t='Hook: pukul 2 pagi', d=3, sec='MASALAH', vis='Malam, ruang tamu gelap. Danish bongkok atas sofa, muka disinari skrin telefon. Jam tunjuk 2:00 pagi. Ameng intai dari pintu.',
      cam='Wide statik, kemudian zoom laju ke muka Danish yang bercahaya biru.',
      dl=[('AMENG', 'tak percaya', 'Danish! Dah pukul 2 pagi, tak tidur lagi?')], txt='CUTI SEKOLAH... ATAU CUTI SEMUA BENDA?',
      svg=lambda: f'<rect width="270" height="480" fill="#3a4258"/>' + window(170, 60, True) + clock(70, 90, '2:00 pagi').replace('fill="#2b2b2b" font-weight', 'fill="#fff" font-weight') + floor() + sofa(60, 420) + fig(130, 405, legs='sit', arms='phone', face='happy', **DAN) + '<circle cx="130" cy="330" r="45" fill="#9fd8ff" opacity=".25"/>' + R(222, 230, 48, 190, fill='#5a4a3a', sw=2) + fig(246, 420, .9, hat='cap', face='shock', arms='down') + bubble(150, 200, 'Dah pukul 2 pagi?!')),
 dict(t='Subuh pun liat', d=4, sec='MASALAH', vis='Pagi. Danish berselubung selimut. Ameng goyang selimut. Jam 6:10 → cut ke 11:00, Danish masih tidur.',
      cam='Top-down atas katil, jump cut jam 6:10 ke 11:00.',
      dl=[('AMENG', 'geram', 'Bangun, Subuh dah nak habis!'), ('DANISH', 'bawah selimut', 'Kejap laaa...')], txt='',
      svg=lambda: window(30, 40) + clock(215, 75, '6:10 → 11:00') + floor() + R(20, 330, 200, 60, fill='#cfdcf0', sw=3, rx=18) + R(20, 380, 200, 40, fill='#a88', sw=2.5) + C(55, 340, 16, fill='#fff') + T(150, 320, 'z z z', 18) + fig(235, 420, .9, hat='cap', arms='point', face='sad') + bubble(150, 230, 'Bangun! Subuh!') + bubble(90, 280, 'Kejap laaa...')),
 dict(t='Mak minta tolong', d=4, sec='MASALAH', vis='Mak bawa bakul kain. Danish tak angkat muka dari telefon, tangan kibas.',
      cam='Over-the-shoulder dari belakang Danish ke Mak, telefon tajam di depan.',
      dl=[('MAK', 'lembut', 'Danish, tolong angkat kain kejap.'), ('DANISH', 'tak pandang', 'Nanti la Mak, tengah game!')], txt='',
      svg=lambda: floor() + sofa(20, 420, 120) + fig(80, 405, legs='sit', arms='phone', **DAN) + R(165, 345, 70, 28, fill='#e9d3a8', sw=2.5, rx=10) + fig(200, 420, 1, hat='tudung', arms='hold', face='sad') + bubble(170, 190, 'Tolong angkat kain?') + bubble(90, 245, 'Nanti la, game!')),
 dict(t='Problem statement', d=4, sec='MASALAH', vis='Ameng duduk sebelah Danish, pandang kamera, mengeluh. Tiga ikon masalah pop masuk satu-satu.',
      cam='Medium close-up Ameng ke kamera, ikon timbul kiri kanan.',
      dl=[('AMENG', 'ke kamera, letih', 'Cuti enam minggu, yang naik cuma screen time.')], txt='Liat solat · Tak dengar kata · Tak urus diri',
      svg=lambda: floor() + sofa(30, 420, 210) + fig(95, 405, legs='sit', arms='phone', **DAN) + fig(185, 405, legs='sit', arms='fold', hat='cap', face='sad') + card(40, 'MASALAH', '#b5531b') + info_rows(95, ['1. Liat solat', '2. Tak dengar kata', '3. Tak pandai urus diri'])),
 dict(t='Raja masuk', d=4, sec='PENYELESAIAN', vis='Raja masuk sambil senyum, tunjuk telefon dia (poster KKM).',
      cam='Whip pan ke pintu, Raja masuk frame.',
      dl=[('RAJA', 'yakin', 'Bukan salah phone je, Meng. Budak ni perlukan tempat belajar pimpin diri.'), ('AMENG', 'curious', 'Habis tu, nak buat apa?')], txt='',
      svg=lambda: floor() + fig(70, 420, 1, hat='cap', arms='hips', face='shock') + fig(195, 420, 1, hat='kopiah', arms='point', face='happy') + R(225, 300, 18, 28, sw=2, fill='#7cc47c') + bubble(135, 200, 'Belajar pimpin diri!') + bubble(80, 255, 'Habis tu?')),
 dict(t='Penyelesaian: KKM', d=3, sec='PENYELESAIAN', vis='Logo Kem Khalifah Muda meletup masuk dengan confetti, tagline di bawah.',
      cam='Zoom masuk ke skrin telefon Raja, terus jadi logo penuh skrin.',
      dl=[('RAJA', 'teruja', 'Hantar dia ke Kem Khalifah Muda!')], txt='Taat kepada Allah, memimpin dengan amanah',
      svg=lambda: '<rect width="270" height="480" fill="#eaf3e6"/>' + logo(150) + ''.join(R(30 + (i * 37) % 210, [60, 100, 290, 340, 390][i % 5] + (i * 7) % 30, 8, 8, sw=0, fill=['#d9a21b', '#1f6a3a', '#b5531b'][i % 3], rx=1) for i in range(14))),
 dict(t='Asas Kepimpinan', d=3, sec='PENYELESAIAN', vis='Danish pakai tag "KETUA", pegang bendera, pimpin kumpulan beratur.',
      cam='Low angle dari depan kumpulan, Danish hero shot.',
      dl=[('RAJA (VO)', 'upbeat', 'Belajar jadi ketua,')], txt='ASAS KEPIMPINAN',
      svg=lambda: sun(225, 60) + floor(430) + fig(80, 420, .85, arms='flag', face='happy', tag=True) + ''.join(fig(140 + i * 38, 400 - i * 12, .62 - i * .05, hat='tudung' if i == 1 else None, face='happy') for i in range(3)) + card(20, 'ASAS KEPIMPINAN')),
 dict(t='Latihan Dalam Kumpulan', d=3, sec='PENYELESAIAN', vis='Kumpulan angkat batang kayu sama-sama, bersorak.',
      cam='Tracking sisi, slow-mo sikit masa bersorak.',
      dl=[('RAJA (VO)', 'upbeat', 'kerja dalam team,')], txt='LATIHAN DALAM KUMPULAN',
      svg=lambda: card(20, 'LATIHAN DALAM KUMPULAN', size=15) + floor() + L((25, 330), (250, 330), w=10, c='#8a5a36') + ''.join(fig(45 + i * 60, 420, .75, hat='tudung' if i == 2 else None, arms='up', face='happy') for i in range(4))),
 dict(t='Asas Solat', d=3, sec='PENYELESAIAN', vis='Saf peserta di surau, ustaz jadi imam. Danish dalam saf, tegak dan khusyuk.',
      cam='Wide simetri dari belakang saf, perlahan naik (crane up).',
      dl=[('RAJA (VO)', 'upbeat', 'betulkan solat,')], txt='ASAS SOLAT',
      svg=lambda: card(20, 'ASAS SOLAT') + L((20, 120), (135, 75), (250, 120), w=3) + R(40, 120, 190, 300, sw=2.5, fill='#f6f1e4', rx=0) + fig(135, 250, .8, hat='kopiah', arms='fold') + ''.join(fig(70 + i * 44, 400, .7, hat='kopiah', arms='fold') for i in range(4)) + floor()),
 dict(t='Tadabbur Alam', d=3, sec='PENYELESAIAN', vis='Jalan hutan Al-Hijrah. Danish tunjuk burung atas pokok, kawan-kawan tengok. Tiada telefon.',
      cam='Drone rendah ikut dari belakang, kemudian pusing ke depan muka mereka.',
      dl=[('RAJA (VO)', 'upbeat', 'dan kenal ciptaan Allah.')], txt='TADABBUR ALAM',
      svg=lambda: card(20, 'TADABBUR ALAM') + tree(50, 380, 1.3) + tree(220, 360, 1.1) + L((0, 330), (90, 260), (160, 310), (270, 240), w=2, c='#888') + L((150, 150), (158, 144), (166, 150), w=2) + fig(110, 430, .75, arms='point', face='happy') + fig(165, 435, .6, hat='tudung', face='happy') + fig(205, 438, .62, face='happy')),
 dict(t='Info kem', d=5, sec='PENYELESAIAN', vis='Raja dan Ameng berdiri tepi kad info yang pop masuk satu-satu.',
      cam='Medium two-shot, kad info muncul ikut dialog.',
      dl=[('AMENG', 'kagum', 'Tidur, makan, semua sedia. Tiga hari dua malam!'), ('RAJA', 'yakin', 'Umur 10 hingga 16, lelaki perempuan. RM280 je.')], txt='',
      svg=lambda: info_rows(40, ['25–27 Dis 2026 (Jumaat–Ahad)', 'Penginapan 3H2M', 'Makan disediakan', '10–16 tahun, lelaki & perempuan', 'Yuran RM280']) + floor() + fig(80, 420, .9, hat='cap', arms='up', face='happy') + fig(190, 420, .9, hat='kopiah', arms='point', face='happy')),
 dict(t='Harapan: Danish lain macam', d=4, sec='PENYELESAIAN', vis='Selepas kem: subuh, Danish dah berbaju melayu, kejut Ameng yang pula tidur. Twist lawak.',
      cam='Sama macam babak 2 (cermin), tapi kali ini Danish berdiri tepi katil.',
      dl=[('DANISH', 'ceria', 'Abang, bangun! Subuh!'), ('AMENG', 'mamai', 'Eh... siapa ni?')], txt='',
      svg=lambda: window(30, 40) + clock(215, 75, '6:00 pagi') + floor() + R(20, 330, 200, 60, fill='#cfdcf0', sw=3, rx=18) + R(20, 380, 200, 40, fill='#a88', sw=2.5) + C(55, 340, 16, fill='#fff') + L((40, 326), (52, 318), (72, 326), fill='#555', w=2) + T(150, 320, 'z z z', 18) + fig(235, 420, .8, hat='kopiah', arms='point', face='happy') + bubble(165, 225, 'Abang, bangun! Subuh!') + bubble(80, 280, 'Eh... siapa ni?')),
 dict(t='CTA', d=6, sec='CTA', vis='Raja, Ameng dan Danish depan banner KKM di Perkampungan Al-Hijrah. Nombor WhatsApp besar, kod QR poster di sudut.',
      cam='Pull back + naik, nampak Perkampungan Al-Hijrah.',
      dl=[('AMENG', 'teruja', 'Tempat terhad, 130 orang je!'), ('RAJA', 'mesra', 'WhatsApp 018-276 7116. Jumpa kat Al-Hijrah!')], txt='WhatsApp 018-276 7116 · Lot 1131, Jalan Lenggeng-Pantai, Seremban',
      svg=lambda: logo(30) + R(30, 140, 210, 50, sw=0, fill='#d9a21b', rx=10) + T(135, 172, 'WhatsApp 018-276 7116', 15, c='#fff') + T(135, 214, 'Terhad 130 peserta!', 15, c='#b5531b') + floor() + fig(65, 420, .9, hat='cap', arms='wave', face='happy') + fig(135, 420, .72, hat='kopiah', arms='up', face='happy') + fig(205, 420, .9, hat='kopiah', arms='wave', face='happy') + R(205, 240, 50, 50, sw=2, fill='#fff', rx=2) + T(230, 270, 'QR', 13)),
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
page = f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Storyboard Borak Hadis EP5</title>
<meta name="claude:search" content="Storyboard lakaran 13 babak untuk video animasi pendek yang mempromosi program kem kepimpinan remaja. Format masalah ke penyelesaian: remaja asyik main telefon masa cuti sekolah, kemudian kem sebagai jalan keluar. Setiap babak ada lakaran ringkas, dialog Melayu santai, nota kamera dan teks skrin.">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f4f7ee,#0f1a12);--card:light-dark(#fff,#1a2a1e);--ink:light-dark(#16261a,#e8f2e6);--mute:light-dark(#566b5a,#a9bfaa);--green:#1f6a3a}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--green);color:#fff;padding:34px 16px 26px}}header>div,main,.info{{max-width:1240px;margin:0 auto}}
h1{{font:800 clamp(32px,6vw,50px)/1.05 "Baloo 2",sans-serif;margin:0 0 8px}}header p{{margin:4px 0;max-width:72ch}}header b{{color:#ffd84a}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px;padding:18px 16px}}
.info div{{background:var(--card);border-radius:14px;padding:12px 14px;font-size:15px}}.info b{{display:block;color:var(--green)}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:18px;padding:8px 16px 40px}}
article{{background:var(--card);border-radius:16px;overflow:hidden;border-top:6px solid #1f6a3a}}article.masalah{{border-color:#b5531b}}article.cta{{border-color:#d9a21b}}
.sk svg{{display:block;width:100%;height:auto;font-family:Nunito,sans-serif}}
.tx{{padding:12px 15px 16px}}.tx p{{margin:6px 0;font-size:15px}}.sec{{font-weight:800;font-size:13px!important;color:var(--mute)}}
h2{{font:800 21px/1.15 "Baloo 2",sans-serif;margin:0;display:flex;gap:8px;align-items:center}}
h2 span{{background:var(--green);color:#fff;border-radius:50%;width:28px;height:28px;display:grid;place-items:center;font-size:14px;flex:none}}
.masalah h2 span{{background:#b5531b}}.tm{{color:var(--mute);font-weight:700}}.cam{{background:light-dark(#eaf3e6,#203826);border-radius:10px;padding:8px 10px}}.cam b{{color:var(--green)}}
.dl b{{color:#b5531b}}.dl i{{color:var(--mute)}}.sfx{{color:var(--mute)}}
</style></head><body>
<header><div><h1>Borak Hadis EP5: Cuti Sekolah, Anak Asyik Main Phone?</h1>
<p>Storyboard draf 2, lakaran ringkas. Format <b>masalah → penyelesaian</b>, tanpa hadis. Danish (adik Ameng) habiskan cuti dengan telefon. Raja cadangkan <b>Kem Khalifah Muda</b>. Laju, ±{t} saat.</p></div></header>
<section class="info">
<div><b>Masalah (babak 1–4)</b>Tidur lewat, liat Subuh, tak tolong Mak, screen time naik</div>
<div><b>Penyelesaian (babak 5–12)</b>KKM: kepimpinan, team, solat, tadabbur alam, info kem, harapan</div>
<div><b>CTA (babak 13)</b>Terhad 130 · WhatsApp 018-276 7116</div>
<div><b>Gaya akhir</b>Low-poly macam EP4, watak Raja, Ameng + Danish (baru)</div>
</section>
<main>{"".join(cards)}</main>
</body></html>'''
open(sys.argv[1], 'w').write(page); print('total', t)
