# EP8: kemas setiap baris VO (buang tag, rapatkan jeda, laju 1.16x), susun timeline -> ../anim/timing.js + vo.wav
# Suara: ElevenLabs eleven_v4, flow brakK3Rq3nwEnOO7Noz1. Masa perkataan dari ElevenLabs (lines.json).
import json, subprocess, numpy as np, os, re
SR = 48000; TEMPO = 1.16; MAXGAP = .20; KEEP = .15; FPS = 30
H = os.path.dirname(os.path.abspath(__file__)); L = {l['file']: l for l in json.load(open(f'{H}/lines.json'))}
os.makedirs(f'{H}/tl', exist_ok=True)
# (fail, jeda sebelum baris dalam saat; negatif = bertindih)
SC = [('s01', .75, ['s01a_awan', ('s01b_musafir', .45)], .45), ('s02', .55, ['s02_ameng'], .3),
      ('s03', .2, ['s03a_raja', ('s03b_ameng', .1), ('s03c_raja', .3)], .45), ('s04', .4, ['s04_raja'], .5),
      ('s05', .7, ['s05_raja'], .8), ('s06', .5, ['s06_raja'], .7), ('s07', .5, ['s07_raja'], 1.0),
      ('s08', .4, ['s08a_musafir', ('s08b_tani', .3)], .3), ('s09', .2, ['s09_musafir'], .4), ('s10', .35, ['s10_tani'], .8),
      ('s11', .4, ['s11a_ameng', ('s11b_raja', .15)], .3), ('s12', .35, ['s12a_ameng', ('s12b_budak', .2), ('s12c_ameng', .55), ('s12d_raja', .1)], .5),
      ('s13', .35, ['s13a_ameng', ('s13b_raja', .3)], .35), ('s14', .55, ['s14a_ameng', ('s14b_raja', .25)], 2.2)]
def load(fn): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
def save(fn, x, af=None):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-'] + (['-af', af] if af else []) + [fn], input=(np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
def words(l):
    out = []; tag = False
    for w in l['words']:
        x = w['text']
        if x.startswith('['): tag = True
        t = tag
        if ']' in x: tag = False
        if not t: out.append((x, w['start'], w['end']))
    return out
def tight(x):
    hop = SR // 100; n = len(x) // hop; r = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, 1) + 1e-12); db = 20 * np.log10(r)
    loud = db > max(db.max() - 36, -48); idx = np.where(loud)[0]; a, b = max(0, idx[0] - 3), min(n, idx[-1] + 9); seg = []; cur = i = a
    while i < b:
        if not loud[i]:
            j = i
            while j < b and not loud[j]: j += 1
            if (j - i) * .01 > MAXGAP and j < b: k = int(KEEP * 50); seg.append((cur, i + k)); cur = j - k
            i = j
        else: i += 1
    seg.append((cur, b)); m = []; t = 0
    for s, e in seg: m.append((s * .01, e * .01, t)); t += (e - s) * .01
    def mp(ts):
        for s, e, d in m:
            if ts < s: return d
            if ts <= e: return d + ts - s
        return t
    out = []
    for s, e in seg:
        y = x[s * hop:e * hop].copy(); f = 240; y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); out.append(y)
    return np.concatenate(out), mp
t = 0; scenes = []; mix = np.zeros(SR * 120, np.float32)
for sid, pre, ls, post in SC:
    st = t; t += pre; lines = []
    for it in ls:
        f, g = (it, 0) if isinstance(it, str) else it
        t += g; x, mp = tight(load(f'{H}/raw/{f}.mp3')); save(f'{H}/tl/{f}.wav', x, f'atempo={TEMPO}'); y = load(f'{H}/tl/{f}.wav')
        y *= .11 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)); y = np.tanh(y * 1.1) / 1.1
        i = int(t * SR); d = len(y) / SR; z = y
        if f == 's01a_awan':  # suara dari awan: gema panjang
            save(f'{H}/tl/_g.wav', np.concatenate([y, np.zeros(SR * 2, np.float32)]), 'highpass=f=120,aecho=0.9:0.85:90|210|380|620:0.42|0.32|0.22|0.13'); z = load(f'{H}/tl/_g.wav') * 1.1
        mix[i:i + len(z)] += z; hop = SR // FPS; n = len(y) // hop + 1
        e = np.array([np.sqrt(np.mean(y[max(0, k * hop - hop // 2):(k + 1) * hop] ** 2) + 1e-9) for k in range(n)]); e = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1.2)
        lines.append(dict(id=f, who=f.split('_')[1], t0=round(t, 3), t1=round(t + d, 3), env=[round(float(v), 2) for v in e], words=[[w, round(t + mp(a) / TEMPO, 3), round(t + mp(b) / TEMPO, 3)] for w, a, b in words(L[f])]))
        t += d
    t += post; scenes.append(dict(id=sid, t0=round(st, 3), t1=round(t, 3), lines=lines)); print(sid, round(st, 2), round(t - st, 2), ' | '.join(f"{l['id']} {l['t0'] - st:.2f}-{l['t1'] - st:.2f}" for l in lines))
save(f'{H}/vo.wav', mix[:int(t * SR)])
os.makedirs(f'{H}/../anim', exist_ok=True)
open(f'{H}/../anim/timing.js', 'w').write('export default ' + json.dumps(dict(fps=FPS, total=round(t, 3), scenes=scenes), ensure_ascii=False) + ';\n'); print('TOTAL', round(t, 2))
