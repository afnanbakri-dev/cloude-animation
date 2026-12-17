# EP5 "Kau Ketua, Meng!" (promo Kem Khalifah Muda) storyboard stills: LOW-POLY, set Perkampungan Al-Hijrah (GLB),
# watak Raja & Ameng + 3 adik sepupu, penjaga zoo, kambing, pengunjung latar, kumpulan peserta KKM.
# Guna: python ep5lp.py -- --glb "<folder 3D MODEL GLB>" --out dir [--res 0.5] [--only s01,s02]
# Kalau fail GLB tiada, bangunan diganti kotak placeholder (untuk semak kamera sahaja).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', '..', 'ep4-anak-burung', 'lowpoly')
exec(open(os.path.join(LIB, 'base.py')).read())
exec(open(os.path.join(LIB, 'lp_people.py')).read())
exec(open(os.path.join(LIB, 'assets.py')).read())
import bpy, math, random
from mathutils import Vector
random.seed(5)
GLB = arg('--glb', '/mnt/user-data/uploads/3D MODEL GLB')
OUTD = os.path.abspath(arg('--out', '/tmp/ep5lp'))
MISSING = []

def import_glb(rel, loc=(0, 0, 0), rotz=0, s=1.0, ph=(8, 8, 5), col='#d9c7a3'):
    r = emp(loc, rot=(0, 0, rotz)); r.scale = (s,) * 3
    fp = os.path.join(GLB, rel)
    if not os.path.exists(fp):
        MISSING.append(rel)
        box(col, (0, 0, ph[2] / 2), ph, parent=r); box('#8a4a2a', (0, 0, ph[2] + 0.6), (ph[0] * 1.1, ph[1] * 1.1, 1.2), parent=r)
        return r
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=fp)
    for o in [o for o in bpy.data.objects if o not in before]:
        if o.parent is None: o.parent = r
    return r

HEADS = {}
def goat(name, loc, face=0, s=0.55, body='#efe6d8', leg='#cfc2ad', head_down=False):
    root = emp(loc, name=name, rot=(0, 0, face)); root.scale = (s,) * 3
    ico(body, (0, 0, 0.95), 0.5, scl=(1.25, 0.6, 0.6), parent=root)
    for x, y in ((0.42, 0.17), (0.42, -0.17), (-0.42, 0.17), (-0.42, -0.17)):
        cyl(leg, (x, y, 0.42), 0.07, 0.85, parent=root, v=6)
    hz = 1.05 if head_down else 1.5; hx = 0.95 if head_down else 0.8
    cyl(body, ((0.6 + hx) / 2, 0, (1.05 + hz) / 2 + 0.05), 0.13, 0.55, rot=(0, 60 if head_down else 30, 0), parent=root, v=6)
    hd = emp((hx, 0, hz), root)
    box(body, (0.12, 0, 0), (0.42, 0.24, 0.24), rot=(0, 15, 0), parent=hd)
    for sd in (-1, 1):
        ico('#1a110d', (0.16, 0.125 * sd, 0.05), 0.03, parent=hd)
        cyl('#b8ab94', (-0.02, 0.07 * sd, 0.2), 0.035, 0.28, rot=(0, -35, 0), parent=hd, r2=0.0, v=5)
        box(body, (-0.04, 0.17 * sd, 0.04), (0.06, 0.16, 0.05), rot=(0, 0, 25 * sd), parent=hd)
    box('#e8e0cf', (0.28, 0, -0.17), (0.05, 0.05, 0.12), parent=hd)   # janggut kambing
    cyl(body, (-0.66, 0, 1.15), 0.05, 0.25, rot=(0, -45, 0), parent=root, v=5)
    HEADS[name] = hd
    return root

def flag(loc, col='#1f7a3a', rotz=0, parent=None):
    r = emp(loc, parent, rot=(0, 0, rotz))
    cyl('#d8d0c0', (0, 0, 1.2), 0.025, 2.4, parent=r, v=6)
    box(col, (0.36, 0, 2.15), (0.7, 0.02, 0.45), parent=r); box('#f2c230', (0.36, -0.012, 2.15), (0.22, 0.01, 0.22), parent=r)
    return r

def label(text, loc, size=0.4, col='#ffffff', rotx=90, rotz=0, parent=None, emit=0.6):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object
    t.data.body = text; t.data.size = size; t.data.align_x = 'CENTER'; t.data.extrude = 0.01
    R(t, (rotx, 0, rotz)); t.data.materials.append(mat(col, emit=emit))
    if parent: t.parent = parent
    return t

# ---------------- SET: Perkampungan Al-Hijrah ----------------
lowground('#8fb35a', (0, 20, -0.02), 220, seg=30, amp=0.25, seed=2)
box('#d8c08a', (0.0, -12, 0.0), (2.6, 18, 0.03))
box('#d8c08a', (6, -12.5, 0.0), (22, 2.2, 0.03))
box('#d8c08a', (-8, 8, 0.0), (2.4, 26, 0.03), rot=(0, 0, -25))          # laluan ke masjid
ZOO = import_glb('fasiliti/11_Mini_Zoo.glb', (0, 0, 0), 0, ph=(10, 6, 3.5))
MASJID = import_glb('fasiliti/02_Masjid_Al_Hijrah.glb', (-17, 20, 0), 25, ph=(12, 12, 7), col='#f2ede0')
import_glb('fasiliti/04_Kafe_Kampong_Kito.glb', (17, 7, 0), -35, ph=(8, 6, 4))
import_glb('fasiliti/01_Pusat_Islam_Al_Hijrah.glb', (6, 32, 0), 0, ph=(14, 10, 6))
import_glb('fasiliti/04b_Taman_Duria.glb', (-20, -2, 0), 70, ph=(6, 6, 3))
import_glb('fasiliti/07_Mini_Court_Playground.glb', (14, -6, 0), -20, ph=(8, 6, 1.5), col='#4a8ac0')
for p in ((-11, -9), (-12, 3), (9, -4), (10, 2), (-4, 12), (4, 13), (-25, 12), (24, -2), (-14, -15), (12, -16), (-3, -20), (5, -22)):
    palm((p[0], p[1], 0), random.uniform(1.1, 1.5))
for p in ((-30, 30), (30, 25), (-40, 10), (40, 12), (-10, 45), (20, 50), (-28, -18), (30, -20), (-18, -30), (16, -32)):
    tree((p[0], p[1], 0), random.uniform(1.6, 2.4))
for p in ((-60, 120, 30), (10, 140, 40), (70, 120, 28)):
    cyl('#6f9a5a', p[:2] + (p[2] / 2,), 50, p[2], r2=0, v=7)

# kandang kambing (x -9..-5, y -6..-3)
PX0, PX1, PY0, PY1 = -9.2, -4.8, -6.2, -3.0
for x in [PX0 + i * 0.55 for i in range(9)]:
    for y in (PY0, PY1):
        box('#8a5a36', (x, y, 0.45), (0.08, 0.08, 0.9))
for y in [PY0 + i * 0.53 for i in range(7)]:
    for x in (PX0, PX1):
        box('#8a5a36', (x, y, 0.45), (0.08, 0.08, 0.9))
for z in (0.35, 0.75):
    for y in (PY0, PY1): box('#a8744a', ((PX0 + PX1) / 2, y, z), (PX1 - PX0, 0.05, 0.08))
    for x in (PX0, PX1): box('#a8744a', (x, (PY0 + PY1) / 2, z), (0.05, PY1 - PY0, 0.08))
box('#c9a45c', ((PX0 + PX1) / 2, (PY0 + PY1) / 2, 0.012), (PX1 - PX0, PY1 - PY0, 0.02))   # jerami
box('#6e4730', (PX0 + 0.6, PY1 + 0.15, 1.15), (0.08, 0.08, 0.5)); box('#e0761f', (PX0 + 0.6, PY1 + 0.12, 1.45), (1.0, 0.05, 0.4))  # papan
box('#6e4730', (PX0 + 0.8, PY0 + 0.6, 0.25), (1.0, 0.45, 0.3))     # bekas makanan
GOATS = [goat('g1', (-6.2, -4.4, 0), 200), goat('g2', (-7.6, -5.2, 0), 30, head_down=True),
         goat('g3', (-8.2, -3.8, 0), -60, body='#6b4a34', leg='#4e3524'), goat('g4', (-5.6, -5.6, 0), 120, s=0.45),
         goat('g5', (-7.0, -3.6, 0), 90, s=0.4, body='#f4efe6')]
STRAY = goat('g6', (-4.2, -6.8, 0), -30, body='#d9b98f', leg='#b8946a')   # kambing terlepas

# bangku tempat Ameng lepak
BX, BY = 0.6, -6.0
box('#6e4730', (BX, BY, 0.45), (1.8, 0.45, 0.06)); box('#6e4730', (BX, BY + 0.22, 0.75), (1.8, 0.06, 0.5))
for sx in (-0.8, 0.8): box('#4e3524', (BX + sx, BY, 0.22), (0.08, 0.4, 0.44))

RAJA = person('raja', loc=(2.2, -4.4, 0), face=0)
AMENG = person('ameng', loc=(BX, BY, 0), face=0, spec=dict(capdir=1))
PHONE = box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=AMENG['foreR'])
box('#5aa6b0', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=PHONE)

SK = ['#c48a5f', '#d6a07a', '#b47a52', '#e0b08a', '#a8704a']
def V(name, kind, loc, face, top, scale=1.0, **kw):
    spec = dict(kind=kind, skin=kw.pop('skin', random.choice(SK)), top=top, top2=kw.pop('top2', top), **kw)
    return person(name, loc=loc, face=face, spec=spec, scale=scale)
# adik-adik sepupu
AISYAH = V('aisyah', 'kurung', (0, 0, 0), 0, '#f2a0b8', 0.52, skirt='#f2a0b8', hat='tudung', hatc='#ffffff', skin='#d6a07a')
DANISH = V('danish', 'tshirt', (0, 0, 0), 0, '#f0c23a', 0.6, pants='#3a5a8a', shoe='#e04a3a', skin='#d39c74')
UMAR = V('umar', 'tshirt', (0, 0, 0), 0, '#e05a3a', 0.48, pants='#2b3f6b', skin='#c48a5f')
KIDS = [AISYAH, DANISH, UMAR]
KEEPER = V('penjaga', 'tshirt', (-6.8, -4.8, 0), 0, '#3f7a3a', pants='#4a3a2a', hat='cap', hatc='#2a4a2a', capdir=1)
STICK = cyl('#8a5a36', (0, -0.05, -0.55), 0.02, 1.2, parent=KEEPER['foreR'], v=5)
# pengunjung latar
CROWD = [
    V('ayah1', 'tshirt', (-2.6, -1.0, 0), 185, '#2b3f6b', pants='#8a7a5a'),
    V('anak1', 'tshirt', (-2.0, -1.0, 0), 175, '#7ac0e0', scale=0.6, pants='#3a5a8a'),
    V('ibu1', 'kurung', (1.6, -0.95, 0), 180, '#d98aa0', skirt='#d98aa0', hat='tudung', hatc='#f2e6d8'),
    V('anak2', 'kurung', (2.15, -1.0, 0), 190, '#8ac6d9', skirt='#8ac6d9', hat='tudung', hatc='#ffffff', scale=0.58),
    V('atuk', 'melayu', (5.8, -1.0, 0), 200, '#e8e4da', pants='#e8e4da', hat='kopiah', hatc='#ffffff', beard=True),
    V('cucu', 'tshirt', (6.3, -1.2, 0), 160, '#e05a3a', scale=0.55),
    V('suami', 'melayu', (-10.5, -1.6, 0), 140, '#3a6ea8', pants='#3a6ea8', hat='kopiah', hatc='#1d1d22'),
    V('isteri', 'kurung', (-11.1, -1.2, 0), 145, '#7a5aa8', skirt='#4a3a6a', hat='tudung', hatc='#3a2a5a'),
    V('pelawat1', 'tshirt', (15.5, 4.5, 0), 120, '#4a8a5a'),
    V('pelawat2', 'kurung', (16.4, 4.2, 0), 220, '#e0a040', skirt='#7a5a3a', hat='tudung', hatc='#b05a3a'),
]
def pose(p, loc=None, rotz=None, armL=(0, 0, 0), armR=(0, 0, 0), head=(0, 0, 0), foreL=-8, foreR=-8, hip=(0, 0, 0)):
    if loc is not None: p['root'].location = loc
    if rotz is not None: R(p['root'], (0, 0, rotz))
    R(p['armL'], armL); R(p['armR'], armR); R(p['head'], head); R(p['hip'], hip)
    R(p['foreL'], (foreL, 0, 0)); R(p['foreR'], (foreR, 0, 0))
pose(CROWD[1], armR=(-150, 0, 10), foreR=-10, head=(-12, 0, 0)); pose(CROWD[0], armL=(-20, 0, 0), foreL=-40)
pose(CROWD[3], armL=(-30, 0, 10), foreL=-20); pose(CROWD[4], armR=(-35, 0, 0), foreR=-60, head=(0, 0, -20))
pose(CROWD[5], armL=(-160, 0, -10), foreL=0); pose(CROWD[6], armL=(-15, 0, 0), foreL=-50)
for c_ in CROWD + KIDS + [KEEPER]: face(c_, 'smile')

# ---------------- SET CTA: padang program KKM depan Pusat Islam ----------------
_pre = set(bpy.data.objects)
CX, CY = 6.0, 21.0
lowground('#93b860', (CX, CY - 2, 0.0), 18, seg=10, amp=0.05, seed=9)
BAN = emp((CX, CY + 3.2, 0))
for sx in (-2.6, 2.6): cyl('#d8d0c0', (sx, 0, 1.4), 0.05, 2.8, parent=BAN, v=6)
box('#1f6a3a', (0, 0, 2.45), (5.4, 0.06, 0.95), parent=BAN); box('#f2c230', (0, -0.035, 2.45), (5.5, 0.02, 1.05), parent=BAN)
box('#1f6a3a', (0, -0.05, 2.45), (5.3, 0.02, 0.85), parent=BAN)
label('KEM KHALIFAH MUDA', (0, -0.08, 2.32), 0.42, '#ffd84a', parent=BAN)
USTAZ = V('ustaz', 'melayu', (CX - 0.2, CY + 1.6, 0), 180, '#1f6a3a', pants='#1f6a3a', hat='kopiah', hatc='#1d1d22', beard=True)
USTAZAH = V('ustazah', 'kurung', (CX + 2.4, CY + 1.2, 0), 200, '#1f6a3a', skirt='#1f6a3a', hat='tudung', hatc='#1f6a3a')
PESERTA = []
for i in range(8):
    girl = i % 3 == 2
    x = CX - 2.1 + (i % 4) * 1.15 + random.uniform(-0.1, 0.1); y = CY - 0.3 - (i // 4) * 1.2
    if girl:
        p = V(f'p{i}', 'kurung', (x, y, 0), 0, '#2f8a4a', random.uniform(0.7, 0.8), skirt='#2a4a3a', hat='tudung', hatc='#f2f2ea')
    else:
        p = V(f'p{i}', 'tshirt', (x, y, 0), 0, '#2f8a4a', random.uniform(0.7, 0.82), pants='#2b2b30', hat='kopiah' if i % 2 else None, hatc='#ffffff')
    face(p, 'happy'); PESERTA.append(p)
FLAG = flag((CX - 2.6, CY - 0.3, 0), parent=None)
CTA_OBJS = [o for o in bpy.data.objects if o not in _pre]

# ---------------- cahaya, kamera ----------------
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.data.angle = math.radians(3)
world = bpy.data.worlds.new('w'); scn.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']
def env(sky, sun_e, sun_col, sun_rot, amb=1.0):
    BG.inputs[0].default_value = hexc(sky); BG.inputs[1].default_value = amb
    SUN.data.energy = sun_e; SUN.data.color = hexc(sun_col)[:3]; R(SUN, sun_rot)
PAGI = ('#9fd2ee', 4.2, '#ffe6c4', (58, 6, 38), 0.95)
TGH = ('#a9d8f2', 4.6, '#fff2dc', (35, 4, 20), 1.0)
EMAS = ('#f6c08a', 4.0, '#ffc98a', (70, 0, 60), 0.85)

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
def H(p): return Vector(p['root'].location) + Vector((0, 0, 1.55 * p['root'].scale[0]))
OFF = (0, -60, -80)

def reset():
    env(*PAGI)
    pose(RAJA, OFF, 0); pose(AMENG, (BX - 0.3, BY - 0.35, 0), 0)
    pose(AISYAH, (BX + 0.5, BY - 0.55, 0), 20); pose(DANISH, (BX + 1.1, BY - 0.4, 0), -20); pose(UMAR, (BX - 1.0, BY - 0.5, 0), 30)
    pose(KEEPER, (-6.8, -4.8, 0), 160, armR=(-30, 0, 0), foreR=-30)
    for p in (RAJA, AMENG, *KIDS): face(p, 'smile'); mouth(p, 0)
    PHONE.scale = (0.085, 0.015, 0.16); place(STRAY, (-4.2, -6.8, 0))
    for o in CTA_OBJS: o.hide_render = False

def s01():  # establishing: crane turun ke zoo & kandang kambing
    reset(); pose(AMENG, (BX - 0.3, BY - 0.35, 0), 10, armR=(-70, 0, -10), foreR=-60, head=(15, 0, 0))
    shoot((-16, -28, 15), (-2, -3, 0.8), 30)
def s02():  # hook: Ameng main game, adik-adik keliling
    reset()
    pose(AMENG, (BX - 0.3, BY - 0.35, 0), 0, armR=(-75, 0, -15), foreR=-75, armL=(-60, 0, 25), foreL=-70, head=(14, 0, 0))
    face(AMENG, 'excited'); mouth(AMENG, 0.7)
    pose(AISYAH, None, 30, armR=(-40, 0, 0), foreR=-30, head=(-10, 0, -20)); face(AISYAH, 'curious')
    pose(DANISH, None, -50, armR=(-150, 0, 0), foreR=-10, head=(-10, 0, 0))
    shoot((BX + 0.2, BY - 4.2, 0.9), (BX + 0.1, BY - 0.4, 1.0), 26, focus=H(AMENG), f=2.8)
def s03():  # huru-hara: adik-adik bersepah, Ameng tak perasan
    reset()
    pose(AMENG, (BX - 0.3, BY - 0.35, 0), 0, armR=(-75, 0, -15), foreR=-75, armL=(-60, 0, 25), foreL=-70, head=(16, 0, 0))
    pose(UMAR, (-4.65, -5.4, 0.35), 90, armL=(-170, 0, 0), armR=(-160, 0, 0), foreL=0, foreR=0)       # panjat pagar kambing
    pose(DANISH, (6.5, -8.0, 0), -70, armL=(40, 0, 0), armR=(-50, 0, 0), hip=(0, -15, 0))          # lari ke taman permainan
    pose(AISYAH, (BX + 0.9, BY - 1.4, 0), 200, armL=(-120, 0, 30), armR=(-120, 0, -30), foreL=-90, foreR=-90, head=(10, 0, 0))
    face(AISYAH, 'guilty'); face(UMAR, 'excited'); face(DANISH, 'happy')
    place(STRAY, (-3.3, -7.6, 0), (0, 0, -60))
    shoot((BX + 5.5, BY - 9.5, 5.2), (BX - 1.8, BY + 0.2, 0.4), 22)
def s04():  # Raja masuk bawa Umar & Danish, OTS dari belakang Ameng
    reset()
    pose(AMENG, (BX - 0.3, BY - 0.35, 0), -10, armL=(-25, 0, 20), foreL=-40, armR=(-30, 0, 0), foreR=-30); face(AMENG, 'surprised')
    pose(RAJA, (BX - 0.9, BY - 2.9, 0), 170, armL=(-35, 0, -10), foreL=-20, armR=(-120, 0, -10), foreR=-20, head=(-5, 0, 0))
    face(RAJA, 'smile'); mouth(RAJA, 0.6)
    pose(UMAR, (BX - 1.35, BY - 3.0, 0), 175, armR=(-40, 0, 20), foreR=-10); face(UMAR, 'happy')
    pose(DANISH, (BX - 0.15, BY - 3.3, 0), 160, head=(0, 0, 15)); face(DANISH, 'guilty')
    pose(AISYAH, (BX + 0.4, BY - 1.0, 0), 200)
    shoot((BX + 0.35, BY + 1.0, 1.7), (BX - 0.9, BY - 2.9, 1.1), 30, focus=H(RAJA), f=2.4)
def s05():  # kad tajuk: kambing pandang kamera
    reset()
    bpy.context.view_layer.update(); hp = HEADS['g1'].matrix_world.translation.copy()
    pose(KEEPER, (-8.4, -3.6, 0), 120)
    shoot((hp.x - 0.75, hp.y - 0.95, hp.z - 0.1), (hp.x + 0.15, hp.y, hp.z - 0.05), 34, focus=hp, f=2.0)
def s06():  # hadis: Raja & Ameng di pagar kandang
    reset(); env(*TGH)
    pose(RAJA, (-4.2, -4.0, 0), 120, armR=(-80, 0, -20), foreR=-50, head=(0, 0, 10)); face(RAJA, 'sincere'); mouth(RAJA, 0.6)
    pose(AMENG, (-3.6, -5.3, 0), 60, armL=(-10, 0, 0), head=(0, 0, -15)); face(AMENG, 'curious')
    pose(UMAR, (-4.4, -6.2, 0), 100, armR=(-90, 0, 0), foreR=-10, head=(-15, 0, 0))
    shoot((-1.0, -8.2, 1.5), (-4.6, -4.4, 1.1), 28, focus=H(RAJA), f=3.5)
def s07():  # ra'in = penggembala: penjaga zoo pandu kambing yang terlepas
    reset(); env(*TGH)
    pose(KEEPER, (-3.6, -7.0, 0), 110, armR=(-60, 0, -20), foreR=-30, armL=(-40, 0, 20), foreL=-30, head=(-10, 0, 0))
    place(STRAY, (-4.4, -6.7, 0), (0, 0, 150))
    shoot((-3.0, -10.6, 0.5), (-4.3, -6.2, 1.0), 26, focus=(-4.2, -6.8, 0.8), f=2.8, roll=4)
def s08():  # montaj: ayah, ibu, atuk dengan anak cucu
    reset(); env(*TGH)
    pose(CROWD[4], None, -20, armR=(-60, 0, 0), foreR=-40, head=(-4, 0, 10))
    pose(CROWD[5], None, 20, armL=(-60, 0, 0), foreL=-30, head=(-15, 0, 0)); face(CROWD[5], 'happy')
    for o in CTA_OBJS: o.hide_render = True
    shoot((6.3, -4.2, 1.0), (6.0, -1.1, 1.0), 32, focus=(6.0, -1.1, 1.0), f=2.0)
def s09():  # Ameng sedar: push-in muka
    reset(); env(*TGH)
    pose(AMENG, (-3.6, -5.3, 0), 60, armL=(-20, 0, 10), foreL=-30, head=(8, 0, -10)); face(AMENG, 'guilty'); mouth(AMENG, 0.4)
    pose(RAJA, (-4.2, -4.0, 0), 120, armR=(-30, 0, 0), foreR=-60); face(RAJA, 'smile')
    shoot((-2.1, -6.4, 1.5), (-3.6, -5.3, 1.45), 45, focus=H(AMENG), f=1.8)
def s10():  # Ameng pimpin adik-adik ke masjid (tracking dari belakang)
    reset()
    pose(AMENG, (-7.8, 5.0, 0), 155, armL=(-15, 0, 0), armR=(-25, 0, 0));
    pose(UMAR, (-7.2, 4.7, 0), 155, armL=(-40, 0, 0)); pose(AISYAH, (-8.45, 5.15, 0), 155, armR=(-40, 0, 0))
    pose(DANISH, (-7.6, 5.9, 0), 160, armR=(-150, 0, 0), foreR=-10, head=(-10, 0, 0))
    pose(RAJA, (-5.9, 3.2, 0), 160); face(RAJA, 'happy')
    shoot((-6.3, 1.6, 1.45), (-9.6, 9.5, 1.9), 28, focus=(-7.8, 5.0, 1.0), f=4.0)
def s11():  # Raja pandang kamera (pivot ke promo)
    reset()
    pose(RAJA, (-7.4, 1.2, 0), 18, armR=(-95, 0, -10), foreR=-60, head=(0, 0, 0)); face(RAJA, 'happy'); mouth(RAJA, 0.6)
    pose(AMENG, (-8.4, 4.6, 0), 155); pose(UMAR, (-7.8, 4.3, 0), 155); pose(AISYAH, (-9.0, 4.75, 0), 155); pose(DANISH, (-8.2, 5.4, 0), 160)
    shoot((-6.7, -1.0, 1.55), (-7.4, 1.2, 1.5), 40, focus=H(RAJA), f=2.0)
def s12():  # CTA: peserta KKM berkumpulan, ustaz pimpin, bendera
    reset(); env(*PAGI)
    pose(USTAZ, None, 180, armR=(-130, 0, -20), foreR=-10); face(USTAZ, 'happy'); mouth(USTAZ, 0.6)
    pose(USTAZAH, None, 200, armL=(-60, 0, 0), foreL=-50)
    for i, p in enumerate(PESERTA):
        pose(p, None, random.uniform(-10, 10), armR=(-170, 0, 5) if i in (1, 4, 6) else (0, 0, 0), foreR=0)
    shoot((CX + 3.6, CY - 6.8, 2.8), (CX - 0.2, CY + 0.6, 1.0), 28)
def s13():  # penutup: drone tarik belakang, petang keemasan, semua lambai
    reset(); env(*EMAS)
    pose(RAJA, (CX - 1.2, CY - 3.0, 0), 0, armR=(-160, 0, 20), foreR=-5); face(RAJA, 'happy'); mouth(RAJA, 0.5)
    pose(AMENG, (CX + 0.3, CY - 3.0, 0), 0, armL=(-160, 0, -20), foreL=-5); face(AMENG, 'excited'); mouth(AMENG, 0.8)
    pose(AISYAH, (CX - 0.45, CY - 3.4, 0), 0, armR=(-160, 0, 0), foreR=0); pose(UMAR, (CX + 1.0, CY - 3.4, 0), 0, armL=(-160, 0, 0), foreL=0)
    pose(DANISH, (CX - 1.9, CY - 3.3, 0), 0, armR=(-160, 0, 0), foreR=0)
    for i, p in enumerate(PESERTA): pose(p, None, 0, armR=(-160, 0, 10), foreR=0)
    pose(USTAZ, None, 0, armR=(-150, 0, 10)); pose(USTAZAH, None, 0)
    shoot((CX + 0.5, CY - 13.0, 4.2), (CX, CY + 1.0, 1.6), 30)

SHOTS = dict(s01=s01, s02=s02, s03=s03, s04=s04, s05=s05, s06=s06, s07=s07, s08=s08, s09=s09, s10=s10, s11=s11, s12=s12, s13=s13)
scn.render.engine = 'BLENDER_EEVEE'
try: scn.eevee.taa_render_samples = int(arg('--samples', 32)); scn.eevee.use_shadows = True
except Exception: pass
scn.view_settings.view_transform = 'AgX'
try: scn.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
scn.render.image_settings.file_format = 'PNG'
os.makedirs(OUTD, exist_ok=True)
if MISSING: print('GLB MISSING (placeholder):', MISSING, flush=True)
only = arg('--only')
for k, fn in SHOTS.items():
    if only and k not in only.split(','): continue
    fn(); bpy.context.view_layer.update()
    scn.render.filepath = os.path.join(OUTD, f'{k}.png')
    bpy.ops.render.render(write_still=True)
    print('STILL', k, flush=True)
if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
print('STILLS OK')
