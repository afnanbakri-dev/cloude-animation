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
# Amir & Daus versi "filem animasi 3D": kadar badan lebih manusia, muka ada hidung, telinga,
# kelopak mata, iris, bibir, janggut (Amir), rambut, tangan berjari, baju melayu + sampin / hoodie + jeans.
# Pulangkan kunci yang sama dengan person() EP3 supaya pose, ekspresi dan lipsync masih jalan.
CH = {
    'amir': dict(skin='#c99067', top='#b5532b', pants='#b5532b', shoe='#6e4730', hair='#1a120d', hat='kopiah'),
    'daus': dict(skin='#d6a07a', top='#2f7f7a', pants='#34465e', shoe='#f0f0ea', hair='#1a120d', hat='cap'),
}
def person(name, body, dark, skin, hat, loc, face=0):
    c = CH[name]; skin = c['skin']; top = c['top']
    root = emp(loc, name=name, rot=(0, 0, face))
    hip = emp((0, 0, 0.95), root, name + '_hip')
    # kaki
    for s in (-1, 1):
        cyl(c['pants'], (0.095 * s, 0, -0.25), 0.088, 0.52, parent=hip, r2=0.072, v=16)
        cyl(c['pants'], (0.095 * s, 0, -0.68), 0.07, 0.42, parent=hip, r2=0.06, v=16)
        if name == 'daus':
            box(c['shoe'], (0.095 * s, -0.04, -0.915), (0.11, 0.27, 0.075), parent=hip)
            box('#c9c9c0', (0.095 * s, -0.04, -0.948), (0.115, 0.28, 0.02), parent=hip)
        else:
            box(skin, (0.095 * s, -0.04, -0.91), (0.09, 0.22, 0.06), parent=hip)
            box(c['shoe'], (0.095 * s, -0.04, -0.945), (0.11, 0.26, 0.025), parent=hip)
            box(c['shoe'], (0.095 * s, -0.09, -0.905), (0.1, 0.035, 0.05), parent=hip)
    # badan
    cyl(top, (0, 0, 0.24), 0.165, 0.5, parent=hip, r2=0.2, v=20, scl=(1, 0.64, 1))
    ico(top, (0, 0, 0.47), 0.21, sub=2, scl=(1.12, 0.64, 0.42), parent=hip)
    cyl(top, (0, 0, -0.06), 0.2, 0.2, parent=hip, r2=0.168, v=20, scl=(1, 0.68, 1))
    if name == 'amir':
        cyl('#1f4a3d', (0, 0, -0.06), 0.206, 0.26, parent=hip, r2=0.178, v=20, scl=(1, 0.7, 1))  # sampin
        for zz in (-0.13, 0.0): cyl('#d4a53a', (0, 0, zz), 0.207, 0.018, parent=hip, v=20, scl=(1, 0.7, 1))
        cyl(top, (0, 0, 0.535), 0.062, 0.05, parent=hip, v=16)  # kolar cekak musang
        for zz in (0.46, 0.4, 0.34): ico('#d4a53a', (0, -0.128, zz), 0.011, sub=2, parent=hip)
    else:
        ico('#2a7069', (0, 0.1, 0.53), 0.15, sub=2, scl=(1.25, 0.75, 0.5), parent=hip)  # hud
        box('#2a7069', (0, -0.118, 0.12), (0.2, 0.03, 0.13), parent=hip)  # poket
        for s in (-1, 1): cyl('#f3efe6', (0.04 * s, -0.13, 0.4), 0.006, 0.14, parent=hip, v=8)
    # kepala
    head = emp((0, 0, 0.52), hip, name + '_head')
    cyl(skin, (0, 0, 0.05), 0.052, 0.13, parent=head, v=16)
    ico(skin, (0, 0, 0.175), 0.118, sub=2, scl=(0.9, 1.0, 1.1), parent=head)
    ico(skin, (0, -0.022, 0.105), 0.085, sub=2, scl=(0.95, 0.9, 0.72), parent=head)
    ico(skin, (0, -0.116, 0.162), 0.02, sub=2, scl=(0.75, 1.1, 1.35), parent=head)
    ico(skin, (0, -0.126, 0.146), 0.016, sub=2, parent=head)
    for s in (-1, 1):
        ico(skin, (0.106 * s, 0.0, 0.168), 0.03, sub=2, scl=(0.35, 0.7, 1.0), parent=head)
        ico(skin, (0.048 * s, -0.078, 0.14), 0.03, sub=2, scl=(1, 0.5, 0.7), parent=head)  # pipi
    eyes, brows = [], []
    for s in (-1, 1):
        ey = emp((0.041 * s, -0.096, 0.192), head, f'{name}_eye{s}')
        ico('#f6f1ea', (0, 0, 0), 0.024, sub=2, scl=(1, 0.7, 0.85), parent=ey)
        ico('#4a2e1c', (0, -0.013, 0), 0.014, sub=2, scl=(1, 0.45, 1), parent=ey)
        ico('#0b0806', (0, -0.018, 0), 0.007, sub=2, scl=(1, 0.4, 1), parent=ey)
        ico(skin, (0, -0.001, 0.014), 0.026, sub=2, scl=(1.05, 0.8, 0.34), parent=ey)  # kelopak
        eyes.append(ey)
        bw = emp((0.042 * s, -0.104, 0.222), head, f'{name}_brow{s}')
        box(c['hair'], (0, 0, 0), (0.042, 0.013, 0.01), parent=bw)
        brows.append(bw)
    mo = emp((0, -0.121, 0.118), head, name + '_mouth')
    mc = emp((0, 0, 0), mo, name + '_mc')
    box('#4a1812', (0, 0, 0), (0.042, 0.012, 0.7), parent=mc)
    mc.scale = (1, 1, 0.012)
    box('#b5735c', (0, 0.002, 0.008), (0.044, 0.01, 0.006), parent=mo)
    corners = []
    for s in (-1, 1):
        cn = emp((0.023 * s, 0, 0), mo, f'{name}_mcorner{s}')
        box('#8a4a3a', (0.005 * s, 0, 0), (0.014, 0.012, 0.007), parent=cn)
        corners.append(cn)
    ico(c['hair'], (0, 0.012, 0.198), 0.119, sub=2, scl=(0.93, 1.0, 0.82), parent=head)  # rambut
    if name == 'amir':
        ico('#1f1712', (0, -0.03, 0.075), 0.088, sub=2, scl=(1.05, 0.98, 0.55), parent=head)  # janggut
        box('#1f1712', (0, -0.124, 0.134), (0.05, 0.014, 0.011), parent=head)  # misai
        cyl('#f3efe6', (0, 0.004, 0.258), 0.112, 0.085, parent=head, v=28)  # kopiah
        cyl('#e2dccd', (0, 0.004, 0.302), 0.112, 0.006, parent=head, v=28)
    else:
        ico('#1a1a1a', (0, 0.006, 0.232), 0.121, sub=2, scl=(0.96, 1.04, 0.62), parent=head)
        box('#1a1a1a', (0, 0.135, 0.215), (0.17, 0.11, 0.012), rot=(-12, 0, 0), parent=head)
        ico('#f3efe6', (0, 0.006, 0.305), 0.012, sub=2, parent=head)
    # tangan
    arms = []
    for s in (-1, 1):
        sh = emp((0.235 * s, 0, 0.465), hip, f'{name}_arm{s}')
        ico(top, (0, 0, -0.02), 0.07, sub=2, parent=sh)
        cyl(top, (0, 0, -0.16), 0.066, 0.3, parent=sh, r2=0.058, v=16)
        cyl(top, (0, 0, -0.42), 0.057, 0.26, parent=sh, r2=0.05, v=16)
        ico(skin, (0, 0, -0.575), 0.047, sub=2, scl=(0.5, 1.0, 1.15), parent=sh)
        for i, yy in enumerate((-0.022, -0.007, 0.008, 0.022)):
            cyl(skin, (0, yy, -0.64), 0.0105, 0.075 - (0.012 if i == 3 else 0), parent=sh, v=8)
        cyl(skin, (0.012 * -s, -0.03, -0.57), 0.011, 0.06, rot=(40, 0, 0), parent=sh, v=8)
        arms.append(sh)
    return dict(root=root, hip=hip, head=head, armL=arms[1], armR=arms[0], eyeL=eyes[1], eyeR=eyes[0],
                browL=brows[1], browR=brows[0], mc=mc, cL=corners[1], cR=corners[0], name=name, bz=0.222)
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
def R(o, deg): o.rotation_euler = [math.radians(a) for a in deg]
