# EP5: rapatkan jeda panjang dalam setiap baris VO, laju 1.08x, susun timeline -> timing.json + vo_track.wav
import json, subprocess, numpy as np, os, sys
SR = 44100; TEMPO = 1.08; MAXGAP = 0.40; KEEP = 0.28; FPS = 24
HERE = os.path.dirname(os.path.abspath(__file__))
L = [l for l in json.load(open(os.path.join(HERE, 'lines.json'))) if l['take'] == 1]
NOTIGHT = {'ep5_s07_raja.mp3'}   # jeda '...' dikekalkan (montaj 4 aktiviti)
PITCH = {'danish': 1.22}           # suara budak: naik pic, durasi sama
OUT = os.path.join(HERE, 'tl'); os.makedirs(OUT, exist_ok=True)

def load(fn):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def tighten(x, maxgap=MAXGAP):
    hop = int(SR * 0.01); n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms); thr = max(db.max() - 38, -50)
    loud = db > thr
    idx = np.where(loud)[0]; a, b = idx[0], idx[-1] + 1
    a = max(0, a - 3); b = min(n, b + 8)              # sedikit nafas di depan/belakang
    segs = []  # (src_start, src_end) dalam sampel yang dikekalkan
    i = a; cur = a
    while i < b:
        if not loud[i]:
            j = i
            while j < b and not loud[j]: j += 1
            if (j - i) * 0.01 > maxgap and j < b:
                k = int(KEEP / 0.01)
                segs.append((cur, i + k // 2)); cur = j - k // 2
            i = j
        else: i += 1
    segs.append((cur, b))
    parts = [x[s * hop:e * hop] for s, e in segs]
    # peta masa: src -> dst
    m = []; t = 0
    for s, e in segs: m.append((s * 0.01, e * 0.01, t)); t += (e - s) * 0.01
    def mp(ts):
        for s, e, d in m:
            if ts < s: return d
            if ts <= e: return d + ts - s
        return t
    return np.concatenate(parts), mp

timeline = []
SC = ['s01', 's02', 's03', 's04', 's05', 's06', 's07', 's11', 's12', 's13']   # s07 dipecah jadi s07-s10 ikut perkataan
PRE = dict(s01=1.2, s02=0.3, s03=0.2, s04=0.3, s06=0.2, s07=0.25, s12=0.4)
POST = dict(s04=0.3, s06=0.5, s07=0.5, s13=1.6)
GAP = 0.22
t = 0.0; track = []
for sc in SC:
    st = t; t += PRE.get(sc, 0.12)
    lines = []
    for l in [l for l in L if l['scene'].startswith(sc)]:
        x, mp = tighten(load(os.path.join(HERE, l['file'])), 9.0 if l['file'] in NOTIGHT else MAXGAP)
        fn = os.path.join(OUT, l['file'].replace('.mp3', '.wav'))
        import wave
        with wave.open('/tmp/_t.wav', 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        pf = PITCH.get(l['who'])
        af = f'atempo={TEMPO}' if not pf else f'asetrate={int(SR * pf)},aresample={SR},atempo={TEMPO / pf:.4f}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_t.wav', '-af', af, fn], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fn], capture_output=True, text=True).stdout)
        words = []; inb = False
        for w_ in l['words']:
            if w_.get('type', 'word') != 'word' or not w_['text'].strip(): continue
            tx = w_['text']
            tag = inb or tx.startswith('[')            # tag berbilang perkataan: [short pause], [laughs softly]
            if tx.startswith('['): inb = True
            if ']' in tx: inb = False
            words.append(dict(text=w_['text'], tag=tag, t0=round(t + mp(w_['start']) / TEMPO, 3), t1=round(t + mp(w_['end']) / TEMPO, 3)))
        lines.append(dict(who=l['who'], file=os.path.basename(fn), start=round(t, 3), dur=round(d, 3), words=words))
        track.append((t, fn)); t += d + GAP
    t += POST.get(sc, 0.1) - GAP if lines else POST.get(sc, 0)
    timeline.append(dict(id=sc, start=round(st, 3), end=round(t, 3), lines=lines))
# pecah s07 (satu baris VO) kepada 4 babak montaj ikut perkataan pertama setiap frasa
i7 = [i for i, s in enumerate(timeline) if s['id'] == 's07'][0]; s7 = timeline[i7]
ws = s7['lines'][0]['words']
def wt(txt): return next(w['t0'] for w in ws if not w['tag'] and w['text'].lower().startswith(txt))
cutsx = [s7['start'], wt('kerja') - 0.12, wt('betulkan') - 0.12, wt('dan') - 0.12, s7['end']]
parts = [dict(id=f's{k:02d}', start=round(cutsx[j], 3), end=round(cutsx[j + 1], 3), lines=s7['lines'] if j == 0 else []) for j, k in enumerate((7, 8, 9, 10))]
for p_ in parts[1:]: p_['lines'] = [dict(s7['lines'][0], words=[])]   # mulut Raja tak tunjuk (VO)
parts[0]['lines'] = [dict(s7['lines'][0], words=[])]
timeline[i7:i7 + 1] = parts
json.dump(dict(fps=FPS, total=round(t, 3), scenes=timeline), open(os.path.join(HERE, 'timing.json'), 'w'), indent=1, ensure_ascii=False)
# trek VO penuh
cmd = ['ffmpeg', '-v', 'error', '-y']
for _, f in track: cmd += ['-i', f]
fl = ''.join(f'[{i}]adelay={int(s * 1000)}|{int(s * 1000)}[d{i}];' for i, (s, f) in enumerate(track))
fl += ''.join(f'[d{i}]' for i in range(len(track))) + f'amix=inputs={len(track)}:normalize=0,apad=whole_dur={t}[o]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '[o]', '-ar', '44100', os.path.join(HERE, 'vo_track.wav')], check=True)
for s in timeline: print(s['id'], s['start'], s['end'], round(s['end'] - s['start'], 2))
print('TOTAL', round(t, 2))
