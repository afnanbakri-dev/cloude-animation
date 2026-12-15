# Amir & Daus dibina dengan MPFB (MakeHuman Plugin For Blender) supaya rupa lebih realistik
# tapi masih gaya animasi. Perlu: extension MPFB dipasang + asset pack CC0 (system assets, hair01,
# eyebrows01, eyelashes01, shoes01, suits01, hats01, faceunits01).
import bpy, importlib, sys, math, addon_utils
if not any(m.endswith('mpfb.services.humanservice') for m in sys.modules):
    addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
def _imp(pkg, key):
    for m in list(sys.modules):
        if m.endswith(pkg): return getattr(importlib.import_module(m), key)
    raise ValueError(pkg)
HumanService = _imp("mpfb.services.humanservice", "HumanService")
TargetService = _imp("mpfb.services.targetservice", "TargetService")
AssetService = _imp("mpfb.services.assetservice", "AssetService")
FaceService = _imp("mpfb.services.faceservice", "FaceService")
HOP = _imp("mpfb.entities.objectproperties", "HumanObjectProperties")

def _hex(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c] + [1]

def recolor(obj, hexcol, zmin=None, plain=False):
    """Warnakan baju. zmin: hanya bahagian atas (koordinat Generated Z > zmin) ditukar warna.
    plain: buang tekstur asal (logo) dan guna kain berwarna rata dengan sedikit hingar."""
    if not obj.material_slots:
        obj.data.materials.append(bpy.data.materials.new(obj.name + '_mat'))
        plain = True
    for slot in obj.material_slots:
        m = slot.material
        if not m: continue
        if plain and zmin is None:  # bahan baru sepenuhnya (cth. topi)
            m = bpy.data.materials.new(obj.name + '_plain'); m.use_nodes = True; slot.material = m
        else:
            m = m.copy(); slot.material = m
        nt = m.node_tree
        b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b:
            nt.nodes.clear()
            b = nt.nodes.new('ShaderNodeBsdfPrincipled'); out = nt.nodes.new('ShaderNodeOutputMaterial')
            nt.links.new(b.outputs[0], out.inputs[0])
        src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
        col = nt.nodes.new('ShaderNodeMix'); col.data_type = 'RGBA'; col.blend_type = 'MULTIPLY'
        col.inputs['Factor'].default_value = 1.0; col.inputs['B'].default_value = _hex(hexcol)
        if src and not plain:
            bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(src, bw.inputs[0])
            mr = nt.nodes.new('ShaderNodeMapRange')
            mr.inputs['From Max'].default_value = 0.7; mr.inputs['To Min'].default_value = 0.55; mr.inputs['To Max'].default_value = 1.15
            nt.links.new(bw.outputs[0], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], col.inputs['A'])
        else:
            nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 120.0
            mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.85; mr.inputs['To Max'].default_value = 1.05
            nt.links.new(nz.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], col.inputs['A'])
        final = col.outputs['Result']
        if zmin is not None and src:
            tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
            nt.links.new(tc.outputs['Generated'], sep.inputs[0])
            st = nt.nodes.new('ShaderNodeMath'); st.operation = 'GREATER_THAN'; st.inputs[1].default_value = zmin
            nt.links.new(sep.outputs['Z'], st.inputs[0])
            sel = nt.nodes.new('ShaderNodeMix'); sel.data_type = 'RGBA'
            nt.links.new(st.outputs[0], sel.inputs['Factor']); nt.links.new(src, sel.inputs['A']); nt.links.new(final, sel.inputs['B'])
            final = sel.outputs['Result']
        nt.links.new(final, b.inputs['Base Color'])
        b.inputs['Roughness'].default_value = 0.85

def asset(base, sub, fname, atype):
    p = AssetService.find_asset_absolute_path(fname, asset_subdir=sub)
    if p is None:
        print('MISSING', sub, fname); return None
    before = set(bpy.data.objects)
    HumanService.add_mhclo_asset(p, base, asset_type=atype, subdiv_levels=1)
    new = [o for o in bpy.data.objects if o not in before and o.type == 'MESH']
    return new[0] if new else None

SPEC = {
    'amir': dict(gender=1.0, age=0.56, muscle=0.6, weight=0.55, height=0.55, asian=0.7, african=0.12, caucasian=0.18,
                 skin='middleage_asian_male.mhmat', hair='short01.mhclo', brows='mindfront_eyebrows_03.mhclo',
                 clothes=[('male_casualsuit01.mhclo', {'*': '#a8452a'}), ('shoes01.mhclo', None)]),
    'daus': dict(gender=1.0, age=0.47, muscle=0.5, weight=0.45, height=0.5, asian=0.72, african=0.13, caucasian=0.15,
                 skin='young_asian_male.mhmat', hair='short04.mhclo', brows='mindfront_eyebrows_05.mhclo',
                 clothes=[('male_casualsuit02.mhclo', {'*': '#2f7f7a', 'zmin': 0.52, 'plain': True}), ('shoes05.mhclo', None),
                          ('jujube_newsboy_cap.mhclo', {'*': '#1e1e1e', 'plain': True})]),
}

def build_human(name, loc=(0, 0, 0), face=0):
    s = SPEC[name]
    base = HumanService.create_human()
    base.name = name + '_body'
    for k in ('gender', 'age', 'muscle', 'weight', 'height', 'asian', 'african', 'caucasian'):
        HOP.set_value(k, s[k], entity_reference=base)
    TargetService.reapply_macro_details(base)
    rig = HumanService.add_builtin_rig(base, 'default')
    rig.name = name
    for sub, f, t in (('eyes', 'high-poly.mhclo', 'Eyes'), ('eyebrows', s['brows'], 'Eyebrows'),
                      ('eyelashes', 'mindfront_eyelashes_01.mhclo', 'Eyelashes'),
                      ('teeth', 'teeth_base.mhclo', 'Teeth'), ('tongue', 'tongue01.mhclo', 'Tongue'),
                      ('hair', s['hair'], 'Hair')):
        asset(base, sub, f, t)
    for f, col in s['clothes']:
        o = asset(base, 'clothes', f, 'Clothes')
        if o is not None and col: recolor(o, col['*'], col.get('zmin'), col.get('plain', False))
    skin = AssetService.find_asset_absolute_path(s['skin'], asset_subdir='skins')
    if skin: HumanService.set_character_skin(skin, base, skin_type='MAKESKIN')
    rig.location = loc; rig.rotation_euler = (0, 0, math.radians(face))
    return dict(rig=rig, base=base, name=name)

def pb(h, bone): return h['rig'].pose.bones.get(bone)
def bend(h, bone, x=0, y=0, z=0):
    b = pb(h, bone)
    if b is None: return
    b.rotation_mode = 'XYZ'; b.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
def expression(h, units):
    FaceService.clear_expression(h['base'])
    if units: FaceService.set_expression(h['base'], units)

def attach(obj, h, bone):
    """Lekat objek pada tulang rig tanpa ubah kedudukan dunia."""
    bpy.context.view_layer.update()
    mw = obj.matrix_world.copy()
    obj.parent = h['rig']; obj.parent_type = 'BONE'; obj.parent_bone = bone
    bpy.context.view_layer.update()
    obj.matrix_world = mw

def _cyl(col, loc, r, d, scl=(1, 1, 1), v=40, r2=None, name=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=d, location=loc)
    o = bpy.context.object; o.scale = scl
    m = bpy.data.materials.new(name or 'cm'); m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value = _hex(col)
    b.inputs['Roughness'].default_value = 0.8; b.inputs['Sheen Weight'].default_value = 0.5
    o.data.materials.append(m); o.data.shade_smooth()
    md = o.modifiers.new('bev', 'BEVEL'); md.width = 0.006; md.segments = 3
    if name: o.name = name
    return o

def amir_extras(h):
    """Sampin songket dan kopiah putih untuk Amir (rig mesti dalam pose rehat)."""
    rig = h['rig']; x0, y0 = rig.location.x, rig.location.y
    s = _cyl('#1f4a3d', (x0, y0 + 0.005, 0.8), 0.215, 0.4, scl=(1, 0.74, 1), r2=0.19, name='amir_sampin')
    for z in (0.64, 0.97):
        g = _cyl('#d4a53a', (x0, y0 + 0.005, z), 0.195 if z > 0.9 else 0.218, 0.025, scl=(1, 0.74, 1), name='amir_songket')
        attach(g, h, 'root')
    attach(s, h, 'root')
    top = max((h['base'].matrix_world @ v.co).z for v in h['base'].data.vertices)
    k = _cyl('#f3efe6', (x0, y0 - 0.015, top - 0.025), 0.098, 0.09, scl=(1, 1.15, 1), name='amir_kopiah')
    attach(k, h, 'head')
