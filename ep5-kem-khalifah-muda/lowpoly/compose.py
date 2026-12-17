# EP5: caption PNG + kad teks skrin + campuran audio (VO, SFX, muzik) + gabung atas video Blender -> MP4 akhir
# Guna: python compose.py                -> buat cap/*.png, mix.wav, fc.txt, compose_pc.bat
#       python compose.py <bg.mp4> <out.mp4>  -> terus gabung (perlu ffmpeg)
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, '..', 'audio')
T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8'))
SC = {s['id']: s for s in T['scenes']}
TOT = T['total']
W, H = 1080, 1920
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
CAP = os.path.join(HERE, 'final', 'cap'); os.makedirs(CAP, exist_ok=True)
GOLD = (255, 205, 60); WHITE = (255, 255, 255); GREEN = (31, 106, 58); RUST = (181, 83, 27); INK = (20, 12, 8)
KEY = {'danish', 'subuh', 'game', 'screen', 'time', 'kem', 'khalifah', 'muda', 'ketua', 'team', 'solat', 'allah', 'pimpin',
       'whatsapp', 'terhad', 'rm280', '130', 'al-hijrah', 'diri'}
# frasa nombor: ditulis penuh untuk suara, dipapar sebagai angka
PHR = [('dua pagi', '2 pagi'), ('enam minggu', '6 minggu'), ('tiga hari dua malam', '3 hari 2 malam'),
       ('sepuluh hingga enam belas tahun', '10 hingga 16 tahun'), ('dua ratus lapan puluh ringgit', 'RM280'),
       ('dua puluh lima hingga dua puluh tujuh disember', '25 hingga 27 Disember'), ('seratus tiga puluh', '130'),
       ('kosong satu lapan, dua tujuh enam, tujuh satu satu enam', '018-276 7116')]
def norm(w): return re.sub(r'[^\w-]', '', w.lower())

def text_img(words, size=66, path=None, maxw=940):
    f = ImageFont.truetype(FB, size)
    lines, cur = [], []
    for w in words:
        test = ' '.join(cur + [w])
        if cur and f.getlength(test) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    lh = int(size * 1.22); hgt = lh * len(lines) + 30
    im = Image.new('RGBA', (W, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        tw = f.getlength(' '.join(ln)); x = (W - tw) / 2; y = 10 + i * lh
        for w in ln:
            col = GOLD if norm(w) in KEY or any(ch.isdigit() for ch in w) else WHITE
            d.text((x, y), w, font=f, fill=col, stroke_width=7, stroke_fill=INK)
            x += f.getlength(w + ' ')
    im.save(path); return hgt

# ---------- caption ----------
caps = []
for s in T['scenes']:
    for ln in s['lines']:
        ws = [w for w in ln['words'] if not w['tag']]
        toks, i = [], 0
        while i < len(ws):
            hit = None
            for src, dst in PHR:
                n = len(src.split())
                seg = ' '.join(norm(x['text']) for x in ws[i:i + n])
                if seg == ' '.join(norm(x) for x in src.split()):
                    trail = re.search(r'[.,!?]+$', ws[i + n - 1]['text']); hit = (n, dst + (trail.group(0) if trail else '')); break
            if hit:
                n, dst = hit; toks.append(dict(t0=ws[i]['t0'], t1=ws[i + n - 1]['t1'], text=dst)); i += n
            else:
                toks.append(dict(t0=ws[i]['t0'], t1=ws[i]['t1'], text=ws[i]['text'].strip('"'))); i += 1
        chunk = []
        for j, w in enumerate(toks):
            chunk.append(w)
            end_p = re.search(r'[.,!?…:]$', w['text'])
            if len(chunk) >= 4 or (end_p and len(chunk) >= 2) or j == len(toks) - 1:
                caps.append([chunk[0]['t0'], chunk[-1]['t1'], [x['text'] for x in chunk]]); chunk = []
# montaj s07-s10: baris VO tanpa perkataan dalam babak; caption ikut perkataan asal dari lines.json? guna label aktiviti sahaja
for i in range(len(caps) - 1):
    if caps[i + 1][0] - caps[i][1] < 0.35: caps[i][1] = caps[i + 1][0]
    else: caps[i][1] += 0.2
caps[-1][1] += 0.3
over = []   # (png, x, y, t0, t1)
for i, (a, b, ws) in enumerate(caps):
    p = os.path.join(CAP, f'c{i:03d}.png'); text_img(ws, path=p); over.append((p, 0, 1380, a, b))

def card(path, lines, w=900, pad=34, bg=(31, 106, 58, 235), border=GOLD, r=40):
    fs = [(ImageFont.truetype(FK if j == 0 else FB, sz), txt, col) for j, (txt, sz, col) in enumerate(lines)]
    hs = [int(sz * 1.25) for _, sz, _ in lines]; hh = sum(hs) + pad * 2
    im = Image.new('RGBA', (W, hh + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (W - w) / 2
    d.rounded_rectangle((x0, 10, x0 + w, 10 + hh), r, fill=bg, outline=border, width=8 if border else 0)
    y = 10 + pad
    for (f, txt, col), h_ in zip(fs, hs):
        d.text(((W - f.getlength(txt)) / 2, y), txt, font=f, fill=col); y += h_
    im.save(path); return hh + 20
def wt(sc, txt, default=None):
    for ln in SC[sc]['lines']:
        for w in ln['words']:
            if w['text'].lower().startswith(txt.lower()): return w['t0']
    return SC[sc]['start'] if default is None else default

# tag siri
p = os.path.join(CAP, 'tag.png'); f4 = ImageFont.truetype(FB, 32)
im = Image.new('RGBA', (520, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 6, f4.getlength('BORAK HADIS · EP5') + 44, 62), 28, fill=(224, 118, 31, 225)); d.text((22, 14), 'BORAK HADIS · EP5', font=f4, fill=WHITE)
im.save(p); over.append((p, 50, 140, 0, SC['s06']['start']))
# s01 hook
p = os.path.join(CAP, 'hook.png'); card(p, [('CUTI SEKOLAH...', 70, WHITE), ('ATAU CUTI SEMUA BENDA?', 58, GOLD)], bg=(20, 12, 8, 200), border=None)
over.append((p, 0, 260, SC['s01']['start'] + 0.3, SC['s01']['end']))
# s02 jam
s2 = SC['s02']; mid = s2['start'] + (s2['end'] - s2['start']) * 0.55
p = os.path.join(CAP, 'jam1.png'); card(p, [('6:10 PAGI', 76, WHITE)], w=460, bg=(20, 12, 8, 200), border=None); over.append((p, 0, 260, s2['start'] + 0.1, mid))
p = os.path.join(CAP, 'jam2.png'); card(p, [('11:00 PAGI', 76, GOLD)], w=500, bg=(181, 83, 27, 230), border=None); over.append((p, 0, 260, mid, s2['end']))
# s04 masalah: kad pop satu-satu
s4 = SC['s04']; d4 = s4['end'] - s4['start']
p = os.path.join(CAP, 'mas0.png'); card(p, [('MASALAH', 64, WHITE)], w=520, bg=(181, 83, 27, 240), border=None); over.append((p, 0, 230, s4['start'] + 0.1, s4['end']))
for j, txt in enumerate(('Liat solat', 'Tak dengar kata', 'Tak pandai urus diri')):
    p = os.path.join(CAP, f'mas{j + 1}.png'); card(p, [(txt, 52, (40, 30, 20))], w=640, bg=(255, 255, 255, 240), border=(181, 83, 27), r=30)
    over.append((p, 0, 400 + j * 125, s4['start'] + 0.5 + j * 0.55, s4['end']))
# s06 logo KKM
s6 = SC['s06']
p = os.path.join(CAP, 'logo.png'); card(p, [('Kem', 64, WHITE), ('KHALIFAH MUDA', 96, GOLD), ('Taat kepada Allah, memimpin dengan amanah', 34, WHITE)], w=980)
over.append((p, 0, 330, wt('s06', 'Kem', s6['start'] + 0.8) - 0.1, s6['end']))
# s07-s10 aktiviti
for k, txt in (('s07', 'ASAS KEPIMPINAN'), ('s08', 'LATIHAN DALAM KUMPULAN'), ('s09', 'ASAS SOLAT'), ('s10', 'TADABBUR ALAM')):
    p = os.path.join(CAP, f'akt_{k}.png'); card(p, [(txt, 62 if len(txt) < 18 else 50, WHITE)], w=900); over.append((p, 0, 250, SC[k]['start'], SC[k]['end']))
# s11 info kem
s11 = SC['s11']
info = [('3 HARI 2 MALAM', wt('s11', 'Tiga')), ('MAKAN DISEDIAKAN', wt('s11', 'makan')), ('10–16 TAHUN · LELAKI & PEREMPUAN', wt('s11', 'Umur')), ('YURAN RM280', wt('s11', 'Yuran'))]
for j, (txt, t0) in enumerate(info):
    p = os.path.join(CAP, f'info{j}.png'); card(p, [(txt, 48, WHITE if j < 3 else GOLD)], w=900, bg=(31, 106, 58, 235), border=GOLD if j == 3 else None, r=30)
    over.append((p, 0, 200 + j * 120, t0 - 0.1, s11['end']))
# s12 lepas kem
s12 = SC['s12']
p = os.path.join(CAP, 'lepas.png'); card(p, [('SELEPAS KEM...', 60, GOLD)], w=600, bg=(20, 12, 8, 200), border=None); over.append((p, 0, 260, s12['start'], s12['start'] + 1.8))
# s13 CTA
s13 = SC['s13']
p = os.path.join(CAP, 'cta_a.png'); card(p, [('25–27 DISEMBER 2026', 56, WHITE), ('Jumaat – Ahad · Terhad 130 peserta!', 40, GOLD)], w=960)
over.append((p, 0, 200, s13['start'] + 0.2, TOT))
p = os.path.join(CAP, 'cta_b.png'); card(p, [('DAFTAR: WHATSAPP', 44, WHITE), ('018-276 7116', 92, GOLD), ('Perkampungan Al-Hijrah, Lenggeng, Seremban', 32, WHITE)], w=960)
over.append((p, 0, 470, s13['lines'][-1]['start'] - 0.2, TOT))

# ---------- audio ----------
SFX = os.path.join(AUD, 'sfx')
ev = []  # (file, start, vol, dur or None, fade)
def bed(f, a, b, v): ev.append((f, a, v, b - a, 0.3))
bed('night.mp3', SC['s01']['start'], SC['s01']['end'], 0.5)
ev.append(('game.mp3', SC['s01']['start'], 0.35, SC['s01']['end'] - SC['s01']['start'], 0.3))
bed('morning.mp3', SC['s02']['start'], SC['s02']['end'], 0.45)
ev.append(('tick.mp3', mid - 0.9, 0.5, None, 0))
ev.append(('game.mp3', SC['s03']['start'], 0.25, SC['s04']['end'] - SC['s03']['start'], 0.3))
ev.append(('scratch.mp3', wt('s03', 'Nanti') + 0.9, 0.45, None, 0))
for j in range(3): ev.append(('pop.mp3', s4['start'] + 0.5 + j * 0.55, 0.55, None, 0))
ev.append(('door.mp3', SC['s05']['start'], 0.6, 2.0, 0.3))
ev.append(('reveal.mp3', wt('s06', 'Kem', s6['start'] + 0.8) - 0.15, 0.6, None, 0))
for k in ('s07', 's08', 's09', 's10'): ev.append(('whoosh.mp3', SC[k]['start'] - 0.15, 0.4, None, 0))
ev.append(('cheer.mp3', SC['s07']['start'], 0.35, SC['s08']['end'] - SC['s07']['start'], 0.3))
bed('surau.mp3', SC['s09']['start'], SC['s09']['end'], 0.5)
bed('forest.mp3', SC['s10']['start'], SC['s10']['end'], 0.55)
for j, (_, t0) in enumerate(info): ev.append(('pop.mp3', t0 - 0.1, 0.5, None, 0))
bed('morning.mp3', SC['s12']['start'], SC['s12']['end'], 0.45)
ev.append(('scratch.mp3', s12['lines'][-1]['start'] - 0.25, 0.4, None, 0))
ev.append(('cheer.mp3', s13['start'], 0.3, s13['end'] - s13['start'], 0.8))
ev.append(('reveal.mp3', s13['lines'][-1]['start'] - 0.3, 0.45, None, 0))
for k in ('s05', 's06', 's11', 's12', 's13'): ev.append(('whoosh.mp3', SC[k]['start'] - 0.3, 0.35, None, 0))

def mix(out):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(AUD, 'vo_track.wav'), '-i', os.path.join(SFX, 'music.mp3')]
    for f_, *_ in ev: cmd += ['-i', os.path.join(SFX, f_)]
    fl = [f'[1]atrim=0:{TOT},afade=t=in:d=1.0,afade=t=out:st={TOT - 2.5}:d=2.5,volume=0.24[mus]',
          '[0]asplit=2[vo][vosc]', '[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[musd]']
    names = []
    for i, (f_, st, v, dur, fd) in enumerate(ev):
        ch = f'[{i + 2}]'
        if dur: ch += f'atrim=0:{dur:.3f},afade=t=in:d={fd},afade=t=out:st={max(0, dur - fd):.3f}:d={fd},'
        ch += f'volume={v},adelay={int(max(0, st) * 1000)}|{int(max(0, st) * 1000)}[e{i}]'
        fl.append(ch); names.append(f'[e{i}]')
    fl.append('[vo][musd]' + ''.join(names) + f'amix=inputs={len(names) + 2}:normalize=0:duration=first,alimiter=limit=0.95[a]')
    subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', out], check=True)

def overlay_graph(cap_rel=False):
    fl = ['[0:v]scale=1080:1920,setsar=1[v0]']; last = 'v0'
    for i, (p_, x, y, a, b) in enumerate(over):
        fl.append(f"[{last}][{i + 2}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b:.3f})':shortest=1[v{i + 1}]"); last = f'v{i + 1}'
    return ';'.join(fl), last

if __name__ == '__main__':
    FIN = os.path.join(HERE, 'final')
    mixf = os.path.join(FIN, 'mix.wav'); mix(mixf)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mixf, '-c:a', 'aac', '-b:a', '192k', os.path.join(FIN, 'mix.m4a')], check=True)
    g, last = overlay_graph(); open(os.path.join(FIN, 'fc.txt'), 'w').write(g)
    ins = ' '.join(f'-loop 1 -i "cap\\{os.path.basename(p_)}"' for p_, *_ in over)
    bat = ('@echo off\r\nREM Gabung video Blender + caption + audio -> MP4 akhir. Jalankan dari folder final.\r\n'
           'set BG=%1\r\nset OUT=%2\r\n'
           f'ffmpeg -y -i %BG% -i mix.m4a {ins} -/filter_complex fc.txt -map "[{last}]" -map 1:a -c:v libx264 -crf 18 -preset medium '
           f'-pix_fmt yuv420p -c:a aac -b:a 192k -t {TOT:.3f} -movflags +faststart %OUT%\r\n')
    open(os.path.join(FIN, 'compose_pc.bat'), 'w').write(bat)
    print('mix + caps ok', len(over), 'overlays')
    if len(sys.argv) > 2:
        bg, out = sys.argv[1], sys.argv[2]
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', bg, '-i', mixf]
        for p_, *_ in over: cmd += ['-loop', '1', '-i', p_]
        open('/tmp/fc.txt', 'w').write(g)
        subprocess.run(cmd + ['-filter_complex_script', '/tmp/fc.txt', '-map', f'[{last}]', '-map', '1:a', '-c:v', 'libx264', '-crf', '19',
                              '-preset', os.environ.get('PRESET', 'medium'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(TOT), '-movflags', '+faststart', out], check=True)
        print('video ok', out)
