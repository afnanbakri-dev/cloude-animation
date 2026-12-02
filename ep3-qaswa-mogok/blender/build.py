# Bina adegan 3D low-poly EP3 "Al-Qaswa Mogok?" dalam Blender 5.3 dari timing.json.
# Guna:  blender -b -P blender/build.py -- [--save out.blend] [--render outdir] [--engine EEVEE|WORKBENCH|CYCLES]
#        [--res 1.0] [--frames a-b] [--stills t1,t2,...]
# Nabi ﷺ tidak dilukis: hanya cahaya (orb) di atas pelana. Sahabat hanya bayang di tanah.
import bpy, json, math, os, sys, random
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default

T = json.load(open(os.path.join(ROOT, 'timing.json')))
FPS = 30
def F(t): return int(round(t * FPS)) + 1
SC = {k: (v[0], v[0] + v[1]) for k, v in T['scenes'].items()}
EV = T['ev']
LN = {l['id']: l for l in T['lines']}
END = F(T['total'])
random.seed(7)

# ---------- asas ----------
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
scn = bpy.context.scene
scn.render.fps = FPS
scn.frame_start, scn.frame_end = 1, END
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.resolution_percentage = int(float(arg('--res', 1.0)) * 100)
scn.view_settings.view_transform = 'Standard'
scn.view_settings.look = 'None'
prefs = bpy.context.preferences.edit

from bpy_extras import anim_utils
def setint(idb, path, f, interp):
    ad = idb.animation_data
    if not ad or not ad.action: return
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    for fc in cb.fcurves:
        if fc.data_path == path:
            for kp in fc.keyframe_points:
                if abs(kp.co.x - f) < 0.01: kp.interpolation = interp
SEEN = set()
def key(obj, path, f, val, interp='BEZIER', index=-1):
    k = (obj.name, path)
    if k not in SEEN:
        SEEN.add(k)
        if f > 1:  # kunci nilai asal di frame 1 supaya kunci lewat tak 'bocor' ke belakang
            obj.keyframe_insert(path, frame=1); setint(obj, path, 1, 'CONSTANT')
    setattr(obj, path, val)
    obj.keyframe_insert(path, frame=f, index=index)
    setint(obj, path, f, interp)

def kloc(o, f, v, i='BEZIER'): key(o, 'location', f, v, i)
def krot(o, f, v, i='BEZIER'): key(o, 'rotation_euler', f, [math.radians(a) for a in v], i)
def kscl(o, f, v, i='BEZIER'):
    if isinstance(v, (int, float)): v = (v, v, v)
    key(o, 'scale', f, v, i)

MATS = {}
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c] + [1]
def mat(h, emit=0.0, rough=0.85):
    k = (h, emit)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(f"m{h}{emit}")
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = hexc(h)
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = hexc(h)
        b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = hexc(h)
    MATS[k] = m
    return m

def _fin(o, color, loc, rot, scl, parent, name, emit=0):
    o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]
    o.scale = scl if not isinstance(scl, (int, float)) else (scl, scl, scl)
    if color: o.data.materials.append(mat(color, emit))
    if parent: o.parent = parent
    if name: o.name = name
    return o

def cyl(color, loc=(0, 0, 0), r=1, d=1, rot=(0, 0, 0), scl=1, v=7, parent=None, name=None, r2=None, emit=0):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=d)
    return _fin(bpy.context.object, color, loc, rot, scl, parent, name, emit)
def ico(color, loc=(0, 0, 0), r=1, scl=1, rot=(0, 0, 0), sub=1, parent=None, name=None, emit=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r)
    return _fin(bpy.context.object, color, loc, rot, scl, parent, name, emit)
def box(color, loc=(0, 0, 0), scl=1, rot=(0, 0, 0), parent=None, name=None, emit=0):
    bpy.ops.mesh.primitive_cube_add(size=1)
    return _fin(bpy.context.object, color, loc, rot, scl, parent, name, emit)
def emp(loc=(0, 0, 0), parent=None, name=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name or 'e', None)
    bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    if parent: o.parent = parent
    return o
def lowground(color, loc, size, seg=14, amp=0.4, seed=1):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=seg, y_subdivisions=seg, size=size)
    o = bpy.context.object
    rnd = random.Random(seed)
    for vtx in o.data.vertices:
        vtx.co.z += rnd.uniform(-amp, amp)
        vtx.co.x += rnd.uniform(-1, 1) * size / seg * 0.25
        vtx.co.y += rnd.uniform(-1, 1) * size / seg * 0.25
    return _fin(o, color, loc, (0, 0, 0), 1, None, None)

# ---------- watak ----------
def person(name, body, dark, skin, hat, loc, face=0):
    root = emp(loc, name=name, rot=(0, 0, face))
    hip = emp((0, 0, 0.82), root, name + '_hip')
    for s in (-1, 1):
        cyl(dark, (0.12 * s, 0, -0.41), 0.09, 0.82, parent=hip, v=6)
        box('#2b1d14', (0.12 * s, -0.05, -0.8), (0.16, 0.26, 0.08), parent=hip)
    torso = cyl(body, (0, 0, 0.36), 0.3, 0.74, parent=hip, r2=0.22, v=7)
    head = emp((0, 0, 0.92), hip, name + '_head')
    ico(skin, (0, 0, 0), 0.22, scl=(1, 0.95, 1.08), parent=head)
    eyes, brows = [], []
    for s in (-1, 1):
        ey = emp((0.08 * s, -0.19, 0.03), head, f'{name}_eye{s}')
        ico('#fffaf3', (0, -0.005, 0), 0.036, scl=(1, 0.5, 1.1), sub=2, parent=ey)
        ico('#1a110d', (0, -0.022, -0.003), 0.024, sub=2, parent=ey)
        eyes.append(ey)
        bw = emp((0.085 * s, -0.2, 0.1), head, f'{name}_brow{s}')
        box('#2b1d14', (0, 0, 0), (0.075, 0.02, 0.018), parent=bw)
        brows.append(bw)
    mo = emp((0, -0.205, -0.085), head, name + '_mouth')
    mc = emp((0, 0, 0), mo, name + '_mc')
    box('#5a1f17', (0, 0, 0), (0.07, 0.02, 1.0), parent=mc)
    mc.scale = (1, 1, 0.012)
    corners = []
    for s in (-1, 1):
        cn = emp((0.038 * s, 0, 0), mo, f'{name}_mcorner{s}')
        box('#5a1f17', (0.006 * s, 0, 0), (0.024, 0.02, 0.012), parent=cn)
        corners.append(cn)
    if hat == 'kopiah':
        cyl('#f3efe6', (0, 0, 0.16), 0.2, 0.12, parent=head, v=8)
    else:
        ico('#2b1d14', (0, 0, 0.1), 0.215, scl=(1, 1, 0.65), parent=head)
        box('#2b1d14', (0, 0.22, 0.08), (0.22, 0.2, 0.03), parent=head)
    arms = []
    for s in (-1, 1):
        sh = emp((0.33 * s, 0, 0.66), hip, f'{name}_arm{s}')
        cyl(body, (0, 0, -0.3), 0.075, 0.6, parent=sh, v=6)
        ico(skin, (0, 0, -0.62), 0.07, parent=sh)
        arms.append(sh)
    return dict(root=root, hip=hip, head=head, armL=arms[1], armR=arms[0], eyeL=eyes[1], eyeR=eyes[0], browL=brows[1], browR=brows[0], mc=mc, cL=corners[1], cR=corners[0], name=name)

def camel(name, loc, face=0, orb=False, scale=1.0):
    root = emp(loc, name=name, rot=(0, 0, face))
    root.scale = (scale,) * 3
    body = emp((0, 0, 1.55), root, name + '_body')
    sand, sand2, legc = '#d4a46a', '#e6bd85', '#a06a3e'
    ico(sand, (0, 0, 0), 0.6, scl=(1.35, 0.62, 0.62), parent=body)
    ico(sand2, (-0.1, 0, 0.42), 0.38, scl=(1.1, 0.8, 0.9), parent=body)
    neck = emp((0.7, 0, 0.1), body, name + '_neck', rot=(0, -35, 0))
    cyl('#c8955a', (0, 0, 0.45), 0.17, 0.95, parent=neck, r2=0.13, v=6)
    head = emp((0, 0, 0.92), neck, name + '_headp', rot=(0, 35, 0))
    box('#c8955a', (0.2, 0, 0.0), (0.55, 0.26, 0.26), parent=head)
    box('#b8854a', (0.46, 0, -0.04), (0.16, 0.22, 0.2), parent=head)
    for s in (-1, 1):
        ico('#1a110d', (0.22, 0.13 * s, 0.07), 0.035, parent=head)
        box('#a06a3e', (0.02, 0.1 * s, 0.17), (0.06, 0.04, 0.1), parent=head)
    tail = cyl('#a06a3e', (-0.85, 0, -0.1), 0.04, 0.5, rot=(0, -20, 0), parent=body, v=5)
    legs = {}
    for nm, x, y in (('fl', 0.5, 0.2), ('fr', 0.5, -0.2), ('bl', -0.5, 0.2), ('br', -0.5, -0.2)):
        hp = emp((x, y, -0.2), body, f'{name}_{nm}')
        cyl(legc, (0, 0, -0.62), 0.08, 1.25, parent=hp, v=6)
        box('#7a4c2c', (0.04, 0, -1.26), (0.2, 0.16, 0.06), parent=hp)
        legs[nm] = hp
    sad = None
    if orb:
        box('#2f7f7a', (0, 0, 0.52), (0.5, 0.75, 0.1), parent=body)
        box('#e0761f', (0, 0, 0.6), (0.36, 0.5, 0.08), parent=body)
        sad = emp((0, 0, 1.25), body, name + '_orb')
        ico('#ffd27a', (0, 0, 0), 0.16, sub=2, parent=sad, emit=1.3)
        bpy.ops.object.light_add(type='POINT', location=(0, 0, 0))
        L = bpy.context.object; L.parent = sad; L.data.energy = 120; L.data.color = (1, 0.88, 0.6)
        L.data.shadow_soft_size = 0.4
    return dict(root=root, body=body, neck=neck, head=head, legs=legs, orb=sad)

def camel_stand(c, f, i='BEZIER'):
    kloc(c['body'], f, (0, 0, 1.55), i)
    for nm, hp in c['legs'].items(): krot(hp, f, (0, 0, 0), i)
    krot(c['neck'], f, (0, -35, 0), i)
def camel_kneel(c, f, i='BEZIER'):
    kloc(c['body'], f, (0, 0, 0.55), i)
    for nm, hp in c['legs'].items():
        krot(hp, f, (0, 88 if nm[0] == 'f' else -88, 0), i)
    krot(c['neck'], f, (0, -55, 0), i)
def camel_walk(c, f0, f1, step=10):
    f = f0; ph = 0
    while f <= f1:
        a = 18 if ph % 2 == 0 else -18
        for nm, hp in c['legs'].items():
            sgn = 1 if nm in ('fl', 'br') else -1
            krot(hp, f, (0, a * sgn, 0))
        kloc(c['body'], f, (0, 0, 1.55 + (0.04 if ph % 2 else 0)))
        f += step; ph += 1
    camel_stand(c, f1 + 4)

def quad(name, loc, face, body, leg, size=1.0, neck=0.5, ears=None, tail=True):
    root = emp(loc, name=name, rot=(0, 0, face)); root.scale = (size,) * 3
    ico(body, (0, 0, 1.0), 0.5, scl=(1.3, 0.55, 0.6), parent=root)
    for x, y in ((0.45, 0.17), (0.45, -0.17), (-0.45, 0.17), (-0.45, -0.17)):
        cyl(leg, (x, y, 0.45), 0.07, 0.9, parent=root, v=6)
    nk = cyl(body, (0.6, 0, 1.2 + neck * 0.3), 0.13, 0.4 + neck * 0.6, rot=(0, 30, 0), parent=root, v=6)
    hx, hz = 0.75 + neck * 0.3, 1.45 + neck * 0.55
    box(body, (hx + 0.12, 0, hz), (0.45, 0.22, 0.22), parent=root)
    for s in (-1, 1):
        ico('#1a110d', (hx + 0.12, 0.12 * s, hz + 0.05), 0.03, parent=root)
    if ears == 'antler':
        for s in (-1, 1):
            cyl('#7a4c2c', (hx, 0.12 * s, hz + 0.32), 0.03, 0.5, rot=(25 * s, -10, 0), parent=root, v=4)
            cyl('#7a4c2c', (hx + 0.08, 0.2 * s, hz + 0.45), 0.025, 0.25, rot=(0, 40, 0), parent=root, v=4)
    elif ears == 'horn':
        for s in (-1, 1): cyl('#e8dcc8', (hx, 0.08 * s, hz + 0.2), 0.04, 0.25, rot=(0, -30, 0), parent=root, r2=0.0, v=5)
    else:
        for s in (-1, 1): box(body, (hx, 0.08 * s, hz + 0.18), (0.06, 0.05, 0.16), parent=root)
    if ears is None:  # surai kuda
        box('#3b2a20', (0.62, 0, 1.55), (0.12, 0.06, 0.5), rot=(0, 30, 0), parent=root)
    if tail: cyl(leg, (-0.7, 0, 0.9), 0.05, 0.5, rot=(0, -30, 0), parent=root, v=5)
    return root

def peacock(name, loc, face):
    root = emp(loc, name=name, rot=(0, 0, face))
    ico('#1f5fa8', (0, 0, 0.55), 0.28, scl=(1.2, 0.8, 1), parent=root)
    cyl('#1f5fa8', (0.18, 0, 0.9), 0.07, 0.5, rot=(0, 15, 0), parent=root, v=5)
    ico('#1f5fa8', (0.24, 0, 1.15), 0.1, parent=root)
    box('#e0b84a', (0.35, 0, 1.13), (0.1, 0.04, 0.04), parent=root)
    for s in (-1, 1): cyl('#a06a3e', (0, 0.08 * s, 0.2), 0.025, 0.4, parent=root, v=4)
    for i in range(9):
        a = -60 + i * 15
        cyl('#2f8f5a', (-0.3, 0, 0.9), 0.14, 1.3, rot=(a, -15, 0), parent=root, r2=0.02, v=4)
        ico('#1f5fa8', (-0.3 - 0.1, math.sin(math.radians(a)) * -1.0, 0.9 + math.cos(math.radians(a)) * 1.0), 0.08, parent=root, emit=0.3)
    return root

def tree(loc, s=1, col='#3f6b2c'):
    r = emp(loc); r.scale = (s,) * 3
    cyl('#6e4730', (0, 0, 0.8), 0.14, 1.6, parent=r, v=5)
    ico(col, (0, 0, 2.1), 0.9, scl=(1, 1, 1.15), parent=r)
    ico(col, (0.4, 0.2, 1.7), 0.55, parent=r)
    return r
def palm(loc, s=1):
    r = emp(loc); r.scale = (s,) * 3
    cyl('#7a5233', (0, 0, 1.6), 0.12, 3.2, rot=(0, 6, 0), parent=r, r2=0.09, v=5)
    for i in range(7):
        a = i * 360 / 7
        box('#3f7a33', (math.cos(math.radians(a)) * 0.7, math.sin(math.radians(a)) * 0.7, 3.1), (1.5, 0.35, 0.05), rot=(0, 25, a), parent=r)
    return r
def shadowfig(loc, rotz, parent=None, length=2.2, col='#6e4428'):
    # bayang orang di atas tanah (tiada figura)
    r = emp(loc, parent, rot=(0, 0, rotz))
    box(col, (length * 0.55, 0, 0.02), (length * 0.7, 0.34, 0.02), parent=r)
    box(col, (length * 0.12, 0.09, 0.02), (length * 0.3, 0.1, 0.02), parent=r)
    box(col, (length * 0.12, -0.09, 0.02), (length * 0.3, 0.1, 0.02), parent=r)
    cyl(col, (length * 0.98, 0, 0.02), 0.16, 0.02, parent=r, v=8)
    return r


# ---------- muka: ekspresi, kelip mata, gerak mulut ----------
ALIGN = json.load(open(os.path.join(ROOT, 'tools', 'align.json')))
EXPR = {  # (kening dalam turun +/ naik -, kening naik z, sudut mulut + senyum, saiz mata)
    'neutral': (0, 0, 0, 1.0), 'angry': (22, -0.01, -25, 0.95), 'smile': (-5, 0.008, 28, 1.0),
    'happy': (-10, 0.015, 38, 1.05), 'surprised': (-12, 0.03, -5, 1.35), 'awe': (-18, 0.02, 8, 1.2),
    'sincere': (-10, 0.006, 15, 1.0), 'smug': (8, 0.01, 30, 0.9), 'curious': (-6, 0.02, 5, 1.12),
}
def expr(p, f, kind, i='BEZIER'):
    a, z, sm, es = EXPR[kind]
    krot(p['browL'], f, (0, a, 0), i); krot(p['browR'], f, (0, -a, 0), i)
    kloc(p['browL'], f, (0.085, -0.2, 0.1 + z), i); kloc(p['browR'], f, (-0.085, -0.2, 0.1 + z), i)
    krot(p['cL'], f, (0, -sm, 0), i); krot(p['cR'], f, (0, sm, 0), i)
    kscl(p['eyeL'], f, es, i); kscl(p['eyeR'], f, es, i)
    p['es'] = es
def blinks(p, f0, f1, every=95, off=0):
    f = f0 + 20 + off
    while f < f1 - 6:
        es = p.get('es', 1.0)
        for e in (p['eyeL'], p['eyeR']):
            kscl(e, f, es); kscl(e, f + 2, (es, es, 0.12)); kscl(e, f + 5, es)
        f += every + (17 if (f // every) % 2 else -9)
VOW = {'a': (1.0, 1.15), 'e': (0.6, 1.25), 'i': (0.45, 1.3), 'o': (0.85, 0.8), 'u': (0.7, 0.7)}
def lipsync(p, lid):
    a = ALIGN[lid]; t0 = LN[lid]['start']
    fa, fb = F(t0) - 1, F(LN[lid]['end']) + 2
    kscl(p['mc'], fa, (1, 1, 0.012))
    ch = a['chars']; st = a['st']; et = a['et']
    for f in range(fa + 1, fb, 2):
        t = (f - 1) / FPS - t0; op, w = 0.0, 1.0
        for c, s_, e_ in zip(ch, st, et):
            if s_ <= t < e_ + 0.02:
                c = c.lower()
                if c in VOW: op, w = VOW[c]
                elif c in 'mbp': op, w = 0.0, 0.95
                elif c.isalpha(): op, w = 0.3, 1.05
                break
        kscl(p['mc'], f, (w, 1, 0.012 + op * 0.055))
    kscl(p['mc'], fb, (1, 1, 0.012))
def talk(p, lid, arms=True, amp=1.0):
    fa, fb = F(LN[lid]['start']), F(LN[lid]['end'])
    k = 0
    for f in range(fa, fb, 9):
        krot(p['head'], f, (amp * (6 if k % 2 else -3), amp * (4 if k % 3 == 0 else -3), amp * (5 if k % 4 < 2 else -4)))
        k += 1
    krot(p['head'], fb + 6, (0, 0, 0))
    if arms:
        g = p['armR'] if lid not in ('L16',) else p['armL']
        krot(g, fa, (0, 0, 0)); krot(g, fa + 10, (-55, 0, 0 if g is p['armR'] else 0)); krot(g, fa + 22, (-35, 0, 0))
        krot(g, max(fa + 23, fb - 10), (-50, 0, 0)); krot(g, fb + 6, (0, 0, 0))
def listen(p, f0, f1):
    k = 0
    for f in range(f0, f1, 24):
        krot(p['head'], f, (5 if k % 2 else 0, 0, 3 if k % 3 == 0 else -2)); k += 1

# ---------- set ----------
SKY_FARM, SKY_DUSK, SKY_DARK, SKY_SEPIA = '#8fd0dc', '#f0a46a', '#1e1411', '#d9b48a'

# 1) Ladang Al-Hijrah (x=0)
lowground('#9fbf5a', (0, 10, 0), 80, seg=18, amp=0.15, seed=2)
lowground('#c9a66b', (0, 0, 0.03), 14, seg=8, amp=0.04, seed=3)
for x in range(-7, 8, 2):
    cyl('#6e4730', (x, 6, 0.6), 0.08, 1.2, v=5)
box('#8a5a36', (0, 6, 0.95), (15, 0.08, 0.1)); box('#8a5a36', (0, 6, 0.55), (15, 0.08, 0.1))
for y in range(-3, 7, 2):
    cyl('#6e4730', (-7, y, 0.6), 0.08, 1.2, v=5); cyl('#6e4730', (7, y, 0.6), 0.08, 1.2, v=5)
box('#8a5a36', (-7, 1.5, 0.95), (0.08, 9, 0.1)); box('#8a5a36', (7, 1.5, 0.95), (0.08, 9, 0.1))
box('#b5532b', (4.5, 10, 1.3), (4, 3, 2.6))
box('#7a3d2a', (4.5, 10, 2.85), (4.6, 3.6, 0.3), rot=(8, 0, 0))
for p in ((-9, 14), (-4, 18), (10, 16), (14, 22), (-14, 24), (2, 26)): tree((p[0], p[1], 0), random.uniform(1, 1.6))
for p in ((-11, 9), (12, 8), (-6, 30)): palm((p[0], p[1], 0), 1.3)
for p in ((-30, 60, 9), (0, 70, 12), (30, 62, 10)):
    cyl('#5f8f4a', (p[0], p[1], p[2] / 2), 18, p[2], r2=0, v=6)
ico('#fff3c4', (16, 60, 26), 3, emit=3)
ico('#ffffff', (-12, 50, 22), 3, scl=(2.2, 1, 0.7)); ico('#ffffff', (10, 55, 28), 2.5, scl=(2.4, 1, 0.7))
for m_ in MATS.values(): pass

FARM_CAMEL = camel('farmCamel', (1.3, 1.5, 0), face=180)
DAUS = person('daus', '#2f7f7a', '#2b3440', '#d6a07a', 'cap', (-1.5, 1.2, 0), face=90)
AMIR = person('amir', '#b5532b', '#3b2a20', '#c99067', 'kopiah', (-9, 0.5, 0), face=90)
rope = cyl('#d8c39a', (0, 0, 0), 0.04, 1.0, v=5, name='rope')

# Haiwan CTA (mula skala 0)
CTA_ANIMALS = [
    (quad('kuda', (-1.9, 3.6, 0), -60, '#7a4c2c', '#5a3a26', 1.15, 0.7), 'kuda'),
    (quad('rusa', (2.0, 3.8, 0), -120, '#b07a45', '#7a5233', 0.95, 0.6, 'antler'), 'rusa'),
    (peacock('merak', (-1.1, 1.6, 0), -70), 'merak'),
    (quad('kambing', (1.1, 1.8, 0), -110, '#efe6d8', '#cfc2ad', 0.7, 0.3, 'horn'), 'macam'),
]

# 2) Bukit Thaniyyah al-Murar (x=200)
HX = 200
lowground('#d2a26a', (HX, 10, 0), 90, seg=22, amp=0.35, seed=5)
lowground('#c48f58', (HX, 0, 0.05), 16, seg=10, amp=0.06, seed=6)
for p in ((-30, 50, 16), (-6, 60, 22), (22, 55, 18), (42, 45, 12), (-46, 40, 10)):
    cyl('#b67a48', (HX + p[0], p[1], p[2] / 2), p[2] * 1.1, p[2], r2=0, v=5)
for i in range(18):
    ico('#8a5a36', (HX + random.uniform(-12, 12), random.uniform(-4, 20), 0.1), random.uniform(0.2, 0.7), scl=(1, 1, 0.6))
ico('#fff0c0', (HX - 12, 70, 14), 4, emit=3)
POND = emp((HX + 5.5, 6, 0.06))
cyl('#5aa6b0', (0, 0, 0), 1.6, 0.05, parent=POND, v=10, scl=(1.4, 1, 1))
HILL_CAMEL = camel('hillCamel', (HX, 1.5, 0), face=0, orb=True)
SHADOWS = [shadowfig((HX - 3.5, -0.5, 0.06), 20), shadowfig((HX + 3.6, 0, 0.06), 160),
           shadowfig((HX - 2.5, 3.5, 0.06), -20), shadowfig((HX + 3, 3.8, 0.06), 200), shadowfig((HX - 4.5, 1.8, 0.06), 0)]
for s_ in SHADOWS: s_.scale = (0, 0, 0)

# 3) Peta (x=400) - pandangan atas
MX = 400
lowground('#e2c48e', (MX, 0, 0), 40, seg=16, amp=0.12, seed=9)
for p in ((-6, 4, 1.4), (5, -3, 1.8), (-4, -8, 1.2), (7, 8, 1.5), (-8, 12, 1.0)):
    cyl('#c49a62', (MX + p[0], p[1], p[2] / 2), p[2] * 1.6, p[2], r2=0, v=5)
path = [(MX + 3, 13), (MX + 2.2, 9), (MX + 0.6, 5), (MX - 0.6, 1), (MX - 1.4, -3), (MX - 2.0, -7.5)]
DOTS = []
def lerp_path(u):
    seg = min(int(u * (len(path) - 1)), len(path) - 2); lu = u * (len(path) - 1) - seg
    a, b = path[seg], path[seg + 1]
    return (a[0] + (b[0] - a[0]) * lu, a[1] + (b[1] - a[1]) * lu)
for i in range(30):
    x, y = lerp_path(i / 29)
    d = box('#e0761f', (x, y, 0.15), (0.12, 0.12, 0.04)); d.scale = (0, 0, 0); DOTS.append(d)
KA = box('#1f1714', (MX - 2.0, -8.6, 0.5), (0.9, 0.9, 1.0)); box('#e0b84a', (0, 0, 0.25), (1.02, 1.02, 0.12), parent=KA)
MAP_CAMEL = camel('mapCamel', (MX + 3, 13, 0.1), face=-100, orb=True, scale=0.6)
CROWD = []
for i in range(14):
    c_ = ico('#f3efe6', (0, 0, 0), 0.12); CROWD.append(c_)

# 4) Set gelap (x=600): tajuk, sabda, skrol
DX = 600
box('#2a1c16', (DX, 0, -0.05), (40, 40, 0.1))
TITLE_CAMEL = camel('titleCamel', (DX - 1.6, 0, 0), face=0)
bpy.ops.object.light_add(type='SPOT', location=(DX - 1.2, -3, 7)); SP = bpy.context.object
SP.data.energy = 0; SP.data.spot_size = math.radians(45); SP.data.color = (1, 0.75, 0.45)
SP.rotation_euler = (math.radians(25), 0, 0)
SAB = emp((DX + 20, 0, 2))
ico('#ffd27a', (0, 0, 0), 0.3, sub=2, parent=SAB, emit=1.5)
for i in range(26):
    ico('#ffd27a', (random.uniform(-3, 3), random.uniform(-1, 3), random.uniform(-3, 3)), random.uniform(0.03, 0.08), parent=SAB, emit=5)
bpy.ops.object.light_add(type='POINT', location=(DX + 20, -1, 2)); SABL = bpy.context.object; SABL.data.energy = 0; SABL.data.color = (1, 0.85, 0.55)
# meja & skrol
SX = DX + 40
box('#5a3a26', (SX, 0, 0.9), (5, 3, 0.15));
for x_, y_ in ((-2.2, -1.2), (2.2, -1.2), (-2.2, 1.2), (2.2, 1.2)): box('#3b2a20', (SX + x_, y_, 0.42), (0.15, 0.15, 0.85))
SCR = emp((SX, 0, 1.03))
paper = box('#f3e2c7', (0, 0, 0), (2.4, 1.6, 0.02), parent=SCR)
rollT = cyl('#8a5a36', (0, 0.85, 0.06), 0.09, 2.7, rot=(0, 90, 0), parent=SCR, v=8)
rollB = cyl('#8a5a36', (0, -0.85, 0.06), 0.09, 2.7, rot=(0, 90, 0), parent=SCR, v=8)
SLINES = [box('#7a6352', (-0.2 + (i % 2) * 0.1, 0.55 - i * 0.2, 0.02), (1.7 - (i % 3) * 0.3, 0.05, 0.01), parent=SCR) for i in range(6)]
bpy.ops.object.light_add(type='POINT', location=(SX - 1.5, -1.5, 3)); LAMP = bpy.context.object; LAMP.data.energy = 0; LAMP.data.color = (1, 0.75, 0.45)
ico('#f2a54a', (SX - 2, 0.9, 1.25), 0.18, emit=6)

# 5) Gajah (x=800), suasana sepia
EX = 800
lowground('#d9b48a', (EX, 10, 0), 80, seg=18, amp=0.3, seed=11)
for p in ((-20, 50, 12), (14, 55, 16), (35, 45, 10)):
    cyl('#c49a6a', (EX + p[0], p[1], p[2] / 2), p[2] * 1.2, p[2], r2=0, v=5)
KA2 = box('#1f1714', (EX + 6, 22, 1.5), (3, 3, 3)); box('#e0b84a', (0, 0, 0.25), (1.02, 1.02, 0.1), parent=KA2)
ELE = emp((EX - 6, 6, 0), name='gajah', rot=(0, 0, 55))
eb = emp((0, 0, 0), ELE)
ico('#5b4a44', (0, 0, 2.3), 1.3, scl=(1.4, 0.9, 0.95), parent=eb)
ico('#5b4a44', (1.7, 0, 2.7), 0.75, parent=eb)
cyl('#4a3c37', (2.3, 0, 1.8), 0.22, 1.6, rot=(0, -15, 0), parent=eb, r2=0.12, v=6)
for s in (-1, 1):
    box('#6b5852', (1.4, 0.75 * s, 2.8), (0.2, 0.8, 1.0), rot=(0, 0, 20 * s), parent=eb)
    ico('#1a110d', (2.2, 0.38 * s, 3.0), 0.06, parent=eb)
    cyl('#efe6d8', (2.2, 0.3 * s, 2.0), 0.06, 0.6, rot=(0, 60, 0), parent=eb, r2=0.0, v=5)
ELEGS = []
for x_, y_ in ((0.9, 0.5), (0.9, -0.5), (-0.9, 0.5), (-0.9, -0.5)):
    lp = emp((x_, y_, 1.5), eb); cyl('#4a3c37', (0, 0, -0.75), 0.3, 1.5, parent=lp, v=7); ELEGS.append(lp)
BEAM = emp((EX - 1.5, 9.5, 0))
cyl('#fff3d6', (0, 0, 15), 0.9, 30, parent=BEAM, v=10, emit=10)
BEAM.scale = (1, 1, 0)

# ---------- cahaya & langit (berubah ikut babak) ----------
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object
SUN.data.angle = math.radians(4)
world = bpy.data.worlds.new('w'); scn.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']
def env(f, sky, sun_e, sun_col, sun_rot, amb=1.0):
    nt = world.node_tree
    BG.inputs[0].default_value = hexc(sky); BG.inputs[0].keyframe_insert('default_value', frame=f)
    BG.inputs[1].default_value = amb; BG.inputs[1].keyframe_insert('default_value', frame=f)
    for pth in ('nodes["Background"].inputs[0].default_value', 'nodes["Background"].inputs[1].default_value'): setint(nt, pth, f, 'CONSTANT')
    SUN.data.energy = sun_e; SUN.data.keyframe_insert('energy', frame=f); setint(SUN.data, 'energy', f, 'CONSTANT')
    SUN.data.color = hexc(sun_col)[:3]; SUN.data.keyframe_insert('color', frame=f); setint(SUN.data, 'color', f, 'CONSTANT')
    SUN.rotation_euler = [math.radians(a) for a in sun_rot]; SUN.keyframe_insert('rotation_euler', frame=f); setint(SUN, 'rotation_euler', f, 'CONSTANT')
def light(o, f, e):
    o.data.energy = e; o.data.keyframe_insert('energy', frame=f); setint(o.data, 'energy', f, 'CONSTANT')

FARM_ENV = (SKY_FARM, 4.0, '#fff1d8', (50, 10, 35), 0.9)
DUSK_ENV = (SKY_DUSK, 3.2, '#ffb070', (68, 0, -150), 0.8)
DARK_ENV = (SKY_DARK, 0.0, '#ffffff', (50, 0, 0), 0.05)
SEP_ENV = (SKY_SEPIA, 3.0, '#ffd9a0', (55, 0, 30), 0.8)

# ---------- kamera ----------
CAMS = {}
def camera(name, lens=32):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    CAMS[name] = o; return o
def look(cam, f, pos, target, i='BEZIER'):
    d = Vector(target) - Vector(pos)
    rot = d.to_track_quat('-Z', 'Y').to_euler()
    kloc(cam, f, pos, i); key(cam, 'rotation_euler', f, list(rot), i)
def cut(t, cam):
    m = scn.timeline_markers.new(cam.name + str(t), frame=F(t)); m.camera = cam

def S(k): return F(SC[k][0])
def E(k): return F(SC[k][1])

# s1 hook: Daus tarik unta yang duduk
c1 = camera('c1', 30); cut(SC['s1'][0], c1); env(S('s1'), *FARM_ENV)
look(c1, S('s1'), (-0.3, -10.5, 1.8), (-0.1, 1.4, 1.0)); look(c1, E('s1'), (-0.2, -9.3, 1.7), (-0.1, 1.4, 1.0))
camel_kneel(FARM_CAMEL, 1, 'CONSTANT')
for f in range(S('s1'), E('s1') + 1, 14):
    krot(DAUS['hip'], f, (16, 0, 0)); krot(DAUS['hip'], f + 7, (7, 0, 0))
for a in (DAUS['armL'], DAUS['armR']): krot(a, 1, (-80, 0, 0))
for f in range(S('s1'), E('s2'), 20):
    krot(FARM_CAMEL['head'], f, (0, 35, 0)); krot(FARM_CAMEL['head'], f + 10, (0, 35, -15))
# tali: dari tangan Daus ke kepala unta (pemalar)
rope.location = (-0.3, 1.25, 1.42); rope.rotation_euler = (0, math.radians(84), 0); rope.scale = (1, 1, 1.3)
key(rope, 'scale', 1, (1, 1, 1.3), 'CONSTANT')

# s2 Amir masuk
c2 = camera('c2', 28); cut(SC['s2'][0], c2)
look(c2, S('s2'), (-3, -9, 2.2), (-1.5, 1, 1.2)); look(c2, E('s2'), (-2.4, -8.2, 2.0), (-1.2, 1, 1.2))
kloc(AMIR['root'], 1, (-9, 0.5, 0), 'CONSTANT'); kloc(AMIR['root'], S('s2'), (-8, 0.5, 0)); kloc(AMIR['root'], S('s2') + 30, (-3.6, 0.6, 0))
for f in range(S('s2'), S('s2') + 31, 8):
    krot(AMIR['armL'], f, (25, 0, 0)); krot(AMIR['armR'], f, (-25, 0, 0))
    krot(AMIR['armL'], f + 4, (-25, 0, 0)); krot(AMIR['armR'], f + 4, (25, 0, 0))
krot(AMIR['armL'], S('s2') + 36, (0, 0, 0)); krot(AMIR['armR'], S('s2') + 36, (0, 0, 0))
key(rope, 'scale', S('s2'), (0, 0, 0), 'CONSTANT')
krot(DAUS['hip'], S('s2'), (7, 0, 0)); krot(DAUS['hip'], S('s2') + 8, (0, 0, 0))
for a in (DAUS['armL'], DAUS['armR']): krot(a, S('s2'), (-80, 0, 0)); krot(a, S('s2') + 8, (0, 0, 0))
krot(DAUS['root'], S('s2'), (0, 0, 90)); krot(DAUS['root'], S('s2') + 12, (0, 0, -40))

# s3 tajuk: unta duduk di set gelap
c3 = camera('c3', 40); cut(SC['s3'][0], c3); env(S('s3'), *DARK_ENV)
light(SP, S('s3'), 900); light(SP, E('s3'), 0)
camel_kneel(TITLE_CAMEL, 1, 'CONSTANT')
look(c3, S('s3'), (DX - 1.2, -9, 1.0), (DX - 1.2, 0, 0.3)); look(c3, E('s3'), (DX - 1.2, -8, 0.9), (DX - 1.2, 0, 0.3))

# s4 peta
c4 = camera('c4', 35); cut(SC['s4'][0], c4); env(S('s4'), '#f1dfbf', 3.5, '#fff1d8', (30, 0, 20), 1.0)
look(c4, S('s4'), (MX + 0.5, -1, 26), (MX + 0.5, 2.5, 0)); look(c4, E('s4'), (MX + 0, -3, 24), (MX - 0.5, 1.0, 0))
n = len(DOTS); s4a, s4b = S('s4') + 3, E('s4') - 8
for i, d in enumerate(DOTS):
    f = s4a + int((s4b - s4a) * i / n); kscl(d, 1, 0, 'CONSTANT'); kscl(d, f, 0); kscl(d, f + 4, (0.18, 0.18, 0.05))
for k_ in range(0, 11):
    u = k_ / 10; f = s4a + int((s4b - s4a) * u); x, y = lerp_path(u)
    kloc(MAP_CAMEL['root'], f, (x, y, 0.1))
    for j, c_ in enumerate(CROWD):
        uu = max(0, u - 0.03 * (j + 2)); xx, yy = lerp_path(uu)
        kloc(c_, f, (xx + ((j % 3) - 1) * 0.35, yy + 0.3 * (j // 3), 0.15))
camel_walk(MAP_CAMEL, s4a, s4b, 6)

# s5 bukit: unta berjalan lalu duduk
c5 = camera('c5', 30); cut(SC['s5'][0], c5); env(S('s5'), *DUSK_ENV)
look(c5, S('s5'), (HX - 4, -7.5, 1.8), (HX, 1.5, 1.4)); look(c5, E('s5'), (HX - 2.5, -6.2, 1.5), (HX, 1.5, 1.0))
kd = F(EV['duduk5'])
kloc(HILL_CAMEL['root'], 1, (HX - 3.5, 1.5, 0), 'CONSTANT'); kloc(HILL_CAMEL['root'], S('s5'), (HX - 3.5, 1.5, 0))
kloc(HILL_CAMEL['root'], kd - 8, (HX, 1.5, 0))
camel_walk(HILL_CAMEL, S('s5'), kd - 10, 9)
camel_kneel(HILL_CAMEL, kd + 8)
for i, s_ in enumerate(SHADOWS):
    kscl(s_, 1, 0, 'CONSTANT'); kscl(s_, S('s5'), 0); kscl(s_, S('s5') + 10 + i * 3, 1)
    kloc(s_, S('s5'), tuple(s_.location)); kloc(s_, kd, tuple(Vector(s_.location) + Vector((0.6 if s_.location.x < HX else -0.6, 0, 0))))

# s6 orang ramai, kemudian Daus di ladang
c6 = camera('c6', 26); cut(SC['s6'][0], c6)
look(c6, S('s6'), (HX + 1, -8.5, 4.2), (HX, 1.5, 0.6)); look(c6, F(EV['daus7']), (HX + 0.6, -7.2, 3.6), (HX, 1.5, 0.6))
for f in range(S('s6'), F(EV['daus7']), 16):
    krot(HILL_CAMEL['head'], f, (0, 35, 10)); krot(HILL_CAMEL['head'], f + 8, (0, 35, -10))
c6b = camera('c6b', 32); cut(EV['daus7'], c6b); env(F(EV['daus7']), *FARM_ENV)
look(c6b, F(EV['daus7']), (-1.2, -4.2, 1.7), (-1.6, 1.2, 1.4)); look(c6b, E('s6'), (-1.3, -3.6, 1.7), (-1.6, 1.2, 1.4))
krot(DAUS['root'], F(EV['daus7']) - 1, (0, 0, 35), 'CONSTANT')
krot(DAUS['armL'], F(EV['daus7']), (0, 0, 0)); krot(DAUS['armL'], F(EV['daus7']) + 6, (-95, 0, 0))
kloc(AMIR['root'], F(EV['daus7']) - 1, (-3.6, 0.6, 0), 'CONSTANT')

# s7 sabda: cahaya di set gelap
c7 = camera('c7', 35); cut(SC['s7'][0], c7); env(S('s7'), *DARK_ENV)
light(SABL, S('s7'), 300); light(SABL, E('s7'), 0)
look(c7, S('s7'), (DX + 20, -9, 1.0), (DX + 20, 0, 2.4)); look(c7, E('s7'), (DX + 20, -7.5, 1.2), (DX + 20, 0, 2.4))
krot(SAB, S('s7'), (0, 0, 0)); krot(SAB, E('s7'), (0, 0, 40))

# s8 gajah
c8 = camera('c8', 28); cut(SC['s8'][0], c8); env(S('s8'), *SEP_ENV)
look(c8, S('s8'), (EX - 20, -5, 3.5), (EX - 1, 14, 3.5)); look(c8, E('s8'), (EX - 19, -3.8, 3.5), (EX - 1, 14, 3.5))
ft = F(EV['tahan'])
kloc(ELE, S('s8'), (EX - 7, 5, 0)); kloc(ELE, ft - 4, (EX - 4, 7.6, 0)); kloc(ELE, ft + 10, (EX - 4.3, 7.3, 0)); kloc(ELE, E('s8'), (EX - 4.3, 7.3, 0))
f = S('s8'); ph = 0
while f < ft - 4:
    for i, lp in enumerate(ELEGS): krot(lp, f, (0, (14 if (ph + i) % 2 else -14), 0))
    krot(eb, f, (0, 0, 2 if ph % 2 else -2)); f += 12; ph += 1
for lp in ELEGS: krot(lp, ft, (0, 0, 0))
kscl(BEAM, 1, (1, 1, 0), 'CONSTANT'); kscl(BEAM, ft - 6, (1, 1, 0)); kscl(BEAM, ft + 6, (1, 1, 1))
krot(eb, ft + 2, (0, 0, 0)); krot(eb, ft + 10, (0, -6, 0)); krot(eb, ft + 30, (0, 0, 0))

# s9 bukit: unta bangun, pusing, ke kolam
c9 = camera('c9', 28); cut(SC['s9'][0], c9); env(S('s9'), *DUSK_ENV)
fb = F(EV['bangun12'])
look(c9, S('s9'), (HX - 1, -9.5, 2.2), (HX, 1.5, 1.1)); look(c9, fb + 12, (HX - 0.6, -9.5, 2.2), (HX + 0.4, 1.8, 1.2)); look(c9, E('s9'), (HX + 1.5, -8, 2.4), (HX + 3.5, 4.2, 1.2))
camel_kneel(HILL_CAMEL, fb - 2)
camel_stand(HILL_CAMEL, fb + 8)
krot(HILL_CAMEL['root'], fb + 8, (0, 0, 0)); krot(HILL_CAMEL['root'], fb + 20, (0, 0, 45))
kloc(HILL_CAMEL['root'], fb + 12, (HX, 1.5, 0)); kloc(HILL_CAMEL['root'], E('s9'), (HX + 3.4, 4.2, 0))
camel_walk(HILL_CAMEL, fb + 14, E('s9') - 4, 9)
for s_ in SHADOWS: kscl(s_, S('s9'), 1, 'CONSTANT'); kscl(s_, fb + 12, 1); kscl(s_, fb + 24, 0)

# s10 skrol perjanjian
c10 = camera('c10', 35); cut(SC['s10'][0], c10); env(S('s10'), *DARK_ENV)
light(LAMP, S('s10'), 400); light(LAMP, E('s10'), 0)
look(c10, S('s10'), (SX, -5.5, 5.5), (SX, 0.3, 1.0)); look(c10, E('s10'), (SX, -4.8, 5.0), (SX, 0.3, 1.0))
fp = F(EV['perjanjian'])
kscl(paper, 1, (2.4, 0.02, 0.02), 'CONSTANT'); kscl(paper, S('s10') + 4, (2.4, 0.02, 0.02)); kscl(paper, fp, (2.4, 1.6, 0.02))
kloc(rollT, S('s10') + 4, (0, 0.06, 0.06)); kloc(rollT, fp, (0, 0.85, 0.06))
kloc(rollB, S('s10') + 4, (0, -0.06, 0.06)); kloc(rollB, fp, (0, -0.85, 0.06))
for i, l_ in enumerate(SLINES):
    sx = l_.scale.x; kscl(l_, 1, (0, 0.05, 0.01), 'CONSTANT'); kscl(l_, fp + i * 5, (0, 0.05, 0.01)); kscl(l_, fp + i * 5 + 8, (sx, 0.05, 0.01))

# s11 ladang: pengajaran, unta bangun sendiri
c11 = camera('c11', 28); cut(SC['s11'][0], c11); env(S('s11'), *FARM_ENV)
fe = F(EV['eh16'])
kloc(AMIR['root'], S('s11') - 1, (-3.0, 0.4, 0), 'CONSTANT'); krot(AMIR['root'], S('s11') - 1, (0, 0, 30), 'CONSTANT')
kloc(DAUS['root'], S('s11') - 1, (-0.6, 0.0, 0), 'CONSTANT'); krot(DAUS['root'], S('s11') - 1, (0, 0, -30), 'CONSTANT')
krot(DAUS['armL'], S('s11') - 1, (0, 0, 0), 'CONSTANT')
look(c11, S('s11'), (-0.8, -11, 2.0), (-0.7, 1, 1.2)); look(c11, E('s11'), (-0.7, -10, 1.9), (-0.6, 1, 1.2))
for f in range(S('s11'), fe - 20, 24):
    krot(AMIR['armL'], f, (0, 0, 0)); krot(AMIR['armL'], f + 12, (-45, -20, 0))
camel_kneel(FARM_CAMEL, fe - 6); camel_stand(FARM_CAMEL, fe + 6)
kloc(DAUS['root'], fe - 2, (-0.6, 0.0, 0)); kloc(DAUS['root'], fe + 4, (-0.9, -0.3, 0.45)); kloc(DAUS['root'], fe + 10, (-1.0, -0.4, 0))
for a in (DAUS['armL'], DAUS['armR']): krot(a, fe - 2, (0, 0, 0)); krot(a, fe + 4, (0, -150 if a is DAUS['armL'] else 150, 0)); krot(a, fe + 16, (0, 0, 0))

# s12 CTA: haiwan muncul
c12 = camera('c12', 26); cut(SC['s12'][0], c12)
kloc(AMIR['root'], S('s12') - 1, (-1.5, -0.8, 0), 'CONSTANT'); krot(AMIR['root'], S('s12') - 1, (0, 0, 10), 'CONSTANT')
kloc(DAUS['root'], S('s12') - 1, (1.5, -0.8, 0), 'CONSTANT'); krot(DAUS['root'], S('s12') - 1, (0, 0, -10), 'CONSTANT')
kloc(FARM_CAMEL['root'], S('s12') - 1, (0.3, 5.0, 0), 'CONSTANT'); krot(FARM_CAMEL['root'], S('s12') - 1, (0, 0, -150), 'CONSTANT')
look(c12, S('s12'), (0, -11, 2.2), (0, 2, 2.2)); look(c12, E('s12'), (0, -10.2, 2.2), (0, 2, 2.2))
for a, evn in CTA_ANIMALS:
    s0 = a.scale.x; fa = F(EV[evn]); kscl(a, 1, 0, 'CONSTANT'); kscl(a, fa - 1, 0); kscl(a, fa + 5, s0 * 1.15); kscl(a, fa + 9, s0)
for f in range(F(LN['L18']['start']), E('s12'), 16):
    krot(AMIR['armR'], f, (0, 150, 0)); krot(AMIR['armR'], f + 8, (0, 120, 0))


# ---------- ekspresi watak ikut dialog ----------
for P_ in (DAUS, AMIR): expr(P_, 1, 'neutral', 'CONSTANT')
blinks(DAUS, 1, END, 97, 0); blinks(AMIR, 1, END, 103, 40)
# s1: Daus geram
expr(DAUS, S('s1'), 'angry'); lipsync(DAUS, 'L1'); 
for f in range(S('s1'), E('s1'), 14): krot(DAUS['head'], f, (-6, 0, 4)); krot(DAUS['head'], f + 7, (2, 0, -4))
# s2: Amir senyum nakal, Daus ingin tahu
expr(AMIR, S('s2'), 'smile'); expr(DAUS, S('s2') + 4, 'curious')
lipsync(AMIR, 'L2'); talk(AMIR, 'L2', arms=False)
krot(AMIR['root'], S('s2') + 32, (0, 0, 90)); krot(AMIR['root'], S('s2') + 42, (0, 0, 35))
c2b = camera('c2b', 34); cut(LN['L2']['start'] + 1.3, c2b)
look(c2b, F(LN['L2']['start'] + 1.3), (-1.75, -2.05, 1.7), (-3.6, 0.6, 1.5)); look(c2b, E('s2'), (-1.95, -1.8, 1.7), (-3.6, 0.6, 1.5))
# s6b: Daus ketawa, tunjuk
expr(DAUS, F(EV['daus7']), 'smug'); lipsync(DAUS, 'L7'); talk(DAUS, 'L7', arms=False, amp=1.4)
# s11: Amir ikhlas, Daus dengar; unta bangun, Daus terkejut lalu senyum
expr(AMIR, S('s11'), 'sincere'); expr(DAUS, S('s11'), 'neutral')
lipsync(AMIR, 'L15'); talk(AMIR, 'L15'); listen(DAUS, F(LN['L15']['start']), F(LN['L15']['end']))
c11a = camera('c11a', 34); cut(LN['L15']['start'] + 0.6, c11a)
look(c11a, F(LN['L15']['start'] + 0.6), (-1.4, -2.35, 1.7), (-3.0, 0.4, 1.5)); look(c11a, F(LN['L15']['end']), (-1.55, -2.1, 1.7), (-3.0, 0.4, 1.5))
cut(LN['L15']['end'] - 0.1, c11)
fe_ = F(EV['eh16'])
expr(DAUS, fe_ - 2, 'neutral'); expr(DAUS, fe_ + 3, 'surprised'); expr(AMIR, fe_ + 3, 'curious')
lipsync(DAUS, 'L16')
expr(DAUS, fe_ + 40, 'happy'); expr(AMIR, fe_ + 40, 'happy')
c11b = camera('c11b', 34); cut(EV['eh16'] + 1.4, c11b)
look(c11b, fe_ + 42, (-2.6, -3.1, 1.7), (-1.0, -0.4, 1.5)); look(c11b, E('s11'), (-2.4, -2.85, 1.7), (-1.0, -0.4, 1.5))
# s12: dua-dua gembira
expr(DAUS, S('s12'), 'happy'); expr(AMIR, S('s12'), 'smile')
lipsync(DAUS, 'L17'); talk(DAUS, 'L17', arms=False, amp=1.2); listen(AMIR, F(LN['L17']['start']), F(LN['L17']['end']))
lipsync(AMIR, 'L18'); talk(AMIR, 'L18', arms=False)
expr(AMIR, F(LN['L18']['start']), 'happy')
# nafas (badan naik turun perlahan)
for P_ in (DAUS, AMIR):
    for f in range(1, END, 40):
        kloc(P_['hip'], f, (0, 0, 0.82)); kloc(P_['hip'], f + 20, (0, 0, 0.835))

# ---------- tahan nilai merentas potongan babak ----------
BOUND = sorted(S(k) for k in SC)
def _fix(idb):
    ad = getattr(idb, 'animation_data', None)
    if not ad or not ad.action: return
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    for fc in cb.fcurves:
        kp = fc.keyframe_points
        for i in range(len(kp) - 1):
            a, b = kp[i].co.x, kp[i + 1].co.x
            if any(a < bb - 1 <= b for bb in BOUND): kp[i].interpolation = 'CONSTANT'
for o in bpy.data.objects:
    _fix(o)
    if o.data is not None and hasattr(o.data, 'animation_data'): _fix(o.data)
_fix(world.node_tree)

# ---------- enjin ----------
eng = arg('--engine', 'EEVEE')
scn.render.engine = {'EEVEE': 'BLENDER_EEVEE', 'WORKBENCH': 'BLENDER_WORKBENCH', 'CYCLES': 'CYCLES'}[eng]
if eng == 'EEVEE':
    try:
        scn.eevee.taa_render_samples = int(arg('--samples', 32))
        scn.eevee.use_shadows = True
    except Exception: pass
if eng == 'CYCLES':
    scn.cycles.samples = 24; scn.cycles.use_denoising = True
if eng == 'WORKBENCH':
    sh = scn.display.shading
    sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = True; sh.show_cavity = True

if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
scn.render.image_settings.file_format = 'PNG'
if arg('--stills'):
    out = arg('--render', '/tmp/stills')
    os.makedirs(out, exist_ok=True)
    for t in arg('--stills').split(','):
        scn.frame_set(F(float(t))); scn.render.filepath = os.path.join(out, f"t{float(t):06.2f}.png")
        bpy.ops.render.render(write_still=True)
elif arg('--video'):
    a_, b_ = (arg('--frames') or f'1-{END}').split('-')
    scn.frame_start, scn.frame_end = int(a_), int(b_)
    r = scn.render
    if hasattr(r.image_settings, 'media_type'): r.image_settings.media_type = 'VIDEO'
    r.image_settings.file_format = 'FFMPEG'
    r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'
    r.ffmpeg.audio_codec = 'NONE'
    r.filepath = os.path.abspath(arg('--video'))
    bpy.ops.render.render(animation=True)
elif arg('--render'):
    a, b = (arg('--frames') or f'1-{END}').split('-')
    scn.frame_start, scn.frame_end = int(a), int(b)
    scn.render.filepath = os.path.join(os.path.abspath(arg('--render')), 'f')
    bpy.ops.render.render(animation=True)
print('BUILD OK frames', END)
