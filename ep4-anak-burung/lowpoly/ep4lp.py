# EP4 "Siapa Ambil Anak Burung Ni?" draf 5: LOW-POLY, set sebenar Perkampungan Al-Hijrah (GLB),
# pengunjung latar (ramai tapi tak sesak), kamera cinematic ikut cerita. Watak: Raja & Ameng.
# Guna: python ep4lp.py -- --glb "<folder 3D MODEL GLB>" --out dir [--res 0.5] [--only s01,s02]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'base.py')).read())
exec(open(os.path.join(HERE, 'lp_people.py')).read())
exec(open(os.path.join(HERE, 'assets.py')).read())
import bpy, math, random
from mathutils import Vector
random.seed(4)
GLB = arg('--glb', '/mnt/user-data/uploads/3D MODEL GLB')
OUTD = os.path.abspath(arg('--out', '/tmp/ep4lp'))

def import_glb(rel, loc=(0, 0, 0), rotz=0, s=1.0):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(GLB, rel))
    new = [o for o in bpy.data.objects if o not in before]
    r = emp(loc, rot=(0, 0, rotz)); r.scale = (s,) * 3
    for o in new:
        if o.parent is None: o.parent = r
    return r

# ---------------- SET A: Perkampungan Al-Hijrah (x=0) ----------------
lowground('#8fb35a', (0, 20, -0.02), 220, seg=30, amp=0.25, seed=2)
box('#d8c08a', (0.0, -12, 0.0), (2.6, 18, 0.03))                         # laluan ke zoo
box('#d8c08a', (6, -12.5, 0.0), (22, 2.2, 0.03))
ZOO = import_glb('fasiliti/11_Mini_Zoo.glb', (0, 0, 0), 0)
import_glb('fasiliti/02_Masjid_Al_Hijrah.glb', (-17, 20, 0), 25)
import_glb('fasiliti/04_Kafe_Kampong_Kito.glb', (17, 7, 0), -35)
import_glb('fasiliti/01_Pusat_Islam_Al_Hijrah.glb', (6, 32, 0), 0)
import_glb('fasiliti/04b_Taman_Duria.glb', (-20, -2, 0), 70)
import_glb('fasiliti/07_Mini_Court_Playground.glb', (14, -6, 0), -20)
for p in ((-8, -6), (-9, 4), (9, -4), (10, 2), (-4, 12), (4, 13), (-25, 12), (24, -2), (-12, -14), (12, -16)):
    palm((p[0], p[1], 0), random.uniform(1.1, 1.5))
for p in ((-30, 30), (30, 25), (-40, 10), (40, 12), (-10, 45), (20, 50), (-28, -18), (30, -20)):
    tree((p[0], p[1], 0), random.uniform(1.6, 2.4))
for p in ((-60, 120, 30), (10, 140, 40), (70, 120, 28)):
    cyl('#6f9a5a', p[:2] + (p[2] / 2,), 50, p[2], r2=0, v=7)
# pokok sarang (zon burung) di depan zoo
ZTREE = emp((4.6, -3.4, 0))
cyl('#6e4730', (0, 0, 1.0), 0.13, 2.0, parent=ZTREE, v=6, r2=0.09)
cyl('#6e4730', (-0.45, 0, 1.55), 0.05, 1.0, rot=(0, -70, 0), parent=ZTREE, v=5)
ico('#3f6b2c', (0, 0, 2.5), 0.95, scl=(1.1, 1, 0.9), parent=ZTREE)
ico('#4f8236', (0.5, -0.2, 2.2), 0.6, parent=ZTREE); ico('#3f6b2c', (-0.6, 0.2, 2.2), 0.55, parent=ZTREE)
ZNEST = nest((3.8, -3.4, 1.58)); ZNEST.scale = (0.8,) * 3
ZCH = [chick((3.76, -3.45, 1.66), -90), chick((3.86, -3.33, 1.66), -110)]
box('#8a5a36', (6.2, -2.6, 0.55), (0.1, 0.1, 1.1)); box('#e0761f', (6.2, -2.65, 1.2), (1.1, 0.06, 0.5))  # papan "zon burung"
box('#6e4730', (-2.5, -2.9, 0.45), (1.6, 0.1, 0.06)); box('#6e4730', (-2.5, -2.9, 0.25), (1.6, 0.4, 0.06))  # bangku

RAJA = person('raja', loc=(2.2, -4.4, 0), face=0)
AMENG = person('ameng', loc=(3.6, -4.0, 0), face=0, spec=dict(capdir=1))
PHONE = box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=AMENG['foreR'])
box('#5aa6b0', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=PHONE)
HCH = chick((0, -0.06, -0.33), 0, 0.85, parent=AMENG['foreL'])
MOM = bird('mom', (0, -40, -50), 0, 0.9, 'up')

# pengunjung latar: keluarga kecil di pagar zoo dan yang lalu-lalang
SK = ['#c48a5f', '#d6a07a', '#b47a52', '#e0b08a', '#a8704a']
def V(name, kind, loc, face, top, scale=1.0, **kw):
    spec = dict(kind=kind, skin=random.choice(SK), top=top, top2=kw.pop('top2', top), **kw)
    return person(name, loc=loc, face=face, spec=spec, scale=scale)
CROWD = [
    V('ayah1', 'tshirt', (-3.6, -1.0, 0), 185, '#2b3f6b', pants='#8a7a5a'),
    V('anak1', 'tshirt', (-3.0, -1.0, 0), 175, '#f0c23a', scale=0.6, pants='#3a5a8a', shoe='#e04a3a'),
    V('ibu1', 'kurung', (0.2, -0.95, 0), 180, '#d98aa0', skirt='#d98aa0', hat='tudung', hatc='#f2e6d8'),
    V('anak2', 'kurung', (0.75, -1.0, 0), 190, '#8ac6d9', skirt='#8ac6d9', hat='tudung', hatc='#ffffff', scale=0.58),
    V('atuk', 'melayu', (5.8, -1.0, 0), 200, '#e8e4da', pants='#e8e4da', hat='kopiah', hatc='#ffffff', beard=True),
    V('cucu', 'tshirt', (6.3, -1.2, 0), 160, '#e05a3a', scale=0.55),
    V('suami', 'melayu', (-6.0, -4.6, 0), 140, '#3a6ea8', pants='#3a6ea8', hat='kopiah', hatc='#1d1d22'),
    V('isteri', 'kurung', (-6.6, -4.2, 0), 145, '#7a5aa8', skirt='#4a3a6a', hat='tudung', hatc='#3a2a5a'),
    V('remaja', 'tshirt', (-1.4, -8.5, 0), 10, '#c0392b', pants='#2b2b30', hat='cap', hatc='#f0f0f0', capdir=-1),
    V('pelawat1', 'tshirt', (15.5, 4.5, 0), 120, '#4a8a5a'),
    V('pelawat2', 'kurung', (16.4, 4.2, 0), 220, '#e0a040', skirt='#7a5a3a', hat='tudung', hatc='#b05a3a'),
]
def pose(p, loc=None, rotz=None, armL=(0, 0, 0), armR=(0, 0, 0), head=(0, 0, 0), foreL=-8, foreR=-8, hip=(0, 0, 0)):
    if loc is not None: p['root'].location = loc
    if rotz is not None: R(p['root'], (0, 0, rotz))
    R(p['armL'], armL); R(p['armR'], armR); R(p['head'], head); R(p['hip'], hip)
    R(p['foreL'], (foreL, 0, 0)); R(p['foreR'], (foreR, 0, 0))
# pose orang ramai (tetap)
pose(CROWD[1], armR=(-150, 0, 10), foreR=-10, head=(-12, 0, 0))   # budak tunjuk kambing
pose(CROWD[0], armL=(-20, 0, 0), foreL=-40)
pose(CROWD[3], armL=(-30, 0, 10), foreL=-20, head=(-6, 0, 0))
pose(CROWD[4], armR=(-35, 0, 0), foreR=-60, head=(0, 0, -20))
pose(CROWD[5], armL=(-160, 0, -10), foreL=0)
pose(CROWD[6], armL=(-15, 0, 0), foreL=-50); pose(CROWD[7], armR=(-30, 0, 0), foreR=-40, head=(0, 0, 25))
pose(CROWD[8], armR=(-70, 0, -10), foreR=-70, head=(10, 0, 0))   # remaja main telefon
for c_ in CROWD: face(c_, 'smile')
box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=CROWD[8]['foreR'])

# ---------------- SET B & C: padang pasir (x=200) dan set gelap (x=600) ----------------
exec(open(os.path.join(HERE, 'desert.py')).read())

# ---------------- cahaya, kamera, render ----------------
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.data.angle = math.radians(3)
world = bpy.data.worlds.new('w'); scn.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']
def env(sky, sun_e, sun_col, sun_rot, amb=1.0):
    BG.inputs[0].default_value = hexc(sky); BG.inputs[1].default_value = amb
    SUN.data.energy = sun_e; SUN.data.color = hexc(sun_col)[:3]; R(SUN, sun_rot)
PAGI = ('#9fd2ee', 4.2, '#ffe6c4', (58, 6, 38), 0.95)     # pagi Al-Hijrah
EMAS = ('#f6c08a', 4.0, '#ffc98a', (70, 0, 60), 0.85)     # petang keemasan (CTA)
DUSK = ('#f0a46a', 3.0, '#ffb070', (70, 0, -150), 0.75)
DARK = ('#1e1411', 0.0, '#ffffff', (50, 0, 0), 0.04)

cd = bpy.data.cameras.new('cam'); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_end = 2000
CAM = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(CAM); scn.camera = CAM
def shoot(pos, target, lens=30, focus=None, f=2.8, roll=0):
    cd.lens = lens; CAM.location = pos
    q = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    q.rotate_axis('Z', math.radians(roll)); CAM.rotation_euler = q
    if focus is not None:
        cd.dof.use_dof = True; cd.dof.focus_distance = (Vector(focus) - Vector(pos)).length; cd.dof.aperture_fstop = f
    else:
        cd.dof.use_dof = False
def place(o, loc, rot=None, s=None):
    o.location = loc
    if rot is not None: R(o, rot)
    if s is not None: o.scale = (s,) * 3
def hide(objs):
    for o in objs: place(o, (o.location.x, -40, -50))
def wings(b, mode):
    a = {'open': 8, 'up': 55, 'fold': -70, 'down': -25}[mode]
    for w in [c for c in b.children if c.type == 'EMPTY']: R(w, (a * (1 if w.location.y > 0 else -1), 0, 0))
def H(p): return Vector(p['root'].location) + Vector((0, 0, 1.55 * p['root'].scale[0]))

def reset():
    env(*PAGI)
    pose(RAJA, (1.9, -4.6, 0), 35); pose(AMENG, (3.5, -4.1, 0), -30)
    face(RAJA, 'smile'); face(AMENG, 'smile'); mouth(RAJA, 0); mouth(AMENG, 0)
    place(ZCH[0], (3.76, -3.45, 1.66)); place(ZCH[1], (3.86, -3.33, 1.66)); HCH.scale = (0.85,) * 3
    hide([MOM]); PHONE.scale = (0.085, 0.015, 0.16)

def s01():  # establishing: crane turun ke zoo
    reset(); place(ZCH[0], (3.76, -3.45, 1.66)); hide([ZCH[1]])
    pose(AMENG, (3.5, -4.1, 0), 150, armR=(-60, 0, 0), foreR=-60)
    shoot((-14, -26, 14), (1.5, -1.5, 1.0), 30)
def s02():  # hook: Ameng selfie dengan anak burung, mak burung menjunam
    reset(); hide([ZCH[1]])
    pose(AMENG, (3.5, -4.1, 0), -10, armL=(-45, 0, 10), foreL=-70, armR=(-115, 0, -30), foreR=-50, head=(-8, 0, 12))
    face(AMENG, 'excited'); mouth(AMENG, 0.8); hide([RAJA['root']])
    place(MOM, (3.6, -4.3, 2.45), (0, -25, 160), 0.9); wings(MOM, 'up')
    shoot((2.35, -5.55, 1.35), (3.45, -4.1, 1.75), 28, focus=H(AMENG), f=2.0)
def s03():  # Raja masuk: over-the-shoulder dari belakang Ameng
    reset(); hide([ZCH[1]])
    pose(AMENG, (3.5, -4.1, 0), -62, armL=(30, 0, 0), foreL=-60, head=(0, 0, 0)); face(AMENG, 'surprised')
    pose(RAJA, (1.8, -5.0, 0), 118, armL=(-130, 0, -30), foreL=-10, head=(-14, 0, 0)); face(RAJA, 'smile'); mouth(RAJA, 0.6)
    place(MOM, (3.9, -3.6, 2.6), (0, 0, 120), 0.9); wings(MOM, 'open')
    shoot((4.49, -4.03, 1.78), (1.8, -5.0, 1.55), 35, focus=H(RAJA), f=2.2)
def s04():  # kad tajuk
    env(*DARK); shoot((DX + 0.9, -2.3, 1.5), (DX, 0, 0.75), 38, focus=(DX, 0, 0.7), f=2.0)
def s05():  # rombongan berhenti, cahaya menjauh
    env(*DUSK); hide([DMOM] + HANDS)
    DORB.location = (HX + 7, 9, 1.5); [c for c in DORB.children if c.type == 'LIGHT'][0].data.energy = 150
    shoot((HX - 4.5, -8.5, 1.0), (HX + 2.5, 8, 1.6), 24)
def s06():  # tangan sahabat ambil anak burung (makro, rack focus)
    env(*DUSK)
    place(DCH[0], (HX - 0.42, 1.4, 1.15)); place(DCH[1], (HX - 0.05, 1.05, 1.32), (0, 0, -60))
    place(HANDS[0], (HX + 0.02, 1.05, 1.26), (0, -70, -20)); hide([HANDS[1], DMOM])
    shoot((HX + 1.1, -0.6, 1.45), (HX - 0.25, 1.3, 1.2), 38, focus=(HX - 0.1, 1.1, 1.3), f=1.8)
def s07():  # mak burung pulang: worm's-eye ke langit
    env(*DUSK); hide(DCH + HANDS)
    place(DMOM, (HX - 0.3, 1.2, 2.3), (0, 15, -120), 1.3); wings(DMOM, 'up')
    shoot((HX + 0.2, 0.2, 0.6), (HX - 0.3, 1.3, 2.3), 22, focus=(HX - 0.3, 1.2, 2.3), f=2.0, roll=-8)
def s08():  # Ameng tersentak: push-in, rack focus dari mak burung ke Ameng
    reset(); hide([ZCH[1], RAJA['root']])
    pose(AMENG, (3.5, -4.1, 0), -5, armL=(-45, 0, 10), foreL=-75, head=(12, 0, -10)); face(AMENG, 'guilty')
    place(MOM, (5.0, -3.0, 1.25), (0, 0, 200), 0.9); wings(MOM, 'fold')
    box('#6e4730', (5.0, -3.0, 0.55), (0.08, 0.08, 1.1))
    shoot((2.9, -5.9, 1.55), (3.75, -3.9, 1.5), 40, focus=H(AMENG), f=1.8)
def s09():  # sabda: set gelap, cahaya
    env(*DARK); DORB.location = (HX + 9, -40, -50); shoot((DX + 20, -6, 2.0), (DX + 20, 0, 2.4), 35)
def s10():  # anak dipulangkan (top-down)
    env(*DUSK)
    place(DCH[0], (HX - 0.42, 1.4, 1.15)); place(DCH[1], (HX - 0.26, 1.52, 1.15))
    place(DMOM, (HX - 0.33, 1.48, 1.5), (0, 0, -100), 1.1); wings(DMOM, 'open')
    place(HANDS[0], (HX + 0.25, 1.05, 1.45), (0, -55, -30)); hide([HANDS[1]])
    shoot((HX + 0.6, 0.0, 3.4), (HX - 0.33, 1.45, 1.1), 36, focus=(HX - 0.35, 1.45, 1.15), f=2.4)
def s11():  # busut semut: crane turun
    env(*DUSK); hide([DMOM] + HANDS)
    shoot((HX - 6.8, -3.0, 1.2), (HX - 6, -1, 0.2), 28, focus=(HX - 6, -1, 0.2), f=2.0)
def s12():  # pengajaran: Ameng pulangkan anak burung, keluarga tengok
    reset()
    pose(AMENG, (3.85, -3.95, 0), -20, armL=(-95, 0, 5), foreL=-25, head=(-8, 0, 0)); face(AMENG, 'sincere')
    HCH.scale = (0, 0, 0); place(ZCH[1], (3.9, -3.5, 1.66))
    pose(RAJA, (3.2, -4.3, 0), -30, armL=(-75, 0, -20), foreL=-30, head=(0, 0, -10)); face(RAJA, 'happy'); mouth(RAJA, 0.3)
    place(MOM, (3.7, -3.2, 2.05), (0, 0, -110), 0.9); wings(MOM, 'open')
    shoot((1.4, -7.2, 1.3), (3.6, -3.7, 1.55), 35, focus=H(AMENG), f=2.8)
def s13():  # CTA: drone tarik ke belakang, petang keemasan
    reset(); env(*EMAS)
    pose(RAJA, (1.0, -6.5, 0), 0, armR=(-160, 0, 20), foreR=-5); face(RAJA, 'happy'); mouth(RAJA, 0.5)
    pose(AMENG, (2.4, -6.5, 0), 0, armL=(-160, 0, -20), foreL=-5); face(AMENG, 'excited'); mouth(AMENG, 0.8)
    HCH.scale = (0, 0, 0)
    shoot((1.7, -14.5, 3.4), (1.7, -2, 2.2), 30)

SHOTS = dict(s01=s01, s02=s02, s03=s03, s04=s04, s05=s05, s06=s06, s07=s07, s08=s08, s09=s09, s10=s10, s11=s11, s12=s12, s13=s13)
scn.render.engine = 'BLENDER_EEVEE'
try: scn.eevee.taa_render_samples = int(arg('--samples', 32)); scn.eevee.use_shadows = True
except Exception: pass
scn.view_settings.view_transform = 'AgX'
try: scn.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
scn.render.image_settings.file_format = 'PNG'
os.makedirs(OUTD, exist_ok=True)
only = arg('--only')
for k, fn in SHOTS.items():
    if only and k not in only.split(','): continue
    fn(); bpy.context.view_layer.update()
    scn.render.filepath = os.path.join(OUTD, f'{k}.png')
    bpy.ops.render.render(write_still=True)
    print('STILL', k, flush=True)
if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
print('STILLS OK')
