# Contoh gaya 3D: babak sama (Amir & Daus berborak depan rumah kampung) dalam pelbagai gaya.
# Guna: python styles3d.py -- --style toon --out dir [--res 0.5] [--samples 48]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'base.py')).read())
import bpy, math, random
from mathutils import Vector

STYLE = arg('--style', 'lowpoly')
LP = '--lp' in ARGS
if LP: exec(open(os.path.join(HERE, 'lp_chars.py')).read())
SHOT = arg('--shot', 'pair')
OUTD = os.path.abspath(arg('--out', '/tmp/s3d'))
random.seed(3)

# ---------------- babak ----------------
GROUND = lowground('#7fb04f', (0, 10, 0), 80, seg=24, amp=0.12, seed=2)
PATH = box('#d8bf8a', (0.2, 4, 0.01), (1.3, 14, 0.04), rot=(0, 0, 4))
HOUSE = emp((0.9, 9.5, 0))
for x in (-1.6, -0.5, 0.6, 1.7):
    for y in (-1.0, 1.0):
        cyl('#5a3a26', (x, y, 0.45), 0.07, 0.9, parent=HOUSE, v=8)
box('#b97a45', (0.05, 0, 1.75), (3.6, 2.2, 1.7), parent=HOUSE)
box('#8a5a36', (0.05, -1.12, 1.0), (3.7, 0.08, 0.1), parent=HOUSE)
for wx in (-1.0, 1.0):
    box('#3b2418', (wx, -1.11, 1.85), (0.6, 0.04, 0.8), parent=HOUSE)
    box('#d9a36a', (wx, -1.13, 1.85), (0.66, 0.02, 0.06), parent=HOUSE)
for s in (-1, 1):
    box('#7a3a24', (0.05, s * 0.75, 3.15), (4.2, 1.75, 0.08), rot=(s * 38, 0, 0), parent=HOUSE)
box('#c48850', (0.05, -1.05, 3.0), (2.8, 0.05, 0.9), rot=(0, 0, 0), parent=HOUSE)
for i in range(4):
    box('#6e4730', (0.05, -1.25 - i * 0.22, 0.85 - i * 0.22), (0.9, 0.24, 0.05), parent=HOUSE)
for p in ((-3.2, 5.2), (3.6, 4.6), (-5.5, 11), (6.5, 12)):
    palm((p[0], p[1], 0), random.uniform(1.1, 1.35))
for p in ((-8, 16), (9, 18), (-3, 20), (4, 22), (13, 14), (-12, 13)):
    tree((p[0], p[1], 0), random.uniform(1.2, 1.7))
for p in ((-30, 55, 12), (5, 65, 16), (32, 58, 11)):
    cyl('#6f9a5a', (p[0], p[1], p[2] / 2), 20, p[2], r2=0, v=24)
for (x, y, z, s) in ((-8, 40, 14, 3), (9, 45, 17, 2.5)):
    ico('#ffffff', (x, y, z), s, scl=(2.2, 1, 0.7), sub=3)
for i in range(18):
    a = random.uniform(-4, 4); b = random.uniform(-1, 4)
    if abs(a) < 1.2: continue
    ico('#5e9a3e', (a, b, 0.05), random.uniform(0.12, 0.25), scl=(1, 1, 0.6), sub=2)

AMIR = person('amir', '#b5532b', '#3b2a20', '#c99067', 'kopiah', (0, 0, 0))
DAUS = person('daus', '#2f7f7a', '#2b3440', '#d6a07a', 'cap', (0, 0, 0))
PHONE = box('#1a110d', (0, -0.06, -0.31) if LP else (0, -0.07, -0.66), (0.085, 0.015, 0.16), parent=DAUS['foreR'] if LP else DAUS['armR'])
box('#5aa6b0', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=PHONE)

def pose(p, loc, rotz, armL=(0, 0, 0), armR=(0, 0, 0), head=(0, 0, 0)):
    p['root'].location = loc; R(p['root'], (0, 0, rotz))
    R(p['armL'], armL); R(p['armR'], armR); R(p['head'], head)
pose(AMIR, (-0.47, 0.3, 0), 42, armL=(-30, 0, 8), head=(0, 0, 8))
pose(DAUS, (0.47, 0.3, 0), -42, armR=(-42, 0, 8), head=(-8, 0, -6))
if LP:
    pose(AMIR, (-0.47, 0.3, 0), 42, armL=(-25, 0, 10), head=(0, 0, 6)); R(AMIR['foreL'], (-55, 0, 0))
    R(AMIR['foreR'], (-8, 0, 0)); R(DAUS['foreL'], (-8, 0, 0))
    pose(DAUS, (0.47, 0.3, 0), -42, armR=(-12, 0, 6), head=(-6, 0, -6)); R(DAUS['foreR'], (-75, 0, 0))
face(AMIR, 'sincere'); mouth(AMIR, 0.5)
face(DAUS, 'curious'); mouth(DAUS, 0.15)

# ---------------- cahaya & kamera ----------------
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object
SUN.data.energy = 4.0; SUN.data.angle = math.radians(3); R(SUN, (52, 8, 35))
SUN.data.color = hexc('#fff1d8')[:3]
world = bpy.data.worlds.new('w'); scn.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']
BG.inputs[0].default_value = hexc('#8fd0f0'); BG.inputs[1].default_value = 0.9

cd = bpy.data.cameras.new('cam'); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
CAM = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(CAM); scn.camera = CAM
def shoot(pos, target, lens=35):
    cd.lens = lens; CAM.location = pos
    CAM.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
shoot((0, -2.45, 1.55), (0, 0.35, 1.4), 27)

# ---------------- alat gaya ----------------
MESHES = [o for o in scn.objects if o.type == 'MESH']
CHARS = set()
def _desc(o):
    for c in o.children:
        CHARS.add(c); _desc(c)
for p in (AMIR, DAUS): _desc(p['root'])

def all_mats():
    return [m for m in bpy.data.materials if m.name.startswith('m#')]
def base_of(m):
    return list(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)
def bsdf(m): return m.node_tree.nodes['Principled BSDF']
def smooth(objs, level=2):
    w = {1: 0.006, 2: 0.012}.get(level, 0.012)
    for o in objs:
        if o.type != 'MESH' or not o.data.polygons: continue
        for f in o.data.polygons: f.use_smooth = True
        nv = len(o.data.vertices)
        if nv <= 40 or nv in (42, 162, 642) and all(len(f.vertices) == 3 for f in o.data.polygons):
            pass
        if not all(len(f.vertices) == 3 for f in o.data.polygons):  # bukan sfera: bevel tepi + normal berwajaran
            md = o.modifiers.new('bv', 'BEVEL'); md.width = w; md.segments = 3; md.limit_method = 'ANGLE'
            md.harden_normals = False
            o.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
        else:
            md = o.modifiers.new('ss', 'SUBSURF'); md.levels = 1; md.render_levels = 2
def flat(objs):
    for o in objs:
        if o.type == 'MESH':
            for f in o.data.polygons: f.use_smooth = False
def cycles(samples=48):
    scn.render.engine = 'CYCLES'; scn.cycles.device = 'CPU'
    scn.cycles.samples = int(arg('--samples', samples)); scn.cycles.use_denoising = True
    scn.cycles.use_adaptive_sampling = True; scn.cycles.max_bounces = 6
def eevee(samples=32):
    scn.render.engine = 'BLENDER_EEVEE'
    try: scn.eevee.taa_render_samples = samples; scn.eevee.use_shadows = True
    except Exception: pass
def agx(look='None'):
    scn.view_settings.view_transform = 'AgX'
    try: scn.view_settings.look = look
    except Exception: scn.view_settings.look = 'None'
def dof(target, fstop=2.8):
    cd.dof.use_dof = True; cd.dof.focus_distance = (Vector(target) - CAM.location).length; cd.dof.aperture_fstop = fstop
def area_fill(loc=(-3, -4, 3), e=300, size=4, col='#ffffff'):
    bpy.ops.object.light_add(type='AREA', location=loc); L = bpy.context.object
    L.data.energy = e; L.data.size = size; L.data.color = hexc(col)[:3]
    L.rotation_euler = (Vector((0, 0.3, 1.2)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return L
def noise_bump(m, scale, strength, detail=6, kind='noise'):
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = bsdf(m)
    tc = N.new('ShaderNodeTexCoord')
    if kind == 'voronoi':
        t = N.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value = scale; out = t.outputs['Distance']
    else:
        t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; out = t.outputs['Fac']
    Lk.new(tc.outputs['Object'], t.inputs['Vector'])
    bm = N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = strength
    Lk.new(out, bm.inputs['Height']); Lk.new(bm.outputs['Normal'], b.inputs['Normal'])
def outline(objs, th=0.012, col='#1a1020'):
    om = bpy.data.materials.new('outline'); om.use_nodes = True
    N = om.node_tree.nodes; N.clear()
    e = N.new('ShaderNodeEmission'); e.inputs['Color'].default_value = hexc(col); e.inputs['Strength'].default_value = 1
    o_ = N.new('ShaderNodeOutputMaterial'); om.node_tree.links.new(e.outputs[0], o_.inputs[0])
    om.use_backface_culling = True
    for o in objs:
        if o.type != 'MESH' or max(o.dimensions) < 0.03: continue
        n = len(o.data.materials); o.data.materials.append(om)
        md = o.modifiers.new('ol', 'SOLIDIFY'); md.thickness = -th; md.use_flip_normals = True
        md.material_offset = n; md.use_rim = False
def toon(m, shadow_mul=0.62, tint=(0.85, 0.85, 1.1), halftone=False):
    base = base_of(m); N = m.node_tree.nodes; Lk = m.node_tree.links
    emit = bsdf(m).inputs['Emission Strength'].default_value
    N.clear()
    out = N.new('ShaderNodeOutputMaterial')
    if emit > 0:
        e = N.new('ShaderNodeEmission'); e.inputs['Color'].default_value = base; e.inputs['Strength'].default_value = 1
        Lk.new(e.outputs[0], out.inputs[0]); return
    d = N.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (1, 1, 1, 1)
    s2r = N.new('ShaderNodeShaderToRGB'); Lk.new(d.outputs[0], s2r.inputs[0])
    bw = N.new('ShaderNodeRGBToBW'); Lk.new(s2r.outputs[0], bw.inputs[0])
    sh = [min(1, c * shadow_mul * t) for c, t in zip(base[:3], tint)] + [1]
    hi = [min(1, c * 1.08) for c in base[:3]] + [1]
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
    cr.color_ramp.elements[0].color = sh; cr.color_ramp.elements[1].position = 0.3; cr.color_ramp.elements[1].color = base
    el = cr.color_ramp.elements.new(0.85); el.color = hi
    Lk.new(bw.outputs[0], cr.inputs[0])
    col = cr.outputs[0]
    if halftone:
        tc = N.new('ShaderNodeTexCoord')
        sep = N.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['Window'], sep.inputs[0])
        def mth(op, a, b=None, v=None):
            n = N.new('ShaderNodeMath'); n.operation = op
            Lk.new(a, n.inputs[0]) if not isinstance(a, float) else n.inputs[0].__setattr__('default_value', a)
            if b is not None: Lk.new(b, n.inputs[1])
            if v is not None: n.inputs[1].default_value = v
            return n.outputs[0]
        sx = mth('SINE', mth('MULTIPLY', sep.outputs[0], v=380.0))
        sy = mth('SINE', mth('MULTIPLY', sep.outputs[1], v=380.0 * 16 / 9))
        pat = mth('MULTIPLY', sx, sy)
        dark = mth('LESS_THAN', bw.outputs[0], v=0.3)
        dots = mth('GREATER_THAN', pat, v=0.25)
        mask = mth('MULTIPLY', dark, dots)
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        Lk.new(mask, mx.inputs['Factor']); Lk.new(col, mx.inputs['A'])
        mx.inputs['B'].default_value = [c * 0.35 for c in base[:3]] + [1]
        col = mx.outputs['Result']
    e = N.new('ShaderNodeEmission'); Lk.new(col, e.inputs['Color'])
    Lk.new(e.outputs[0], out.inputs[0])

# ---------------- gaya ----------------
def st_lowpoly():
    for o in MESHES:
        if LP and o in CHARS: continue
        if max(o.dimensions) > 0.05 and o.data and len(o.data.vertices) > 30:
            md = o.modifiers.new('dec', 'DECIMATE'); md.ratio = 0.25
    flat(MESHES); eevee(); agx('Medium High Contrast')
    BG.inputs[0].default_value = hexc('#f2b27a'); SUN.data.color = hexc('#ffc890')[:3]; R(SUN, (68, 0, 40))

def st_film():
    smooth(CHARS, 2)
    for m in all_mats():
        b = bsdf(m); h = m.name[1:8]
        if h in ('#c99067', '#d6a07a'):
            b.inputs['Subsurface Weight'].default_value = 0.35; b.inputs['Subsurface Radius'].default_value = (0.4, 0.2, 0.1)
            b.inputs['Subsurface Scale'].default_value = 0.03; b.inputs['Roughness'].default_value = 0.45
        else:
            noise_bump(m, 40, 0.08)
    area_fill(e=250); cycles(48); agx('Punchy'); dof((0, 0.3, 1.55), 2.0)
    SUN.data.energy = 5.0; SUN.data.color = hexc('#ffc27a')[:3]; R(SUN, (72, 0, -150)); BG.inputs[0].default_value = hexc('#f2b880'); BG.inputs[1].default_value = 0.8

def st_toon():
    smooth(CHARS, 1)
    for m in all_mats(): toon(m)
    outline(CHARS, 0.01); outline([o for o in MESHES if o not in CHARS], 0.03)
    eevee(); scn.view_settings.view_transform = 'Standard'
    BG.inputs[0].default_value = hexc('#4aa8ff')

def st_comic():
    smooth(CHARS, 1)
    for m in all_mats(): toon(m, shadow_mul=0.75, tint=(1, 0.8, 1.2), halftone=True)
    outline(CHARS, 0.016, '#0a0612'); outline([o for o in MESHES if o not in CHARS], 0.05, '#0a0612')
    eevee(); scn.view_settings.view_transform = 'Standard'
    BG.inputs[0].default_value = hexc('#ffcf4a'); R(SUN, (55, 0, 70))
    shoot((0.3, -2.3, 0.95), (0, 0.4, 1.5), 24)

def st_clay():
    smooth(MESHES, 2)
    for m in all_mats():
        b = bsdf(m); b.inputs['Roughness'].default_value = 0.75
        b.inputs['Subsurface Weight'].default_value = 0.15; b.inputs['Subsurface Radius'].default_value = (0.3, 0.2, 0.15)
        b.inputs['Subsurface Scale'].default_value = 0.02
        noise_bump(m, 90, 1.0, 2, 'voronoi')
        c = base_of(m); b.inputs['Base Color'].default_value = [min(1, x * 1.15) for x in c[:3]] + [1]
    for o in CHARS:
        if o.type == 'MESH' and max(o.dimensions) > 0.08:
            md = o.modifiers.new('dsp', 'DISPLACE'); t = bpy.data.textures.new('cl', 'CLOUDS'); t.noise_scale = 0.08
            md.texture = t; md.strength = 0.018
    area_fill(e=400, size=6, col='#ffe8d0'); SUN.data.energy = 2.5; SUN.data.angle = math.radians(15)
    cycles(48); agx(); dof((0, 0.3, 1.55), 1.8)
    BG.inputs[0].default_value = hexc('#bfe3f2')

def st_toy():
    smooth(MESHES, 2)
    for m in all_mats():
        b = bsdf(m)
        if m.name[1:8] in ('#7fb04f', '#d8bf8a', '#6f9a5a', '#ffffff'): continue
        b.inputs['Roughness'].default_value = 0.22
        b.inputs['Coat Weight'].default_value = 0.6; b.inputs['Coat Roughness'].default_value = 0.08
        c = base_of(m); mx = max(c[:3]) or 1
        b.inputs['Base Color'].default_value = [min(1, (x / mx) ** 1.25 * mx * 1.05) for x in c[:3]] + [1]
    area_fill(e=500, size=5); area_fill((4, -3, 2.5), 250, 3, '#d8e8ff'); BG.inputs[0].default_value = hexc('#ffd6e8'); BG.inputs[1].default_value = 1.2
    cycles(48); agx('Punchy'); dof((0, 0.3, 1.55), 2.0)

def st_felt():
    smooth(MESHES, 2)
    for m in all_mats():
        b = bsdf(m); b.inputs['Roughness'].default_value = 1.0
        b.inputs['Sheen Weight'].default_value = 1.0; b.inputs['Sheen Roughness'].default_value = 0.35
        b.inputs['Sheen Tint'].default_value = [min(1, c * 1.6 + 0.2) for c in base_of(m)[:3]] + [1]
        noise_bump(m, 700, 1.0, 10)
    area_fill(e=350, size=6, col='#fff0dc'); SUN.data.angle = math.radians(10)
    cycles(48); agx(); dof((0, 0.3, 1.55), 1.6)

def st_voxel():
    bpy.context.view_layer.update()
    for o in MESHES:
        if not o.data or len(o.data.vertices) < 4: continue
        ws = max(o.matrix_world.to_scale())
        dim = max(o.dimensions)
        if dim < 0.04:
            continue
        vox = 0.035 if o in CHARS else 0.25
        depth = max(1, min(8, round(math.log2(max(dim / vox, 2)))))
        md = o.modifiers.new('rm', 'REMESH'); md.mode = 'BLOCKS'; md.octree_depth = depth; md.use_remove_disconnected = False
    flat(MESHES); eevee(); scn.view_settings.view_transform = 'Standard'

def st_diorama():
    # pulau kecil bulat, kamera tinggi, DOF kuat = rasa miniatur
    for o in MESHES:
        x, y = o.matrix_world.translation.x, o.matrix_world.translation.y
        if (x * x + (y - 4.8) ** 2) ** 0.5 > 6.6 and o.parent is None: o.hide_render = True
    GROUND.hide_render = True
    cyl('#7fb04f', (0, 4.8, -0.05), 6.8, 0.1, v=64)
    cyl('#7a5233', (0, 4.8, -0.9), 6.8, 1.6, r2=6.5, v=64)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 4, -1.7)); pl = bpy.context.object
    pl.data.materials.append(mat('#e9e2d6'))
    BG.inputs[0].default_value = hexc('#e9e2d6')
    smooth(CHARS, 1)
    shoot((0, -17, 13.5), (0, 4.0, -0.2), 38); cd.dof.use_dof = True; cd.dof.focus_object = AMIR['hip']; cd.dof.aperture_fstop = 0.15
    area_fill((-6, -8, 8), 1500, 8); cycles(48); agx('Punchy')
    scn.render.resolution_percentage = int(float(arg('--res', 0.5)) * 100)

def st_paper():
    for o in MESHES:
        if max(o.dimensions) > 0.05 and len(o.data.vertices) > 30:
            md = o.modifiers.new('dec', 'DECIMATE'); md.ratio = 0.12
    flat(MESHES)
    for m in all_mats():
        b = bsdf(m); c = base_of(m)
        b.inputs['Base Color'].default_value = [c_ * 0.88 + 0.07 for c_ in c[:3]] + [1]
        b.inputs['Roughness'].default_value = 0.95
        noise_bump(m, 300, 0.12, 4)
    area_fill(e=300, size=6); cycles(32); agx()
    BG.inputs[0].default_value = hexc('#f4ead8')

STYLES = dict(lowpoly=st_lowpoly, film=st_film, toon=st_toon, comic=st_comic, clay=st_clay, toy=st_toy,
              felt=st_felt, voxel=st_voxel, diorama=st_diorama, paper=st_paper)
STYLES[STYLE]()
if SHOT == 'closea':
    shoot((0.2, -0.75, 1.55), (-0.47, 0.3, 1.52), 38)
elif SHOT == 'closed':
    shoot((-0.2, -0.75, 1.55), (0.47, 0.3, 1.52), 38)
elif SHOT == 'turn':
    pose(AMIR, (-0.45, 0.3, 0), 10); pose(DAUS, (0.45, 0.3, 0), -10)
    for P_ in (AMIR, DAUS):
        for k in ('foreL', 'foreR'): R(P_[k], (-8, 0, 0))
    R(DAUS['foreR'], (-70, 0, 0)); face(AMIR, 'smile'); face(DAUS, 'smile'); mouth(AMIR, 0.1); mouth(DAUS, 0.1)
    shoot((0, -3.6, 1.1), (0, 0.3, 0.95), 30)
scn.render.image_settings.file_format = 'PNG'
os.makedirs(OUTD, exist_ok=True)
scn.render.filepath = os.path.join(OUTD, f'{STYLE}_{SHOT}{"_lp" if LP else ""}.png')
bpy.ops.render.render(write_still=True)
print('DONE', STYLE)
