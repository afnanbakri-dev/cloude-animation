# EP8: bina index.html HyperFrames (kad + kapsyen ikut suara) dari ../anim/timing.js. Guna: python tools/build.py
import json, os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.loads(re.sub(r'^export default |;\s*$', '', open(os.path.join(H, '..', 'anim', 'timing.js'), encoding='utf-8').read().strip()))
KEY = set('awan nama semua rm90 rm30 bahagian ikut hujan alur kebun fulan sedekah keluarga makan modal pertiga disebut infaq al-hijrah perkampungan qr imbas komen follow borak hadis belanja ramainya siram screenshot'.split())
WHO = dict(awan='SUARA', raja='RAJA', ameng='AMENG', musafir='MUSAFIR', tani='PEKEBUN', budak='BUDAK')
norm = lambda w: re.sub(r'[^\w-]', '', w.lower())
SC14 = [s for s in T['scenes'] if s['id'] in ('s10', 's14')]
caps = []
for s in T['scenes']:
    for l in s['lines']:
        ws, i, tk = [w for w in l['words'] if not w[0].startswith('[')], 0, []
        while i < len(ws):
            n2 = [norm(w[0]) for w in ws[i:i + 3]]
            if n2[:2] in (['sembilan', 'puluh'], ['tiga', 'puluh']):
                k = 3 if n2[2:] == ['ringgit'] else 2; e = ws[i + k - 1]; tk.append([('RM90' if n2[0] == 'sembilan' else 'RM30') + re.search(r'[.,!?]*$', e[0])[0], ws[i][1], e[2]]); i += k; continue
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
S0 = {x['id']: x['t0'] for x in T['scenes']}
for c in caps: c['y'] = next((1490 if s['id'] == 's10' else 1500 for s in SC14 if s['t0'] <= c['t0'] < s['t1']), 1300)
Y = {'Raja!': 1165, 'RM90,': 1490, 'RM30': 1110, 'Haa,': 1180}  # elak tutup papan gerai, duit dan papan kecil
for c in caps:
    if S0['s02'] <= c['t0'] < S0['s03'] or S0['s11'] <= c['t0'] < S0['s12']: c['y'] = Y.get(c['w'][0]['x'], c['y'])
    if c['w'][0]['x'] == 'RM90,' and c['y'] == 1490: c['t1'] = min(c['t1'], S0['s11'] + 2.95)
    c['t0'] = round(c['t0'], 3); c['t1'] = round(c['t1'], 3)
D = dict(total=T['total'], sc={s['id']: [s['t0'], s['t1']] for s in T['scenes']}, caps=caps)
o = open(os.path.join(H, 'tools', 'index.src.html'), encoding='utf-8').read().replace('__DATA__', json.dumps(D, ensure_ascii=False)).replace('__TOTAL__', f"{T['total']:.3f}")
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(o); print(len(caps), 'kapsyen')
