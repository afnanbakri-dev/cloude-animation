# Campuran audio EP7: suara + muzik (bertukar kafe/kisah, turun bila orang bercakap) + bunyi -> hf/mix.m4a
import json, os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw')
T = json.loads(re.sub(r'^export default |;\s*$', '', open(os.path.join(H, '..', 'anim', 'timing.js'), encoding='utf-8').read().strip()))
S = {s['id']: s['t0'] for s in T['scenes']}; TOT = T['total']
KISAH = [(S['s01'], S['s02']), (S['s04'] - .3, S['s08']), (S['s09'], S['s11'])]
ev = []
hit = lambda f, s, t, v: ev.append((f, S[s] + t, v, None))
bed = lambda f, a, b, v: ev.append((f, a, v, b - a))
for a, b in KISAH: bed('x_wind', a, b, 1.5)
for a, b in [(S['s02'], S['s04']), (S['s08'], S['s09']), (S['s11'], TOT)]: bed('x_cafe', a, b, .9)
hit('x_reveal', 's01', 0, .22); hit('x_coin', 's01', .5, 1.6); hit('x_coin', 's01', 2.25, 1.9); hit('x_whoosh', 's01', 2.15, .3)
hit('x_whoosh', 's02', -.12, .4); hit('x_slide', 's02', 2.0, 5); hit('x_pop', 's02', 3.9, 1.4)
hit('x_tick', 's03', .1, .25); hit('x_pop', 's03', 2.85, 1.2); hit('x_whoosh', 's03', 8.9, .4)
hit('x_dig', 's04', .9, .5); hit('x_dig', 's04', 2.9, .75); hit('x_coin', 's04', 3.0, 2.0); hit('x_whoosh', 's04', 3.5, .28); hit('x_reveal', 's04', 4.05, .5)
hit('x_coin', 's05', .3, 1.4); hit('x_whoosh', 's05', 2.95, .3); hit('x_pop', 's05', 3.4, 1.2)
hit('x_whoosh', 's06', -.1, .3); hit('x_pop', 's06', .35, 1.2)
hit('x_scratch', 's07', -.1, .22); hit('x_coin', 's07', 3.1, 1.8); hit('x_coin', 's07', 4.1, 1.8); hit('x_whoosh', 's07', 4.1, .35)
hit('x_scratch', 's08', .0, .3); hit('x_pop', 's08', 1.5, 1.8)
hit('x_whoosh', 's09', -.1, .3); hit('x_tick', 's09', 2.55, .2); hit('x_reveal', 's09', 6.3, .25)
hit('x_reveal', 's10', 0, .4); bed('x_cheer', S['s10'], S['s10'] + 3.9, 1.1); hit('x_coin', 's10', 4.2, 1.9)
hit('x_whoosh', 's11', -.1, .35); hit('x_slide', 's11', 2.3, 7); hit('x_slide', 's11', 5.9, 7)
for t in (.05, .9): hit('x_slide', 's12', t, 7)
hit('x_scratch', 's12', 1.85, .25); hit('x_dig', 's12', 2.12, .45); hit('x_slide', 's12', 2.55, 7); hit('x_coin', 's12', 5.9, 1.3); hit('x_pop', 's12', 5.95, 1.6)
hit('x_whoosh', 's13', -.1, .35); hit('x_pop', 's13', .45, 1.5); hit('x_pop', 's13', .7, 1.5); hit('x_reveal', 's13', 3.15, .4)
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
