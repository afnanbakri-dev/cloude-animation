# Campuran audio EP8: suara + muzik (bertukar kafe/kisah, turun bila orang bercakap) + bunyi -> hf/mix.m4a
import json, os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw')
T = json.loads(re.sub(r'^export default |;\s*$', '', open(os.path.join(H, '..', 'anim', 'timing.js'), encoding='utf-8').read().strip()))
S = {s['id']: s['t0'] for s in T['scenes']}; TOT = T['total']
KISAH = [(S['s01'], S['s02']), (S['s04'] - .3, S['s11'])]
LN = {l['id']: l for s in T['scenes'] for l in s['lines']}; S0 = {l['id']: s['t0'] for s in T['scenes'] for l in s['lines']}
def wt(line, word, n=0): return [w[1] for w in LN[line]['words'] if re.sub(r'[^\w]', '', w[0].lower()) == word][n] + (S0[line] if LN[line]['t0'] < S0[line] else 0)
ev = []
hit = lambda f, s, t, v: ev.append((f, S[s] + t, v, None))
at = lambda f, t, v: ev.append((f, t, v, None))
bed = lambda f, a, b, v: ev.append((f, a, v, b - a))
bed('x_wind', S['s01'], S['s02'], 1.6); bed('x_wind', S['s04'] - .3, S['s06'], 1.5); bed('x_wind', S['s08'], S['s10'], .7)
for a, b in [(S['s02'], S['s04'] - .3), (S['s11'], TOT)]: bed('x_cafe', a, b, .8); bed('x_fry', a, b, 1.6)
hit('x_thunder', 's01', 0, .3); hit('x_reveal', 's01', .72, .2); hit('x_whoosh', 's01', 2.6, .3)
hit('x_whoosh', 's02', -.12, .4); hit('x_coin', 's02', .35, 1.5); hit('x_pop', 's02', .6, 1.3); at('x_coin', wt('s02_ameng', 'semua'), 1.7)
hit('x_pop', 's03', .1, 1.0); hit('x_whoosh', 's03', 8.65, .4)
bed('x_steps', S['s04'], S['s04'] + 2.9, 1.3); hit('x_thunder', 's04', 3.0, .28); at('x_reveal', wt('s04_raja', 'suara'), .25)
bed('x_steps', S['s05'], S['s06'], 1.8); hit('x_whoosh', 's05', -.1, .25)
hit('x_whoosh', 's06', -.1, .3); hit('x_thunder', 's06', 0, .4); bed('x_rain', S['s06'], S['s07'] + .2, 4.0); bed('x_water', S['s06'] + 2.9, S['s07'], 4.5)
hit('x_whoosh', 's07', -.1, .35); bed('x_water', S['s07'], S['s09'], 3.6); bed('x_steps', S['s07'], S['s07'] + 2.6, 1.2)
bed('x_wind', wt('s08b_tani', 'si') - .3, wt('s08b_tani', 'si') + 1.5, 4.5); bed('x_water', S['s09'], S['s11'], 2.6)
at('x_reveal', wt('s09_musafir', 'awan') - .1, .18)
hit('x_whoosh', 's10', 1.45, .3)
for i in range(3): at('x_pop', wt('s10_tani', 'pertiga', i), 1.6); at('x_coin', wt('s10_tani', 'pertiga', i) + .25, 1.0)
hit('x_whoosh', 's11', -.1, .4); hit('x_slide', 's11', .5, 6)
for w in ('sedekah', 'makan', 'modal'): at('x_slide', wt('s11a_ameng', w) - .35, 6); at('x_pop', wt('s11a_ameng', w), 1.6)
hit('x_whoosh', 's12', -.1, .35); at('x_scratch', wt('s12c_ameng', 'eh') - .05, .16); at('x_kids', wt('s12c_ameng', 'eh') - .6, .45); hit('x_coin', 's12', 8.0, 1.3)
hit('x_whoosh', 's13', -.1, .35); hit('x_pop', 's13', .4, 1.5); hit('x_pop', 's13', .75, 1.7); hit('x_pop', 's13', 3.75, 1.0)
hit('x_whoosh', 's14', .3, .35); hit('x_reveal', 's14', .85, .35); at('x_coin', wt('s14a_ameng', 'infaq'), 1.4); at('x_pop', wt('s14b_raja', 'imbas'), 1.4); at('x_tick', wt('s14b_raja', 'screenshot'), .22)
gate = '+'.join(f'(clip((t-{a-.25:.2f})/.5,0,1)*clip(({b+.25:.2f}-t)/.5,0,1))' for a, b in KISAH)
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/vo.wav', '-i', f'{RAW}/m_kafe.mp3', '-i', f'{RAW}/m_kisah.mp3']
for f, *_ in ev: cmd += ['-i', f'{RAW}/{f}.mp3']
fl = [f"[1]aloop=-1:2e9,atrim=0:{TOT},volume='0.26*(1-min(1,{gate}))':eval=frame[a]", f"[2]aloop=-1:2e9,atrim=0:{TOT},volume='0.32*min(1,{gate})':eval=frame[b]",
      f"[a][b]amix=2:normalize=0,afade=t=out:st={TOT-1.6}:d=1.6[m]", '[0]aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,asplit=2[vo][k]', '[m]aresample=48000[m2];[m2][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[md]']
nm = []
for i, (f, t, v, d) in enumerate(ev):
    c = f'[{i+3}]aresample=48000,aformat=channel_layouts=stereo,'
    if d: c += f'aloop=-1:2e9,atrim=0:{d:.3f},afade=t=in:d=0.3,afade=t=out:st={d-.4:.3f}:d=0.4,'
    ms = int(max(0, t) * 1000); fl.append(c + f'volume={v},adelay={ms}|{ms}[e{i}]'); nm.append(f'[e{i}]')
fl.append('[vo][md]' + ''.join(nm) + f'amix={len(nm)+2}:normalize=0:duration=longest,atrim=0:{TOT},alimiter=limit=0.89[o]')
out = os.path.join(H, '..', 'hf', 'mix.m4a'); os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '224k', out], check=True); print('mix ok', len(ev), TOT)
