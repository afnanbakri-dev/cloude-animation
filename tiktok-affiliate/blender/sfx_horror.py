"""Synthesise horror SFX (mono 44.1k WAV) with numpy only. Usage: python sfx_horror.py <outdir>"""
import sys, wave, numpy as np

SR = 44100
out = sys.argv[1]
rng = np.random.default_rng(3)


def save(name, x, gain=0.9):
    x = np.asarray(x, dtype=np.float64)
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    with wave.open(f"{out}/{name}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def t(sec):
    return np.arange(int(SR * sec)) / SR


def env(n, a=0.01, r=0.2):
    e = np.ones(n); ai = int(a * SR); ri = int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e


def lowpass(x, alpha):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += alpha * (v - acc); y[i] = acc
    return y


# drone: 10 s, detuned low sines + slow noise swell, loop-friendly fades
tt = t(10)
d = (np.sin(2 * np.pi * 55 * tt) + 0.7 * np.sin(2 * np.pi * 55.7 * tt) + 0.5 * np.sin(2 * np.pi * 82.4 * tt + 1)
     + 0.3 * np.sin(2 * np.pi * 110.9 * tt))
d *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.15 * tt)
noise = lowpass(rng.standard_normal(len(tt)), 0.02) * 3
save("drone", (d + noise) * env(len(tt), 1.5, 1.5), 0.8)

# clock tick
tt = t(0.08)
tick = np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 90) + 0.4 * rng.standard_normal(len(tt)) * np.exp(-tt * 200)
save("tick", tick, 0.7)

# heartbeat (lub-dub)
tt = t(0.9)
def thump(t0, f=55, dec=18):
    s = np.zeros_like(tt); m = tt >= t0; x = tt[m] - t0
    s[m] = np.sin(2 * np.pi * f * x * (1 - 0.3 * x)) * np.exp(-x * dec)
    return s
save("heartbeat", thump(0.0) + 0.8 * thump(0.22, 50), 0.95)

# scratching: bursts of band-ish noise
tt = t(1.6)
n = rng.standard_normal(len(tt))
hp = n - lowpass(n, 0.15)
am = (np.sin(2 * np.pi * 7 * tt) > 0.2).astype(float) * (0.6 + 0.4 * rng.random(len(tt)))
am = lowpass(am, 0.01)
save("scratch", hp * am * env(len(tt), 0.02, 0.2), 0.7)

# stinger: dissonant cluster swell + hit
tt = t(2.2)
cl = sum(np.sin(2 * np.pi * f * tt) for f in (233, 247, 262, 349, 370, 494)) / 6
sw = np.minimum(1, tt / 0.12) * np.exp(-tt * 1.4)
hit = rng.standard_normal(len(tt)) * np.exp(-tt * 12) * 0.6 + np.sin(2 * np.pi * 45 * tt) * np.exp(-tt * 4)
save("stinger", cl * sw + hit, 0.95)

# door creak: sawtooth with wobbling pitch
tt = t(1.4)
f = 180 + 90 * np.sin(2 * np.pi * 1.3 * tt) + 40 * rng.standard_normal(len(tt)).cumsum() / SR * 30
ph = 2 * np.pi * np.cumsum(f) / SR
saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
save("creak", lowpass(saw, 0.25) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * tt))) * env(len(tt), 0.05, 0.3), 0.6)

# light switch click
tt = t(0.12)
save("switch", rng.standard_normal(len(tt)) * np.exp(-tt * 120) + np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 80), 0.7)

# cute monster squeal: fast falling pitch with vibrato
tt = t(0.9)
f = 1300 * np.exp(-tt * 1.6) + 60 * np.sin(2 * np.pi * 18 * tt)
ph = 2 * np.pi * np.cumsum(f) / SR
sq = np.sign(np.sin(ph)) * 0.4 + np.sin(ph)
save("squeal", lowpass(sq, 0.35) * env(len(tt), 0.01, 0.35), 0.6)

# bubbles / foam fizz
tt = t(1.5)
b = np.zeros_like(tt)
for k in range(26):
    t0 = rng.random() * 1.2; fr = 600 + rng.random() * 1400
    m = tt >= t0; x = tt[m] - t0
    b[m] += np.sin(2 * np.pi * fr * x * (1 + 3 * x)) * np.exp(-x * 40)
save("bubbles", b * env(len(tt), 0.01, 0.3), 0.6)

# calm music box (end)
notes = [72, 76, 79, 84, 79, 76, 74, 77, 81, 77, 76, 72]
tt = t(4.8); mb = np.zeros_like(tt)
for i, nn in enumerate(notes):
    t0 = i * 0.36; fr = 440 * 2 ** ((nn - 69) / 12)
    m = tt >= t0; x = tt[m] - t0
    mb[m] += (np.sin(2 * np.pi * fr * x) + 0.3 * np.sin(2 * np.pi * fr * 2 * x)) * np.exp(-x * 3.5)
save("musicbox", mb * env(len(tt), 0.01, 0.8), 0.6)

# low whoosh-hit for the tail scare
tt = t(1.2)
wn = lowpass(rng.standard_normal(len(tt)), 0.05) * np.minimum(1, tt / 0.5) * np.exp(-np.maximum(0, tt - 0.5) * 6)
save("tailhit", wn + np.sin(2 * np.pi * 40 * tt) * np.exp(-np.abs(tt - 0.5) * 8), 0.9)
print("ok")
