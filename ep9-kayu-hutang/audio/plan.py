# EP9: kemas setiap baris VO (buang tag, rapatkan jeda, laju 1.16x), susun timeline -> ../anim/timing.js + vo.wav
# Suara: ElevenLabs eleven_v4, flow VClqwgrMiImU3yPlFgbr. Masa perkataan dari ElevenLabs (lines.json).
import json, subprocess, numpy as np, os, re
SR = 48000; TEMPO = 1.16; MAXGAP = .20; KEEP = .15; FPS = 30
H = os.path.dirname(os.path.abspath(__file__)); L = {l['file']: l for l in json.load(open(f'{H}/lines.json'))}
os.makedirs(f'{H}/tl', exist_ok=True)
# (fail, jeda sebelum baris dalam saat; negatif = bertindih)
SC = [('s01', .75, ['s01_raja'], .55), ('s02', .4, ['s02a_raja', ('s02b_ameng', .15)], .35), ('s03', .15, ['s03a_ameng', ('s03b_raja', .3)], .6),
      ('s04', .55, ['s04a_pinjam', ('s04b_hutang', .25)], .3), ('s05', .25, ['s05a_pinjam', ('s05b_hutang', .25), ('s05c_pinjam', .3), ('s05d_hutang', .35)], .9),
      ('s06', .5, ['s06_raja'], .65), ('s07', .6, ['s07_pinjam'], .5), ('s08', .5, ['s08_raja'], .9), ('s09', .9, ['s09_pinjam'], 2.5),
      ('s10', .6, ['s10_raja'], .7), ('s11', .7, ['s11_hutang'], .6), ('s12', 1.5, ['s12_hutang'], .5), ('s13', .8, ['s13a_pinjam', ('s13b_hutang', .3)], .9),
      ('s14', .6, ['s14a_ameng', ('s14b_raja', .3)], .5), ('s15', .35, ['s15a_raja', ('s15b_ameng', .2)], .4), ('s16', .5, ['s16a_ameng', ('s16b_raja', .2)], 3.0)]
TP = {'s09_pinjam': 1.0, 's10_raja': 1.08}; GAP = {'s09_pinjam': (.6, .55)}   # doa: jangan dilajukan, biar ada nafas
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
def tight(x, MAXGAP=MAXGAP, KEEP=KEEP):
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
t = 0; scenes = []; mix = np.zeros(SR * 150, np.float32)
for sid, pre, ls, post in SC:
    st = t; t += pre; lines = []
    for it in ls:
        f, g = (it, 0) if isinstance(it, str) else it
        t += g; tp = TP.get(f, TEMPO); x, mp = tight(load(f'{H}/raw/{f}.mp3'), *GAP.get(f, (MAXGAP, KEEP))); save(f'{H}/tl/{f}.wav', x, f'atempo={tp}'); y = load(f'{H}/tl/{f}.wav')
        y *= .11 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)); y = np.tanh(y * 1.1) / 1.1
        i = int(t * SR); d = len(y) / SR; z = y
        mix[i:i + len(z)] += z; hop = SR // FPS; n = len(y) // hop + 1
        e = np.array([np.sqrt(np.mean(y[max(0, k * hop - hop // 2):(k + 1) * hop] ** 2) + 1e-9) for k in range(n)]); e = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1.2)
        lines.append(dict(id=f, who=f.split('_')[1], t0=round(t, 3), t1=round(t + d, 3), env=[round(float(v), 2) for v in e], words=[[w, round(t + mp(a) / tp, 3), round(t + mp(b) / tp, 3)] for w, a, b in words(L[f])]))
        t += d
    t += post; scenes.append(dict(id=sid, t0=round(st, 3), t1=round(t, 3), lines=lines)); print(sid, round(st, 2), round(t - st, 2), ' | '.join(f"{l['id']} {l['t0'] - st:.2f}-{l['t1'] - st:.2f}" for l in lines))
save(f'{H}/vo.wav', mix[:int(t * SR)])
os.makedirs(f'{H}/../anim', exist_ok=True)
open(f'{H}/../anim/timing.js', 'w').write('export default ' + json.dumps(dict(fps=FPS, total=round(t, 3), scenes=scenes), ensure_ascii=False) + ';\n'); print('TOTAL', round(t, 2))
