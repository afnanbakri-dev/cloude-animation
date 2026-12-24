# Helper lakaran SVG (dari EP5 lakaran/make.py)
import sys, html, math
E = html.escape
INK = '#2b2b2b'

def L(*pts, w=3, c=INK, fill='none', close=False):
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + (' Z' if close else '')
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x, y, r, w=3, fill='none', c=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{fill}"/>'
def T(x, y, s, size=16, anchor='middle', c=INK, wgt=700):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" font-weight="{wgt}">{E(s)}</text>'
def R(x, y, w, h, sw=3, fill='none', rx=4, c=INK): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" stroke="{c}" stroke-width="{sw}" fill="{fill}"/>'

def fig(x, y, s=1.0, hat=None, arms='down', legs='stand', face=None, label=None, tag=None):
    """Orang lidi: (x,y) = tapak kaki. hat: cap/kopiah/tudung. arms: down/up/wave/phone/point/hold/hips/fold."""
    h = 120 * s; hr = 15 * s; top = y - h; hy = top + hr; neck = hy + hr; hip = y - 50 * s
    o = [C(x, hy, hr, fill='#fff')]
    if hat == 'cap': o.append(L((x - hr, hy - 4 * s), (x - hr * .7, hy - hr), (x + hr * .7, hy - hr), (x + hr, hy - 4 * s), (x + hr * 1.6, hy - 4 * s), fill='#555'))
    if hat == 'kopiah': o.append(R(x - hr * .85, hy - hr * 1.35, hr * 1.7, hr * .7, sw=2.5, fill='#fff'))
    if hat == 'tudung': o.append(L((x - hr * 1.1, hy + hr * 1.5), (x - hr * 1.15, hy - hr * .3), (x, hy - hr * 1.2), (x + hr * 1.15, hy - hr * .3), (x + hr * 1.1, hy + hr * 1.5), fill='#ddd', w=2.5)); o.append(C(x, hy + 1, hr * .72, w=2, fill='#fff'))
    if face == 'happy': o.append(L((x - 6 * s, hy + 4 * s), (x, hy + 8 * s), (x + 6 * s, hy + 4 * s), w=2))
    elif face == 'sad': o.append(L((x - 6 * s, hy + 8 * s), (x, hy + 4 * s), (x + 6 * s, hy + 8 * s), w=2))
    elif face == 'shock': o.append(C(x, hy + 6 * s, 3.5 * s, w=2))
    elif face == 'sleep': o.append(L((x - 7 * s, hy - 1), (x - 2 * s, hy - 1), w=2) + L((x + 2 * s, hy - 1), (x + 7 * s, hy - 1), w=2))
    if face and face != 'sleep': o.append(C(x - 5 * s, hy - 2 * s, 1.5, w=2, fill=INK) + C(x + 5 * s, hy - 2 * s, 1.5, w=2, fill=INK))
    o.append(L((x, neck), (x, hip), w=3.5))
    sh = neck + 10 * s; a = 34 * s
    A = {'down': [(-a * .5, a), (a * .5, a)], 'up': [(-a * .7, -a), (a * .7, -a)], 'wave': [(-a * .5, a), (a * .6, -a)],
         'phone': [(-a * .2, a * .55), (a * .2, a * .55)], 'point': [(-a * .5, a), (a * 1.1, -a * .1)], 'hold': [(-a * .9, a * .1), (a * .9, a * .1)],
         'hips': [(-a * .6, a * .5), (a * .6, a * .5)], 'fold': [(-a * .1, a * .35), (a * .1, a * .35)], 'flag': [(-a * .5, a), (a * .6, -a * .6)]}[arms]
    for dx, dy in A:
        mid = (x + dx * .5 + (8 * s if arms in ('hips', 'fold') else 0) * (1 if dx > 0 else -1), sh + dy * .45 + (10 * s if arms in ('hips', 'phone', 'fold') else 0))
        o.append(L((x, sh), mid, (x + dx, sh + dy), w=3))
    if arms == 'phone': o.append(R(x - 7 * s, sh + a * .3, 14 * s, 20 * s, sw=2, fill='#9fd8ff'))
    if arms == 'flag':
        px, py = x + a * .6, sh - a * .6
        o.append(L((px, py + 40 * s), (px, py - 50 * s), w=2.5) + L((px, py - 50 * s), (px + 34 * s, py - 40 * s), (px, py - 28 * s), fill='#7cc47c', w=2))
    lg = 26 * s
    if legs == 'stand': o.append(L((x - lg * .5, y), (x, hip), (x + lg * .5, y), w=3.5))
    elif legs == 'walk': o.append(L((x - lg * .8, y), (x, hip), (x + lg * .7, y - 4), w=3.5))
    elif legs == 'sit': o.append(L((x - lg, hip), (x, hip), w=3.5) + L((x - lg, hip), (x - lg, y), w=3.5) + L((x + 4, hip), (x + lg * .8, hip + 2), (x + lg * .8, y), w=3.5))
    if label: o.append(T(x, y + 18, label, 12, wgt=400))
    if tag: o.append(R(x - 13 * s, sh + 8 * s, 26 * s, 12 * s, sw=1.5, fill='#ffe066', rx=2))
    return ''.join(o)

def bubble(x, y, s, w=None, up=False):
    w = w or max(70, len(s) * 7.2 + 20)
    return (f'<rect x="{x - w / 2:.0f}" y="{y - 16}" width="{w:.0f}" height="30" rx="14" fill="#fff" stroke="{INK}" stroke-width="2"/>' + T(x, y + 5, s, 13))
def card(y, s, bg='#1f6a3a', fg='#fff', size=17, h=40):
    return f'<rect x="14" y="{y}" width="242" height="{h}" rx="8" fill="{bg}"/>' + T(135, y + h / 2 + 6, s, size, c=fg)
def floor(y=420): return L((0, y), (270, y), w=2, c='#888')
def clock(x, y, t):
    return C(x, y, 20, w=2.5, fill='#fff') + L((x, y), (x, y - 13), w=2.5) + L((x, y), (x + 10, y + 4), w=2.5) + T(x, y + 38, t, 13)
def sofa(x, y, w=150): return R(x, y - 45, w, 45, fill='#e8ddd0', sw=2.5) + R(x - 10, y - 60, 20, 60, fill='#e8ddd0', sw=2.5) + R(x + w - 10, y - 60, 20, 60, fill='#e8ddd0', sw=2.5)
def tree(x, y, s=1): return L((x, y), (x, y - 70 * s), w=4) + C(x, y - 90 * s, 32 * s, fill='#cfe8c4', w=2.5)
def sun(x, y): return C(x, y, 18, fill='#ffe9a6', w=2) + ''.join(L((x + 26 * math.cos(a), y + 26 * math.sin(a)), (x + 34 * math.cos(a), y + 34 * math.sin(a)), w=2) for a in [i * math.pi / 4 for i in range(8)])
def moon(x, y): return C(x, y, 16, fill='#f3f0d0', w=2)
def window(x, y, night=False): return R(x, y, 70, 60, sw=2.5, fill='#2a3550' if night else '#d7ecff') + L((x + 35, y), (x + 35, y + 60), w=2) + (moon(x + 18, y + 18).replace('r="16"', 'r="8"') if night else '')
def logo(y):
    return (f'<rect x="30" y="{y}" width="210" height="96" rx="20" fill="#1f6a3a" stroke="#d9a21b" stroke-width="5"/>' +
            T(135, y + 32, 'Kem', 20, c='#fff') + T(135, y + 62, 'Khalifah Muda', 26, c='#ffd84a') + T(135, y + 84, 'Taat kepada Allah, memimpin dengan amanah', 9.5, c='#fff', wgt=400))
def info_rows(y, rows):
    return ''.join(f'<rect x="20" y="{y + i * 38}" width="230" height="32" rx="8" fill="#fff" stroke="#1f6a3a" stroke-width="2"/>' + T(32, y + i * 38 + 21, r, 13.5, anchor='start') for i, r in enumerate(rows))

