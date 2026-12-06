"""Horror story 'Jangan Garu Jam 2:47' — builds set, characters, 8 shots.
Usage: python story3d.py <outdir> <res_x> <res_y> [frames e.g. 1,45,100 | all] [step]"""
import tempfile
import bpy, bmesh, math, sys, os, random
ARGV = [sys.argv[0]] + (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:])
from mathutils import Matrix, Vector, Euler

out = ARGV[1]; RX, RY = int(ARGV[2]), int(ARGV[3])
FR = ARGV[4] if len(ARGV) > 4 else "all"
STEP = int(ARGV[5]) if len(ARGV) > 5 else 2
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = os.path.join(HERE, "label.png")  # jana dengan: python label.py
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(7)

SHOTS = [90, 90, 90, 90, 90, 90, 120, 120]  # base timing the animation keys are written for
# final lengths (match SHOT in templates/StoryHorror.tsx); override with env SHOTS=...
os.environ.setdefault("SHOTS", "198,190,90,108,114,190,186,210")
START = []
f = 1
for n in SHOTS:
    START.append(f); f += n
END_FRAME = f - 1


def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1,)


# ---------------- materials ----------------
MATS = {}


def toon(name, color=None, image=None, shadow=0.55, spec=0.0, emit=None):
    key = (name,)
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    outp = N("ShaderNodeOutputMaterial")
    if emit is not None:
        em = N("ShaderNodeEmission"); em.inputs[0].default_value = lin(color); em.inputs[1].default_value = emit
        L(em.outputs[0], outp.inputs[0]); MATS[name] = m; return m
    diff = N("ShaderNodeBsdfDiffuse"); s2r = N("ShaderNodeShaderToRGB"); ramp = N("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = (shadow, shadow, shadow * 1.08, 1)
    ramp.color_ramp.elements[1].position = 0.12
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    # keep light colour: multiply ramp mask by light colour (s2r) clamped
    mix = N("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs[0].default_value = 1
    L(diff.outputs[0], s2r.inputs[0]); L(s2r.outputs[0], ramp.inputs[0])
    hue = N("ShaderNodeMix"); hue.data_type = "RGBA"; hue.blend_type = "MIX"; hue.inputs[0].default_value = 0.35
    # tint by light colour (normalised) for mood lighting
    sep = N("ShaderNodeSeparateColor"); L(s2r.outputs[0], sep.inputs[0])
    mx = N("ShaderNodeMath"); mx.operation = "MAXIMUM"; L(sep.outputs[0], mx.inputs[0]); L(sep.outputs[1], mx.inputs[1])
    mx2 = N("ShaderNodeMath"); mx2.operation = "MAXIMUM"; L(mx.outputs[0], mx2.inputs[0]); L(sep.outputs[2], mx2.inputs[1])
    mx3 = N("ShaderNodeMath"); mx3.operation = "MAXIMUM"; L(mx2.outputs[0], mx3.inputs[0]); mx3.inputs[1].default_value = 0.0001
    dv = N("ShaderNodeVectorMath"); dv.operation = "DIVIDE"; L(s2r.outputs[0], dv.inputs[0]); L(mx3.outputs[0], dv.inputs[1])
    hue.inputs[6].default_value = (1, 1, 1, 1); L(dv.outputs[0], hue.inputs[7])
    tint = N("ShaderNodeMix"); tint.data_type = "RGBA"; tint.blend_type = "MULTIPLY"; tint.inputs[0].default_value = 1
    L(ramp.outputs[0], tint.inputs[6]); L(hue.outputs[2], tint.inputs[7])
    L(tint.outputs[2], mix.inputs[6])
    if image:
        tex = N("ShaderNodeTexImage"); tex.image = bpy.data.images.load(image); L(tex.outputs[0], mix.inputs[7])
    else:
        mix.inputs[7].default_value = lin(color)
    last = mix.outputs[2]
    if spec:
        gl = N("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.25
        s2 = N("ShaderNodeShaderToRGB"); r2 = N("ShaderNodeValToRGB"); r2.color_ramp.interpolation = "CONSTANT"
        r2.color_ramp.elements[0].color = (0, 0, 0, 1); r2.color_ramp.elements[1].position = 0.55
        r2.color_ramp.elements[1].color = (spec, spec, spec, 1)
        L(gl.outputs[0], s2.inputs[0]); L(s2.outputs[0], r2.inputs[0])
        add = N("ShaderNodeMix"); add.data_type = "RGBA"; add.blend_type = "ADD"; add.inputs[0].default_value = 1
        L(last, add.inputs[6]); L(r2.outputs[0], add.inputs[7]); last = add.outputs[2]
    em = N("ShaderNodeEmission"); L(last, em.inputs[0]); L(em.outputs[0], outp.inputs[0])
    MATS[name] = m
    return m


INK = toon("Ink", "#2B2140", emit=1.0)
OUTL = bpy.data.materials.new("Outline"); OUTL.use_nodes = True; OUTL.use_backface_culling = True
_n = OUTL.node_tree.nodes; _n.remove(_n["Principled BSDF"]); _e = _n.new("ShaderNodeEmission")
_e.inputs[0].default_value = lin("#1A1530"); OUTL.node_tree.links.new(_e.outputs[0], _n["Material Output"].inputs[0])


def link(ob, parent=None):
    sc.collection.objects.link(ob)
    if parent:
        ob.parent = parent
    return ob


def outline(ob, t=0.012):
    if ob.type != "MESH":
        return
    n = len(ob.data.materials)
    if n == 0:
        ob.data.materials.append(OUTL); n = 0
    ob.data.materials.append(OUTL)
    mod = ob.modifiers.new("ol", "SOLIDIFY"); mod.thickness = t; mod.offset = 1
    mod.use_flip_normals = True; mod.material_offset = n
    return ob


def mesh_prim(kind, name, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), mat=None, parent=None, ol=0.012, **kw):
    if kind == "sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
    elif kind == "ico":
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=kw.get("sub", 3), radius=1)
    elif kind == "cyl":
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1, depth=2)
    elif kind == "cone":
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=kw.get("r1", 1), radius2=kw.get("r2", 0.5), depth=2)
    elif kind == "cube":
        bpy.ops.mesh.primitive_cube_add(size=2)
    elif kind == "torus":
        bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=kw.get("minor", 0.12), major_segments=32, minor_segments=8)
    elif kind == "plane":
        bpy.ops.mesh.primitive_plane_add(size=2)
    ob = bpy.context.active_object
    ob.name = name
    ob.location = loc; ob.scale = scale; ob.rotation_euler = rot
    if kind in ("sphere", "ico", "cyl", "cone", "torus"):
        bpy.ops.object.shade_smooth()
    if kind == "cube" and kw.get("bevel", 0):
        m = ob.modifiers.new("bv", "BEVEL"); m.width = kw["bevel"]; m.segments = 3
    if mat:
        ob.data.materials.append(mat)
    if parent:
        ob.parent = parent
    if ol:
        outline(ob, ol)
    return ob


def arc(name, pts, parent, depth=0.016, mat=INK):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = depth; cu.bevel_resolution = 3
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = bpy.data.objects.new(name, cu); cu.materials.append(mat)
    return link(ob, parent)


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); e.location = loc
    return link(e, parent)


# visibility helper: per-frame-range show/hide via hide_render keyframes
VIS = []


def show_only(ob, ranges):
    """ranges: list of (start,end) inclusive where visible"""
    VIS.append((ob, ranges))


def apply_vis():
    for ob, ranges in VIS:
        objs = [ob] + [c for c in ob.children_recursive if not any(x in (c.name + (c.parent.name if c.parent else '') + (c.parent.parent.name if c.parent and c.parent.parent else '')) for x in ('eyes_', 'mouth_')) and not c.name.startswith('Dot')]
        if any(x in ob.name for x in ('eyes_', 'mouth_')):
            objs = [ob] + list(ob.children_recursive)
        for o in objs:
            o.hide_render = True; o.keyframe_insert("hide_render", frame=0)
            o.hide_viewport = False
            for a, b in ranges:
                o.hide_render = False; o.keyframe_insert("hide_render", frame=a)
                o.hide_render = True; o.keyframe_insert("hide_render", frame=b + 1)
            if o.animation_data and o.animation_data.action:
                for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
                    for k in fc.keyframe_points:
                        k.interpolation = "CONSTANT"


def S(i):  # shot range
    return (START[i], START[i] + SHOTS[i] - 1)


# ---------------- palette ----------------
P = dict(skin="#D9A27E", tud="#9C8ADE", tud2="#7E6CC4", top="#7FC8B8", pants="#3E4A7A", blush="#E98A7E",
         sskin="#E8B48F", hair="#2A2238", card="#F28C6B", tee="#FFF6E8", jeans="#4F6FB0",
         fur="#E4572E", wall="#5C5A8C", floor="#6B4F4A", bed="#8C6A5A", sheet="#C9C3E8", blanket="#8F86C9", pillow="#F2EEF9")

# ---------------- set ----------------
mesh_prim("plane", "Floor", (0, 0, 0), (4, 4, 1), mat=toon("FloorM", P["floor"]), ol=0)
mesh_prim("plane", "BackWall", (0, 3, 2), (4, 2, 1), (math.radians(90), 0, 0), mat=toon("WallM", P["wall"]), ol=0)
mesh_prim("plane", "LeftWall", (-3, 0, 2), (4, 2, 1), (math.radians(90), 0, math.radians(90)), mat=toon("WallM", P["wall"]), ol=0)
mesh_prim("plane", "RightWallA", (3, 1.875, 2), (2.125, 2, 1), (math.radians(90), 0, math.radians(90)), mat=toon("WallM", P["wall"]), ol=0)
mesh_prim("plane", "RightWallB", (3, -2.625, 2), (1.375, 2, 1), (math.radians(90), 0, math.radians(90)), mat=toon("WallM", P["wall"]), ol=0)
mesh_prim("plane", "RightWallC", (3, -0.75, 3.05), (0.5, 0.95, 1), (math.radians(90), 0, math.radians(90)), mat=toon("WallM", P["wall"]), ol=0)
mesh_prim("cube", "DoorFrame", (3.0, -0.75, 2.13), (0.05, 0.56, 0.04), mat=toon("FrameM", "#3B3566"), ol=0.008)
# window on back wall
mesh_prim("cube", "WinFrame", (1.6, 2.97, 2.1), (0.62, 0.03, 0.72), mat=toon("FrameM", "#3B3566"), ol=0.01)
win = mesh_prim("plane", "WinGlass", (1.6, 2.93, 2.1), (0.55, 1, 0.65), (math.radians(90), 0, 0), mat=toon("WinM", "#4A63B8", emit=1.2), ol=0)
mesh_prim("cube", "WinBarV", (1.6, 2.92, 2.1), (0.025, 0.02, 0.65), mat=toon("FrameM", "#3B3566"), ol=0)
mesh_prim("cube", "WinBarH", (1.6, 2.92, 2.1), (0.55, 0.02, 0.025), mat=toon("FrameM", "#3B3566"), ol=0)
mesh_prim("sphere", "Moon", (1.85, 2.9, 2.45), (0.12, 0.02, 0.12), mat=toon("MoonM", "#F4F1D0", emit=2.0), ol=0)
# bed (head at -x)
mesh_prim("cube", "BedBase", (0.2, 1.9, 0.22), (1.35, 0.85, 0.22), mat=toon("BedM", P["bed"]), bevel=0.04)
mesh_prim("cube", "Headboard", (-1.2, 1.9, 0.75), (0.07, 0.9, 0.75), mat=toon("BedM", P["bed"]), bevel=0.05)
mesh_prim("cube", "Mattress", (0.2, 1.9, 0.52), (1.3, 0.82, 0.1), mat=toon("SheetM", P["sheet"]), bevel=0.06)
mesh_prim("cube", "Pillow", (-0.85, 1.9, 0.7), (0.22, 0.5, 0.09), mat=toon("PillowM", P["pillow"]), bevel=0.08)
blanket = mesh_prim("cube", "Blanket", (0.45, 1.9, 0.68), (0.95, 0.86, 0.13), mat=toon("BlanketM", P["blanket"]), bevel=0.45)
# nightstand + clock (left of bed head)
mesh_prim("cube", "Nightstand", (-1.75, 2.45, 0.32), (0.32, 0.3, 0.32), mat=toon("BedM", P["bed"]), bevel=0.03)
mesh_prim("cube", "ClockBox", (-1.75, 2.4, 0.76), (0.2, 0.08, 0.11), mat=toon("ClockM", "#141225"), bevel=0.02)
bpy.ops.object.text_add(location=(-1.75, 2.315, 0.725)); clk = bpy.context.active_object
clk.data.body = "2:47"; clk.data.align_x = "CENTER"; clk.data.size = 0.13; clk.rotation_euler = (math.radians(90), 0, 0)
clk.data.extrude = 0.002; clk.data.materials.append(toon("ClockRed", "#FF3030", emit=4.0))
# lamp
mesh_prim("cyl", "LampBase", (-1.65, 2.55, 0.68), (0.05, 0.05, 0.04), mat=toon("FrameM", "#3B3566"), ol=0.006)
lampshade = mesh_prim("cone", "LampShade", (-1.65, 2.55, 0.86), (0.13, 0.13, 0.1), mat=toon("ShadeOff", "#E8D9B0"), ol=0.006, r1=1, r2=0.6)
# door on right wall (hinge at y=-0.2)
door_h = empty("DoorHinge", (2.97, -0.25, 0))
door = mesh_prim("cube", "Door", (0, -0.5, 1.05), (0.04, 0.5, 1.05), mat=toon("DoorM", "#7A5A4E"), parent=door_h, bevel=0.02)
mesh_prim("sphere", "Knob", (-0.06, -0.88, 1.0), (0.04, 0.04, 0.04), mat=toon("KnobM", "#E2B33A", spec=0.4), parent=door_h, ol=0.004)
hall = mesh_prim("plane", "Hall", (3.15, -0.75, 1.05), (0.5, 1.05, 1), (math.radians(90), 0, math.radians(90)), mat=toon("HallM", "#FFD27A", emit=3.0), ol=0)

# ---------------- characters ----------------
def face_set(parent, kind, y=-0.5, z=1.25, prefix="", happy_mouth="smile"):
    """eyes for one expression; returns empty holding features"""
    g = empty(f"{prefix}eyes_{kind}", parent=parent)
    for sx in (-1, 1):
        x = 0.16 * sx
        if kind == "normal":
            mesh_prim("sphere", f"{prefix}eye{sx}", (x, y, z), (0.05, 0.02, 0.075), mat=INK, parent=g, ol=0)
            mesh_prim("sphere", f"{prefix}hl{sx}", (x + 0.018, y - 0.018, z + 0.03), (0.018, 0.01, 0.018), mat=toon("White", "#FFFFFF", emit=1.0), parent=g, ol=0)
        elif kind == "sleepy":
            arc(f"{prefix}sl{sx}", [(x - 0.07, y, z), (x, y - 0.01, z - 0.04), (x + 0.07, y, z)], g)
        elif kind == "happy":
            arc(f"{prefix}hp{sx}", [(x - 0.07, y, z - 0.02), (x, y - 0.01, z + 0.05), (x + 0.07, y, z - 0.02)], g)
        elif kind == "squeeze":
            arc(f"{prefix}sq{sx}", [(x + 0.06 * sx, y, z + 0.05), (x - 0.05 * sx, y - 0.01, z), (x + 0.06 * sx, y, z - 0.05)], g)
        elif kind == "wide":
            mesh_prim("sphere", f"{prefix}we{sx}", (x, y, z), (0.07, 0.02, 0.085), mat=toon("White", "#FFFFFF", emit=1.0), parent=g, ol=0.006)
            mesh_prim("sphere", f"{prefix}wp{sx}", (x, y - 0.02, z), (0.025, 0.01, 0.03), mat=INK, parent=g, ol=0)
    return g


def mouth_set(parent, kind, y=-0.5, z=1.07, prefix=""):
    g = empty(f"{prefix}mouth_{kind}", parent=parent)
    if kind == "smile":
        arc(f"{prefix}ms", [(-0.06, y, z + 0.02), (0, y - 0.01, z - 0.025), (0.06, y, z + 0.02)], g, 0.013)
    elif kind == "wavy":
        arc(f"{prefix}mw", [(-0.08, y, z), (-0.04, y - 0.01, z + 0.025), (0, y - 0.01, z), (0.04, y - 0.01, z + 0.025), (0.08, y, z)], g, 0.013)
    elif kind == "o":
        mesh_prim("sphere", f"{prefix}mo", (0, y, z), (0.035, 0.015, 0.045), mat=INK, parent=g, ol=0)
    elif kind == "big":
        mesh_prim("sphere", f"{prefix}mb", (0, y, z), (0.08, 0.015, 0.06), mat=INK, parent=g, ol=0)
        mesh_prim("sphere", f"{prefix}mt", (0, y - 0.006, z - 0.025), (0.045, 0.012, 0.025), mat=toon("Tongue", "#E36F6F", emit=1.0), parent=g, ol=0)
    return g


def make_aina():
    rig = empty("Aina")
    skin = toon("Skin", P["skin"]); tud = toon("Tudung", P["tud"])
    # legs, body
    for sx in (-1, 1):
        mesh_prim("cyl", f"Aleg{sx}", (0.14 * sx, 0, 0.2), (0.11, 0.11, 0.2), mat=toon("Pants", P["pants"]), parent=rig)
        mesh_prim("sphere", f"Afoot{sx}", (0.14 * sx, -0.05, 0.03), (0.13, 0.17, 0.07), mat=toon("Feet", "#F4F1EA"), parent=rig)
    mesh_prim("cone", "Abody", (0, 0, 0.62), (0.36, 0.3, 0.26), mat=toon("Top", P["top"]), parent=rig, r1=1, r2=0.78)
    arms = []
    for sx in (-1, 1):
        sh = empty(f"Ashoulder{sx}", (0.33 * sx, 0, 0.82), rig)
        mesh_prim("cyl", f"Aarm{sx}", (0, 0, -0.2), (0.075, 0.075, 0.2), mat=toon("Top2", "#5FAE9D"), parent=sh)
        mesh_prim("sphere", f"Ahand{sx}", (0, 0, -0.42), (0.08, 0.08, 0.08), mat=skin, parent=sh)
        sh.rotation_euler = (0, math.radians(12 * sx), 0)
        arms.append(sh)
    head = empty("Ahead", (0, 0, 0), rig)
    mesh_prim("cone", "Adrape", (0, 0.02, 0.98), (0.5, 0.45, 0.17), mat=tud, parent=head, r1=1, r2=0.6)
    mesh_prim("sphere", "Atud", (0, 0.04, 1.25), (0.52, 0.5, 0.52), mat=tud, parent=head)
    mesh_prim("sphere", "Aface", (0, -0.24, 1.18), (0.37, 0.26, 0.36), mat=skin, parent=head)
    mesh_prim("sphere", "Abrow", (0, -0.3, 1.43), (0.4, 0.22, 0.13), mat=tud, parent=head, ol=0)
    mesh_prim("sphere", "Abrooch", (0.26, -0.4, 0.92), (0.045, 0.02, 0.045), mat=toon("Gold", "#F2C14E", spec=0.4), parent=head, ol=0.004)
    for sx in (-1, 1):
        mesh_prim("sphere", f"Acheek{sx}", (0.22 * sx, -0.46, 1.12), (0.06, 0.015, 0.035), mat=toon("Blush", P["blush"], emit=1.0), parent=head, ol=0)
    ex = {k: face_set(head, k, y=-0.49, z=1.22, prefix="A") for k in ("normal", "sleepy", "happy", "squeeze")}
    mo = {k: mouth_set(head, k, y=-0.49, z=1.05, prefix="A") for k in ("smile", "wavy", "o")}
    return rig, head, arms, ex, mo


def make_sofea():
    rig = empty("Sofea")
    skin = toon("SSkin", P["sskin"]); hair = toon("Hair", P["hair"], shadow=0.7)
    for sx in (-1, 1):
        mesh_prim("cyl", f"Sleg{sx}", (0.14 * sx, 0, 0.2), (0.11, 0.11, 0.2), mat=toon("Jeans", P["jeans"]), parent=rig)
        mesh_prim("sphere", f"Sfoot{sx}", (0.14 * sx, -0.05, 0.03), (0.13, 0.17, 0.07), mat=toon("Feet", "#F4F1EA"), parent=rig)
    mesh_prim("cone", "Sbody", (0, 0, 0.62), (0.36, 0.3, 0.26), mat=toon("Card", P["card"]), parent=rig, r1=1, r2=0.78)
    mesh_prim("cube", "Stee", (0, -0.27, 0.66), (0.1, 0.03, 0.2), mat=toon("Tee", P["tee"]), parent=rig, ol=0)
    arms = []
    for sx in (-1, 1):
        sh = empty(f"Sshoulder{sx}", (0.33 * sx, 0, 0.82), rig)
        mesh_prim("cyl", f"Sarm{sx}", (0, 0, -0.2), (0.075, 0.075, 0.2), mat=toon("Card2", "#D86F4F"), parent=sh)
        mesh_prim("sphere", f"Shand{sx}", (0, 0, -0.42), (0.08, 0.08, 0.08), mat=skin, parent=sh)
        sh.rotation_euler = (0, math.radians(12 * sx), 0)
        arms.append(sh)
    head = empty("Shead", (0, 0, 0), rig)
    mesh_prim("sphere", "Shair", (0, 0.06, 1.24), (0.5, 0.48, 0.5), mat=hair, parent=head)
    mesh_prim("cyl", "Sbob", (0, 0.06, 1.05), (0.5, 0.47, 0.17), mat=hair, parent=head)
    mesh_prim("sphere", "Sface", (0, -0.2, 1.17), (0.38, 0.28, 0.37), mat=skin, parent=head)
    mesh_prim("sphere", "Sfringe", (0.05, -0.28, 1.42), (0.38, 0.2, 0.12), (0, math.radians(-8), 0), mat=hair, parent=head, ol=0)
    for sx in (-1, 1):
        mesh_prim("torus", f"Sglass{sx}", (0.16 * sx, -0.5, 1.21), (0.1, 0.1, 0.1), (math.radians(90), 0, 0), mat=INK, parent=head, ol=0, minor=0.12)
        mesh_prim("sphere", f"Scheek{sx}", (0.22 * sx, -0.45, 1.08), (0.06, 0.015, 0.035), mat=toon("Blush", P["blush"], emit=1.0), parent=head, ol=0)
    mesh_prim("cube", "Sbridge", (0, -0.51, 1.22), (0.05, 0.008, 0.008), mat=INK, parent=head, ol=0)
    ex = {k: face_set(head, k, y=-0.5, z=1.21, prefix="S") for k in ("normal", "wide", "happy")}
    mo = {k: mouth_set(head, k, y=-0.48, z=1.03, prefix="S") for k in ("smile", "o", "big")}
    return rig, head, arms, ex, mo


def make_gatal(name="Gatal"):
    rig = empty(name)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.3, location=(0, 0, 0.32))
    ob = bpy.context.active_object; ob.name = name + "Body"
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for v in bm.verts:
        k = 1.0 + (0.32 if random.random() < 0.35 else 0.0)
        v.co = Vector((0, 0, 0)) + (v.co) * k
    bm.to_mesh(ob.data); bm.free()
    ob.location = (0, 0, 0.32); ob.data.materials.append(toon("Fur", P["fur"], shadow=0.6)); ob.parent = rig
    outline(ob, 0.014)
    for sx in (-1, 1):
        mesh_prim("sphere", f"{name}eyeW{sx}", (0.11 * sx, -0.27, 0.4), (0.09, 0.04, 0.1), mat=toon("White", "#FFFFFF", emit=1.0), parent=rig, ol=0.008)
        mesh_prim("sphere", f"{name}pup{sx}", (0.1 * sx, -0.31, 0.39), (0.035, 0.015, 0.04), mat=INK, parent=rig, ol=0)
        mesh_prim("cube", f"{name}brow{sx}", (0.11 * sx, -0.3, 0.52), (0.08, 0.015, 0.018), (0, math.radians(-20 * sx), 0), mat=toon("FurD", "#8E2A14", emit=1.0), parent=rig, ol=0)
        mesh_prim("cyl", f"{name}leg{sx}", (0.1 * sx, 0, 0.05), (0.035, 0.035, 0.06), mat=toon("FurD2", "#B83A1E"), parent=rig, ol=0.006)
        sh = empty(f"{name}arm{sx}", (0.3 * sx, 0, 0.32), rig)
        mesh_prim("cyl", f"{name}armm{sx}", (0.08 * sx, 0, 0.0), (0.03, 0.03, 0.09), (0, math.radians(70 * sx), 0), mat=toon("FurD2", "#B83A1E"), parent=sh, ol=0.006)
    grin = mesh_prim("sphere", f"{name}grin", (0, -0.3, 0.23), (0.11, 0.02, 0.05), mat=INK, parent=rig, ol=0)
    for dx in (-0.05, 0.0, 0.05):
        mesh_prim("cone", f"{name}tooth{dx}", (dx, -0.322, 0.255), (0.018, 0.005, 0.025), (0, 0, math.radians(180)), mat=toon("White", "#FFFFFF", emit=1.0), parent=rig, ol=0, r1=1, r2=0)
    return rig


aina, ahead, aarms, aex, amo = make_aina()
sofea, shead, sarms, sex, smo = make_sofea()
gatal = make_gatal()

# glowing eyes (under blanket / under bed)
def glow_pair(name, loc, r=0.035, gap=0.12):
    g = empty(name, loc)
    for sx in (-1, 1):
        mesh_prim("sphere", f"{name}{sx}", (gap / 2 * sx, 0, 0), (r, r * 0.6, r * 0.8), mat=toon("RedGlow", "#FF2A2A", emit=2.0), parent=g, ol=0)
    return g


eyes_blanket = glow_pair("EyesBlanket", (0.95, 1.02, 0.7))
eyes_bed = glow_pair("EyesBed", (-0.1, 1.0, 0.12), 0.022, 0.08)
# under-blanket dark gap
gap = mesh_prim("cube", "BlanketGap", (0.95, 1.05, 0.7), (0.3, 0.02, 0.05), mat=toon("Dark", "#07061A", emit=1.0), ol=0)
bedgap = mesh_prim("cube", "BedGap", (-0.1, 1.04, 0.1), (0.45, 0.01, 0.06), mat=toon("Dark", "#07061A", emit=1.0), ol=0)

# Si Gatal wall shadow (flat silhouette on back wall)
def wall_shadow():
    me = bpy.data.meshes.new("GShadow"); bm = bmesh.new()
    n = 36; vs = []
    c = bm.verts.new((0, 0, 0))
    for i in range(n):
        a = 2 * math.pi * i / n; r = 1.0 if i % 2 == 0 else 0.78
        vs.append(bm.verts.new((r * math.cos(a), 0, r * math.sin(a))))
    for i in range(n):
        bm.faces.new((c, vs[i], vs[(i + 1) % n]))
    # claws
    for sx in (-1, 1):
        base = [bm.verts.new((0.85 * sx, 0, 0.35)), bm.verts.new((1.0 * sx, 0, 0.55)), bm.verts.new((1.55 * sx, 0, 1.25)), bm.verts.new((1.25 * sx, 0, 0.5))]
        bm.faces.new(base if sx > 0 else base[::-1])
    bm.to_mesh(me); ob = bpy.data.objects.new("GShadow", me); link(ob)
    ob.data.materials.append(toon("ShadowM", "#0A0818", emit=1.0))
    for sx in (-1, 1):
        mesh_prim("sphere", f"GShEye{sx}", (0.32 * sx, -0.02, 0.15), (0.11, 0.02, 0.09), mat=toon("RedGlow", "#FF2A2A", emit=2.0), parent=ob, ol=0)
    return ob


gshadow = wall_shadow()

# bottle (reuse toon bottle profile, simplified label as image)
def lathe(name, prof, seg=64):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in prof])
    for i in range(seg):
        A, B = rings[i], rings[(i + 1) % seg]
        for j in range(len(prof) - 1):
            bm.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); ob = bpy.data.objects.new(name, me); link(ob)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def make_bottle():
    rig = empty("Bottle")
    b = lathe("BotBody", [(0, 0), (0.34, 0), (0.40, 0.025), (0.425, 0.07), (0.43, 0.14), (0.43, 1.38), (0.425, 1.44), (0.405, 1.50), (0.37, 1.555), (0.32, 1.595), (0.27, 1.615), (0.25, 1.63), (0, 1.63)])
    b.data.materials.append(toon("BotY", "#F5C816", spec=0.3)); b.parent = rig; outline(b, 0.014)
    c = lathe("BotCap", [(0, 1.60), (0.258, 1.60), (0.262, 1.80), (0.278, 1.835), (0.282, 1.93), (0.27, 1.955), (0, 1.955)])
    c.data.materials.append(toon("BotB", "#2638B0", spec=0.3)); c.parent = rig; outline(c, 0.014)
    # label band
    me = bpy.data.meshes.new("BotLabel"); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    span = math.radians(302); st = -math.pi / 2 - span / 2; seg = 80; cols = []
    for i in range(seg + 1):
        a = st + span * i / seg
        cols.append((bm.verts.new((0.434 * math.cos(a), 0.434 * math.sin(a), 0.35)), bm.verts.new((0.434 * math.cos(a), 0.434 * math.sin(a), 1.30)), i / seg))
    for i in range(seg):
        (a0, a1, u0), (b0, b1, u1) = cols[i], cols[i + 1]
        fc = bm.faces.new((a0, b0, b1, a1))
        for lp, (u, v) in zip(fc.loops, [(u0, 0), (u1, 0), (u1, 1), (u0, 1)]):
            lp[uv].uv = (u, v)
    bm.to_mesh(me); lab = bpy.data.objects.new("BotLabel", me); link(lab, rig)
    for p in me.polygons:
        p.use_smooth = True
    if me.polygons[seg // 2].normal.y > 0:
        for p in me.polygons:
            p.flip()
    lab.data.materials.append(toon("BotLab", image=LABEL, shadow=0.7))
    return rig


bottle = make_bottle()

# scratch arm prop (shot 5)
from PIL import Image, ImageDraw
im = Image.new("RGB", (512, 256), (217, 162, 126)); dr = ImageDraw.Draw(im)
for x0 in (170, 210, 250, 330, 365):
    dr.line([(x0, 60), (x0 - 25, 200)], fill=(205, 60, 50), width=9)
for _ in range(14):
    x, y = random.randint(120, 420), random.randint(50, 210); dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(225, 95, 85))
im.save(os.path.join(tempfile.gettempdir(), "armtex.png"))
armprop = mesh_prim("cyl", "ArmProp", (0.3, 1.55, 0.84), (0.13, 0.13, 0.75), (0, math.radians(90), math.radians(-12)), mat=toon("ArmTex", image=os.path.join(tempfile.gettempdir(), "armtex.png")), ol=0.01)
bpy.context.view_layer.objects.active = armprop
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.cylinder_project(direction="ALIGN_TO_OBJECT", scale_to_bounds=True)
bpy.ops.object.mode_set(mode="OBJECT")
handprop = mesh_prim("sphere", "HandProp", (1.12, 1.38, 0.86), (0.15, 0.13, 0.12), mat=toon("Skin", P["skin"]))
sleeve = mesh_prim("cyl", "SleeveProp", (-0.35, 1.68, 0.84), (0.16, 0.16, 0.25), (0, math.radians(90), math.radians(-12)), mat=toon("Top", P["top"]))

# lotion blobs + foam (shot 7)
lotion = [mesh_prim("sphere", f"Lot{i}", (0, 0, 0), (0.05, 0.05, 0.05), mat=toon("Lotion", "#FFF8EA"), ol=0.006) for i in range(4)]
foam = [mesh_prim("sphere", f"Foam{i}", (0, 0, 0), (0.1, 0.1, 0.1), mat=toon("Foam", "#EAF6FB", spec=0.3), ol=0.008) for i in range(9)]
# red dots on Aina skin (shot 2)
dots = [mesh_prim("sphere", f"Dot{i}", (0, 0, 0), (0.025, 0.012, 0.025), mat=toon("DotR", "#FF4A3A", emit=1.5), parent=ahead, ol=0) for i in range(6)]

# ---------------- lights ----------------
def light(name, kind, loc, energy, color, size=1.0, shadow=True):
    l = bpy.data.lights.new(name, kind); l.energy = energy; l.color = lin(color)[:3]
    if kind == "AREA":
        l.size = size
    l.use_shadow = shadow
    ob = bpy.data.objects.new(name, l); ob.location = loc; link(ob)
    return ob


def aim(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


moon = light("MoonKey", "SUN", (0, 0, 5), 2.2, "#8FA8FF", shadow=False)
moon.rotation_euler = (math.radians(60), 0, math.radians(200))
fill = light("Fill", "SUN", (0, 0, 5), 0.6, "#6B5BD0", shadow=False)
fill.rotation_euler = (math.radians(50), 0, math.radians(-30))
red = light("RedRim", "POINT", (0.9, 0.5, 0.4), 0, "#FF3030", shadow=False)
warm = light("Warm", "POINT", (-1.65, 2.4, 1.0), 0, "#FFB060", shadow=False)
hallL = light("HallLight", "AREA", (2.7, -0.75, 1.3), 0, "#FFD28A", size=1.2, shadow=False)
aim(hallL, (0, -0.75, 1.0))

world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]; bg.inputs[0].default_value = lin("#0D0B1F"); bg.inputs[1].default_value = 1

# ---------------- cameras ----------------
cams = []
for i in range(8):
    c = bpy.data.objects.new(f"Cam{i+1}", bpy.data.cameras.new(f"Cam{i+1}")); link(c)
    c.data.lens = 35; c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 24
    t = empty(f"Tgt{i+1}")
    con = c.constraints.new("TRACK_TO"); con.target = t; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"
    cams.append((c, t))
    m = sc.timeline_markers.new(f"S{i+1}", frame=START[i]); m.camera = c


def key(ob, path, frame, value, interp="BEZIER"):
    setattr(ob, path, value) if not isinstance(value, tuple) else setattr(ob, path, value)
    ob.keyframe_insert(path, frame=frame)


def K(ob, frame, loc=None, rot=None, scl=None):
    if loc is not None:
        ob.location = loc; ob.keyframe_insert("location", frame=frame)
    if rot is not None:
        ob.rotation_euler = rot; ob.keyframe_insert("rotation_euler", frame=frame)
    if scl is not None:
        ob.scale = scl if isinstance(scl, tuple) else (scl, scl, scl); ob.keyframe_insert("scale", frame=frame)


def cam_move(i, p0, t0, p1, t1, lens=35, roll=0):
    c, t = cams[i]; a, b = S(i)
    c.data.lens = lens
    K(c, a, loc=p0); K(c, b, loc=p1); K(t, a, loc=t0); K(t, b, loc=t1)
    if roll:
        con = c.constraints[0]  # roll via up axis not possible; use child offset trick
        c.data.shift_x = 0
    return c


LYING = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_euler()
# lying: char +Z -> world -X (head to headboard), face -> up
HEADPOS = (-0.75, 1.9, 0.62)  # where the character's origin goes when lying (feet towards +x)


def lying_loc():
    return (0.6, 1.9, 0.85)


# ---------------- shot animation ----------------
LV = {}
def light_key(ob, frame, energy):
    ob.data.energy = energy; ob.data.keyframe_insert("energy", frame=frame)


def expr(ex, mo, frame, e, m):
    for k, g in ex.items():
        for o in [g] + list(g.children_recursive):
            o.hide_render = (k != e); o.keyframe_insert("hide_render", frame=frame)
    for k, g in mo.items():
        for o in [g] + list(g.children_recursive):
            o.hide_render = (k != m); o.keyframe_insert("hide_render", frame=frame)


# default lighting per shot
night = [(0, 2.2, 0.6), (1, 2.0, 0.5), (2, 1.6, 0.4), (3, 1.4, 0.4), (4, 1.8, 0.5), (5, 1.4, 0.4), (6, 1.8, 0.8), (7, 1.6, 1.0)]
for i, mk, fl in night:
    a, b = S(i)
    light_key(moon, a, mk); light_key(fill, a, fl)
    for L_ in (red, warm, hallL):
        light_key(L_, a, 0)

# Aina lying base (shots 1,2,3,5,7,8 hidden where not needed)
for i in (0, 1, 2, 7):
    a, b = S(i)
    K(aina, a, loc=lying_loc(), rot=tuple(LYING)); K(aina, b, loc=lying_loc(), rot=tuple(LYING))
    for sh in aarms:
        K(sh, a, rot=(0, math.radians(12 * (1 if sh.name.endswith("1") else -1)), 0))
THICK = dict(loc=(0.62, 1.9, 0.95), scl=(0.8, 0.86, 0.3))
FLAT = dict(loc=(0.45, 1.9, 0.68), scl=(0.95, 0.86, 0.13))
for i, st in [(0, THICK), (1, THICK), (2, THICK), (3, FLAT), (4, FLAT), (5, FLAT), (6, FLAT), (7, THICK)]:
    K(blanket, S(i)[0], **st)
# shot 1: wide dolly to clock
a, b = S(0)
cam_move(0, (2.6, -3.4, 2.3), (-0.5, 1.9, 0.8), (-0.9, 0.9, 1.05), (-1.75, 2.4, 0.76), lens=24)
# shot 2: close-up face, dots appear
a, b = S(1)
c2 = cams[1][0]; c2.constraints.remove(c2.constraints[0]); c2.data.lens = 40
def look(pos, tgt, up, roll):
    fw = (Vector(tgt) - Vector(pos)).normalized(); rt = fw.cross(Vector(up)).normalized(); u = rt.cross(fw)
    m = Matrix((rt, u, -fw)).transposed()
    return (m @ Matrix.Rotation(math.radians(roll), 3, "Z")).to_euler()
K(c2, a, loc=(-0.65, 1.45, 3.3), rot=tuple(look((-0.65, 1.45, 3.3), (-0.62, 1.9, 1.3), (-1, 0, 0), 12)))
K(c2, b, loc=(-0.65, 1.6, 2.6), rot=tuple(look((-0.65, 1.6, 2.6), (-0.62, 1.9, 1.3), (-1, 0, 0), 16)))
dpos = [(0.28, -0.44, 1.05), (0.2, -0.47, 0.97), (-0.27, -0.45, 1.0), (-0.18, -0.47, 0.95), (0.3, -0.36, 1.28), (-0.31, -0.38, 1.3)]
for j, (d, p) in enumerate(zip(dots, dpos)):
    K(d, a, loc=p, scl=0.0001); K(d, a + 15 + j * 10, loc=p, scl=0.0001); K(d, a + 22 + j * 10, loc=p, scl=(0.03, 0.012, 0.03))
# shot 3: low angle, eyes under blanket
a, b = S(2)
cam_move(2, (1.5, -0.2, 0.35), (0.9, 1.1, 0.6), (1.25, 0.15, 0.4), (0.95, 1.05, 0.6), lens=38)
K(eyes_blanket, a, scl=(1, 1, 0.0001)); K(eyes_blanket, a + 35, scl=(1, 1, 0.0001)); K(eyes_blanket, a + 45, scl=(1, 1, 1))
K(eyes_blanket, a + 70, scl=(1, 1, 1)); K(eyes_blanket, a + 73, scl=(1, 1, 0.1)); K(eyes_blanket, a + 76, scl=(1, 1, 1))
# shot 4: Aina sits up scratching, shadow on wall grows
a, b = S(3)
K(aina, a, loc=(-0.45, 1.75, 0.45), rot=(0, 0, 0))
light_key(red, a, 60); red.location = (0.5, 0.2, 1.2)
for k in range(0, 90, 6):
    s = 1 if (k // 6) % 2 == 0 else -1
    K(aarms[1], a + k, rot=(math.radians(-60), 0, math.radians(35 + 18 * s)))  # right arm scratching across
K(aarms[0], a, rot=(math.radians(-40), 0, math.radians(-30)))
K(ahead, a, rot=(0, 0, 0)); K(ahead, a + 45, rot=(0, math.radians(8), 0)); K(ahead, b, rot=(0, math.radians(-6), 0))
K(gshadow, a, loc=(0.6, 2.96, 1.7), scl=(0.5, 1, 0.5)); K(gshadow, b, loc=(0.4, 2.96, 1.9), scl=(1.15, 1, 1.15))
cam_move(3, (0.1, -1.6, 1.3), (-0.2, 2.0, 1.25), (0.05, -1.2, 1.25), (-0.2, 2.0, 1.3), lens=30)
# shot 5: arm insert with flicker
a, b = S(4)
cam_move(4, (0.35, 0.2, 2.1), (0.4, 1.5, 0.84), (0.3, 0.4, 1.95), (0.4, 1.5, 0.84), lens=40)
for k in range(0, 90, 4):
    on = random.random() > 0.3
    light_key(moon, a + k, 1.8 if on else 0.4)
for k in range(0, 90, 8):
    s = 1 if (k // 8) % 2 == 0 else -1
    K(handprop, a + k, loc=(0.75 + 0.12 * s, 1.4, 0.92))
# shot 6: door opens, Sofea
a, b = S(5)
K(door_h, a, rot=(0, 0, 0)); K(door_h, a + 6, rot=(0, 0, 0)); K(door_h, a + 20, rot=(0, 0, math.radians(-100))); K(door_h, b, rot=(0, 0, math.radians(-100)))
light_key(hallL, a + 6, 0); light_key(hallL, a + 18, 400)
light_key(moon, a + 30, 1.4); light_key(fill, a + 30, 0.4)
K(sofea, a, loc=(3.05, -0.75, 0)); K(sofea, a + 30, loc=(3.0, -0.75, 0)); K(sofea, a + 50, loc=(2.55, -0.75, 0))
K(sofea, a, rot=(0, 0, math.radians(-80))); K(sofea, b, rot=(0, 0, math.radians(-80)))
K(sarms[0], a, rot=(0, math.radians(-12), 0)); K(sarms[0], a + 50, rot=(math.radians(-80), 0, math.radians(10)))
# bottle in Sofea's right hand (sx=-1 is her right when facing -Y)
K(bottle, a, loc=(0, 0, -100), scl=0.16)
cam_move(5, (-1.2, -1.8, 1.25), (2.8, -0.75, 1.0), (-0.9, -1.6, 1.2), (2.6, -0.75, 1.0), lens=28)
# shot 7: Gatal on blanket, lotion, melt
a, b = S(6)
K(gatal, a, loc=(0.6, 1.5, 0.81), rot=(0, 0, math.radians(30)), scl=1.0)
K(gatal, a + 30, scl=(1.0, 1.0, 1.0)); K(gatal, a + 36, scl=(1.15, 1.15, 0.85)); K(gatal, a + 40, scl=(0.95, 0.95, 1.1))
K(gatal, a + 60, scl=(1.0, 1.0, 1.0)); K(gatal, a + 95, scl=(1.7, 1.7, 0.08))
K(bottle, a, loc=(0.25, 1.35, 1.9), rot=(0, math.radians(-150), 0), scl=0.35)
K(bottle, a + 25, loc=(0.35, 1.4, 1.45), rot=(0, math.radians(-135), 0), scl=0.35)
K(bottle, b, loc=(0.25, 1.35, 1.95), rot=(0, math.radians(-150), 0), scl=0.35)
for j, lb in enumerate(lotion):
    st_ = a + 26 + j * 6
    K(lb, a, loc=(0.42, 1.42, 1.3), scl=0.0001); K(lb, st_, loc=(0.42, 1.42, 1.3), scl=0.0001)
    K(lb, st_ + 1, loc=(0.42, 1.42, 1.3), scl=0.05); K(lb, st_ + 10, loc=(0.55 + 0.04 * j, 1.48, 1.0 - 0.02 * j), scl=0.06)
    K(lb, st_ + 20, scl=0.0001)
for j, fm in enumerate(foam):
    ang = j / 9 * 2 * math.pi
    p = (0.6 + 0.28 * math.cos(ang), 1.5 + 0.18 * math.sin(ang), 0.84 + 0.04 * (j % 3))
    K(fm, a, loc=p, scl=0.0001); K(fm, a + 60 + j * 3, loc=p, scl=0.0001); K(fm, a + 72 + j * 3, loc=p, scl=0.035 + 0.015 * (j % 3))
light_key(warm, a + 40, 0); light_key(warm, a + 90, 60)
light_key(moon, a + 40, 1.8); light_key(moon, a + 90, 1.0)
cam_move(6, (1.7, -0.4, 1.65), (0.5, 1.5, 1.05), (1.55, -0.2, 1.5), (0.55, 1.5, 0.95), lens=32)
# gatal eyes: panic = pupils shrink (scale) at ~a+30
gp = [o for o in gatal.children if "pup" in o.name]
for o in gp:
    K(o, a, scl=(0.035, 0.015, 0.04)); K(o, a + 28, scl=(0.035, 0.015, 0.04)); K(o, a + 32, scl=(0.018, 0.01, 0.02))
# shot 8: calm, warm, tail scare
a, b = S(7)
light_key(warm, a, 80); light_key(moon, a, 0.9); light_key(fill, a, 0.9)
cam_move(7, (1.0, -0.9, 1.7), (-0.4, 1.7, 0.75), (0.9, -0.7, 1.65), (-0.42, 1.7, 0.75), lens=26)
K(eyes_bed, a, scl=(1, 1, 0.0001)); K(eyes_bed, b - 26, scl=(1, 1, 0.0001)); K(eyes_bed, b - 20, scl=(1, 1, 1))
# shade off before shot 8
sh_on = bpy.data.objects["LampShade"]
# breathing
for k in range(0, 120, 30):
    K(blanket, a + k, loc=(0.62, 1.9, 0.95), scl=(0.8, 0.86, 0.3)); K(blanket, a + k + 15, loc=(0.62, 1.9, 0.955), scl=(0.8, 0.86, 0.31))

# ---------------- visibility per shot ----------------
ALL = (1, END_FRAME)
show_only(aina, [S(0), S(1), S(2), S(3), S(7)])
show_only(sofea, [S(5)])
show_only(gatal, [S(6)])
show_only(bottle, [(S(5)[0] + 45, S(5)[1]), S(6)])
show_only(eyes_blanket, [S(2)]); show_only(gap, [S(2)])
show_only(eyes_bed, [S(7)]); show_only(bedgap, [S(7)])
show_only(gshadow, [S(3)])
show_only(armprop, [S(4)]); show_only(handprop, [S(4)]); show_only(sleeve, [S(4)])
for d in dots:
    show_only(d, [S(1)])
for o in lotion + foam:
    show_only(o, [S(6)])

AT = [(S(0), "sleepy", "o"), (S(1), "sleepy", "o"), (S(2), "sleepy", "wavy"), (S(3), "squeeze", "wavy"), (S(7), "happy", "smile")]
s5a, s5b = S(5)
ST = [((s5a, s5a + 54), "wide", "o"), ((s5a + 55, s5b), "happy", "big")]
for table, ex, mo in [(AT, aex, amo), (ST, sex, smo)]:
    for k, g in ex.items():
        show_only(g, [r for r, e, m in table if e == k])
    for k, g in mo.items():
        show_only(g, [r for r, e, m in table if m == k])
apply_vis()
# lamp shade material swap: two objects simpler -> duplicate shade on
shade_on = mesh_prim("cone", "LampShadeOn", (-1.65, 2.55, 0.86), (0.13, 0.13, 0.1), mat=toon("ShadeOn2", "#FFE3A0", emit=2.5), ol=0.006, r1=1, r2=0.6)
lampshade.data.materials[0] = toon("ShadeOff")
VIS.clear(); show_only(shade_on, [S(6), S(7)]); show_only(lampshade, [S(0), S(1), S(2), S(3), S(4), S(5)]); apply_vis()

# Sofea holds bottle in shot 6: parent via child-of constraint to her right hand
hand = bpy.data.objects["Shand-1"]
con = bottle.constraints.new("CHILD_OF"); con.target = hand
con.use_scale_x = con.use_scale_y = con.use_scale_z = False
con.influence = 1.0; con.keyframe_insert("influence", frame=S(5)[0])
con.influence = 0.0; con.keyframe_insert("influence", frame=S(6)[0])
bpy.context.view_layer.update()
con.inverse_matrix = Matrix.Identity(4)
K(bottle, S(5)[0], loc=(0, -0.12, -0.6), rot=(math.radians(80), 0, 0), scl=0.22)
K(bottle, S(5)[1], loc=(0, -0.12, -0.6), rot=(math.radians(80), 0, 0), scl=0.22)

def fcurves_of(act):
    if hasattr(act, "fcurves") and len(getattr(act, "fcurves", [])):
        return list(act.fcurves)
    res = []
    for layer in getattr(act, "layers", []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                res += list(cb.fcurves)
    return res

ids = list(bpy.data.objects) + list(bpy.data.lights)
for idb in ids:
    ad = idb.animation_data
    if not ad or not ad.action:
        continue
    for fc in fcurves_of(ad.action):
        kps = [(k.co[0], k.co[1]) for k in fc.keyframe_points]
        for i in range(8):
            a, b = S(i)
            inside = [k for k in kps if a <= k[0] <= b]
            if inside and not any(abs(k[0] - b) < 0.01 for k in kps):
                last = max(inside, key=lambda k: k[0])
                fc.keyframe_points.insert(b, last[1])
        fc.update()
# ---- retime: stretch each shot to its final length (frames remapped linearly) ----
NEW_SHOTS = [int(x) for x in os.environ.get("SHOTS", "").split(",") if x] or SHOTS
NSTART = []
_f = 1
for n in NEW_SHOTS:
    NSTART.append(_f); _f += n
NEW_END = _f - 1

def remap(x):
    for i in range(8):
        a, b = START[i], START[i] + SHOTS[i]
        if x < b or i == 7:
            t = (x - a) / SHOTS[i]
            return NSTART[i] + t * NEW_SHOTS[i]
    return x

if NEW_SHOTS != SHOTS:
    for idb in list(bpy.data.objects) + list(bpy.data.lights):
        ad = idb.animation_data
        if not ad or not ad.action:
            continue
        for fc in fcurves_of(ad.action):
            for k in fc.keyframe_points:
                x0 = k.co[0]
                nx = remap(x0) if x0 >= 1 else x0
                d = nx - x0
                k.co[0] = nx; k.handle_left[0] += d; k.handle_right[0] += d
            fc.update()
    for m in sc.timeline_markers:
        m.frame = int(round(remap(m.frame)))
    END_FRAME = NEW_END
# set scene
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 8
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x, sc.render.resolution_y = RX, RY
sc.render.fps = 30
sc.frame_start, sc.frame_end, sc.frame_step = 1, END_FRAME, STEP
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = os.path.join(out, "f_")
if FR == "all":
    bpy.ops.render.render(animation=True)
elif FR == "save":
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "jangan-garu-247.blend"))
else:
    for fr in [int(x) for x in FR.split(",")]:
        sc.frame_set(fr)
        sc.render.filepath = os.path.join(out, f"t_{fr:04d}.png")
        bpy.ops.render.render(write_still=True)
print("DONE", END_FRAME)
