# EP7: bina index.html HyperFrames (kad + kapsyen ikut suara) dari ../anim/timing.js. Guna: python tools/build.py
import json, os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.loads(re.sub(r'^export default |;\s*$', '', open(os.path.join(H, '..', 'anim', 'timing.js'), encoding='utf-8').read().strip()))
KEY = {'emas', 'tak', 'nak', 'lima', 'puluh', 'ringgit', 'rezeki', 'tanah', 'tempayan', 'hak', 'orang', 'kahwinkan', 'sedekah', 'tabung', 'masjid', 'pulang', 'komen', 'follow', 'borak', 'hadis', 'poket', 'jaket', 'simpan', 'kahwin', 'rm50'}
WHO = dict(raja='RAJA', ameng='AMENG', beli='PEMBELI', jual='PENJUAL', hakim='HAKIM', mak='MAK NAB')
norm = lambda w: re.sub(r'[^\w]', '', w.lower())
caps = []
for s in T['scenes']:
    for l in s['lines']:
        ws, i, tk = [w for w in l['words'] if not w[0].startswith('[')], 0, []
        while i < len(ws):
            if [norm(w[0]) for w in ws[i:i + 3]] == ['lima', 'puluh', 'ringgit']: tk.append(['RM50!', ws[i][1], ws[i + 2][2]]); i += 3; continue
            w = list(ws[i]); 
            if norm(w[0]) == 'nabi': w[0] = 'Nabi <b class="saw">\ufdfa</b>'
            tk.append(w); i += 1
        ch = []
        for j, w in enumerate(tk):
            ch.append(w); end = j == len(tk) - 1; n = len(' '.join(re.sub('<.*>', '', c[0]) for c in ch))
            if end or (re.search(r'[.,!?]$', w[0]) and (len(ch) >= 2 or w[0][-1] in '.!?')) or len(ch) >= 4 or n >= 17:
                caps.append(dict(t0=ch[0][1], t1=ch[-1][2], who=WHO[l['who']], w=[dict(x=c[0].replace('...', '…'), t=round(c[1], 3), k=int(norm(re.sub('<.*>', '', c[0])) in KEY)) for c in ch])); ch = []
caps.sort(key=lambda c: c['t0'])
for a, b in zip(caps, caps[1:]): a['t1'] = b['t0'] if b['t0'] - a['t1'] < .4 else a['t1'] + .25
caps[-1]['t1'] += .3
for c in caps: c['t0'] = round(c['t0'], 3); c['t1'] = round(c['t1'], 3)
D = dict(total=T['total'], sc={s['id']: [s['t0'], s['t1']] for s in T['scenes']}, caps=caps)
o = open(os.path.join(H, 'tools', 'index.src.html'), encoding='utf-8').read().replace('__DATA__', json.dumps(D, ensure_ascii=False)).replace('__TOTAL__', f"{T['total']:.3f}")
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(o); print(len(caps), 'kapsyen')
