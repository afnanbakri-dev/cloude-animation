# EP7: kemas setiap baris VO (buang tag, rapatkan jeda, laju 1.16x), susun timeline -> ../anim/timing.js + vo.wav
# Suara: ElevenLabs eleven_v4, flow ZFN2sQSFsUKcKHzA6HHe. Masa perkataan dari ElevenLabs (lines.json).
import json, subprocess, numpy as np, os, re
SR = 48000; TEMPO = 1.16; MAXGAP = .20; KEEP = .15; FPS = 30
H = os.path.dirname(os.path.abspath(__file__)); L = {l['file']: l for l in json.load(open(f'{H}/lines.json'))}
os.makedirs(f'{H}/tl', exist_ok=True)
# (fail, jeda sebelum baris dalam saat; negatif = bertindih)
SC = [('s01', .55, ['s01a_beli', ('s01b_jual', .02)], .35), ('s02', 1.0, ['s02_ameng'], .25),
      ('s03', .2, ['s03a_raja', ('s03b_ameng', .1), ('s03c_raja', .3)], .45), ('s04', .35, ['s04_raja'], .7),
      ('s05', .4, ['s05a_ameng', ('s05b_raja', .3)], .35), ('s06', .75, ['s06_beli'], .15),
      ('s07', .2, ['s07a_jual', ('s07b_beli', .05), ('s07c_jual', -.05)], .55), ('s08', .75, ['s08a_ameng', ('s08b_raja', .3)], .45),
      ('s09', .75, ['s09a_hakim', ('s09b_beli', .2), ('s09c_jual', .15)], .5), ('s10', .5, ['s10_raja'], .9),
      ('s11', .8, ['s11a_ameng', ('s11b_raja', .2)], .1), ('s12', .1, ['s12a_ameng', ('s12b_raja', -.12), ('s12c_mak', .15), ('s12d_ameng', .55)], .3),
      ('s13', .35, ['s13a_ameng', ('s13b_raja', .1)], 2.2)]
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
        i = int(t * SR); mix[i:i + len(y)] += y; d = len(y) / SR; hop = SR // FPS; n = len(y) // hop + 1
        e = np.array([np.sqrt(np.mean(y[max(0, k * hop - hop // 2):(k + 1) * hop] ** 2) + 1e-9) for k in range(n)]); e = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1.2)
        lines.append(dict(id=f, who=f.split('_')[1], t0=round(t, 3), t1=round(t + d, 3), env=[round(float(v), 2) for v in e], words=[[w, round(t + mp(a) / TEMPO, 3), round(t + mp(b) / TEMPO, 3)] for w, a, b in words(L[f])]))
        t += d
    t += post; scenes.append(dict(id=sid, t0=round(st, 3), t1=round(t, 3), lines=lines)); print(sid, round(st, 2), round(t - st, 2), ' | '.join(f"{l['id']} {l['t0'] - st:.2f}-{l['t1'] - st:.2f}" for l in lines))
save(f'{H}/vo.wav', mix[:int(t * SR)])
os.makedirs(f'{H}/../anim', exist_ok=True)
open(f'{H}/../anim/timing.js', 'w').write('export default ' + json.dumps(dict(fps=FPS, total=round(t, 3), scenes=scenes), ensure_ascii=False) + ';\n'); print('TOTAL', round(t, 2))
