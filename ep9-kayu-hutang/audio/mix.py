# Campuran audio EP9: suara + muzik (bertukar kafe/kisah, turun bila orang bercakap) + bunyi -> hf/mix.m4a
import json, os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw')
T = json.loads(re.sub(r'^export default |;\s*$', '', open(os.path.join(H, '..', 'anim', 'timing.js'), encoding='utf-8').read().strip()))
S = {s['id']: s['t0'] for s in T['scenes']}; TOT = T['total']
KISAH = [(S['s01'], S['s02']), (S['s04'] - .3, S['s09'] - .1), (S['s10'] + .3, S['s14'])]; SENYAP = (S['s09'] - .3, S['s10'] + .4)   # doa: tiada muzik
LN = {l['id']: l for s in T['scenes'] for l in s['lines']}; S0 = {l['id']: s['t0'] for s in T['scenes'] for l in s['lines']}
def wt(line, word, n=0): return [w[1] for w in LN[line]['words'] if re.sub(r'[^\w]', '', w[0].lower()) == word][n] + (S0[line] if LN[line]['t0'] < S0[line] else 0)
ev = []
hit = lambda f, s, t, v: ev.append((f, S[s] + t, v, None))
at = lambda f, t, v: ev.append((f, t, v, None))
bed = lambda f, a, b, v: ev.append((f, a, v, b - a))
bed('x_ribut', S['s01'], S['s02'], .85); hit('x_whoosh', 's01', .72, .55); hit('x_cebur', 's01', 2.12, .9); hit('x_reveal', 's01', 2.7, .18)
for a, b in [(S['s02'], S['s04'] - .2), (S['s14'], TOT)]: bed('x_kolam', a, b, 6)
hit('x_whoosh', 's02', -.12, .4); at('x_pop', wt('s02a_raja', 'tiga'), 1.2); at('x_tick', wt('s02b_ameng', 'esok') - .1, .2); at('x_tick', wt('s02b_ameng', 'esok', 1) - .1, .2)
hit('x_pop', 's03', .15, 1.0); hit('x_whoosh', 's03', 7.1, .4)
bed('x_wind', S['s04'] - .3, S['s06'], .7); bed('x_steps', S['s04'], S['s04'] + .8, 1.0); at('x_pop', wt('s04b_hutang', 'siapa'), .8)
at('x_reveal', wt('s05a_pinjam', 'allah') - .05, .12); at('x_coin', wt('s05d_hutang', 'ambillah') + .2, 1.5)
hit('x_whoosh', 's06', -.1, .35); bed('x_ombak', S['s06'], S['s07'] + .2, 9); bed('x_wind', S['s06'], S['s07'], 1.6); hit('x_whoosh', 's06', 2.2, .3)
bed('x_ombak', S['s07'], S['s09'], 6); bed('x_steps', S['s07'], S['s07'] + 1.0, .8)
bed('x_pahat', S['s08'], S['s08'] + 2.0, .6)
for i in range(5): at('x_coin', wt('s08_raja', 'masukkan') + .15 + i * .27, .75)
at('x_slide', wt('s08_raja', 'surat') - .35, 6); at('x_pop', wt('s08_raja', 'tutup'), 1.6); hit('x_whoosh', 's08', 4.2, .22)
bed('x_ombak', S['s09'], S['s10'] + .3, 9); hit('x_whoosh', 's09', 10.1, .4); hit('x_cebur', 's09', 10.95, .75)
bed('x_ombak', S['s10'], S['s12'], 8); bed('x_steps', S['s10'] + 1.9, S['s10'] + 4.5, .7)
at('x_pop', wt('s11_hutang', 'eh'), 1.4); at('x_whoosh', wt('s11_hutang', 'boleh') - .3, .3)
bed('x_gergaji', S['s12'], S['s12'] + 1.32, .9); hit('x_reveal', 's12', 1.3, .4); hit('x_coin', 's12', 1.36, 1.9); hit('x_coin', 's12', 1.6, 1.4); at('x_slide', wt('s12_hutang', 'eh'), 5)
bed('x_steps', S['s13'], S['s13'] + 1.0, 1.7); at('x_coin', wt('s13a_pinjam', 'ini'), 1.3); at('x_reveal', wt('s13b_hutang', 'allah') - .05, .2); at('x_coin', wt('s13b_hutang', 'balik') + .1, 1.2)
hit('x_whoosh', 's14', -.1, .4); hit('x_pop', 's14', .1, 1.3); at('x_whoosh', wt('s14a_ameng', 'nah') - .3, .25); at('x_pop', wt('s14a_ameng', 'kayu'), 1.3); at('x_reveal', wt('s14b_raja', 'duit') - .1, .25); at('x_scratch', wt('s14b_raja', 'now') + .1, .1)
hit('x_whoosh', 's15', -.1, .35); hit('x_pop', 's15', .3, 1.5); hit('x_pop', 's15', .75, 1.6); at('x_pop', wt('s15b_ameng', 'tag'), 1.0)
hit('x_whoosh', 's16', .3, .35); hit('x_reveal', 's16', .85, .35); at('x_coin', wt('s16a_ameng', 'infaq'), 1.4); at('x_pop', wt('s16b_raja', 'imbas'), 1.4); at('x_tick', wt('s16b_raja', 'screenshot'), .22)
gate = '+'.join(f'(clip((t-{a-.25:.2f})/.5,0,1)*clip(({b+.25:.2f}-t)/.5,0,1))' for a, b in KISAH)
# lagu kisah ada senyap di 17-18s dan 42-45s: susun semula supaya bahagian penuh jatuh tepat pada mula babak
import numpy as np
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{RAW}/m_kisah.mp3', '-ac', '2', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2); tl = np.zeros((int(TOT * 48000) + 48000, 2), np.float32)
for a, b, pos in [(0, S['s02'] + .3, 0), (S['s04'] - .35, S['s08'] + .1, 18), (S['s08'] - .05, S['s09'] + .4, 0), (S['s10'] - .1, S['s14'] + .2, 18)]:
    n = int((b - a) * 48000); y = x[int(pos * 48000):][:n].copy(); f = 5000; y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; tl[int(a * 48000):][:len(y)] += y
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', '-', f'{H}/kisah_tl.wav'], input=tl.tobytes(), check=True)
sn = f'(1-clip((t-{SENYAP[0]:.2f})/.6,0,1)*clip(({SENYAP[1]+.6:.2f}-t)/.6,0,1))'
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/vo.wav', '-i', f'{RAW}/m_kafe.mp3', '-i', f'{H}/kisah_tl.wav']
for f, *_ in ev: cmd += ['-i', f'{RAW}/{f}.mp3']
fl = [f"[1]aloop=-1:2e9,atrim=0:{TOT},volume='0.26*(1-min(1,{gate}))*{sn}':eval=frame[a]", f"[2]atrim=0:{TOT},volume='0.32*min(1,{gate})*{sn}':eval=frame[b]",
      f"[a][b]amix=2:normalize=0,afade=t=out:st={TOT-1.6}:d=1.6[m]", '[0]aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,asplit=2[vo][k]', '[m]aresample=48000[m2];[m2][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[md]']
nm = []
for i, (f, t, v, d) in enumerate(ev):
    c = f'[{i+3}]aresample=48000,aformat=channel_layouts=stereo,'
    if d: c += f'aloop=-1:2e9,atrim=0:{d:.3f},afade=t=in:d=0.3,afade=t=out:st={d-.4:.3f}:d=0.4,'
    ms = int(max(0, t) * 1000); fl.append(c + f'volume={v},adelay={ms}|{ms}[e{i}]'); nm.append(f'[e{i}]')
fl.append('[vo][md]' + ''.join(nm) + f'amix={len(nm)+2}:normalize=0:duration=longest,atrim=0:{TOT},alimiter=limit=0.89[o]')
out = os.path.join(H, '..', 'hf', os.environ.get('KELUAR', 'mix.m4a')); os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '224k', out], check=True); print('mix ok', len(ev), TOT)
