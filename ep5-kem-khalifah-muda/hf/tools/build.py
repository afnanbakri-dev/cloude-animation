# EP5: bina index.html HyperFrames (kad bergerak + kapsyen karaoke) dari ../lowpoly/timing.json
# Guna: python tools/build.py   -> index.html (perlukan index.src.html; audio = mix.m4a dari ../lowpoly/compose.py, video = ep5_bg.mp4)
import json, os, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(HERE, '..', 'lowpoly', 'timing.json'), encoding='utf-8'))
SC = {s['id']: s for s in T['scenes']}
KEY = {'danish', 'subuh', 'game', 'screen', 'time', 'kem', 'khalifah', 'muda', 'ketua', 'team', 'solat', 'allah', 'pimpin',
       'whatsapp', 'terhad', 'rm280', '130', 'al-hijrah', 'diri', 'tidur', 'makan', 'yuran'}
PHR = [('dua pagi', '2 pagi'), ('enam minggu', '6 minggu'), ('tiga hari dua malam', '3 hari 2 malam'),
       ('sepuluh hingga enam belas tahun', '10 hingga 16 tahun'), ('dua ratus lapan puluh ringgit', 'RM280'),
       ('dua puluh lima hingga dua puluh tujuh disember', '25 hingga 27 Disember'), ('seratus tiga puluh', '130'),
       ('kosong satu lapan, dua tujuh enam, tujuh satu satu enam', '018-276 7116')]
WHO = dict(ameng='AMENG', danish='DANISH', mak='MAK JAH', raja='RAJA')
def norm(w): return re.sub(r'[^\w-]', '', w.lower())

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
                caps.append(dict(t0=chunk[0]['t0'], t1=chunk[-1]['t1'], who=WHO.get(ln['who'], ln['who'].upper()),
                                 w=[dict(x=c['text'], t=round(c['t0'], 3), k=int(norm(c['text']) in KEY or any(ch.isdigit() for ch in c['text'])))
                                    for c in chunk]))
                chunk = []
for i in range(len(caps) - 1):
    if caps[i + 1]['t0'] - caps[i]['t1'] < 0.35: caps[i]['t1'] = caps[i + 1]['t0']
    else: caps[i]['t1'] += 0.2
caps[-1]['t1'] += 0.3
for c in caps: c['t0'] = round(c['t0'], 3); c['t1'] = round(c['t1'], 3)

def wt(sc, txt, default=None):
    for ln in SC[sc]['lines']:
        for w in ln['words']:
            if w['text'].lower().startswith(txt.lower()): return round(w['t0'], 3)
    return SC[sc]['start'] if default is None else default

s2 = SC['s02']
data = dict(
    total=T['total'],
    sc={k: [round(v['start'], 3), round(v['end'], 3)] for k, v in SC.items()},
    caps=caps,
    ev=dict(
        jamMid=round(s2['start'] + (s2['end'] - s2['start']) * 0.55, 3),   # sama dgn compose.py (bunyi tick)
        kem=wt('s06', 'Kem', SC['s06']['start'] + 0.8),
        info=[wt('s11', 'Tidur'), wt('s11', 'Tiga'), wt('s11', 'Umur'), wt('s11', 'Yuran')],
        lastLine=round(SC['s13']['lines'][-1]['start'], 3),
        terhad=wt('s13', 'Tempat'),
        screen=wt('s04', 'screen'),
    ),
)
src = open(os.path.join(HERE, 'tools', 'index.src.html'), encoding='utf-8').read()
out = src.replace('__DATA__', json.dumps(data, ensure_ascii=False)).replace('__TOTAL__', f"{T['total']:.3f}")
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html ok', len(caps), 'caps, total', T['total'])
