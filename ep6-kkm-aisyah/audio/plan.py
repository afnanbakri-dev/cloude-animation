# Promo KKM 2 "Aisyah Tak Berani?": rapatkan jeda VO, laju 1.08x, susun timeline -> ../lowpoly/timing.json + vo_track.wav
# VO: ElevenLabs eleven_v3, flow DPjLO1soRQyNprBtMxJ1 (raw/*.mp3). Masa perkataan dianggar ikut tenaga audio,
# kecuali s07 (guna masa sebenar ElevenLabs untuk pecah montaj 4 aktiviti).
import json, subprocess, numpy as np, os, wave, re
SR = 44100; TEMPO = 1.08; MAXGAP = 0.40; KEEP = 0.28; FPS = 24
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [  # (scene, who, file, text tanpa tag)
 ('s01', 'mak', 's01a_mak', 'Aisyah! Cikgu pilih Aisyah jadi ketua kelas tahun depan!'),
 ('s01', 'aisyah', 's01b_aisyah', 'Hah?! Tak nak lah Mak! Malu lah!'),
 ('s02', 'ameng', 's02a_ameng', 'Dah besar panjang pun, Mak lagi yang kemas beg?'),
 ('s02', 'aisyah', 's02b_aisyah', 'Alaa... Mak buat lagi cepat.'),
 ('s03', 'mak', 's03a_mak', 'Aisyah... bacalah doa makan.'),
 ('s03', 'aisyah', 's03b_aisyah', 'Mak je lah...'),
 ('s04', 'mak', 's04_mak', 'Pandai kat sekolah... tapi tak berani bercakap. Semua nak Mak buatkan.'),
 ('s05', 'danish', 's05a_danish', 'Kak, Danish dulu pun teruk. Lepas pergi kem tu, terus lain!'),
 ('s05', 'aisyah', 's05b_aisyah', 'Kem apa?'),
 ('s06', 'raja', 's06_raja', 'Kem Khalifah Muda! Lelaki perempuan boleh join. Kat situ, dia belajar memimpin.'),
 ('s07', 'raja', 's07_raja', 'Belajar bercakap depan orang... buat kerja sama-sama team... jadi imam kawan-kawan... dan kenal ciptaan Allah.'),
 ('s11', 'mak', 's11a_mak', 'Makan, tidur, semua dah sedia ke?'),
 ('s11', 'raja', 's11b_raja', 'Semua dah sedia, Mak Jah. Tiga hari dua malam, umur sepuluh hingga enam belas tahun. Dua ratus lapan puluh ringgit je!'),
 ('s12', 'aisyah', 's12a_aisyah', 'Tok Wan, biar Aisyah baca doa.'),
 ('s12', 'ameng', 's12b_ameng', 'Eh... ni Aisyah ke?'),
 ('s13', 'aisyah', 's13a_aisyah', 'Cuti sekolah ni, jom jadi Khalifah Muda!'),
 ('s13', 'raja', 's13b_raja', 'Dua puluh lima hingga dua puluh tujuh Disember, terhad seratus tiga puluh orang je. WhatsApp kosong satu lapan, dua tujuh enam, tujuh satu satu enam!'),
]
# masa sebenar (saat, audio asal) dari ElevenLabs untuk s07
S07W = [('Belajar', .068, .32), ('bercakap', .36, .8), ('depan', .853, 1.12), ('orang...', 1.173, 2.32), ('buat', 2.347, 2.48),
        ('kerja', 2.54, 2.88), ('sama-sama', 2.928, 3.36), ('team...', 3.424, 3.76), ('jadi', 4.12, 4.64), ('imam', 4.72, 5.04),
        ('kawan-kawan...', 5.08, 5.76), ('dan', 5.9, 6.32), ('kenal', 6.4, 6.8), ('ciptaan', 6.88, 7.36), ('Allah.', 7.413, 7.84)]
NOTIGHT = {'s07_raja'}
PITCH = {'danish': 1.22, 'aisyah': 1.05}
OUT = os.path.join(HERE, 'tl'); os.makedirs(OUT, exist_ok=True)

def load(fn):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def loudmask(x):
    hop = int(SR * 0.01); n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms); return db > max(db.max() - 38, -50), hop, n

def tighten(x, maxgap=MAXGAP):
    loud, hop, n = loudmask(x)
    idx = np.where(loud)[0]; a, b = max(0, idx[0] - 3), min(n, idx[-1] + 9)
    segs = []; i = a; cur = a
    while i < b:
        if not loud[i]:
            j = i
            while j < b and not loud[j]: j += 1
            if (j - i) * 0.01 > maxgap and j < b:
                k = int(KEEP / 0.01); segs.append((cur, i + k // 2)); cur = j - k // 2
            i = j
        else: i += 1
    segs.append((cur, b))
    m = []; t = 0
    for s, e in segs: m.append((s * 0.01, e * 0.01, t)); t += (e - s) * 0.01
    def mp(ts):
        for s, e, d in m:
            if ts < s: return d
            if ts <= e: return d + ts - s
        return t
    return np.concatenate([x[s * hop:e * hop] for s, e in segs]), mp

def est_words(text, y):
    """anggar masa perkataan: agih ikut panjang suku kata dalam kawasan bersuara (audio y yang dah dirapatkan)"""
    loud, hop, n = loudmask(y)
    act = [i * 0.01 for i in np.where(loud)[0]]
    ws = text.split(); wt = [max(1, len(re.findall(r'[aeiouAEIOU]+', w))) + 0.4 * bool(re.search(r'[.,!?]$', w)) for w in ws]
    # masa bersuara sahaja (langkau senyap) supaya perkataan tak jatuh dalam jeda
    tot = sum(wt); out = []; acc = 0
    for w, k in zip(ws, wt):
        i0 = int(len(act) * acc / tot); acc += k; i1 = max(i0, int(len(act) * acc / tot) - 1)
        out.append((w, act[min(i0, len(act) - 1)], act[min(i1, len(act) - 1)] + 0.01))
    return out

SC = ['s01', 's02', 's03', 's04', 's05', 's06', 's07', 's11', 's12', 's13']
PRE = dict(s01=0.9, s02=0.35, s03=0.5, s04=0.3, s05=0.25, s06=0.2, s07=0.25, s11=0.2, s12=0.6, s13=0.3)
POST = dict(s01=0.2, s03=0.5, s04=0.35, s06=0.4, s07=0.5, s12=0.6, s13=1.6)
GAP = 0.2
t = 0.0; track = []; timeline = []
for sc in SC:
    st = t; t += PRE.get(sc, 0.12); lines = []
    for sc_, who, fn, text in [l for l in LINES if l[0] == sc]:
        x, mp = tighten(load(os.path.join(HERE, 'raw', fn + '.mp3')), 9.0 if fn in NOTIGHT else MAXGAP)
        with wave.open('/tmp/_t.wav', 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        pf = PITCH.get(who); out = os.path.join(OUT, fn + '.wav')
        af = f'atempo={TEMPO}' if not pf else f'asetrate={int(SR * pf)},aresample={SR},atempo={TEMPO / pf:.4f}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_t.wav', '-af', af, out], check=True)
        y = load(out); d = len(y) / SR
        if fn == 's07_raja': words = [(w, t + mp(a) / TEMPO, t + mp(b) / TEMPO) for w, a, b in S07W]
        else: words = [(w, t + a, t + b) for w, a, b in est_words(text, y)]
        lines.append(dict(who=who, file=fn + '.wav', start=round(t, 3), dur=round(d, 3), text=text,
                          words=[dict(text=w, tag=False, t0=round(a, 3), t1=round(b, 3)) for w, a, b in words]))
        track.append((t, out)); t += d + GAP
    t += POST.get(sc, 0.1) - GAP
    timeline.append(dict(id=sc, start=round(st, 3), end=round(t, 3), lines=lines))
# pecah s07 jadi 4 babak montaj
i7 = [i for i, s in enumerate(timeline) if s['id'] == 's07'][0]; s7 = timeline[i7]; ws = s7['lines'][0]['words']
def wt(txt): return next(w['t0'] for w in ws if w['text'].lower().startswith(txt))
cx = [s7['start'], wt('buat') - 0.12, wt('jadi') - 0.12, wt('dan') - 0.12, s7['end']]
parts = [dict(id=f's{k:02d}', start=round(cx[j], 3), end=round(cx[j + 1], 3), lines=[dict(s7['lines'][0], words=[])]) for j, k in enumerate((7, 8, 9, 10))]
parts[0]['vo'] = s7['lines'][0]          # simpan perkataan untuk kapsyen
timeline[i7:i7 + 1] = parts
json.dump(dict(fps=FPS, total=round(t, 3), scenes=timeline), open(os.path.join(HERE, '..', 'lowpoly', 'timing.json'), 'w'), indent=1, ensure_ascii=False)
cmd = ['ffmpeg', '-v', 'error', '-y']
for _, f in track: cmd += ['-i', f]
fl = ''.join(f'[{i}]adelay={int(s * 1000)}|{int(s * 1000)}[d{i}];' for i, (s, f) in enumerate(track))
fl += ''.join(f'[d{i}]' for i in range(len(track))) + f'amix=inputs={len(track)}:normalize=0,apad=whole_dur={t}[o]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '[o]', '-ar', '44100', os.path.join(HERE, 'vo_track.wav')], check=True)
for s in timeline: print(s['id'], s['start'], s['end'], round(s['end'] - s['start'], 2))
print('TOTAL', round(t, 2))
