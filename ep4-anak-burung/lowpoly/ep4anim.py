# EP4 "Siapa Ambil Anak Burung Ni?" - ANIMASI PENUH low-poly (Raja & Ameng).
# Set, watak & syot asas datang dari ep4lp.py (storyboard draf 5); skrip ni gerakkan semuanya ikut timing.json
# (suara ElevenLabs): gerak mulut ikut perkataan, kelip mata, gerak kepala/tangan, burung kepak, kamera cinematic.
# Guna:
#   blender -b -P ep4anim.py -- --glb "<folder 3D MODEL GLB>" --timing timing.json --render <folder frames>
#           [--res 1.0] [--samples 32] [--frames a-b] [--save ep4.blend]
#   --stills 1,40,300  : render frame tertentu sahaja (untuk semak)
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'ep4lp.py'), encoding='utf-8').read().split('SHOTS = dict')[0]
exec(_src)
import bpy
from mathutils import Vector

T = json.load(open(arg('--timing', os.path.join(HERE, 'timing.json')), encoding='utf-8'))
FPS = T['fps']; scn.render.fps = FPS
NF = int(round(T['total'] * FPS)); scn.frame_start, scn.frame_end = 1, NF
SCENES = T['scenes']

# s08 asal cipta tiang baru setiap kali dipanggil: buat sekali, sorok bila tak guna
POST = box('#6e4730', (5.0, -40, -50), (0.08, 0.08, 1.1))
_s08 = s08
def s08():
    _s08_body(); place(POST, (5.0, -3.0, 0.55))
def _s08_body():
    reset(); hide([ZCH[1], RAJA['root']])
    pose(AMENG, (3.5, -4.1, 0), -5, armL=(-45, 0, 10), foreL=-75, head=(12, 0, 0)); face(AMENG, 'guilty')
    place(MOM, (5.0, -3.0, 1.25), (0, 0, 200), 0.9); wings(MOM, 'fold')
    shoot((2.9, -5.9, 1.55), (3.75, -3.9, 1.5), 40, focus=H(AMENG), f=1.8)

# rakam argumen shoot() supaya kamera boleh digerakkan
SHOT = {}
_shoot = shoot
def shoot(pos, target, lens=30, focus=None, f=2.8, roll=0):
    SHOT.update(pos=Vector(pos), target=Vector(target), lens=lens, focus=None if focus is None else Vector(focus), f=f, roll=roll)
def apply_cam(pos, target, lens, focus, f, roll):
    cd.lens = lens; CAM.location = pos
    q = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    q.rotate_axis('Z', math.radians(roll)); CAM.rotation_euler = q
    cd.dof.use_dof = True
    if focus is not None:
        cd.dof.focus_distance = (Vector(focus) - Vector(pos)).length; cd.dof.aperture_fstop = f
    else:
        cd.dof.focus_distance = (Vector(target) - Vector(pos)).length; cd.dof.aperture_fstop = 64

_reset = reset
def reset():
    _reset(); place(POST, (5.0, -40, -50))
    for w in TOUCH_RESET: w()
TOUCH_RESET = []
def s09():  # draf 2: Raja sampaikan sabda kepada Ameng (bukan set gelap)
    reset(); hide([ZCH[1]])
    pose(AMENG, (3.5, -4.1, 0), -62, armL=(-40, 0, 10), foreL=-75, head=(6, 0, 0)); face(AMENG, 'curious')
    pose(RAJA, (1.8, -5.0, 0), 118, armR=(-35, 0, 0), foreR=-40, head=(-4, 0, 0)); face(RAJA, 'sincere')
    place(MOM, (4.6, -3.0, 2.2), (0, 0, 200), 0.9); wings(MOM, 'fold')
    shoot((5.24, -9.39, 1.6), (2.65, -4.55, 1.25), 30, focus=H(RAJA), f=2.8)
BASE = dict(s01=s01, s02=s02, s03=s03, s04=s04, s05=s05, s06=s06, s07=s07, s08=s08, s09=s09, s10=s10, s11=s11, s12=s12, s13=s13)

# ---------- set semula benda yang syot gurun/gelap ubah ----------
DORB_L = [c for c in DORB.children if c.type == 'LIGHT'][0]
SORB_L = [c for c in SORB.children if c.type == 'LIGHT'][0]
DEF = {}
for o in [DMOM, DORB, *DCH, *HANDS]:
    DEF[o.name] = (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale))
def reset_desert():
    for o in [DMOM, DORB, *DCH, *HANDS]:
        l, r, s = DEF[o.name]; o.location = l; o.rotation_euler = r; o.scale = s
    DORB_L.data.energy = 150; SORB_L.data.energy = 300; FL.data.energy = 200
TOUCH_RESET.append(reset_desert)
# orang ramai & anak burung tajuk: pose tetap, simpan dan pulihkan setiap frame (elak putaran terkumpul)
FIXED = []
for c_ in CROWD:
    FIXED += [c_['head'], c_['hip'], c_['armL'], c_['armR'], c_['root']]
FIXED += list(TCH) + [SORB]
FIX0 = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in FIXED}
def reset_fixed():
    for o in FIXED:
        l, r, s_ = FIX0[o.name]; o.location = l; o.rotation_euler = r; o.scale = s_
TOUCH_RESET.append(reset_fixed)

# ---------- utiliti masa ----------
def ss(x):  # smoothstep
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def vl(a, b, u): return Vector(a).lerp(Vector(b), u)
rng = random.Random(11)
BLINKS = {}
for nm in ('raja', 'ameng'):
    t, bl = 0.6, []
    while t < T['total']: bl.append(t); t += rng.uniform(2.2, 4.2)
    BLINKS[nm] = bl
def blink(nm, t):
    for b in BLINKS[nm]:
        if 0 <= t - b < 0.16: return 1 - abs((t - b) / 0.08 - 1)
    return 0.0
VOW = set('aeiouAEIOU')
def syl(w):
    n, prev = 0, False
    for ch in w:
        v = ch in VOW
        if v and not prev: n += 1
        prev = v
    return max(1, n)
def talk(sc, who, t):
    """bukaan mulut 0..1 ikut perkataan dalam timing.json"""
    for ln in sc['lines']:
        if ln['who'] != who: continue
        for w in ln['words']:
            if w['tag']: continue
            if w['t0'] - 0.03 <= t <= w['t1']:
                d = max(0.06, w['t1'] - w['t0']); k = syl(w['text'])
                ph = (t - w['t0']) / d * k
                return 0.25 + 0.75 * abs(math.sin(math.pi * ph)) * (0.8 + 0.2 * math.sin(7 * w['t0']))
    return 0.0
def speaking(sc, who, t):
    for ln in sc['lines']:
        if ln['who'] == who and ln['start'] - 0.1 <= t <= ln['start'] + ln['dur'] + 0.1: return True
    return False
def word_time(sc, txt, default):
    for ln in sc['lines']:
        for w in ln['words']:
            if w['text'].lower().startswith(txt.lower()): return w['t0']
    return default
def flap(b, t, speed=7, amp=50, base=10):
    a = base + amp * math.sin(2 * math.pi * speed * t)
    for w in [c for c in b.children if c.type == 'EMPTY']: R(w, (a * (1 if w.location.y > 0 else -1), 0, 0))
def add_rot(o, d):
    o.rotation_euler = [o.rotation_euler[i] + math.radians(d[i]) for i in range(3)]

def idle(p, nm, t, sc, talking_amp=1.0):
    """nafas, kelip, gerak kepala ketika bercakap"""
    add_rot(p['hip'], (0.8 * math.sin(t * 1.7), 0, 1.2 * math.sin(t * 0.9)))
    tg_ = sc['start'] + t                      # masa global (perkataan dalam timing.json guna masa global)
    op = talk(sc, nm, tg_)
    mouth(p, op * talking_amp)
    if speaking(sc, nm, tg_):
        add_rot(p['head'], (3.5 * math.sin(t * 4.1) + 3 * op, 0, 4 * math.sin(t * 1.3)))
    else:
        add_rot(p['head'], (1.0 * math.sin(t * 1.1), 0, 2 * math.sin(t * 0.7)))
    b = blink(nm, tg_)
    if b:
        for e in (p['eyeL'], p['eyeR']): e.scale = (e.scale[0], e.scale[1], e.scale[2] * (1 - 0.9 * b))

CROWD_PH = [rng.uniform(0, 6) for _ in CROWD]
def crowd_idle(t):
    for i, c_ in enumerate(CROWD):
        ph = CROWD_PH[i]
        add_rot(c_['head'], (2 * math.sin(t * 0.8 + ph), 0, 12 * math.sin(t * 0.35 + ph)))
        add_rot(c_['hip'], (0, 0, 2 * math.sin(t * 0.5 + ph)))
        if i in (1, 5): add_rot(c_['armL' if i == 5 else 'armR'], (10 * math.sin(t * 3 + ph), 0, 0))

def cam_move(kind, u, amt=0.15, **kw):
    """ubah SHOT ikut jenis gerakan; u = 0..1 (smoothstep dah dikira)"""
    p, tg = SHOT['pos'].copy(), SHOT['target'].copy(); lens = SHOT['lens']; roll = SHOT['roll']
    d = tg - p
    if kind == 'push': p = p + d * (amt * u)
    elif kind == 'pull': p = p - d * (amt * u)
    elif kind == 'crane': p = p + Vector(kw['frm']) * (1 - u)
    elif kind == 'drone': p = p + Vector(kw['to']) * u
    elif kind == 'orbit':
        a = math.radians(amt * (u - 0.5)); v = p - tg
        v = Vector((v.x * math.cos(a) - v.y * math.sin(a), v.x * math.sin(a) + v.y * math.cos(a), v.z)); p = tg + v
    elif kind == 'truck': p = p + Vector(kw['by']) * u; tg = tg + Vector(kw['by']) * u * kw.get('tgk', 0.6)
    return p, tg, lens, roll

# ---------- animasi per syot: fn(t, dur, sc) dipanggil selepas syot asas ----------
def a01(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('crane', u, frm=(-6, -8, 9))
    tg = tg + Vector((0, 0, 2.5)) * (1 - u); finish_cam(p, tg, l, r)
    # Ameng jalan ke arah pokok
    AMENG['root'].location = vl((1.8, -6.5, 0), (3.5, -4.1, 0), ss(t / D * 1.1))
    R(AMENG['root'], (0, 0, 150)); walk(AMENG, t)
    idle(AMENG, 'ameng', t, sc)
    HCH.scale = (0, 0, 0); place(ZCH[1], (3.86, -3.33, 1.66))
def walk(p, t, sp=7.0, a=22):
    s = math.sin(t * sp)
    R(p['armL'], (a * s, 0, 4)); R(p['armR'], (-a * s, 0, -4)); add_rot(p['hip'], (0, 0, 3 * s))
    p['root'].location.z = 0.02 * abs(math.cos(t * sp))
def a02(t, D, sc):
    """draf 3: Ameng AMBIL anak burung dari sarang (jelas), selfie, baru mak burung serang"""
    st = sc['start']
    tg_ = word_time(sc, 'Meh', st + 1.4) - st          # saat tangan ambil anak burung
    tself = word_time(sc, 'selfie', st + 3.5) - st
    te = word_time(sc, 'eh', st + D * 0.7) - st
    grab = t >= tg_
    # anak burung: dalam sarang sebelum diambil, kemudian dalam tangan kiri Ameng
    place(ZCH[1], (3.86, -3.33, 1.66) if not grab else (3.86, -40, -50))
    HCH.scale = ((0.85,) * 3) if grab else (0, 0, 0)
    # badan: menghadap sarang & jengket -> pusing ke kamera
    turn = ss((t - tg_ - 0.1) / 0.7)
    AMENG['root'].location = vl((3.68, -3.98, 0.04 * (1 - turn)), (3.5, -4.1, 0), turn)
    R(AMENG['root'], (0, 0, lerp(172, 350, turn)))
    reach = ss(t / max(0.3, tg_ - 0.1))
    if not grab or turn < 0.05:
        R(AMENG['armL'], (lerp(-20, -150, reach), 0, lerp(4, 18, reach))); R(AMENG['foreL'], (lerp(-10, -5, reach), 0, 0))
        R(AMENG['armR'], (-10, 0, -4)); R(AMENG['head'], (lerp(0, -22, reach), 0, 0))
    else:
        R(AMENG['armL'], (lerp(-150, -45, turn), 0, lerp(18, 10, turn))); R(AMENG['foreL'], (lerp(-5, -75, turn), 0, 0))
        up = ss((t - tself + 0.6) / 0.6)
        R(AMENG['armR'], (lerp(-10, -115, up), 0, lerp(-4, -30, up))); R(AMENG['foreR'], (-50, 0, 0))
    # kamera: mula sisi (nampak sarang + tangan), kemudian masuk ke depan Ameng
    k = ss((t - tg_) / 1.1)
    p0, t0 = Vector((2.05, -4.75, 1.65)), Vector((3.8, -3.4, 1.45))
    p1, tg1, l, r = cam_move('push', ss(t / D), 0.12)
    p = p0.lerp(p1, k); tgt = t0.lerp(tg1, k)
    if t > te: p = p + Vector((math.sin(t * 37) * 0.025, 0, math.cos(t * 29) * 0.02)) * max(0, 1 - (t - te) / 1.2)
    finish_cam(p, tgt, lerp(28, l, k), r, focus=Vector((3.8, -3.4, 1.6)).lerp(H(AMENG), k))
    idle(AMENG, 'ameng', t, sc)
    face(AMENG, 'excited')
    if t < te:
        R(MOM, (0, -25, 160)); MOM.location = (6.1, -1.3, 5.9)          # belum nampak
    else:
        kk = ss((t - te) / 0.5)
        MOM.location = vl((6.1, -1.3, 5.9), (3.6, -4.3, 2.45), kk) + Vector((0.08 * math.sin(t * 9), 0, 0.06 * math.sin(t * 11)))
        R(MOM, (0, -25, 160)); flap(MOM, t, 9, 55); face(AMENG, 'surprised')
        add_rot(AMENG['hip'], (-10 * kk, 0, 0)); R(AMENG['armR'], (lerp(-115, -150, kk), 0, -10))
        R(AMENG['armL'], (-45 - 20 * kk, 0, 10)); add_rot(AMENG['head'], (-8 * kk, 0, 0))
    mouth(AMENG, talk(sc, 'ameng', st + t) * 1.1)
def a03(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.12); finish_cam(p, tg, l, r, focus=H(RAJA))
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc)
    R(RAJA['armL'], (lerp(-130, -60, ss((t - 1.5) / 1.0)), 0, -30))
    MOM.location = Vector((3.9, -3.6, 2.6)) + Vector((0.35 * math.cos(t * 1.6), 0.35 * math.sin(t * 1.6), 0.08 * math.sin(t * 5)))
    R(MOM, (0, 0, math.degrees(t * 1.6) + 180)); flap(MOM, t, 8, 45)
def a04(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.18); finish_cam(p, tg, l, r, focus=SHOT['focus'])
    for i, c_ in enumerate(TCH): add_rot(c_, (0, 4 * math.sin(t * 5 + i), 8 * math.sin(t * 2 + i)))
def a05(t, D, sc):
    p, tg, l, r = cam_move('truck', ss(t / D), by=(1.8, 0.8, 0)); finish_cam(p, tg, l, r)
    DORB.location = vl((HX + 4, 8, 1.5), (HX + 9, 12, 1.6), ss(t / D)); DORB_L.data.energy = 150 + 30 * math.sin(t * 3)
    FL.data.energy = 200 + 40 * math.sin(t * 13) * math.sin(t * 7)
def a06(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('push', u, 0.1)
    reach = ss(t / (D * 0.45)); lift = ss((t - D * 0.5) / (D * 0.4))
    hp = vl((HX + 0.5, 0.6, 1.5), (HX + 0.02, 1.05, 1.26), reach) + Vector((0.25, -0.35, 0.35)) * lift
    HANDS[0].location = hp
    DCH[1].location = Vector((HX - 0.05, 1.05, 1.32)) + Vector((0.25, -0.35, 0.35)) * lift
    DCH[0].location = (HX - 0.42, 1.4, 1.15 + 0.01 * math.sin(t * 20))
    # rack focus: dari anak burung (jauh) ke tangan (dekat)
    fc = vl((HX - 0.42, 1.4, 1.15), Vector((HX - 0.05, 1.05, 1.32)) + Vector((0.25, -0.35, 0.35)) * lift, ss((t - 0.8) / 1.2))
    finish_cam(p, tg, l, r, focus=fc, f=1.8)
    FL.data.energy = 200 + 40 * math.sin(t * 13)
def a07(t, D, sc):
    p, tg, l, r = cam_move('orbit', ss(t / D), 30); r = r + 6 * math.sin(t * 0.8)
    c = Vector((HX - 0.5, 2.6, 3.0)); a = t * 2.0
    DMOM.location = c + Vector((0.55 * math.cos(a), 0.45 * math.sin(a), 0.12 * math.sin(a * 2)))
    DMOM.scale = (0.8,) * 3
    R(DMOM, (0, 15, math.degrees(a) + 90)); flap(DMOM, t, 7, 55)
    tg = tg.lerp(c, 0.7)
    finish_cam(p, tg, l, r, focus=DMOM.location, f=2.0)
def a08(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.3)
    fc = vl(MOM.location, H(AMENG), ss((t - 0.4) / 0.8)); finish_cam(p, tg, l, r, focus=fc, f=1.8)
    idle(AMENG, 'ameng', t, sc, 0.6)
    add_rot(AMENG['head'], (0, 0, -18 * ss(t / 1.0)))           # toleh ke mak burung
    add_rot(MOM, (0, 0, 10 * math.sin(t * 3)))
def a09(t, D, sc):
    tq = word_time(sc, 'Siapa', sc['start'] + D * 0.4) - sc['start']     # mula petik sabda
    # dua-syot, kemudian tolak perlahan ke arah Raja bila sabda dibaca
    u = ss((t - tq + 0.5) / 2.5)
    p, tg, l, r = cam_move('push', ss(t / D) * 0.3 + u * 0.7, 0.45)
    tg = tg.lerp(H(RAJA) - Vector((0, 0, 0.15)), u * 0.6)
    finish_cam(p, tg, l, r, focus=H(RAJA), f=2.4)
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc)
    k = ss((t - tq) / 0.8)                   # Raja angkat tangan, serius
    R(RAJA['armR'], (lerp(-35, -80, k) + 6 * math.sin(t * 3) * k, 0, lerp(0, -15, k))); R(RAJA['foreR'], (lerp(-40, -70, k), 0, 0))
    if t > tq: face(RAJA, 'guilty' if False else 'sincere')
    g = ss((t - tq - 2.0) / 1.0)             # Ameng tunduk tengok anak burung di tangan
    add_rot(AMENG['head'], (14 * g, 0, 8 * g))
    if t > tq + 2.0: face(AMENG, 'guilty')
def a10(t, D, sc):
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(0, 0, 0.4))
    k = ss(t / (D * 0.5)); land = ss((t - D * 0.35) / (D * 0.4))
    HANDS[0].location = vl((HX - 0.1, 1.2, 1.35), (HX + 0.7, 0.5, 0.9), k)
    DCH[1].location = vl((HX - 0.15, 1.35, 1.3), (HX - 0.26, 1.52, 1.15), k)
    DMOM.location = vl((HX - 0.6, 1.0, 2.3), (HX - 0.33, 1.48, 1.5), land)
    if land < 0.98: flap(DMOM, t, 7, 50 * (1 - land) + 5)
    else: wings(DMOM, 'fold')
    finish_cam(p, tg, l, r, focus=SHOT['focus'], f=2.4)
def a11(t, D, sc):
    env('#f2c08a', 4.6, '#ffd2a0', (55, 0, -150), 1.15)   # lebih terang dari senja biasa
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(-0.8, -1.5, 1.6)); finish_cam(p, tg, l, r, focus=SHOT['focus'], f=2.0)
    FL.data.energy = 200 + 40 * math.sin(t * 13)
def a12(t, D, sc):
    p, tg, l, r = cam_move('orbit', ss(t / D), 14); finish_cam(p, tg, l, r, focus=H(AMENG), f=2.8)
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc)
    tb = next((ln['start'] for ln in sc['lines'] if ln['who'] == 'ameng'), sc['start'] + D * 0.6) - sc['start']
    put = ss((t - (tb - 0.2)) / 1.2)               # Ameng letak anak burung semasa cakap "sorry"
    HCH.scale = (0.85 * (1 - (put > 0.97)),) * 3
    if put > 0.97: place(ZCH[1], (3.9, -3.5, 1.66))
    else: place(ZCH[1], (3.9, -40, -50))
    R(AMENG['armL'], (lerp(-20, -95, put), 0, 5)); R(AMENG['foreL'], (lerp(-60, -25, put), 0, 0))
    land = ss((t - (tb + 1.0)) / 1.5)
    MOM.location = vl((3.2, -2.4, 2.9), (3.95, -3.35, 1.7), land)
    if land < 0.98: flap(MOM, t, 8, 45)
    else: wings(MOM, 'fold')
    if t < tb: face(AMENG, 'guilty')
def a13(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('drone', u, to=(0, -7, 5)); tg = tg + Vector((0, 0, -0.6)) * u
    finish_cam(p, tg, l, r)
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc)
    R(RAJA['armR'], (-150 + 12 * math.sin(t * 6), 0, 20 + 10 * math.sin(t * 6)))
    R(AMENG['armL'], (-150 + 12 * math.sin(t * 6 + 1), 0, -20 - 10 * math.sin(t * 6 + 1)))
    MOM.location = Vector((2.0, -3.0, 3.6)) + Vector((1.5 * math.cos(t * 0.9), 0.8 * math.sin(t * 0.9), 0.2 * math.sin(t * 2)))
    R(MOM, (0, 0, math.degrees(t * 0.9) + 180)); flap(MOM, t, 6, 45)

def finish_cam(p, tg, l, r, focus=None, f=None):
    apply_cam(p, tg, l, focus if focus is not None else SHOT['focus'], f if f is not None else SHOT['f'], r)

ANIM = dict(s01=a01, s02=a02, s03=a03, s04=a04, s05=a05, s06=a06, s07=a07, s08=a08, s09=a09, s10=a10, s11=a11, s12=a12, s13=a13)
ZOO_SHOTS = {'s01', 's02', 's03', 's08', 's09', 's12', 's13'}

def state_at(f):
    t = (f - 1) / FPS
    sc = next((s for s in SCENES if s['start'] <= t < s['end']), SCENES[-1])
    for w in TOUCH_RESET: w()
    BASE[sc['id']]()
    tl = t - sc['start']; D = sc['end'] - sc['start']
    if sc['id'] in ZOO_SHOTS:
        crowd_idle(t)
        if sc['id'] not in ('s02', 's03', 's08', 's12', 's13', 's01'):
            pass
    ANIM[sc['id']](tl, D, sc)
    return sc['id']

# ---------- kumpul objek yang bergerak ----------
SKIP_ROOTS = set()
def all_objs():
    return [o for o in bpy.data.objects if o.type in ('EMPTY', 'MESH', 'LIGHT', 'CAMERA')]
def snap(objs):
    return {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in objs}
OBJS = all_objs()
probe = sorted(set([1, NF] + [int(s['start'] * FPS) + 2 for s in SCENES] + [int((s['start'] + s['end']) / 2 * FPS) for s in SCENES] + list(range(1, NF, 7))))
ref = None; dyn = set()
for f in probe:
    state_at(f); cur = snap(OBJS)
    if ref is None: ref = cur; continue
    for k, v in cur.items():
        if v != ref[k]: dyn.add(k)
dyn = [bpy.data.objects[n] for n in sorted(dyn)]
print('DYN objects', len(dyn), flush=True)

# props bukan transform
EXTRA = [
    (cd, 'lens', lambda: cd.lens), (cd, 'dof.focus_distance', lambda: cd.dof.focus_distance),
    (cd, 'dof.aperture_fstop', lambda: cd.dof.aperture_fstop),
    (SUN.data, 'energy', lambda: SUN.data.energy), (SUN.data, 'color', lambda: tuple(SUN.data.color)),
    (world.node_tree, 'nodes["Background"].inputs[0].default_value', lambda: tuple(BG.inputs[0].default_value)),
    (world.node_tree, 'nodes["Background"].inputs[1].default_value', lambda: BG.inputs[1].default_value),
    (DORB_L.data, 'energy', lambda: DORB_L.data.energy), (SORB_L.data, 'energy', lambda: SORB_L.data.energy),
    (FL.data, 'energy', lambda: FL.data.energy),
]
cd.dof.use_dof = True

frames = list(range(1, NF + 1))
data = {o.name: {'location': [], 'rotation_euler': [], 'scale': []} for o in dyn}
xdata = [[] for _ in EXTRA]
cuts = set()
prev = None
for f in frames:
    sid = state_at(f)
    if sid != prev: cuts.add(f); prev = sid
    for o in dyn:
        d = data[o.name]; d['location'].append(tuple(o.location)); d['rotation_euler'].append(tuple(o.rotation_euler)); d['scale'].append(tuple(o.scale))
    for i, (_, _, g) in enumerate(EXTRA): xdata[i].append(g())
print('SAMPLED', len(frames), flush=True)

def write_curves(idb, path, series):
    vals = series
    if not isinstance(vals[0], (tuple, list)): vals = [(v,) for v in vals]; single = True
    else: single = False
    n = len(vals[0])
    if idb.animation_data is None: idb.animation_data_create()
    ad = idb.animation_data
    if ad.action is None:
        ad.action = bpy.data.actions.new(idb.name + '_act')
    act = ad.action
    for i in range(n):
        col = [v[i] for v in vals]
        if max(col) - min(col) < 1e-6:
            # tetap: tulis nilai sahaja
            try:
                if single: exec_set(idb, path, col[0], None)
                else: exec_set(idb, path, col[0], i)
            except Exception: pass
            continue
        fc = act.fcurve_ensure_for_datablock(idb, path, index=0 if single else i)
        # buang titik berlebihan (linear sama) supaya fail ringan
        keep = [0]
        for j in range(1, len(col) - 1):
            a, b, c = col[keep[-1]], col[j], col[j + 1]
            jj = keep[-1]
            pred = a + (c - a) * (j - jj) / (j + 1 - jj)
            if abs(pred - b) > 1e-4 or (j + 1) in cuts or j + 1 in cuts or (j + 2) in cuts: keep.append(j)
        keep.append(len(col) - 1)
        fc.keyframe_points.add(len(keep))
        co = []
        for j in keep: co += [frames[j], col[j]]
        fc.keyframe_points.foreach_set('co', co)
        fc.keyframe_points.foreach_set('interpolation', [1] * len(keep))  # LINEAR
        fc.update()
def exec_set(idb, path, v, i):
    obj = idb; parts = path.split('.')
    if '[' in path:  # laluan nod: biar nilai terakhir
        return
    for p_ in parts[:-1]: obj = getattr(obj, p_)
    if i is None: setattr(obj, parts[-1], v)
    else:
        arr = list(getattr(obj, parts[-1])); arr[i] = v; setattr(obj, parts[-1], arr)

for o in dyn:
    for pth, ser in data[o.name].items(): write_curves(o, pth, ser)
for (idb, pth, _), ser in zip(EXTRA, xdata): write_curves(idb, pth, ser)
print('KEYED', flush=True)

# ---------- render ----------
scn.render.engine = 'BLENDER_EEVEE'
try: scn.eevee.taa_render_samples = int(arg('--samples', 32)); scn.eevee.use_shadows = True
except Exception: pass
scn.view_settings.view_transform = 'AgX'
try: scn.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
scn.render.image_settings.file_format = 'PNG'
if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
if arg('--probe'):
    for f in [int(x) for x in arg('--probe').split(',')]:
        scn.frame_set(f)
        print('PROBE', f, 'cam', tuple(round(v, 2) for v in CAM.matrix_world.translation), 'raja', tuple(round(v, 2) for v in RAJA['root'].matrix_world.translation), 'ameng', tuple(round(v, 2) for v in AMENG['root'].matrix_world.translation), 'fwd', tuple(round(v, 2) for v in (CAM.matrix_world.to_3x3() @ Vector((0, 0, -1)))), 'lens', round(cd.lens, 1), 'rh', tuple(round(v, 2) for v in RAJA['head'].matrix_world.translation), 'ah', tuple(round(v, 2) for v in AMENG['head'].matrix_world.translation), 'rs', tuple(round(v, 2) for v in RAJA['root'].scale), 'hip', tuple(round(math.degrees(v)) for v in RAJA['hip'].rotation_euler), 'rot', tuple(round(math.degrees(v)) for v in CAM.rotation_euler), flush=True)
OUT = arg('--render')
if OUT:
    OUT = os.path.abspath(OUT); os.makedirs(OUT, exist_ok=True)
    st = arg('--stills')
    if st:
        for f in [int(x) for x in st.split(',')]:
            scn.frame_set(f); scn.render.filepath = os.path.join(OUT, f'f{f:05d}.png')
            bpy.ops.render.render(write_still=True); print('STILL', f, flush=True)
    else:
        fr = arg('--frames')
        if fr: a, b = fr.split('-'); scn.frame_start, scn.frame_end = int(a), int(b)
        scn.render.filepath = os.path.join(OUT, '')
        scn.render.use_overwrite = False; scn.render.use_placeholder = True
        bpy.ops.render.render(animation=True)
print('ANIM OK', NF, 'frames')
