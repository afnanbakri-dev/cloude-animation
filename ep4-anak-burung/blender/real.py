# Lapisan "realistik" untuk stills.py (--real): bahan bertekstur, bentuk licin, rumput,
# langit fizikal, AgX, DOF dan Cycles. Dijalankan selepas semua set dibina, sebelum render.
import bpy, math, random
from mathutils import Vector

rnd = random.Random(11)
SKIN = {'#c99067', '#d6a07a'}
HAIR = {'#1a120d', '#1f1712'}
CLOTH = {'#34465e', '#1a1a1a', '#1f4a3d', '#2a7069', '#2f7f7a', '#b5532b', '#2b3440', '#3b2a20', '#f3efe6', '#e8dcc8', '#7a5233'}
LEAF = {'#3f6b2c', '#4f8236', '#56722f', '#3f7a33', '#5f8f4a', '#2f8f5a'}
GROUND = {'#9fbf5a', '#b9a06a', '#d2a26a', '#c48f58', '#b67a48', '#2b1d14'}
BARK = {'#6e4730', '#5a3a26', '#7a5233', '#8a5a36', '#5d3a1f', '#a06a3e'}

def hex_of(m):
    return m.name[1:8] if m.name.startswith('m#') else None

def upgrade_material(m):
    h = hex_of(m)
    if not h: return
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N.get('Principled BSDF')
    if b.inputs['Emission Strength'].default_value > 0: return
    base = list(b.inputs['Base Color'].default_value)
    tc = N.new('ShaderNodeTexCoord')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0 if h in GROUND else 9.0
    nz.inputs['Detail'].default_value = 10.0
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    dark = 0.7 if h in GROUND | LEAF | BARK else 0.86
    mix.inputs['A'].default_value = [c * dark for c in base[:3]] + [1]
    mix.inputs['B'].default_value = [min(1, c * 1.12) for c in base[:3]] + [1]
    L.new(nz.outputs['Fac'], mix.inputs['Factor']); L.new(mix.outputs['Result'], b.inputs['Base Color'])
    nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 60.0 if h in CLOTH else 25.0
    nz2.inputs['Detail'].default_value = 6.0
    L.new(tc.outputs['Object'], nz2.inputs['Vector'])
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.35 if h in GROUND | BARK else (0.08 if h in SKIN else 0.18)
    L.new(nz2.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    if h in SKIN:
        b.inputs['Roughness'].default_value = 0.5
        b.inputs['Subsurface Weight'].default_value = 0.25
        b.inputs['Subsurface Radius'].default_value = (0.9, 0.35, 0.2)
        b.inputs['Subsurface Scale'].default_value = 0.02
    elif h in ('#fffaf3', '#1a110d', '#f6f1ea', '#4a2e1c', '#0b0806'):
        b.inputs['Roughness'].default_value = 0.12; b.inputs['Coat Weight'].default_value = 0.6
    elif h in HAIR:
        b.inputs['Roughness'].default_value = 0.75; b.inputs['Sheen Weight'].default_value = 0.6
    elif h in CLOTH:
        b.inputs['Roughness'].default_value = 0.92; b.inputs['Sheen Weight'].default_value = 0.4
    elif h in LEAF:
        b.inputs['Roughness'].default_value = 0.55
        try: b.inputs['Transmission Weight'].default_value = 0.08
        except Exception: pass
    elif h in ('#5aa6b0',):
        b.inputs['Roughness'].default_value = 0.05
    elif h in ('#c4553a', '#a8452a', '#7a3020', '#8a3420', '#e8b08a', '#e9c9a2', '#f0d6b4'):
        b.inputs['Roughness'].default_value = 0.8; b.inputs['Sheen Weight'].default_value = 0.8
        b.inputs['Sheen Tint'].default_value = (1, 0.9, 0.8, 1)

for m in list(bpy.data.materials):
    if m.use_nodes: upgrade_material(m)

# ---------- bentuk: licin, bevel, subdivisi ----------
def kind(o):
    n = len(o.data.vertices)
    if n == 8: return 'box'
    if all(len(pg.vertices) == 3 for pg in o.data.polygons): return 'ico'
    if o.name.startswith('Grid') or n > 120: return 'ground'
    return 'cyl'
for o in list(bpy.data.objects):
    if o.type != 'MESH' or o.location.z < -40: continue
    if o.name.startswith(('amir', 'daus')) or (o.parent and o.parent.name in ('amir', 'daus')): continue
    k = kind(o)
    mats = [hex_of(m) for m in o.data.materials if m]
    h = mats[0] if mats else None
    if k == 'box':
        md = o.modifiers.new('bev', 'BEVEL'); md.width = 0.12; md.offset_type = 'PERCENT'
        md.width_pct = 18; md.segments = 3; md.limit_method = 'NONE'
        o.data.shade_smooth(); 
        try: o.data.set_sharp_from_angle(angle=math.radians(50))
        except Exception: pass
    elif k == 'ico':
        md = o.modifiers.new('sub', 'SUBSURF'); md.levels = md.render_levels = 2
        o.data.shade_smooth()
        if h in LEAF:  # dedaun bergumpal
            tx = bpy.data.textures.new('leafn', 'CLOUDS'); tx.noise_scale = 0.12; tx.noise_depth = 3
            md.levels = md.render_levels = 3
            d = o.modifiers.new('disp', 'DISPLACE'); d.texture = tx; d.strength = 0.25; d.texture_coords = 'GLOBAL'; d.mid_level = 0.5
    elif k == 'ground':
        md = o.modifiers.new('sub', 'SUBSURF'); md.levels = md.render_levels = 1
        o.data.shade_smooth()
    elif max(o.dimensions.x, o.dimensions.y) > 8:  # bukit jauh: licin, berbonggol
        o.data.shade_smooth()
        md = o.modifiers.new('sub', 'SUBSURF'); md.levels = md.render_levels = 3; md.subdivision_type = 'SIMPLE'
        tx = bpy.data.textures.new('hilln', 'CLOUDS'); tx.noise_scale = 4.0; tx.noise_depth = 2
        d = o.modifiers.new('disp', 'DISPLACE'); d.texture = tx; d.strength = 2.5; d.texture_coords = 'GLOBAL'
        md2 = o.modifiers.new('sub2', 'SUBSURF'); md2.levels = md2.render_levels = 1
    else:
        o.data.shade_smooth()
        try: o.data.set_sharp_from_angle(angle=math.radians(40))
        except Exception: pass
        if h not in ('#7a5233', '#e8dcc8') or o.dimensions.z < 1.0:
            md = o.modifiers.new('bev', 'BEVEL'); md.offset_type = 'PERCENT'; md.width_pct = 12; md.segments = 2

# ---------- rumput (ladang) & rumput kering (padang) ----------
def grass(center, size, count, col, length, name):
    bpy.ops.mesh.primitive_plane_add(size=1, location=center); p = bpy.context.object; p.name = name
    p.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    p.data.materials.append(bpy.data.materials.get(f'm{col}0.0') or mat(col))
    ps = p.modifiers.new('hair', 'PARTICLE_SYSTEM').particle_system.settings
    ps.type = 'HAIR'; ps.count = count; ps.hair_length = length
    ps.child_type = 'INTERPOLATED'; ps.rendered_child_count = 12; ps.child_length = 1.0
    ps.child_radius = 0.25; ps.roughness_2 = 0.25; ps.roughness_endpoint = 0.15; ps.length_random = 0.6
    ps.render_type = 'PATH'; ps.root_radius = 0.35; ps.tip_radius = 0.0; ps.radius_scale = 0.012
    ps.use_hair_bspline = True; ps.render_step = 3
    return p
gm = mat('#6f9a3a'); gm2 = mat('#8fae4a')
grass((0, 3, 0.03), (16, 12), 9000, '#6f9a3a', 0.16, 'grassA')
grass((0, 10, 0.05), (24, 10), 6000, '#8fae4a', 0.12, 'grassB')
grass((HX, 2, 0.06), (14, 10), 700, '#b89a5a', 0.18, 'dryGrass')
for m_ in (gm, gm2, bpy.data.materials.get('m#b89a5a0.0')):
    if m_: upgrade_material(m_)

# ---------- langit fizikal ----------
nt = world.node_tree
SKY = nt.nodes.new('ShaderNodeTexSky'); SKY.sky_type = 'MULTIPLE_SCATTERING'; SKY.sun_disc = False
try:
    SKY.altitude = 50; SKY.air_density = 1.0; SKY.aerosol_density = 1.6
except Exception: pass
MIXS = nt.nodes.new('ShaderNodeMix'); MIXS.data_type = 'RGBA'
nt.links.new(SKY.outputs['Color'], MIXS.inputs['B'])
nt.links.new(MIXS.outputs['Result'], BG.inputs['Color'])
_env_old = env
def env(sky, sun_e, sun_col, sun_rot, amb=1.0):
    _env_old(sky, sun_e, sun_col, sun_rot, amb)
    MIXS.inputs['A'].default_value = hexc(sky)
    if sky == '#1e1411':
        MIXS.inputs['Factor'].default_value = 0.0; BG.inputs[1].default_value = 0.03
        return
    el = 90 - sun_rot[0]
    MIXS.inputs['Factor'].default_value = 1.0 if el > 25 else 0.45
    SKY.sun_elevation = math.radians(max(4, el)); SKY.sun_rotation = math.radians(sun_rot[2] + 90)
    BG.inputs[1].default_value = 0.22 if el > 25 else 0.35
    SUN.data.energy = sun_e * 1.4

# haze lembut untuk padang (jarak jauh pudar)
scn.render.film_transparent = False

# ---------- kamera: DOF ----------
_shoot_old = shoot
def shoot(pos, target, lens=30):
    _shoot_old(pos, target, lens)
    cd.dof.use_dof = True
    cd.dof.focus_distance = (Vector(target) - Vector(pos)).length
    cd.dof.aperture_fstop = 2.2 if lens >= 34 else 3.5

# ---------- rupa warna ----------
for vt in ('AgX', 'Filmic'):
    try: scn.view_settings.view_transform = vt; break
    except Exception: pass
for lk in ('AgX - Punchy', 'AgX - Medium High Contrast', 'Medium High Contrast'):
    try: scn.view_settings.look = lk; break
    except Exception: pass
scn.view_settings.exposure = 0.0

# anak burung dalam tangan Daus ikut saiz tangan baru
HCH_S = 0.75
