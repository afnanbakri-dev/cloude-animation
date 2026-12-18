# Draf 3: one continuous ElevenLabs take per voice -> cut into scene phrases, tighten pauses,
# speed up, lay out on a faster timeline, and write timing JSON (scene warp + subtitles + CTA cues).
# usage: python3 build_d3.py N|Z full.mp3 outdir
import sys, json, subprocess, numpy as np
SR = 48000; TEMPO = 1.1
V, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
# phrase [start,end] (s, from ElevenLabs word timestamps) and CTA word starts
W = {
 'N': dict(hook=(.136, 5.605), setiap=(6.607, 7.767), badan=(7.927, 10.727), hati=(11.947, 15.047), kalau=(16.207, 20.647),
           ilmu=(21.98, 26.087), yang=(26.631, 32.334), cta=(33.575, 52.495),
           ctaw=dict(date=34.655, umur=37.108, price=40.895, terhad=44.175, daftar=45.602, wa=47.846)),
 'Z': dict(hook=(.21, 5.365), setiap=(7.167, 8.407), badan=(8.667, 12.2), hati=(13.834, 17.607), kalau=(19.387, 24.327),
           ilmu=(25.98, 30.3), yang=(31.495, 37.936), cta=(39.237, 58.337),
           ctaw=dict(date=40.257, umur=42.577, price=46.297, terhad=49.585, daftar=51.204, wa=53.315)),
}[V]

def load(fn):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
X = load(SRC)

def tighten(x, maxgap=.32, keep=.22):
    hop = int(SR * .01); n = len(x) // hop
    db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, 1)) + 1e-9)
    loud = db > max(db.max() - 36, -50)
    segs = []; i = 0; cur = 0
    while i < n:
        if not loud[i]:
            j = i
            while j < n and not loud[j]: j += 1
            if (j - i) * .01 > maxgap and 0 < i and j < n:
                k = int(keep / .01); segs.append((cur, i + k // 2)); cur = j - k // 2
            i = j
        else: i += 1
    segs.append((cur, n))
    m = []; t = 0
    for s, e in segs: m.append((s * .01, e * .01, t)); t += (e - s) * .01
    def mp(ts):
        for s, e, d in m:
            if ts < s: return d
            if ts <= e: return d + ts - s
        return t
    return np.concatenate([x[s * hop:e * hop] for s, e in segs]), mp

def chunk(a, b, pre=.04, post=.18):
    s0 = max(0, a - pre); y = X[int(s0 * SR):int((b + post) * SR)]
    y, mp = tighten(y)
    tmp = OUT + '/_c.raw'; (y * 32767).astype(np.int16).tofile(tmp)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', tmp, '-af', f'atempo={TEMPO}', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    z = np.frombuffer(r, np.int16).astype(np.float32) / 32768
    return z, (lambda ts: mp(ts - s0) / TEMPO)

track = np.zeros(int(90 * SR), np.float32)
def put(z, t0): i = int(t0 * SR); track[i:i + len(z)] += z; return t0 + len(z) / SR

subs = []; segs = []
# scene 1: hook + "Setiap kita lahir kecil."
z, _ = chunk(*W['hook']); e = put(z, .15)
z, _ = chunk(*W['setiap']); s = e + .25; e = put(z, s)
subs.append([s - .05, None, 'Setiap kita lahir kecil.'])
t = max(e + .25, 4.2); segs.append([0, t, 0, 5])
def scene(key, text, old, mindur, lead=.12, tail=.3):
    global t
    z, _ = chunk(*W[key]); s = t + lead; e = put(z, s)
    if subs[-1][1] is None: subs[-1][1] = t - .05
    subs.append([s - .05, None, text])
    nt = max(e + tail, t + mindur); segs.append([t, nt, old[0], old[1]]); t = nt
scene('badan', 'Badan membesar sendiri. Tak perlu diajar.', (5, 12), 4.2)
scene('hati', 'Tapi hati tak membesar dengan sendirinya.', (12, 20), 5.0)
scene('kalau', 'Kalau yang membesar hanya luaran, apa yang tinggal bila luaran pudar?', (20, 25), 3.6, tail=.15)
subs[-1][1] = t - .05
segs.append([t, t + 1.0, 25, 26]); t += 1.0  # freeze + VHS rewind (no voice)
scene('ilmu', 'Ilmu, adab dan akhlak perlu dipupuk. Dari kecil.', (26, 38), 7.0, lead=.35)
scene('yang', 'Yang membezakan kita bukan setinggi mana kita membesar, tapi apa yang kita bawa dalam diri.', (38, 48), 7.6)
# CTA
z, mp = chunk(*W['cta']); s = t + .25; e = put(z, s)
if subs[-1][1] is None: subs[-1][1] = t - .05
cw = W['ctaw']; ct = {k: round(s - t + mp(v), 2) for k, v in cw.items()}
cs = lambda k: t + ct[k]
subs += [[s - .05, cs('date') - .05, 'Kem Khalifah Muda!'], [cs('date'), cs('umur') - .05, '25-27 Disember.'],
         [cs('umur'), cs('price') - .05, 'Umur 10-16 tahun, lelaki dan perempuan.'], [cs('price'), cs('daftar') - .05, '3 hari 2 malam, RM280 je! Tempat terhad!'],
         [cs('daftar'), cs('wa') - .05, 'Daftar sebelum 24 Disember.'], [cs('wa'), None, 'WhatsApp 018-2767116']]
dur = round(e + 1.6, 2)
subs[-1][1] = dur - .1
segs.append([t, dur, 48, 48 + dur - t])
for x in subs: x[0], x[1] = round(x[0], 2), round(x[1], 2)
for x in segs: x[:] = [round(v, 3) for v in x]
json.dump(dict(dur=dur, segs=segs, subs=subs, cta=ct), open(f'{OUT}/timing_{V}.json', 'w'), indent=1)
y = track[:int(dur * SR)]
(np.clip(y, -1, 1) * 32767).astype(np.int16).tofile(OUT + '/_c.raw')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', OUT + '/_c.raw', f'{OUT}/vo_{V}.wav'], check=True)
print(V, 'dur', dur); print(json.dumps(segs)); print(ct)
