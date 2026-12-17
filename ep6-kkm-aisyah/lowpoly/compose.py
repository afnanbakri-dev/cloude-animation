# Promo KKM 2: campuran audio (VO + SFX + muzik) -> final/mix.wav + ../hf/mix.m4a. SFX/muzik guna semula EP5 (audio/sfx).
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, '..', 'audio'); SFX = os.path.join(HERE, '..', '..', 'ep5-kem-khalifah-muda', 'audio', 'sfx')
T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8'))
SC = {s['id']: s for s in T['scenes']}; TOT = T['total']
def wt(sc, txt, default=None):
    s = SC[sc]; lines = s['lines'] + ([s['vo']] if 'vo' in s else [])
    for ln in lines:
        for w in ln['words']:
            if w['text'].lower().startswith(txt.lower()): return w['t0']
    return s['start'] if default is None else default
def ln(sc, who): return next(l for l in SC[sc]['lines'] if l['who'] == who)
ev = []
def bed(f, a, b, v, fd=0.3): ev.append((f, a, v, b - a, fd))
def hit(f, t, v): ev.append((f, t, v, None, 0))
bed('morning.mp3', SC['s01']['start'], SC['s02']['end'], 0.35)
hit('pop.mp3', SC['s01']['start'] + 0.3, 0.5)                       # notifikasi telefon Mak
hit('scratch.mp3', ln('s01', 'aisyah')['start'] - 0.25, 0.45)      # whip pan
hit('tick.mp3', SC['s02']['start'] + 0.4, 0.35)
for j in range(3): hit('pop.mp3', SC['s02']['start'] + 0.5 + j * 0.45, 0.45)
bed('surau.mp3', SC['s03']['start'], SC['s03']['end'], 0.25)       # suasana kenduri (redup = sound drop)
bed('night.mp3', SC['s04']['start'], SC['s04']['end'], 0.45)
for j in range(3): hit('pop.mp3', SC['s04']['start'] + 0.6 + j * 0.6, 0.55)
hit('door.mp3', SC['s06']['start'], 0.6)
hit('reveal.mp3', wt('s06', 'Kem', SC['s06']['start'] + 0.3) - 0.15, 0.6)
for k in ('s07', 's08', 's09', 's10'): hit('whoosh.mp3', SC[k]['start'] - 0.15, 0.4)
bed('cheer.mp3', SC['s07']['start'], SC['s08']['end'], 0.3)
bed('forest.mp3', SC['s10']['start'], SC['s10']['end'], 0.55)
for w in ('Makan', 'Tiga', 'umur', 'Dua'): hit('pop.mp3', wt('s11', w) - 0.1, 0.45)
bed('surau.mp3', SC['s12']['start'], SC['s12']['end'], 0.3)
hit('reveal.mp3', SC['s12']['start'] + 0.2, 0.4)
hit('scratch.mp3', ln('s12', 'ameng')['start'] - 0.25, 0.35)
bed('cheer.mp3', SC['s13']['start'], SC['s13']['end'], 0.3, 0.8)
hit('reveal.mp3', wt('s13', 'WhatsApp') - 0.3, 0.45)
for k in ('s02', 's03', 's05', 's06', 's11', 's13'): hit('whoosh.mp3', SC[k]['start'] - 0.3, 0.3)

def mix(out):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(AUD, 'vo_track.wav'), '-i', os.path.join(SFX, 'music.mp3')]
    for f_, *_ in ev: cmd += ['-i', os.path.join(SFX, f_)]
    # muzik turun masa kenduri senyap (s03) & naik di s12 (cermin)
    s3a, s3b = SC['s03']['start'], SC['s04']['end']
    fl = [f"[1]aloop=loop=-1:size=2e9,atrim=0:{TOT},afade=t=in:d=1.0,afade=t=out:st={TOT - 2.5}:d=2.5,"
          f"volume='if(between(t,{s3a},{s3b}),0.10,0.24)':eval=frame[mus]",
          '[0]asplit=2[vo][vosc]', '[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[musd]']
    names = []
    for i, (f_, st, v, dur, fd) in enumerate(ev):
        ch = f'[{i + 2}]'
        if dur: ch += f'aloop=loop=-1:size=2e9,atrim=0:{dur:.3f},afade=t=in:d={fd},afade=t=out:st={max(0, dur - fd):.3f}:d={fd},'
        ch += f'volume={v},adelay={int(max(0, st) * 1000)}|{int(max(0, st) * 1000)}[e{i}]'
        fl.append(ch); names.append(f'[e{i}]')
    fl.append('[vo][musd]' + ''.join(names) + f'amix=inputs={len(names) + 2}:normalize=0:duration=first,alimiter=limit=0.95[a]')
    subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', out], check=True)
if __name__ == '__main__':
    FIN = os.path.join(HERE, 'final'); os.makedirs(FIN, exist_ok=True)
    m = os.path.join(FIN, 'mix.wav'); mix(m)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', m, '-c:a', 'aac', '-b:a', '192k', os.path.join(HERE, '..', 'hf', 'mix.m4a')], check=True)
    print('mix ok', len(ev), 'sfx', TOT)
