"""Toon ClearLab bottle in Blender (EEVEE). Usage: python bottle3d.py <still|anim> <outdir>"""
import tempfile
import bpy, bmesh, math, sys, os
ARGV = [sys.argv[0]] + (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:])

mode, out = ARGV[1], ARGV[2]
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = os.path.join(HERE, "label.png")  # jana dengan: python label.py
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1,)


def lathe(name, prof, seg=96):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in prof])
    for i in range(seg):
        A, B = rings[i], rings[(i + 1) % seg]
        for j in range(len(prof) - 1):
            bm.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def label_band(r=0.434, z0=0.35, z1=1.30, deg=302, seg=120):
    me = bpy.data.meshes.new("Label")
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new()
    span = math.radians(deg)
    start = -math.pi / 2 - span / 2  # centred on -Y (camera side)
    cols = []
    for i in range(seg + 1):
        a = start + span * i / seg
        cols.append((bm.verts.new((r * math.cos(a), r * math.sin(a), z0)), bm.verts.new((r * math.cos(a), r * math.sin(a), z1)), i / seg))
    for i in range(seg):
        (a0, a1, u0), (b0, b1, u1) = cols[i], cols[i + 1]
        f = bm.faces.new((a0, b0, b1, a1))
        for loop, (u, v) in zip(f.loops, [(u0, 0), (u1, 0), (u1, 1), (u0, 1)]):
            loop[uv].uv = (u, v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    ob = bpy.data.objects.new("Label", me)
    sc.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    # make normals face outward
    if me.polygons[seg // 2].normal.y > 0:
        bpy.context.view_layer.objects.active = ob
        for p in me.polygons:
            p.flip()
    return ob


def toon(name, color=None, image=None, shadow=0.62, spec=0.35):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    outp = N("ShaderNodeOutputMaterial")
    diff = N("ShaderNodeBsdfDiffuse")
    s2r = N("ShaderNodeShaderToRGB")
    ramp = N("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = (shadow, shadow, shadow * 1.05, 1)
    ramp.color_ramp.elements[1].position = 0.32
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    gl = N("ShaderNodeBsdfGlossy")
    gl.inputs["Roughness"].default_value = 0.25
    s2r2 = N("ShaderNodeShaderToRGB")
    ramp2 = N("ShaderNodeValToRGB")
    ramp2.color_ramp.interpolation = "CONSTANT"
    ramp2.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp2.color_ramp.elements[1].position = 0.55
    ramp2.color_ramp.elements[1].color = (spec, spec, spec, 1)
    mul = N("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1
    add = N("ShaderNodeMix"); add.data_type = "RGBA"; add.blend_type = "ADD"; add.inputs[0].default_value = 1
    em = N("ShaderNodeEmission")
    L = nt.links.new
    L(diff.outputs[0], s2r.inputs[0]); L(s2r.outputs[0], ramp.inputs[0])
    L(gl.outputs[0], s2r2.inputs[0]); L(s2r2.outputs[0], ramp2.inputs[0])
    L(ramp.outputs[0], mul.inputs[6])
    if image:
        tex = N("ShaderNodeTexImage"); tex.image = bpy.data.images.load(image)
        L(tex.outputs[0], mul.inputs[7])
    else:
        mul.inputs[7].default_value = lin(color)
    L(mul.outputs[2], add.inputs[6]); L(ramp2.outputs[0], add.inputs[7])
    L(add.outputs[2], em.inputs[0]); L(em.outputs[0], outp.inputs[0])
    return m


outline = bpy.data.materials.new("Outline")
outline.use_nodes = True
outline.use_backface_culling = True
e = outline.node_tree.nodes["Principled BSDF"]
outline.node_tree.nodes.remove(e)
em = outline.node_tree.nodes.new("ShaderNodeEmission")
em.inputs[0].default_value = lin("#2B2140")
outline.node_tree.links.new(em.outputs[0], outline.node_tree.nodes["Material Output"].inputs[0])


def add_outline(ob, t=0.014):
    ob.data.materials.append(outline)
    mod = ob.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = t
    mod.offset = 1
    mod.use_flip_normals = True
    mod.material_offset = 1


body = lathe("Body", [(0, 0), (0.34, 0), (0.40, 0.025), (0.425, 0.07), (0.43, 0.14), (0.43, 1.38), (0.425, 1.44),
                      (0.405, 1.50), (0.37, 1.555), (0.32, 1.595), (0.27, 1.615), (0.25, 1.63), (0, 1.63)])
body.data.materials.append(toon("Yellow", "#F5C816"))
add_outline(body)
cap = lathe("Cap", [(0, 1.60), (0.258, 1.60), (0.262, 1.80), (0.278, 1.835), (0.282, 1.93), (0.27, 1.955), (0, 1.955)])
cap.data.materials.append(toon("Blue", "#2638B0", shadow=0.55))
add_outline(cap)
lab = label_band()
lab.data.materials.append(toon("Label", image=LABEL, shadow=0.7, spec=0.0))
add_outline(lab, 0.006)

rig = bpy.data.objects.new("Rig", None)
sc.collection.objects.link(rig)
for o in (body, cap, lab):
    o.parent = rig

# camera + light
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
sc.collection.objects.link(cam)
cam.data.lens = 85
cam.location = (0, -9.0, 1.05)
cam.rotation_euler = (math.radians(89.5), 0, 0)
sc.camera = cam
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sc.collection.objects.link(sun)
sun.location = (-4, -6, 6)
tgt = bpy.data.objects.new("Tgt", None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 0.9)
tc = sun.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
sun.data.energy = 3
sun.data.use_shadow = False

world = bpy.data.worlds.new("W"); sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.05, 0.08, 1)

sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"

if mode == "blend":
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "clearlab-toon.blend"))
elif mode == "still":
    for nm, rot in [("depan", 0), ("tiga-suku", -40)]:
        rig.rotation_euler = (0, 0, math.radians(rot))
        sc.render.filepath = os.path.join(out, f"clearlab-toon-{nm}.png")
        bpy.ops.render.render(write_still=True)
else:
    # 2s loop: full spin with a little squash-and-stretch hop
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, 60
    for f in range(1, 61):
        t = (f - 1) / 60
        rig.rotation_euler = (0, 0, -2 * math.pi * t)
        hop = math.sin(math.pi * ((t * 2) % 1))
        rig.location = (0, 0, 0.18 * hop)
        sq = 1 + 0.06 * math.cos(2 * math.pi * t * 2)
        rig.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        rig.keyframe_insert("rotation_euler", frame=f)
        rig.keyframe_insert("location", frame=f)
        rig.keyframe_insert("scale", frame=f)
    sc.render.resolution_x, sc.render.resolution_y = int(ARGV[3]) if len(ARGV) > 3 else 540, int(ARGV[4]) if len(ARGV) > 4 else 960
    sc.render.filepath = os.path.join(out, "f_")
    bpy.ops.render.render(animation=True)
print("DONE")
