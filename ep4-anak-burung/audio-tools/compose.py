# EP4: caption PNG + campuran audio (VO, SFX, muzik) + gabung atas video Blender -> MP4 akhir
# Guna: python compose.py <ep4_bg.mp4> <out.mp4>
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8'))
SC = {s['id']: s for s in T['scenes']}
W, H = 1080, 1920
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
CAP = os.path.join(HERE, 'cap'); os.makedirs(CAP, exist_ok=True)
ORANGE = (255, 166, 60); WHITE = (255, 255, 255)
KEY = {'nabi', 'burung', 'anaknya', 'anak', 'mak', 'api', 'sayang', 'kacau', 'al-hijrah', 'selfie', 'serang', 'semut',
       'pulangkan', 'menyakiti', 'humarah', 'merayu', 'tenang', 'menyeksa', 'tuhan', 'perasaan', 'sorry', 'merak', 'arnab'}

def clean(w): return w.strip().replace('Chomel', 'Comel').replace('chomel', 'comel')
def is_key(w): return re.sub(r'[^\w-]', '', w.lower()) in KEY

def text_img(words, size=66, path=None, maxw=940):
    f = ImageFont.truetype(FB, size)
    # bungkus baris
    lines, cur = [], []
    for w in words:
        test = ' '.join(x for x in cur + [w])
        if cur and f.getlength(test) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    lh = int(size * 1.22); hgt = lh * len(lines) + 30
    im = Image.new('RGBA', (W, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        tw = f.getlength(' '.join(ln)); x = (W - tw) / 2; y = 10 + i * lh
        for w in ln:
            col = ORANGE if is_key(w) else WHITE
            d.text((x, y), w, font=f, fill=col, stroke_width=7, stroke_fill=(20, 12, 8))
            x += f.getlength(w + ' ')
    im.save(path); return hgt

# pecah setiap baris kepada cebisan 2-4 perkataan, ikut tanda baca
caps = []
for s in T['scenes']:
    for ln in s['lines']:
        ws = [w for w in ln['words'] if not w['tag']]
        chunk = []
        for i, w in enumerate(ws):
            chunk.append(w)
            end_p = re.search(r'[.,!?…:]$', w['text']) or w['text'].endswith('...')
            if len(chunk) >= 4 or (end_p and len(chunk) >= 2) or i == len(ws) - 1:
                caps.append([chunk[0]['t0'], chunk[-1]['t1'], [clean(x['text'].strip('"')) for x in chunk]]); chunk = []
# tutup jurang kecil supaya caption tak berkelip
for i in range(len(caps) - 1):
    if caps[i + 1][0] - caps[i][1] < 0.35: caps[i][1] = caps[i + 1][0]
    else: caps[i][1] += 0.2
caps[-1][1] += 0.3

over = []   # (png, x, y, t0, t1)
for i, (a, b, ws) in enumerate(caps):
    p = os.path.join(CAP, f'c{i:03d}.png'); h = text_img(ws, path=p)
    over.append((p, 0, 1330, a, b))
# kad tajuk s04
s4 = SC['s04']
p = os.path.join(CAP, 'title.png'); f = ImageFont.truetype(FB, 92)
im = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for j, (txt, col) in enumerate((('SIAPA AMBIL', WHITE), ('ANAK BURUNG NI?', ORANGE))):
    d.text(((W - f.getlength(txt)) / 2, 40 + j * 115), txt, font=f, fill=col, stroke_width=8, stroke_fill=(20, 12, 8))
f2 = ImageFont.truetype(FB, 40); t2 = 'BORAK HADIS · EP4'
d.text(((W - f2.getlength(t2)) / 2, 300), t2, font=f2, fill=(255, 225, 190), stroke_width=5, stroke_fill=(20, 12, 8))
im.save(p); over.append((p, 0, 330, s4['start'] + 0.15, s4['end']))
# sumber hadis (s05..s11)
p = os.path.join(CAP, 'src.png'); f3 = ImageFont.truetype(FB, 34)
txt = 'Hadis riwayat Abu Dawud (no. 2675), sahih'
im = Image.new('RGBA', (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
tw = f3.getlength(txt); d.rounded_rectangle(((W - tw) / 2 - 24, 8, (W + tw) / 2 + 24, 70), 30, fill=(30, 18, 10, 190))
d.text(((W - tw) / 2, 18), txt, font=f3, fill=(255, 200, 140)); im.save(p)
over.append((p, 0, 1620, SC['s05']['start'], SC['s11']['end']))
# label siri kecil
p = os.path.join(CAP, 'tag.png'); f4 = ImageFont.truetype(FB, 32)
im = Image.new('RGBA', (420, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 6, f4.getlength('BORAK HADIS') + 44, 62), 28, fill=(224, 118, 31, 225)); d.text((22, 14), 'BORAK HADIS', font=f4, fill=WHITE)
im.save(p); over.append((p, 50, 140, 0, s4['start'])); over.append((p, 50, 140, s4['end'], T['total']))
# CTA s13
s13 = SC['s13']
p = os.path.join(CAP, 'cta.png'); f5 = ImageFont.truetype(FB, 46); f6 = ImageFont.truetype(FB, 36)
im = Image.new('RGBA', (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((90, 10, W - 90, 190), 36, fill=(30, 18, 10, 200))
a1 = 'PERKAMPUNGAN AL-HIJRAH'; a2 = 'Lenggeng, Seremban · 9 pagi - 6 petang'
d.text(((W - f5.getlength(a1)) / 2, 38), a1, font=f5, fill=ORANGE); d.text(((W - f6.getlength(a2)) / 2, 112), a2, font=f6, fill=WHITE)
im.save(p); ln13 = s13['lines'][-1]; over.append((p, 0, 360, ln13['start'], T['total']))

# ---------- audio ----------
SFX = os.path.join(HERE, 'sfx')
def wt(sc, txt):
    for ln in SC[sc]['lines']:
        for w in ln['words']:
            if w['text'].lower().startswith(txt.lower()): return w['t0']
    return SC[sc]['start']
ev = []  # (file, start, vol, dur or None, fade)
def bed(f, a, b, v): ev.append((f, a, v, b - a, 0.4))
for sc in ('s01', 's02', 's03', 's08', 's09', 's12', 's13'): bed('amb_zoo_1.mp3', SC[sc]['start'], SC[sc]['end'], 0.35)
for sc in ('s05', 's06', 's07', 's10', 's11'): bed('desert_1.mp3', SC[sc]['start'], SC[sc]['end'], 0.4)
bed('fire_1.mp3', SC['s11']['start'], SC['s11']['end'], 0.5)
ev.append(('shutter_1.mp3', wt('s02', 'selfie') + 0.4, 0.9, None, 0))
ev.append(('angrybird_1.mp3', wt('s02', 'eh') - 0.25, 0.8, None, 0))
ev.append(('angrybird_2.mp3', SC['s03']['start'], 0.35, None, 0))
ev.append(('chicks_1.mp3', SC['s04']['start'], 0.5, SC['s04']['end'] - SC['s04']['start'], 0.3))
ev.append(('chicks_2.mp3', SC['s06']['start'], 0.45, SC['s06']['end'] - SC['s06']['start'], 0.3))
ev.append(('mombird_1.mp3', SC['s07']['start'], 0.5, SC['s07']['end'] - SC['s07']['start'], 0.5))
ev.append(('mombird_2.mp3', SC['s08']['start'], 0.25, SC['s08']['end'] - SC['s08']['start'], 0.3))
ev.append(('boom_1.mp3', wt('s09', 'Siapa') - 0.2, 0.55, None, 0))
ev.append(('boom_2.mp3', wt('s09', 'Pulangkan') - 0.1, 0.45, None, 0))
ev.append(('chime_1.mp3', SC['s10']['start'] + 0.8, 0.5, None, 0))
ev.append(('chime_2.mp3', SC['s12']['lines'][-1]['start'] + 1.2, 0.45, None, 0))
for sc in ('s04', 's05', 's08', 's10', 's12'): ev.append(('whoosh_1.mp3', SC[sc]['start'] - 0.35, 0.45, None, 0))

def mix(out):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(HERE, 'vo_track.wav'), '-i', os.path.join(SFX, 'music.mp3')]
    for f_, *_ in ev: cmd += ['-i', os.path.join(SFX, f_)]
    tot = T['total']; fl = []
    fl.append(f'[1]atrim=0:{tot},afade=t=in:d=1.5,afade=t=out:st={tot - 2.5}:d=2.5,volume=0.22[mus]')
    fl.append('[0]asplit=2[vo][vosc]')
    fl.append('[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[musd]')
    names = []
    for i, (f_, st, v, dur, fd) in enumerate(ev):
        ch = f'[{i + 2}]'
        if dur: ch += f'atrim=0:{dur:.3f},afade=t=in:d={fd},afade=t=out:st={max(0, dur - fd):.3f}:d={fd},'
        ch += f'volume={v},adelay={int(st * 1000)}|{int(st * 1000)}[e{i}]'
        fl.append(ch); names.append(f'[e{i}]')
    fl.append('[vo][musd]' + ''.join(names) + f'amix=inputs={len(names) + 2}:normalize=0:duration=first,alimiter=limit=0.95[a]')
    subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', out], check=True)

if __name__ == '__main__':
    mixf = os.path.join(HERE, 'mix.wav'); mix(mixf); print('mix ok')
    if len(sys.argv) > 2:
        bg, out = sys.argv[1], sys.argv[2]
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', bg, '-i', mixf]
        for p_, *_ in over: cmd += ['-loop', '1', '-i', p_]
        fl = ['[0:v]scale=1080:1920,setsar=1[v0]']; last = 'v0'
        for i, (p_, x, y, a, b) in enumerate(over):
            fl.append(f"[{last}][{i + 2}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{b:.3f})':shortest=1[v{i + 1}]"); last = f'v{i + 1}'
        open('/tmp/fc.txt', 'w').write(';'.join(fl))
        subprocess.run(cmd + ['-filter_complex_script', '/tmp/fc.txt', '-map', f'[{last}]', '-map', '1:a', '-c:v', 'libx264', '-crf', '19',
                              '-preset', os.environ.get('PRESET','medium'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(T['total']), '-movflags', '+faststart', out], check=True)
        print('video ok', out)
