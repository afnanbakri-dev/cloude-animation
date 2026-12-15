# Still storyboard Blender untuk EP4 "Siapa Ambil Anak Burung Ni?" (Blender 5.3).
# Guna:  blender -b -P blender/stills.py -- --render outdir [--res 0.5] [--samples 24] [--only s1,s5]
# Watak, bahan dan fungsi asas sama dengan EP3 (ep3-qaswa-mogok/blender/build.py).
# Nabi ﷺ tidak dilukis: hanya cahaya (orb). Sahabat hanya tangan atau bayang, tiada wajah.
import bpy, math, os, sys, random
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default
FPS = 30
random.seed(7)

# ---------- asas ----------
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
scn = bpy.context.scene
scn.render.fps = FPS
scn.frame_start, scn.frame_end = 1, 1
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

if '--real' in ARGS:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chars.py')).read())

# ---------- aset baru EP4 ----------
def R(o, deg): o.rotation_euler = [math.radians(a) for a in deg]

def bird(name, loc, face=0, s=1.0, wings='open'):
    """Burung humarah kecil kemerahan. wings: open / up / fold"""
    root = emp(loc, name=name, rot=(0, 0, face)); root.scale = (s,) * 3
    ico('#c4553a', (0, 0, 0), 0.16, scl=(1.35, 0.85, 0.85), sub=1, parent=root)
    ico('#e8b08a', (0.04, 0, -0.06), 0.11, scl=(1.1, 0.8, 0.6), parent=root)
    ico('#c4553a', (0.19, 0, 0.11), 0.1, sub=1, parent=root)
    cyl('#e0b84a', (0.31, 0, 0.1), 0.035, 0.1, rot=(0, 90, 0), parent=root, r2=0, v=5)
    for sy in (-1, 1): ico('#1a110d', (0.25, 0.07 * sy, 0.14), 0.02, parent=root)
    box('#8a3420', (-0.24, 0, 0.02), (0.22, 0.12, 0.03), rot=(0, -15, 0), parent=root)
    for sy in (-1, 1): cyl('#7a4c2c', (0.02, 0.05 * sy, -0.2), 0.012, 0.12, parent=root, v=4)
    for sy in (-1, 1):
        pv = emp((0, 0.1 * sy, 0.05), root)
        box('#a8452a', (-0.03, 0.17 * sy, 0), (0.24, 0.34, 0.025), parent=pv)
        box('#7a3020', (-0.12, 0.22 * sy, 0.005), (0.1, 0.26, 0.026), parent=pv)
        a = {'open': 8, 'up': 55, 'fold': -70}[wings]
        R(pv, (a * sy, 0, 0))
    return root

def chick(loc, face=0, s=1.0, parent=None):
    r = emp(loc, parent, rot=(0, 0, face)); r.scale = (s,) * 3
    ico('#e9c9a2', (0, 0, 0), 0.07, sub=2, scl=(1.1, 1, 0.95), parent=r)
    ico('#f0d6b4', (0.03, 0, 0.07), 0.05, sub=2, parent=r)
    cyl('#e0761f', (0.085, 0, 0.075), 0.018, 0.04, rot=(0, 90, 0), parent=r, r2=0, v=5)
    for sy in (-1, 1): ico('#1a110d', (0.065, 0.025 * sy, 0.09), 0.009, parent=r)
    return r

def nest(loc, parent=None):
    r = emp(loc, parent)
    cyl('#8a5a36', (0, 0, 0), 0.24, 0.12, parent=r, r2=0.32, v=9)
    cyl('#5d3a1f', (0, 0, 0.055), 0.24, 0.02, parent=r, v=9)
    for i in range(10):
        a = i * 36
        box('#a06a3e', (math.cos(math.radians(a)) * 0.29, math.sin(math.radians(a)) * 0.29, 0.05), (0.2, 0.02, 0.02), rot=(0, 10, a + 90), parent=r)
    return r

def bush(loc, s=1.0, col='#56722f'):
    r = emp(loc); r.scale = (s,) * 3
    cyl('#6e4730', (0, 0, 0.5), 0.08, 1.0, parent=r, v=5)
    cyl('#6e4730', (0.25, 0, 1.0), 0.04, 0.6, rot=(0, 50, 0), parent=r, v=4)
    for p, rr in (((-0.3, 0.1, 1.2), 0.5), ((0.1, 0.2, 1.45), 0.55), ((0.45, 0.25, 1.15), 0.4), ((-0.05, 0.35, 0.9), 0.45)):
        ico(col, p, rr, sub=1, scl=(1, 1, 0.8), parent=r)
    return r

def hand(loc, rot, parent=None):
    """Tangan sahabat: lengan jubah putih + tangan berjari, tiada wajah."""
    r = emp(loc, parent, rot=rot)
    cyl('#f3efe6', (0, 0, 0.3), 0.062, 0.5, parent=r, v=18, r2=0.085)
    ico('#c99067', (0, 0, 0.02), 0.045, sub=2, scl=(0.5, 1, 1.15), parent=r)
    for i, yy in enumerate((-0.022, -0.007, 0.008, 0.022)):
        cyl('#c99067', (0, yy, -0.045), 0.0105, 0.07, parent=r, v=8)
    cyl('#c99067', (0.012, -0.03, 0.025), 0.011, 0.06, rot=(40, 0, 0), parent=r, v=8)
    return r

def orb(loc, e=150):
    r = emp(loc)
    ico('#ffd27a', (0, 0, 0), 0.2, sub=2, parent=r, emit=2.5)
    for i in range(18):
        ico('#ffe9a8', (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1)), random.uniform(0.02, 0.05), parent=r, emit=5)
    bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); L = bpy.context.object
    L.parent = r; L.data.energy = e; L.data.color = (1, 0.88, 0.6); L.data.shadow_soft_size = 0.5
    return r

def tent(loc, rotz=0, col='#7a5233'):
    r = emp(loc, rot=(0, 0, rotz))
    cyl(col, (0, 0, 0.75), 1.3, 1.5, parent=r, r2=0.05, v=4)
    box('#2b1d14', (0, -0.95, 0.4), (0.4, 0.05, 0.8), rot=(-35, 0, 0), parent=r)
    return r

def face(p, kind):
    a, z, sm, es = EXPR[kind]
    R(p['browL'], (0, a, 0)); R(p['browR'], (0, -a, 0))
    p['browL'].location.z = p.get('bz', 0.1) + z * (0.6 if 'bz' in p else 1); p['browR'].location.z = p['browL'].location.z
    R(p['cL'], (0, -sm, 0)); R(p['cR'], (0, sm, 0))
    p['eyeL'].scale = (es,) * 3; p['eyeR'].scale = (es,) * 3
def mouth(p, op=0.0): p['mc'].scale = (1, 1, 0.012 + op * 0.045)
EXPR = {
    'neutral': (0, 0, 0, 1.0), 'smile': (-5, 0.008, 28, 1.0), 'happy': (-10, 0.015, 38, 1.05),
    'surprised': (-12, 0.03, -5, 1.35), 'sincere': (-10, 0.006, 15, 1.0), 'curious': (-6, 0.02, 5, 1.12),
    'guilty': (-16, -0.005, -18, 0.95), 'excited': (-8, 0.02, 30, 1.15),
}

# ---------- set 1: Zon burung Al-Hijrah (x=0) ----------
lowground('#9fbf5a', (0, 10, 0), 80, seg=18, amp=0.15, seed=2)
lowground('#b9a06a', (0, 0, 0.03), 12, seg=8, amp=0.03, seed=3)
for x in (-5, 5):
    for y in (-2, 6):
        cyl('#5a3a26', (x, y, 1.8), 0.08, 3.6, v=6)
for y in (-2, 6): box('#5a3a26', (0, y, 3.6), (10.2, 0.1, 0.1))
for x in (-5, 5): box('#5a3a26', (x, 2, 3.6), (0.1, 8.2, 0.1))
for i in range(-10, 11):  # jaring sangkar burung, garis halus
    box('#3b2a20', (i * 0.5, 6, 1.8), (0.015, 0.015, 3.6))
box('#3b2a20', (0, 6, 1.0), (10, 0.015, 0.015)); box('#3b2a20', (0, 6, 2.6), (10, 0.015, 0.015))
box('#8a5a36', (6.5, 3, 0.55), (0.12, 0.12, 1.1)); box('#e0761f', (6.5, 2.95, 1.25), (1.4, 0.08, 0.6))
ZTREE = emp((1.7, 1.6, 0))
cyl('#6e4730', (0, 0, 1.0), 0.13, 2.0, parent=ZTREE, v=6, r2=0.09)
cyl('#6e4730', (-0.45, 0, 1.55), 0.05, 1.0, rot=(0, -70, 0), parent=ZTREE, v=5)
ico('#3f6b2c', (0, 0, 2.5), 0.95, scl=(1.1, 1, 0.9), parent=ZTREE)
ico('#4f8236', (0.5, -0.2, 2.2), 0.6, parent=ZTREE); ico('#3f6b2c', (-0.6, 0.2, 2.2), 0.55, parent=ZTREE)
ZNEST = nest((0.8, 1.6, 1.58))
ZCH = [chick((0.75, 1.55, 1.68), -90), chick((0.88, 1.68, 1.68), -110)]
for p in ((-9, 14), (-4, 18), (10, 16), (14, 22), (-14, 24), (2, 26)): tree((p[0], p[1], 0), random.uniform(1, 1.6))
for p in ((-11, 9), (12, 8), (-6, 30)): palm((p[0], p[1], 0), 1.3)
for p in ((-30, 60, 9), (0, 70, 12), (30, 62, 10)): cyl('#5f8f4a', (p[0], p[1], p[2] / 2), 18, p[2], r2=0, v=6)
ico('#ffffff', (-12, 50, 22), 3, scl=(2.2, 1, 0.7)); ico('#ffffff', (10, 55, 28), 2.5, scl=(2.4, 1, 0.7))
peacock('merakBg', (-3.5, 4.2, 0), -60)
bird('perch1', (3.8, 5.0, 1.2), -100, 0.8, 'fold')

MPFB = '--mpfb' in ARGS
if MPFB:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mpfb_chars.py')).read())
    DAUS = build_human('daus', (0, 0, 0), 0); AMIR = build_human('amir', (-2, 0, 0), 0)
    amir_extras(AMIR)
    for H_ in (DAUS, AMIR): H_['root'] = H_['rig']
    rigD = DAUS['rig']; bpy.context.view_layer.update()
    wR = rigD.matrix_world @ rigD.pose.bones['wrist.R'].tail; wL = rigD.matrix_world @ rigD.pose.bones['wrist.L'].tail
    PHONE = box('#1a110d', (wR.x - 0.02, wR.y - 0.03, wR.z - 0.05), (0.075, 0.012, 0.15))
    box('#5aa6b0', (0, -0.6, 0), (0.85, 0.3, 0.88), parent=PHONE)
    attach(PHONE, DAUS, 'wrist.R')
    HCH = chick((wL.x + 0.03, wL.y - 0.02, wL.z - 0.02), 0, 0.6)
    attach(HCH, DAUS, 'wrist.L')
else:
    DAUS = person('daus', '#2f7f7a', '#2b3440', '#d6a07a', 'cap', (0, 0, 0), face=0)
    AMIR = person('amir', '#b5532b', '#3b2a20', '#c99067', 'kopiah', (-2, 0, 0), face=0)
    PHONE = box('#1a110d', (0, -0.07, -0.66), (0.09, 0.02, 0.17), parent=DAUS['armR'])
    box('#5aa6b0', (0, -0.012, 0), (0.8, 0.5, 0.85), parent=PHONE)
    HCH = chick((0, -0.06, -0.72), 0, 1.0, parent=DAUS['armL'])
MOM = bird('mom', (0, -40, -50), 0, 1.0, 'up')

# ---------- set 2: Padang pasir senja (x=200) ----------
HX = 200
lowground('#d2a26a', (HX, 10, 0), 90, seg=22, amp=0.35, seed=5)
lowground('#c48f58', (HX, 0, 0.05), 16, seg=10, amp=0.06, seed=6)
for p in ((-30, 50, 16), (-6, 60, 22), (22, 55, 18), (42, 45, 12), (-46, 40, 10)):
    cyl('#b67a48', (HX + p[0], p[1], p[2] / 2), p[2] * 1.1, p[2], r2=0, v=5)
for i in range(16):
    ico('#8a5a36', (HX + random.uniform(-12, 12), random.uniform(-2, 20), 0.1), random.uniform(0.2, 0.6), scl=(1, 1, 0.6))
ico('#fff0c0', (HX - 12, 70, 14), 4, emit=3)
for p, rz, c in (((-5, 8), 20, '#7a5233'), ((-1.5, 11), -10, '#e8dcc8'), ((4.5, 9), 15, '#8a5a36'), ((8, 13), -25, '#e8dcc8')):
    tent((HX + p[0], p[1], 0), rz, c)
FIRE = emp((HX + 1.2, 6, 0.1))
for i in range(5): cyl('#5d3a1f', (0, 0, 0.05), 0.04, 0.6, rot=(0, 90, i * 36), parent=FIRE, v=4)
cyl('#ff9a3a', (0, 0, 0.25), 0.2, 0.45, parent=FIRE, r2=0, v=5, emit=6)
bpy.ops.object.light_add(type='POINT', location=(HX + 1.2, 6, 0.8)); FL = bpy.context.object; FL.data.energy = 200; FL.data.color = (1, 0.6, 0.3)
for p, rz in (((0, 5.2), 10), ((2.4, 5.4), 160), ((1.0, 7.4), -80), ((-0.8, 6.6), 40)):
    shadowfig((HX + p[0], p[1], 0.06), rz, length=1.6)
DBUSH = bush((HX - 0.6, 1.6, 0), 1.0)
DNEST = nest((HX - 0.35, 1.45, 1.05))
DCH = [chick((HX - 0.42, 1.4, 1.15), -90), chick((HX - 0.26, 1.52, 1.15), -110)]
DMOM = bird('dmom', (HX, -40, -50), 0, 1.2, 'up')
HANDS = [hand((HX, -40, -50), (0, 0, 0)), hand((HX, -40, -50), (0, 0, 0))]
DORB = orb((HX + 9, 4, 1.4), 0)
# busut semut, tanah hangus
ANT = emp((HX - 6, -1, 0.07))
cyl('#2b1d14', (0, 0, 0), 1.3, 0.02, parent=ANT, v=12, scl=(1.3, 1, 1))
cyl('#3b2a20', (0.9, 0.5, 0), 0.6, 0.025, parent=ANT, v=9)
cyl('#a06a3e', (0, 0, 0.22), 0.45, 0.45, parent=ANT, r2=0.12, v=8)
cyl('#5d3a1f', (0, 0, 0.45), 0.09, 0.03, parent=ANT, v=8)
for i in range(26):
    a = random.uniform(0, 6.28); d = random.uniform(0.5, 1.9)
    ico('#1a110d', (math.cos(a) * d, math.sin(a) * d * 0.8, 0.03), 0.025, scl=(1.6, 1, 0.8), rot=(0, 0, math.degrees(a)), parent=ANT)
for i in range(8):
    box('#3b2a20', (random.uniform(-1.4, 1.4), random.uniform(-1, 1), 0.03), (0.4, 0.05, 0.05), rot=(0, 0, random.uniform(0, 180)), parent=ANT)

# ---------- set 3: Set gelap (x=600) untuk tajuk & sabda ----------
DX = 600
box('#2a1c16', (DX, 0, -0.05), (40, 40, 0.1))
TNEST = nest((DX, 0, 0.6))
box('#3b2a20', (DX, 0, 0.27), (0.9, 0.9, 0.54))
TCH = [chick((DX - 0.1, -0.03, 0.72), -80, 1.4), chick((DX + 0.1, 0.05, 0.72), -100, 1.4)]
bpy.ops.object.light_add(type='SPOT', location=(DX, -2.5, 4)); SP = bpy.context.object
SP.data.energy = 600; SP.data.spot_size = math.radians(40); SP.data.color = (1, 0.75, 0.45)
SP.rotation_euler = (math.radians(32), 0, 0)
SORB = orb((DX + 20, 0, 2.4), 300)

# ---------- cahaya & langit ----------
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.data.angle = math.radians(4)
world = bpy.data.worlds.new('w'); scn.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']
def env(sky, sun_e, sun_col, sun_rot, amb=1.0):
    BG.inputs[0].default_value = hexc(sky); BG.inputs[1].default_value = amb
    SUN.data.energy = sun_e; SUN.data.color = hexc(sun_col)[:3]; R(SUN, sun_rot)
FARM = ('#8fd0dc', 4.0, '#fff1d8', (50, 10, 35), 0.9)
DUSK = ('#f0a46a', 3.0, '#ffb070', (70, 0, -150), 0.75)
DARK = ('#1e1411', 0.0, '#ffffff', (50, 0, 0), 0.04)

cd = bpy.data.cameras.new('cam'); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
CAM = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(CAM); scn.camera = CAM
def shoot(pos, target, lens=30):
    cd.lens = lens; CAM.location = pos
    CAM.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()

def pose(p, loc, rotz, armL=(0, 0, 0), armR=(0, 0, 0), head=(0, 0, 0), hip=(0, 0, 0)):
    p['root'].location = loc; R(p['root'], (0, 0, rotz))
    R(p['armL'], armL); R(p['armR'], armR); R(p['head'], head); R(p['hip'], hip)
def place(o, loc, rot=None, s=None):
    o.location = loc
    if rot is not None: R(o, rot)
    if s is not None: o.scale = (s,) * 3
def hide(objs):
    for o in objs: place(o, (o.location.x, -40, -50))
def wings(b, mode):
    a = {'open': 8, 'up': 55, 'fold': -70, 'down': -25}[mode]
    pv = [c for c in b.children if c.type == 'EMPTY']
    for k, w in enumerate(pv): R(w, (a * (1 if w.location.y > 0 else -1), 0, 0))

# ---------- still ----------
def s1():  # hook: Daus pegang anak burung + telefon, mak burung serang
    env(*FARM); HCH.scale = ((0.6 if MPFB else globals().get('HCH_S', 1.3)),) * 3
    pose(DAUS, (0.2, 0.9, 0), 20, armL=(-55, 0, -30), armR=(-110, 0, -45), head=(-6, 0, -10))
    face(DAUS, 'excited'); mouth(DAUS, 0.8)
    hide([AMIR['root']]); place(ZCH[0], (0.8, 1.6, 1.68)); hide([ZCH[1]])
    place(MOM, (0.45, 1.3, 2.45), (0, 20, 200), 0.9); wings(MOM, 'up')
    shoot((-0.9, -3.4, 1.65), (0.35, 0.9, 1.65), 30)
def s2():  # Amir masuk, tunjuk mak burung
    env(*FARM)
    pose(AMIR, (-1.3, 0.3, 0), 30, armL=(-100, 0, 30), head=(6, 0, 0)); face(AMIR, 'smile'); mouth(AMIR, 0.5)
    pose(DAUS, (0.6, 0.8, 0), -25, armL=(-20, 0, 0), armR=(10, 0, 0)); face(DAUS, 'curious'); mouth(DAUS, 0)
    place(MOM, (0.9, 1.4, 2.6), (0, 10, 200), 1.2); wings(MOM, 'open')
    shoot((-0.2, -5.0, 1.6), (-0.2, 0.8, 1.4), 30)
def s3():  # tajuk
    env(*DARK); shoot((DX, -3.0, 1.2), (DX, 0, 0.75), 50)
def s4():  # rombongan berhenti, cahaya menjauh
    env(*DUSK); hide([DMOM] + HANDS)
    DORB.location = (HX + 7, 9, 1.5); [c for c in DORB.children if c.type == 'LIGHT'][0].data.energy = 150
    shoot((HX - 2.5, -6.5, 2.2), (HX + 2.5, 8, 1.2), 26)
def s7():  # Daus rasa bersalah, close-up
    env(*FARM); hide([AMIR['root']]); place(ZCH[0], (0.8, 1.6, 1.68)); hide([ZCH[1]])
    pose(DAUS, (0.2, 0.9, 0), 0, armL=(-55, 0, -30), armR=(0, 0, 0), head=(8, 0, 12))
    HCH.scale = ((0.6 if MPFB else globals().get('HCH_S', 1.3)),) * 3; face(DAUS, 'guilty'); mouth(DAUS, 0.15)
    place(MOM, (1.25, 0.6, 2.05), (0, 0, 150), 1.0); wings(MOM, 'fold')
    if MPFB: shoot((0.0, -1.35, 1.5), (0.3, 0.9, 1.42), 34)
    else: shoot((0.15, -1.5, 1.85), (0.45, 0.9, 1.75), 38)
def s5():  # sahabat ambil anak burung
    env(*DUSK)
    place(DCH[0], (HX - 0.42, 1.4, 1.15)); place(DCH[1], (HX - 0.05, 1.05, 1.32), (0, 0, -60))
    place(HANDS[0], (HX + 0.02, 1.05, 1.26), (0, -70, -20)); hide([HANDS[1], DMOM])
    shoot((HX + 0.5, -1.4, 1.5), (HX - 0.3, 1.4, 1.1), 32)
def s6():  # mak burung datang, sarang kosong
    env(*DUSK); hide(DCH + HANDS)
    place(DMOM, (HX - 0.2, 1.3, 1.75), (0, 20, -120), 1.3); wings(DMOM, 'up')
    shoot((HX + 0.4, -1.8, 1.3), (HX - 0.3, 1.4, 1.45), 30)
def s8():  # sabda: cahaya di set gelap
    env(*DARK); DORB.location = (HX + 9, -40, -50); shoot((DX + 20, -6, 2.0), (DX + 20, 0, 2.4), 35)
def s9():  # anak dipulangkan, mak burung lindungi
    env(*DUSK)
    place(DCH[0], (HX - 0.42, 1.4, 1.15)); place(DCH[1], (HX - 0.26, 1.52, 1.15))
    place(DMOM, (HX - 0.33, 1.48, 1.3), (0, 0, -100), 1.1); wings(DMOM, 'down')
    place(HANDS[0], (HX + 0.25, 1.1, 1.35), (0, -60, -20)); hide([HANDS[1]])
    shoot((HX + 0.4, -1.3, 1.5), (HX - 0.3, 1.4, 1.15), 34)
def s10():  # busut semut hangus
    env(*DUSK); hide([DMOM] + HANDS)
    shoot((HX - 6, -4.2, 2.4), (HX - 6, -1, 0.2), 32)
def s11():  # Daus pulangkan anak burung, Amir tepuk bahu
    env(*FARM)
    place(ZCH[0], (0.75, 1.55, 1.68)); place(ZCH[1], (0.88, 1.68, 1.68))
    place(MOM, (0.82, 1.62, 1.82), (0, 0, -100), 0.95); wings(MOM, 'fold')
    pose(DAUS, (0.05, 1.05, 0), -55, armL=(-40, 0, 0), armR=(-20, 0, 20)); face(DAUS, 'sincere'); mouth(DAUS, 0.3)
    pose(AMIR, (-0.9, 0.7, 0), -40, armL=(-60, 0, -40)); face(AMIR, 'happy'); mouth(AMIR, 0)
    HCH.scale = (0, 0, 0)
    shoot((-0.6, -4.2, 1.75), (0.1, 1.0, 1.4), 30)
def s12():  # CTA
    env(*FARM)
    pose(AMIR, (-0.9, 0.2, 0), 10, armR=(0, 150, 0)); face(AMIR, 'happy'); mouth(AMIR, 0.6)
    pose(DAUS, (0.9, 0.2, 0), -10, armL=(-130, 0, 45)); face(DAUS, 'excited'); mouth(DAUS, 0.9)
    HCH.scale = (0, 0, 0); place(MOM, (0.82, 1.62, 1.82), (0, 0, -100), 0.95); wings(MOM, 'fold')
    shoot((0, -5.5, 1.9), (0, 1.5, 1.6), 30)

if MPFB:
    EXU = {
        'neutral': {}, 'smile': {'mouthSmileLeft': .55, 'mouthSmileRight': .55},
        'happy': {'mouthSmileLeft': .85, 'mouthSmileRight': .85, 'cheekSquintLeft': .4, 'cheekSquintRight': .4, 'eyeSquintLeft': .25, 'eyeSquintRight': .25},
        'surprised': {'browInnerUp': .8, 'browOuterUpLeft': .7, 'browOuterUpRight': .7, 'eyeWideLeft': .7, 'eyeWideRight': .7},
        'sincere': {'mouthSmileLeft': .3, 'mouthSmileRight': .3, 'browInnerUp': .3},
        'curious': {'browOuterUpLeft': .6, 'browInnerUp': .3, 'mouthSmileRight': .15},
        'guilty': {'browInnerUp': .8, 'mouthFrownLeft': .5, 'mouthFrownRight': .5, 'eyeLookDownLeft': .4, 'eyeLookDownRight': .4, 'mouthPressLeft': .3, 'mouthPressRight': .3},
        'excited': {'mouthSmileLeft': .9, 'mouthSmileRight': .9, 'eyeWideLeft': .35, 'eyeWideRight': .35, 'browInnerUp': .4},
    }
    def _apply(p):
        d = dict(p.get('ex', {})); d['jawOpen'] = p.get('jaw', 0.0)
        expression(p, d)
    def face(p, kind):
        p['ex'] = EXU[kind]; _apply(p)
    def mouth(p, op=0.0):
        p['jaw'] = op * 0.38; _apply(p)
    from mathutils import Euler, Matrix
    def aim(p, bone, d):
        rig = p['rig']; b = rig.pose.bones[bone]
        bpy.context.view_layer.update()
        M = b.matrix.copy()
        y = (M.to_3x3() @ Vector((0, 1, 0))).normalized()
        q = y.rotation_difference(d.normalized())
        R3 = q.to_matrix() @ M.to_3x3()
        b.matrix = Matrix.Translation(M.translation) @ R3.to_4x4()
    def _dir(e):
        return Euler([math.radians(a) for a in e], 'XYZ').to_matrix() @ Vector((0, 0, -1))
    def pose(p, loc, rotz, armL=(0, 0, 0), armR=(0, 0, 0), head=(0, 0, 0), hip=(0, 0, 0)):
        p['root'].location = loc; R(p['root'], (0, 0, rotz))
        for b in p['rig'].pose.bones: b.rotation_mode = 'XYZ'; b.rotation_euler = (0, 0, 0); b.rotation_quaternion = (1, 0, 0, 0)
        for side, e in (('L', armL), ('R', armR)):
            d = _dir(e)
            if e == (0, 0, 0): d = Vector((0.12 if side == 'L' else -0.12, 0.0, -1))
            aim(p, f'upperarm01.{side}', d)
            raised = d.z > -0.6
            d2 = (d + Vector((0, -0.45, 0.25)) if raised else d + Vector((0, -0.18, 0.0)))
            aim(p, f'lowerarm01.{side}', d2)
        bend(p, 'head', head[0], head[2] * 0.6, -head[1])
        bend(p, 'neck01', head[0] * 0.4, 0, 0)
    for P_ in (DAUS, AMIR): pose(P_, tuple(P_['root'].location), 0)
for P_ in (DAUS, AMIR):
    face(P_, 'neutral'); mouth(P_, 0)

if '--real' in ARGS:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'real.py')).read())
eng = arg('--engine', 'EEVEE')
scn.render.engine = {'EEVEE': 'BLENDER_EEVEE', 'WORKBENCH': 'BLENDER_WORKBENCH', 'CYCLES': 'CYCLES'}[eng]
try:
    scn.eevee.taa_render_samples = int(arg('--samples', 24)); scn.eevee.use_shadows = True
except Exception: pass
if eng == 'CYCLES':
    scn.cycles.device = 'CPU'; scn.cycles.samples = int(arg('--samples', 64))
    scn.cycles.use_denoising = True; scn.cycles.use_adaptive_sampling = True
    scn.cycles.max_bounces = 6; scn.cycles.diffuse_bounces = 3; scn.cycles.glossy_bounces = 2
    scn.cycles.transmission_bounces = 4; scn.cycles.transparent_max_bounces = 8
scn.render.image_settings.file_format = 'PNG'
out = os.path.abspath(arg('--render', '/tmp/ep4stills')); os.makedirs(out, exist_ok=True)
SHOTS = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8, s9=s9, s10=s10, s11=s11, s12=s12)
only = arg('--only')
for k, fn in SHOTS.items():
    if only and k not in only.split(','): continue
    fn(); bpy.context.view_layer.update()
    scn.render.filepath = os.path.join(out, f'{k}.png')
    bpy.ops.render.render(write_still=True)
    print('STILL', k)
if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
print('STILLS OK')
