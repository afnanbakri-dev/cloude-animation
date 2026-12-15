import math, os, sys

OUT = os.path.join(os.path.dirname(__file__), 'out')
WID, HEI = 540, 960

# ---------------------------------------------------------------- styles
BASE_PAL = dict(
    sky1='#7ec8f0', sky2='#d8f0fb', sun='#ffe27a', cloud='#ffffff',
    hill_far='#9cc8a8', hill_near='#6fb07a', ground='#8fc66a', path='#e6cf9a',
    wall='#c98b52', roof='#8a4a2e', stilt='#6b3f26', window='#4a2a1a',
    trunk='#8a6440', leaf='#3f9a4a', coconut='#7a5a2a', grass='#5fa04a',
    skin='#c98e64', skin_sh='#a86f4c', hair='#1d1714', beard='#241a15',
    baju='#2f7d5b', sampin='#7d1f2e', sampin_line='#e2b84a', kopiah='#f4f1ea',
    hoodie='#f08a3c', hoodie_dk='#c96a26', jeans='#3b5d8f', jeans_dk='#2c4670',
    cap='#24325a', shoe_a='#3a2a20', shoe_d='#f2f2f2', phone='#222831',
    eye='#2a1a12', mouth='#7a3030', lip='#b06a5a', white='#ffffff', blush='#ff8f8f',
)

def pal(**kw):
    p = dict(BASE_PAL); p.update(kw); return p

STYLES = {
  'flat': dict(pal=pal(), ol=0, hp=6.6, eyes='dot', T=400),
  'cel': dict(pal=pal(sky1='#4fb3ff', sky2='#c9ecff', hill_far='#5fbf8f', hill_near='#36a35e',
                      ground='#78c850', baju='#1f9a63', hoodie='#ff7a2b', sampin='#a01c34'),
              ol=2.7, olc='#1a1020', hp=5.6, eyes='oval', T=400, shade=0.30),
  'anime': dict(pal=pal(sky1='#2d8cf0', sky2='#bfe6ff', cloud='#ffffff', hill_far='#7fb8d8',
                        hill_near='#4fa36a', ground='#6dbb55', hair='#20202c', baju='#2a8c78',
                        hoodie='#ff8a4c', skin='#e9b48f', skin_sh='#c98e6e'),
                ol=1.2, olc='#2a1a22', hp=6.9, eyes='anime', T=410, shade=0.32, chin=0.55),
  'water': dict(pal=pal(sky1='#a9d4ea', sky2='#f3ead8', hill_far='#b8d3c0', hill_near='#8fbf96',
                        ground='#b5d38f', path='#ecdcb4', baju='#4f9a7d', hoodie='#f2a066',
                        sampin='#a64b5a', wall='#d8a878', roof='#a8604a', leaf='#6aa96e',
                        cap='#4a5f8a', jeans='#6f8fbf'),
                ol=0, hp=6.6, eyes='dot', T=400, alpha=0.94, filt='wc', paper=True),
  'story': dict(pal=pal(sky1='#f4d9a8', sky2='#fbefd6', sun='#f7b955', hill_far='#c9c48e',
                        hill_near='#a9b06a', ground='#b8b86a', path='#ecd2a0', baju='#5d8a6a',
                        hoodie='#d9773f', sampin='#8c3b3b', wall='#d79a5e', roof='#9a4e34',
                        leaf='#6e9450', jeans='#57709a', cap='#3f4a6a'),
                ol=1.2, olc='#5a3b2a', hp=5.2, eyes='dot', T=390, filt='rough', paper=True, blush=True, hatch=True),
  'paper': dict(pal=pal(sky1='#8fd3e8', sky2='#c8ecf3', hill_far='#a8d8a0', hill_near='#78c07a',
                        ground='#9fd06a', baju='#2f8f6b', hoodie='#f39a3c'),
                ol=0, hp=5.4, eyes='dot', T=390, filt='rough2', paper=True, cut=True),
  'semi': dict(pal=pal(sky1='#e9a86a', sky2='#fde4b8', sun='#fff2c8', cloud='#ffe0b8',
                       hill_far='#a8a59a', hill_near='#6f8a5a', ground='#7f9a4f', path='#d8b680',
                       baju='#2b6a52', sampin='#6a1c28', hoodie='#d8752e', hoodie_dk='#a8551e',
                       skin='#b97d58', skin_sh='#8a5a3e', jeans='#344e74', leaf='#3d6e3a',
                       wall='#a87444', roof='#6e3a24'),
               ol=0, hp=7.2, eyes='real', T=420, semi=True, blurbg=True, paper=True, zoom=(1.85, 610)),
  'line': dict(pal=pal(), ol=1.5, olc='#1b1b1b', hp=6.6, eyes='oval', T=400, line=True,
               bgc='#fbf7ef', accents=('hoodie', 'sun')),
  'sil': dict(pal=pal(), ol=0, hp=6.8, eyes='none', T=400, sil=True, zoom=(1.15, 870)),
  'pixel': dict(pal=pal(baju='#2b8a5e', hoodie='#f0802c'), ol=0, hp=5.0, eyes='dot', T=390, pixel=True),
  'chibi': dict(pal=pal(sky1='#ffc6dc', sky2='#fff1d6', hill_far='#c8e8c0', hill_near='#a4dca0',
                        ground='#b8e68c', baju='#46b08a', hoodie='#ffa05a', sampin='#d0506a',
                        skin='#f0c09a', skin_sh='#d8a07c'),
                ol=2.4, olc='#5a3040', hp=2.4, eyes='anime', T=330, shade=0.18, blush=True, chibi=True, zoom=(1.3, 830)),
}

# ---------------------------------------------------------------- drawing ctx
class Ctx:
    def __init__(s, st, mono=False):
        s.st, s.p, s.mono = st, st['pal'], mono
        s.ol = st.get('ol', 0); s.olc = st.get('olc', '#000')
        s.line = st.get('line'); s.sil = st.get('sil'); s.alpha = st.get('alpha', 1)
        s.cut = st.get('cut')
        s.out = []

    def col(s, key):
        if s.line:
            return s.p[key] if key in s.st.get('accents', ()) else s.st['bgc']
        return s.p[key]

    def shape(s, d, key, extra=''):
        if s.mono:
            s.out.append(f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="{max(s.ol,0.5)}"/>'); return
        if s.sil:
            s.out.append(f'<path d="{d}" fill="#120a1e"/>'); return
        stroke = f' stroke="{s.olc}" stroke-width="{s.ol}" stroke-linejoin="round"' if s.ol else ''
        op = f' fill-opacity="{s.alpha}"' if s.alpha < 1 else ''
        flt = ' filter="url(#cutsh)"' if s.cut else ''
        s.out.append(f'<path d="{d}" fill="{s.col(key)}"{stroke}{op}{flt} {extra}/>')

    def ellipse(s, cx, cy, rx, ry, key):
        s.shape(ell(cx, cy, rx, ry), key)

    def limb(s, pts, w, key):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        if s.mono:
            s.out.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w+2*s.ol}" stroke-linecap="round" stroke-linejoin="round"/>'); return
        if s.sil:
            s.out.append(f'<path d="{d}" fill="none" stroke="#120a1e" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'); return
        flt = ' filter="url(#cutsh)"' if s.cut else ''
        if s.ol:
            s.out.append(f'<path d="{d}" fill="none" stroke="{s.olc}" stroke-width="{w+2*s.ol}" stroke-linecap="round" stroke-linejoin="round"/>')
        op = f' stroke-opacity="{s.alpha}"' if s.alpha < 1 else ''
        s.out.append(f'<path d="{d}" fill="none" stroke="{s.col(key)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{op}{flt}/>')

    def detail(s, d, color, w, fill='none'):
        if s.mono or s.sil: return
        if s.line and fill != 'none' and fill not in ('#fff', '#ffffff'):
            fill = s.olc
        s.out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    def raw(s, txt):
        if not (s.mono or s.sil): s.out.append(txt)


def ell(cx, cy, rx, ry):
    return f'M{cx-rx:.1f},{cy:.1f} a{rx:.1f},{ry:.1f} 0 1,0 {2*rx:.1f},0 a{rx:.1f},{ry:.1f} 0 1,0 {-2*rx:.1f},0 Z'

def poly(pts, close=True):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + (' Z' if close else '')

# ---------------------------------------------------------------- character
def person(c, x, y, kind, dir):
    st = c.st; T = st['T']; hp = st['hp']; chibi = st.get('chibi')
    H = T / hp; W = H * (0.92 if chibi else 0.80)
    top = y - T; cy = top + H * 0.52
    sY = top + H * (0.98 if chibi else 1.13)
    L = y - sY
    sw = W * (0.58 if chibi else 1.12) if not chibi else L * 0.38
    p = c.p
    amir = kind == 'amir'
    armW = sw * (0.42 if chibi else 0.34)

    # legs & shoes
    hem = sY + L * (0.64 if amir else 0.46)
    legW = sw * 0.44
    for side in (-1, 1):
        lx = x + side * sw * 0.42
        key = 'baju' if amir else 'jeans'
        c.shape(poly([(lx - legW / 2, hem - 6), (lx + legW / 2, hem - 6), (lx + legW * 0.42, y - 8), (lx - legW * 0.42, y - 8)]), key)
        sk = 'shoe_a' if amir else 'shoe_d'
        fx = lx + dir * legW * 0.2
        c.shape(f'M{fx-legW*0.55:.1f},{y:.1f} Q{fx-legW*0.55:.1f},{y-legW*0.5:.1f} {fx:.1f},{y-legW*0.45:.1f} Q{fx+dir*legW*0.8:.1f},{y-legW*0.4:.1f} {fx+legW*0.75:.1f},{y:.1f} Z'
                if dir > 0 else
                f'M{fx+legW*0.55:.1f},{y:.1f} Q{fx+legW*0.55:.1f},{y-legW*0.5:.1f} {fx:.1f},{y-legW*0.45:.1f} Q{fx-legW*0.8:.1f},{y-legW*0.4:.1f} {fx-legW*0.75:.1f},{y:.1f} Z', sk)

    # hood (behind)
    if not amir:
        c.shape(f'M{x-W*0.55:.1f},{sY+4:.1f} Q{x-dir*W*0.15:.1f},{sY-H*0.45:.1f} {x+W*0.55:.1f},{sY+4:.1f} Z', 'hoodie_dk')

    # torso
    if amir:
        c.shape(f'M{x-sw:.1f},{sY+armW*0.4:.1f} Q{x-sw:.1f},{sY:.1f} {x-sw*0.6:.1f},{sY:.1f} L{x+sw*0.6:.1f},{sY:.1f} Q{x+sw:.1f},{sY:.1f} {x+sw:.1f},{sY+armW*0.4:.1f} L{x+sw*1.02:.1f},{hem:.1f} L{x-sw*1.02:.1f},{hem:.1f} Z', 'baju')
        # sampin
        wY = sY + L * 0.40; sb = sY + L * 0.70
        c.shape(poly([(x - sw * 1.04, wY), (x + sw * 1.04, wY), (x + sw * 1.1, sb), (x - sw * 1.1, sb)]), 'sampin')
        if not (c.line or c.sil or c.mono):
            for i in range(1, 4):
                yy = wY + (sb - wY) * i / 4
                c.detail(f'M{x-sw*1.05:.1f},{yy:.1f} L{x+sw*1.05:.1f},{yy:.1f}', p['sampin_line'], max(1.5, H * 0.04))
            for i in range(-2, 3):
                xx = x + i * sw * 0.42
                c.detail(f'M{xx:.1f},{wY:.1f} L{xx*1.0+i*2:.1f},{sb:.1f}', p['sampin_line'], max(1, H * 0.025))
        elif c.line:
            for i in range(1, 4):
                yy = wY + (sb - wY) * i / 4
                c.detail(f'M{x-sw*1.05:.1f},{yy:.1f} L{x+sw*1.05:.1f},{yy:.1f}', c.olc, 1.2)
        # collar + buttons
        c.detail(f'M{x-W*0.22:.1f},{sY-2:.1f} L{x-W*0.2:.1f},{sY+H*0.12:.1f} M{x+W*0.22:.1f},{sY-2:.1f} L{x+W*0.2:.1f},{sY+H*0.12:.1f}', c.olc if c.ol else '#1e5a40', max(1.2, H * 0.03))
        for i in range(3):
            c.detail(ell(x, sY + H * (0.22 + 0.18 * i), H * 0.03, H * 0.03), '#d9c27a', 0.6, '#e9d48a')
    else:
        c.shape(f'M{x-sw:.1f},{sY+armW*0.5:.1f} Q{x-sw:.1f},{sY:.1f} {x-sw*0.55:.1f},{sY:.1f} L{x+sw*0.55:.1f},{sY:.1f} Q{x+sw:.1f},{sY:.1f} {x+sw:.1f},{sY+armW*0.5:.1f} L{x+sw*1.06:.1f},{hem:.1f} L{x-sw*1.06:.1f},{hem:.1f} Z', 'hoodie')
        c.shape(poly([(x - sw * 1.06, hem - L * 0.05), (x + sw * 1.06, hem - L * 0.05), (x + sw * 1.06, hem), (x - sw * 1.06, hem)]), 'hoodie_dk')
        c.shape(f'M{x-sw*0.55:.1f},{hem-L*0.06:.1f} L{x-sw*0.4:.1f},{hem-L*0.17:.1f} L{x+sw*0.4:.1f},{hem-L*0.17:.1f} L{x+sw*0.55:.1f},{hem-L*0.06:.1f} Z', 'hoodie_dk')
        c.detail(f'M{x-W*0.12:.1f},{sY+2:.1f} L{x-W*0.14:.1f},{sY+H*0.55:.1f} M{x+W*0.12:.1f},{sY+2:.1f} L{x+W*0.1:.1f},{sY+H*0.5:.1f}', '#f4f4f4' if not c.line else c.olc, max(1.2, H * 0.035))

    # neck
    nw = W * (0.34 if not chibi else 0.3)
    c.shape(poly([(x - nw / 2, sY - H * 0.25), (x + nw / 2, sY - H * 0.25), (x + nw / 2, sY + 3), (x - nw / 2, sY + 3)]), 'skin')

    # arms
    sleeve = 'baju' if amir else 'hoodie'
    ua, fa = L * (0.23 if not chibi else 0.26), L * (0.21 if not chibi else 0.22)
    for side in (-1, 1):
        shx = x + side * (sw - armW * 0.45); shy = sY + armW * 0.5
        gesture = (side == dir)
        if gesture and amir:
            ex, ey = shx + side * ua * 0.25, shy + ua * 0.92
            hx, hy = ex + side * fa * 0.78, ey - fa * 0.62
        elif gesture:  # Daus holding phone
            ex, ey = shx + side * ua * 0.12, shy + ua * 0.95
            hx, hy = ex - side * fa * 0.15 + side * fa * 0.55, ey - fa * 0.45
        else:
            ex, ey = shx + side * ua * 0.12, shy + ua * 0.98
            hx, hy = ex + side * fa * 0.05, ey + fa * 0.95
        c.limb([(shx, shy), (ex, ey), (hx, hy)], armW, sleeve)
        c.ellipse(hx, hy, armW * 0.5, armW * 0.55, 'skin')
        if gesture and not amir:
            c.shape(poly([(hx - armW * 0.25, hy - armW * 0.95), (hx + armW * 0.35, hy - armW * 1.05), (hx + armW * 0.55, hy + armW * 0.2), (hx - armW * 0.05, hy + armW * 0.3)]), 'phone')
            c.ellipse(hx - side * armW * 0.1, hy + armW * 0.1, armW * 0.42, armW * 0.32, 'skin')

    # head
    fx = x + dir * W * 0.13  # face centre line
    chin = st.get('chin', 0.22)
    ex_ = x - dir * W * 0.43
    c.ellipse(ex_, cy + H * 0.06, W * 0.1, H * 0.12, 'skin')
    hd = (f'M{x-W/2:.1f},{cy-0.02*H:.1f} C{x-W/2:.1f},{cy-0.68*H:.1f} {x+W/2:.1f},{cy-0.68*H:.1f} {x+W/2:.1f},{cy-0.02*H:.1f} '
          f'C{x+W/2:.1f},{cy+0.30*H:.1f} {fx+W*chin:.1f},{cy+0.5*H:.1f} {fx:.1f},{cy+0.5*H:.1f} '
          f'C{fx-W*chin:.1f},{cy+0.5*H:.1f} {x-W/2:.1f},{cy+0.30*H:.1f} {x-W/2:.1f},{cy-0.02*H:.1f} Z')
    c.shape(hd, 'skin')
    # hair
    if amir:
        c.shape(f'M{x-W*0.52:.1f},{cy+0.05*H:.1f} C{x-W*0.55:.1f},{cy-0.72*H:.1f} {x+W*0.55:.1f},{cy-0.72*H:.1f} {x+W*0.52:.1f},{cy+0.0*H:.1f} L{x+W*0.42:.1f},{cy-0.18*H:.1f} L{x-W*0.42:.1f},{cy-0.18*H:.1f} Z', 'hair')
    else:
        c.shape(f'M{x-W*0.53:.1f},{cy+0.1*H:.1f} C{x-W*0.56:.1f},{cy-0.72*H:.1f} {x+W*0.56:.1f},{cy-0.72*H:.1f} {x+W*0.52:.1f},{cy+0.02*H:.1f} L{x+dir*W*0.2:.1f},{cy-0.12*H:.1f} L{x-dir*W*0.3:.1f},{cy-0.2*H:.1f} Z', 'hair')

    estyle = st['eyes']
    if estyle == 'anime' and not amir:
        fy = cy - H * 0.2
        pts = []
        for i in range(6):
            x0 = x - W * 0.45 + i * W * 0.16
            pts += [(x0, fy), (x0 + W * 0.08 + dir * W * 0.03, fy + H * (0.16 if i % 2 else 0.11))]
        pts.append((x + W * 0.5, fy))
        c.shape(poly(pts), 'hair')
    if estyle == 'real' and not (c.mono or c.sil):
        fc = '#000'
        for d_ in ([(x - sw * 0.5, sY + L * 0.12), (x - sw * 0.35, sY + L * 0.35)], [(x + sw * 0.55, sY + L * 0.1), (x + sw * 0.4, sY + L * 0.33)],
                   [(x - sw * 0.1, sY + L * 0.2), (x - sw * 0.2, sY + L * 0.38)], [(x + sw * 0.7, sY + L * 0.25), (x + sw * 0.85, sY + L * 0.4)]):
            c.raw(f'<path d="{poly(d_, False)}" stroke="{fc}" stroke-opacity=".18" stroke-width="{H*0.06:.1f}" stroke-linecap="round" fill="none" filter="url(#soft2)"/>')
        # cheek/jaw shading + nasolabial
        c.raw(f'<path d="M{fx+dir*W*0.16:.1f},{cy+0.2*H:.1f} Q{fx+dir*W*0.22:.1f},{cy+0.3*H:.1f} {fx+dir*W*0.17:.1f},{cy+0.36*H:.1f}" stroke="{p["skin_sh"]}" stroke-width="{H*0.02:.1f}" fill="none" opacity=".8"/>')
        c.raw(f'<ellipse cx="{x-dir*W*0.18:.1f}" cy="{cy+0.12*H:.1f}" rx="{W*0.16:.1f}" ry="{H*0.18:.1f}" fill="{p["skin_sh"]}" opacity=".35" filter="url(#soft2)"/>')
        c.raw(f'<path d="M{fx+dir*W*0.04:.1f},{cy-0.02*H:.1f} L{fx+dir*W*0.06:.1f},{cy+0.15*H:.1f}" stroke="#f3c79f" stroke-width="{H*0.025:.1f}" opacity=".6" stroke-linecap="round"/>')
    # face
    eye_y = cy + H * (0.12 if chibi else 0.04)
    sp = W * (0.24 if chibi else 0.2)
    estyle = st['eyes']
    blush = st.get('blush')
    if amir:  # beard under facial features
        bd = (f'M{x-W/2+W*0.04:.1f},{cy+0.08*H:.1f} C{x-W/2:.1f},{cy+0.32*H:.1f} {fx-W*chin:.1f},{cy+0.56*H:.1f} {fx:.1f},{cy+0.56*H:.1f} '
              f'C{fx+W*chin:.1f},{cy+0.56*H:.1f} {x+W/2:.1f},{cy+0.32*H:.1f} {x+W/2-W*0.04:.1f},{cy+0.08*H:.1f} '
              f'C{x+W*0.38:.1f},{cy+0.30*H:.1f} {fx+W*0.18:.1f},{cy+0.40*H:.1f} {fx:.1f},{cy+0.40*H:.1f} '
              f'C{fx-W*0.18:.1f},{cy+0.40*H:.1f} {x-W*0.38:.1f},{cy+0.30*H:.1f} {x-W/2+W*0.04:.1f},{cy+0.08*H:.1f} Z')
        c.shape(bd, 'beard')
        c.shape(f'M{fx-W*0.17:.1f},{cy+0.31*H:.1f} Q{fx:.1f},{cy+0.22*H:.1f} {fx+W*0.17:.1f},{cy+0.31*H:.1f} Q{fx:.1f},{cy+0.27*H:.1f} {fx-W*0.17:.1f},{cy+0.31*H:.1f} Z', 'beard')
    if blush and not (c.mono or c.sil or c.line):
        for s_ in (-1, 1):
            c.raw(f'<ellipse cx="{fx+s_*sp*1.25:.1f}" cy="{eye_y+H*0.16:.1f}" rx="{W*0.09:.1f}" ry="{H*0.045:.1f}" fill="{p["blush"]}" opacity=".55"/>')
    ec = c.olc if c.line else p['eye']
    for s_ in (-1, 1):
        exx = fx + s_ * sp * (0.85 if s_ == -dir else 1.0)
        if estyle == 'dot':
            c.detail(ell(exx, eye_y, W * 0.045, H * 0.05), ec, 0.5, ec)
        elif estyle == 'oval':
            c.detail(ell(exx, eye_y, W * 0.075, H * 0.085), ec, max(1, c.ol * 0.5), '#fff')
            c.detail(ell(exx + dir * W * 0.02, eye_y + H * 0.01, W * 0.045, H * 0.06), ec, 0.5, ec)
            c.detail(ell(exx + dir * W * 0.03 - W * 0.015, eye_y - H * 0.02, W * 0.015, H * 0.017), '#fff', 0.3, '#fff')
        elif estyle == 'anime':
            k = 1.35 if chibi else 1.0
            c.detail(ell(exx, eye_y, W * 0.085 * k, H * 0.11 * k), ec, 0.8, '#fff')
            c.raw(f'<ellipse cx="{exx+dir*W*0.015:.1f}" cy="{eye_y+H*0.012:.1f}" rx="{W*0.068*k:.1f}" ry="{H*0.095*k:.1f}" fill="url(#iris)"/>')
            c.detail(ell(exx + dir * W * 0.015, eye_y + H * 0.02, W * 0.03 * k, H * 0.045 * k), '#120808', 0.3, '#120808')
            c.detail(ell(exx - W * 0.02 * k, eye_y - H * 0.04 * k, W * 0.025 * k, H * 0.03 * k), '#fff', 0.3, '#fff')
            c.detail(ell(exx + W * 0.03 * k, eye_y + H * 0.05 * k, W * 0.012 * k, H * 0.014 * k), '#fff', 0.3, '#fff')
            c.detail(f'M{exx-W*0.1*k:.1f},{eye_y-H*0.08*k:.1f} Q{exx:.1f},{eye_y-H*0.15*k:.1f} {exx+W*0.1*k:.1f},{eye_y-H*0.08*k:.1f}', '#1a1018', max(2, H * 0.04))
        elif estyle == 'real':
            ew, eh = W * 0.085, H * 0.035
            c.raw(f'<path d="M{exx-ew:.1f},{eye_y:.1f} Q{exx:.1f},{eye_y-eh*1.6:.1f} {exx+ew:.1f},{eye_y:.1f} Q{exx:.1f},{eye_y+eh*1.2:.1f} {exx-ew:.1f},{eye_y:.1f} Z" fill="#f1e6dc"/>')
            c.raw(f'<circle cx="{exx+dir*ew*0.25:.1f}" cy="{eye_y-eh*0.1:.1f}" r="{eh*1.05:.1f}" fill="#3b2416"/>')
            c.raw(f'<circle cx="{exx+dir*ew*0.25:.1f}" cy="{eye_y-eh*0.1:.1f}" r="{eh*0.5:.1f}" fill="#0c0705"/>')
            c.raw(f'<circle cx="{exx+dir*ew*0.25-eh*0.4:.1f}" cy="{eye_y-eh*0.5:.1f}" r="{eh*0.3:.1f}" fill="#fff" opacity=".85"/>')
            c.detail(f'M{exx-ew*1.1:.1f},{eye_y+eh*0.1:.1f} Q{exx:.1f},{eye_y-eh*1.9:.1f} {exx+ew*1.1:.1f},{eye_y:.1f}', '#2a1810', max(1.4, H * 0.025))
            c.detail(f'M{exx-ew*0.8:.1f},{eye_y-eh*2.6:.1f} Q{exx:.1f},{eye_y-eh*3.4:.1f} {exx+ew:.1f},{eye_y-eh*2.4:.1f}', '#2a1810', 0.5, 'none')
    # brows
    if estyle != 'none':
        bw = max(1.6, H * (0.05 if estyle == 'real' else 0.045))
        for s_ in (-1, 1):
            exx = fx + s_ * sp * (0.85 if s_ == -dir else 1.0)
            by = eye_y - H * (0.14 if estyle != 'anime' else 0.2) * (1.25 if chibi else 1)
            c.detail(f'M{exx-W*0.08:.1f},{by+H*0.01:.1f} Q{exx:.1f},{by-H*0.03:.1f} {exx+W*0.09:.1f},{by+H*0.005:.1f}', ec if not c.line else c.olc, bw)
        # nose
        nx = fx + dir * W * 0.05
        if estyle == 'real':
            c.raw(f'<path d="M{nx:.1f},{cy+0.08*H:.1f} L{nx+dir*W*0.07:.1f},{cy+0.2*H:.1f} Q{nx:.1f},{cy+0.25*H:.1f} {nx-dir*W*0.06:.1f},{cy+0.21*H:.1f}" fill="none" stroke="{p["skin_sh"]}" stroke-width="{H*0.03:.1f}" stroke-linecap="round"/>')
        elif not chibi:
            c.detail(f'M{nx:.1f},{cy+0.12*H:.1f} Q{nx+dir*W*0.06:.1f},{cy+0.2*H:.1f} {nx-dir*W*0.01:.1f},{cy+0.21*H:.1f}', ec if c.line else p['skin_sh'], max(1.2, H * 0.03))
        # mouth (talking)
        my = cy + H * (0.33 if not chibi else 0.3)
        mw = W * (0.13 if amir else 0.15)
        c.detail(f'M{fx-mw:.1f},{my:.1f} Q{fx:.1f},{my+H*0.11:.1f} {fx+mw:.1f},{my:.1f} Z', ec if c.line else '#5a2222', max(1, H * 0.02), '#7a2e2e')
        if estyle == 'real':
            c.raw(f'<path d="M{fx-mw*0.7:.1f},{my+H*0.07:.1f} Q{fx:.1f},{my+H*0.1:.1f} {fx+mw*0.7:.1f},{my+H*0.07:.1f}" fill="none" stroke="{p["lip"]}" stroke-width="{H*0.025:.1f}" opacity=".7"/>')

    # headwear
    if amir:
        kt = cy - H * 0.47; kb = cy - H * 0.2
        c.shape(f'M{x-W*0.53:.1f},{kb:.1f} L{x-W*0.5:.1f},{kt+H*0.08:.1f} Q{x:.1f},{kt-H*0.06:.1f} {x+W*0.5:.1f},{kt+H*0.08:.1f} L{x+W*0.53:.1f},{kb:.1f} Q{x:.1f},{kb+H*0.05:.1f} {x-W*0.53:.1f},{kb:.1f} Z', 'kopiah')
        if not (c.mono or c.sil):
            col = '#d9d3c4' if not c.line else c.olc
            for i in range(-3, 4):
                c.detail(ell(x + i * W * 0.13, (kt + kb) / 2 + H * 0.02, W * 0.022, H * 0.022), col, 0.4, col if not c.line else 'none')
    else:
        ct = cy - H * 0.58; cb = cy - H * 0.17
        c.shape(f'M{x-W*0.55:.1f},{cb:.1f} C{x-W*0.58:.1f},{ct:.1f} {x+W*0.58:.1f},{ct:.1f} {x+W*0.55:.1f},{cb:.1f} Z', 'cap')
        bx = x + dir * W * 0.42
        c.shape(f'M{x+dir*W*0.1:.1f},{cb-H*0.02:.1f} Q{bx+dir*W*0.35:.1f},{cb-H*0.04:.1f} {bx+dir*W*0.42:.1f},{cb+H*0.06:.1f} Q{bx:.1f},{cb+H*0.1:.1f} {x+dir*W*0.05:.1f},{cb+H*0.04:.1f} Z', 'cap')
        c.raw(f'<circle cx="{x+dir*W*0.12:.1f}" cy="{(ct+cb)/2+H*0.06:.1f}" r="{H*0.06:.1f}" fill="{p["hoodie"] if not c.line else "none"}" stroke="{c.olc if c.line else "none"}"/>')
    return dict(x=x, y=y, top=top, sw=sw, H=H, W=W)

# ---------------------------------------------------------------- background
def background(st):
    p = st['pal']; o = []
    if st.get('sil'):
        o.append('<rect width="540" height="960" fill="url(#sunset)"/>')
        o.append('<circle cx="270" cy="560" r="150" fill="#ffd27a" opacity=".95"/>')
        o.append('<path d="M0,600 Q120,520 260,580 T540,560 L540,960 L0,960 Z" fill="#6a2f5a"/>')
        o.append('<path d="M0,680 Q150,630 300,670 T540,650 L540,960 L0,960 Z" fill="#3a1a3e"/>')
        for bx, by in ((330, 300), (360, 320), (300, 330)):
            o.append(f'<path d="M{bx},{by} q8,-8 16,0 q8,-8 16,0" fill="none" stroke="#2a1030" stroke-width="2.5"/>')
        dark = '#120a1e'
        o.append(house(p, 185, 690, dark="#5a2650")); o.append(palm(p, 500, 860, 600, dark=dark)); o.append(palm(p, 30, 780, 440, dark=dark, lean=-1))
        o.append(f'<path d="M0,820 Q270,790 540,820 L540,960 L0,960 Z" fill="{dark}"/>')
        return '\n'.join(o)
    if st.get('line'):
        L = st['olc']; bgc = st['bgc']
        o.append(f'<rect width="540" height="960" fill="{bgc}"/>')
        o.append(f'<circle cx="420" cy="230" r="55" fill="{p["sun"]}" stroke="{L}" stroke-width="2.4"/>')
        o.append(f'<path d="M0,600 Q130,530 280,585 T540,570" fill="none" stroke="{L}" stroke-width="2"/>')
        o.append(f'<path d="M0,700 Q200,680 540,710" fill="none" stroke="{L}" stroke-width="2"/>')
        o.append(f'<path d="M200,960 Q260,800 300,700" fill="none" stroke="{L}" stroke-width="1.6"/><path d="M380,960 Q330,800 330,700" fill="none" stroke="{L}" stroke-width="1.6"/>')
        o.append(house(p, 185, 690, line=(L, bgc))); o.append(palm(p, 505, 900, 640, line=(L, bgc)))
        for gx in range(20, 540, 60):
            o.append(f'<path d="M{gx},880 l4,-12 l4,12" fill="none" stroke="{L}" stroke-width="1.4"/>')
        return '\n'.join(o)
    o.append('<rect width="540" height="960" fill="url(#sky)"/>')
    o.append(f'<circle cx="420" cy="220" r="{60 if not st.get("semi") else 80}" fill="{p["sun"]}" {"filter=\"url(#glow)\"" if st.get("semi") or st.get("anime") else ""}/>')
    cloud_op = '.9'
    for (cx, cy, s) in ((110, 180, 1.2), (330, 120, 0.8), (250, 330, 1.0)):
        o.append(f'<g fill="{p["cloud"]}" opacity="{cloud_op}">' + ''.join(
            f'<circle cx="{cx+dx*s}" cy="{cy+dy*s}" r="{r*s}"/>' for dx, dy, r in ((0, 0, 32), (35, -14, 40), (75, 0, 30), (38, 12, 30))) + '</g>')
    if st is STYLES.get('anime'):
        o.append(f'<g fill="#fff">' + ''.join(f'<circle cx="{60+dx}" cy="{420+dy}" r="{r}"/>' for dx, dy, r in ((0, 0, 60), (70, -50, 75), (150, -20, 65), (220, 10, 50), (100, 30, 60))) + '</g>')
    o.append(f'<path d="M0,600 Q130,520 280,580 T540,560 L540,960 L0,960 Z" fill="{p["hill_far"]}"/>')
    o.append(f'<path d="M0,650 Q180,610 330,640 T540,630 L540,960 L0,960 Z" fill="{p["hill_near"]}"/>')
    o.append(house(p, 185, 690, ol=(st.get('olc') if st.get('ol', 0) > 2 else None)))
    o.append(palm(p, 40, 760, 440, lean=-1, ol=(st.get('olc') if st.get('ol', 0) > 2 else None)))
    o.append(f'<path d="M0,690 Q270,670 540,690 L540,960 L0,960 Z" fill="{p["ground"]}"/>')
    o.append(f'<path d="M190,960 Q250,820 285,700 L320,700 Q330,830 400,960 Z" fill="{p["path"]}"/>')
    o.append(palm(p, 505, 900, 640, ol=(st.get('olc') if st.get('ol', 0) > 2 else None)))
    for gx, gy in ((40, 900), (90, 760), (440, 760), (500, 930), (150, 940)):
        o.append(f'<path d="M{gx},{gy} l-6,-18 l9,10 l3,-20 l5,20 l8,-12 l-4,20 Z" fill="{p["grass"]}"/>')
    return '\n'.join(o)


def house(p, x, base, dark=None, line=None, ol=None):
    def a(fill):
        if dark: return f'fill="{dark}"'
        if line: return f'fill="{line[1]}" stroke="{line[0]}" stroke-width="2"'
        if ol: return f'fill="{fill}" stroke="{ol}" stroke-width="3"'
        return f'fill="{fill}"'
    w, h = 170, 85; wy = base - 55 - h
    o = []
    for sx in (x + 12, x + 60, x + 110, x + w - 14):
        o.append(f'<rect x="{sx}" y="{base-60}" width="8" height="60" {a(p["stilt"])}/>')
    o.append(f'<rect x="{x}" y="{wy}" width="{w}" height="{h}" {a(p["wall"])}/>')
    o.append(f'<path d="M{x-22},{wy+6} L{x+w/2},{wy-75} L{x+w+22},{wy+6} Z" {a(p["roof"])}/>')
    if not dark:
        o.append(f'<rect x="{x+25}" y="{wy+22}" width="34" height="40" {a(p["window"])}/><rect x="{x+105}" y="{wy+22}" width="34" height="40" {a(p["window"])}/>')
        o.append(f'<path d="M{x+w/2-10},{wy-35} l10,-14 l10,14 Z" {a(p["window"])}/>')
    return '\n'.join(o)


def palm(p, x, base, h, lean=1, dark=None, line=None, ol=None):
    def a(fill, extra=''):
        if dark: return f'fill="{dark}"'
        if line: return f'fill="{line[1]}" stroke="{line[0]}" stroke-width="2"'
        if ol: return f'fill="{fill}" stroke="{ol}" stroke-width="3"'
        return f'fill="{fill}"'
    tx, ty = x - lean * h * 0.18, base - h
    tw = h * 0.035
    o = [f'<path d="M{x-tw},{base} Q{x-lean*h*0.02},{base-h*0.5} {tx-tw*0.6},{ty} L{tx+tw*0.6},{ty} Q{x+lean*h*0.02+tw},{base-h*0.5} {x+tw},{base} Z" {a(p["trunk"])}/>']
    for ang in (-160, -120, -75, -35, 10, 200, 150):
        r = math.radians(ang); L = h * 0.42
        ex, ey = tx + math.cos(r) * L, ty + math.sin(r) * L * 0.6 + L * 0.25
        mx, my = tx + math.cos(r) * L * 0.5, ty + math.sin(r) * L * 0.5 - L * 0.12
        nx, ny = -math.sin(r) * L * 0.12, math.cos(r) * L * 0.12
        o.append(f'<path d="M{tx},{ty} Q{mx+nx:.1f},{my+ny:.1f} {ex:.1f},{ey:.1f} Q{mx-nx:.1f},{my-ny:.1f} {tx},{ty} Z" {a(p["leaf"])}/>')
    if not dark:
        for dx in (-8, 6, -1):
            o.append(f'<circle cx="{tx+dx}" cy="{ty+10+abs(dx)}" r="{h*0.022:.1f}" {a(p["coconut"])}/>')
    return '\n'.join(o)

# ---------------------------------------------------------------- compose
def defs(st):
    p = st['pal']
    d = [f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["sky1"]}"/><stop offset=".65" stop-color="{p["sky2"]}"/></linearGradient>',
         '<linearGradient id="sunset" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1e5c"/><stop offset=".45" stop-color="#c8507a"/><stop offset=".75" stop-color="#ffa45a"/></linearGradient>',
         '<radialGradient id="iris" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#9a5a2a"/><stop offset="1" stop-color="#2a140c"/></radialGradient>',
         '<filter id="glow" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="18" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         '<filter id="wc" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter>',
         '<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="3.5" xChannelSelector="R" yChannelSelector="G"/></filter>',
         '<filter id="rough2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.12" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="4" xChannelSelector="R" yChannelSelector="G"/></filter>',
         '<filter id="cutsh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.5" dy="2.5" stdDeviation="1.6" flood-color="#000" flood-opacity=".4"/></filter>',
         '<filter id="cutsh2" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#1a2a10" flood-opacity=".45"/></filter>',
         '<filter id="layersh" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="-4" stdDeviation="5" flood-color="#000" flood-opacity=".3"/></filter>',
         '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .38  0 0 0 .5 0"/></filter>',
         '<filter id="paper2"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.04" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 .4  0 0 0 0 .35  0 0 0 0 .3  0 0 0 .55 0"/></filter>',
         '<filter id="blk"><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0"/></filter>',
         '<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="6" stroke="#4a2a1a" stroke-width="1.3"/></pattern>',
         '<filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"/></filter>',
         '<filter id="dof"><feGaussianBlur stdDeviation="2.2"/></filter>',
         '<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>',
         '<linearGradient id="semish" x1="0" y1="0" x2="1" y2="0.3"><stop offset=".3" stop-color="#2a1830" stop-opacity="0"/><stop offset="1" stop-color="#2a1830" stop-opacity=".55"/></linearGradient>',
         '<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf8a" stop-opacity="0"/><stop offset=".6" stop-color="#ffcf8a" stop-opacity=".35"/><stop offset="1" stop-color="#ffcf8a" stop-opacity="0"/></linearGradient>',
         ]
    return '<defs>' + '\n'.join(d) + '</defs>'


def chars(st, mono=False):
    c = Ctx(st, mono)
    T = st['T']
    a = person(c, 170 if not st.get('chibi') else 180, 870, 'amir', 1)
    b = person(c, 375 if not st.get('chibi') else 360, 872, 'daus', -1)
    return '\n'.join(c.out), (a, b)


def build(name):
    st = STYLES[name]
    body, (a, b) = chars(st)
    monob, _ = chars(st, mono=True)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{WID}" height="{HEI}" viewBox="0 0 {WID} {HEI}">', defs(st)]
    o.append(f'<defs><g id="mono">{monob}</g>'
             f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><use href="#mono"/></mask>'
             f'<mask id="rim" maskUnits="userSpaceOnUse" x="0" y="0" width="540" height="960"><use href="#mono"/><g transform="translate(2.5,1.5)" filter="url(#blk)"><use href="#mono"/></g></mask></defs>')
    bg = background(st)
    flt = st.get('filt')
    if st.get('blurbg'):
        bg = f'<g filter="url(#dof)">{bg}</g>'
    if st.get('cut'):
        bg = '\n'.join(f'<g filter="url(#cutsh2)">{l}</g>' if i > 0 else l for i, l in enumerate(bg.split('\n')))
    if flt:
        o.append(f'<g filter="url(#{flt})">{bg}</g>')
    else:
        o.append(bg)
    if st.get('semi'):
        o.append('<rect width="540" height="960" fill="url(#haze)"/>')
    cb = []
    if not st.get('line') and not st.get('sil'):
        for ch in (a, b):
            cb.append(f'<ellipse cx="{ch["x"]-12}" cy="{ch["y"]+2}" rx="{ch["sw"]*1.7:.0f}" ry="11" fill="#1a1020" opacity="{.18 if not st.get("semi") else .35}" {"filter=\"url(#soft)\"" if st.get("semi") else ""}/>')
    cb.append(f'<g filter="url(#{flt})">{body}</g>' if flt else body)
    if st.get('shade') or st.get('hatch'):
        sh = []
        for ch in (a, b):
            x = ch['x']; W = ch['W']
            sh.append(f'M{x+W*0.12},{ch["top"]-20} L{x+300},{ch["top"]-20} L{x+300},{ch["y"]+10} L{x+W*0.05},{ch["y"]+10} Z')
        if st.get('shade'):
            cb.append(f'<path d="{" ".join(sh)}" fill="#3a2668" opacity="{st["shade"]}" mask="url(#m)" style="mix-blend-mode:multiply"/>')
        if st.get('hatch'):
            cb.append(f'<path d="{" ".join(sh)}" fill="url(#hatch)" opacity=".35" mask="url(#m)"/>')
    if st.get('semi'):
        cb.append('<rect x="-200" y="-200" width="940" height="1400" fill="url(#semish)" mask="url(#m)" style="mix-blend-mode:multiply"/>')
        cb.append('<rect x="-200" y="-200" width="940" height="1400" fill="#ffe2b0" mask="url(#rim)" opacity=".95"/>')
    z, Y0 = st.get('zoom', (1.45, 603))
    o.append(f'<g transform="translate(270,{Y0}) scale({z}) translate(-270,{-Y0})">' + '\n'.join(cb) + '</g>')
    if st.get('semi'):
        o.append('<rect width="540" height="960" fill="url(#haze)" opacity=".5"/>')
        o.append('<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0a10" stop-opacity=".5"/></radialGradient><rect width="540" height="960" fill="url(#vig)"/>')
    if st.get('paper'):
        o.append(f'<rect width="540" height="960" filter="url(#{"paper2" if name in ("water","semi") else "paper"})" opacity="{.35 if name=="water" else .28}" style="mix-blend-mode:multiply"/>')
    if name == 'chibi':
        for sx, sy in ((90, 420), (450, 470), (270, 380), (60, 560), (490, 600)):
            o.append(f'<path d="M{sx},{sy-12} Q{sx+2},{sy-2} {sx+12},{sy} Q{sx+2},{sy+2} {sx},{sy+12} Q{sx-2},{sy+2} {sx-12},{sy} Q{sx-2},{sy-2} {sx},{sy-12} Z" fill="#fff6a8"/>')
    if name == 'anime':
        o.append('<g opacity=".5"><circle cx="420" cy="220" r="110" fill="none" stroke="#fff" stroke-width="2"/><circle cx="300" cy="380" r="14" fill="#fff" opacity=".5"/><circle cx="250" cy="450" r="8" fill="#fff" opacity=".5"/></g>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in (sys.argv[1:] or STYLES):
        with open(os.path.join(OUT, n + '.svg'), 'w') as f:
            f.write(build(n))
    print('ok')
