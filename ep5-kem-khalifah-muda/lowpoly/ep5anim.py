# EP5 "Cuti Sekolah, Anak Asyik Main Phone?" (promo Kem Khalifah Muda) - ANIMASI PENUH low-poly.
# Format masalah -> penyelesaian. Set Al-Hijrah (GLB) + KKM datang dari ep5lp.py; skrip ni tambah rumah (ruang tamu,
# bilik tidur), surau, laluan hutan, watak Danish (12 thn), Danish baju melayu, Mak; dan gerakkan semua ikut timing.json.
# Guna:
#   blender -b -P ep5anim.py -- --glb "<folder 3D MODEL GLB>" --timing timing.json --render <folder frames>
#           [--res 1.0] [--samples 32] [--frames a-b] [--stills 1,40,300]
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
GLB_OBJS = []
_src = open(os.path.join(HERE, 'ep5lp.py'), encoding='utf-8').read().split('SHOTS = dict')[0]
_src = _src.replace("    for o in [o for o in bpy.data.objects if o not in before]:\n        if o.parent is None: o.parent = r",
                    "    _new = [o for o in bpy.data.objects if o not in before]; GLB_OBJS.extend(_new)\n    for o in _new:\n        if o.parent is None: o.parent = r")
exec(_src)
import bpy
from mathutils import Vector

T = json.load(open(arg('--timing', os.path.join(HERE, 'timing.json')), encoding='utf-8'))
FPS = T['fps']; scn.render.fps = FPS
NF = int(round(T['total'] * FPS)); scn.frame_start, scn.frame_end = 1, NF
SCENES = T['scenes']

# ======================= SET TAMBAHAN =======================
# ---- rumah: ruang tamu (LX) ----
LX = 300.0
box('#b8875a', (LX, 0, -0.01), (9.2, 7.2, 0.02))
box('#d9c19a', (LX - 0.4, 0.6, 0.004), (3.4, 2.2, 0.01))                       # permaidani
box('#efe3c8', (LX, 3.55, 1.5), (9.2, 0.1, 3.0))                                 # dinding belakang
box('#e8d8b8', (LX - 4.55, 0, 1.5), (0.1, 7.2, 3.0))                             # dinding kiri
box('#e8d8b8', (LX + 4.55, -1.5, 1.5), (0.1, 4.0, 3.0)); box('#e8d8b8', (LX + 4.55, 2.6, 1.5), (0.1, 1.9, 3.0))
box('#e8d8b8', (LX + 4.55, 1.05, 2.6), (0.1, 1.2, 0.8))                          # atas pintu
DOOR = emp((LX + 4.55, 0.48, 0)); box('#8a5a36', (0, 0.55, 1.1), (0.06, 1.1, 2.2), parent=DOOR)
ico('#d4a53a', (-0.05, 0.95, 1.05), 0.04, parent=DOOR)
box('#7a4c2c', (LX + 4.52, 1.05, 0.06), (0.14, 1.3, 0.1))
# sofa
box('#5b7fa6', (LX - 0.5, 1.9, 0.25), (2.8, 0.95, 0.45)); box('#4e6f93', (LX - 0.5, 2.38, 0.65), (2.8, 0.25, 0.95))
for sx in (-1.5, 1.5): box('#4e6f93', (LX - 0.5 + sx, 1.9, 0.42), (0.25, 0.95, 0.75))
box('#e6c27a', (LX - 1.6, 2.1, 0.6), (0.45, 0.2, 0.35), rot=(0, 0, 10))         # bantal
box('#8a5a36', (LX - 0.3, 0.4, 0.22), (1.3, 0.7, 0.06)); [box('#6e4730', (LX - 0.3 + a, 0.4 + b, 0.1), (0.06, 0.06, 0.2)) for a in (-0.55, 0.55) for b in (-0.28, 0.28)]
box('#c84a3a', (LX - 0.1, 0.35, 0.3), (0.25, 0.18, 0.1))                        # bekas snek
# tingkap, jam, almari TV, lampu, pokok
WIN = box('#2a3550', (LX + 1.9, 3.48, 1.75), (1.6, 0.04, 1.1))
box('#f3efe6', (LX + 1.9, 3.46, 1.75), (1.7, 0.03, 0.08)); box('#f3efe6', (LX + 1.9, 3.46, 1.75), (0.08, 0.03, 1.2))
cyl('#ffffff', (LX - 2.4, 3.47, 2.2), 0.28, 0.05, rot=(90, 0, 0), v=16); cyl('#2b2b2b', (LX - 2.4, 3.44, 2.2), 0.3, 0.02, rot=(90, 0, 0), v=16)
box('#2b2b2b', (LX - 2.4, 3.42, 2.27), (0.02, 0.01, 0.16)); box('#2b2b2b', (LX - 2.34, 3.42, 2.2), (0.12, 0.01, 0.02))
box('#6e4730', (LX + 2.6, 3.1, 0.3), (1.8, 0.5, 0.6)); box('#1a1a1e', (LX + 2.6, 3.2, 1.05), (1.4, 0.06, 0.8))
cyl('#3a3a3a', (LX - 3.6, 2.8, 0.75), 0.03, 1.5, v=6); LSH = cyl('#f2d9a6', (LX - 3.6, 2.8, 1.6), 0.25, 0.3, r2=0.15, v=8, emit=0.5)
bpy.ops.object.light_add(type='POINT', location=(LX - 3.6, 2.6, 1.45)); LAMP = bpy.context.object; LAMP.data.energy = 60; LAMP.data.color = (1, 0.8, 0.55)
cyl('#a8744a', (LX + 3.9, 2.9, 0.25), 0.22, 0.5, v=8); ico('#3f7a33', (LX + 3.9, 2.9, 0.9), 0.45)
bpy.ops.object.light_add(type='POINT', location=(LX, 0, 2.8)); ROOML = bpy.context.object; ROOML.data.energy = 0; ROOML.data.color = (1, 0.95, 0.85)
# bakul kain
BAKUL = emp((LX + 60, 0, 0))
cyl('#e9d3a8', (0, 0, 0.15), 0.3, 0.3, r2=0.25, v=10, parent=BAKUL)
for i, c_ in enumerate(('#e05a3a', '#5aa6b0', '#f0c23a', '#ffffff')): ico(c_, (0.12 * math.cos(i * 1.6), 0.12 * math.sin(i * 1.6), 0.3), 0.13, scl=(1, 1, 0.5), parent=BAKUL)

# ---- bilik tidur (RX) ----
RX = 330.0
box('#b8875a', (RX, 0, -0.01), (7, 6, 0.02))
box('#dfe9f2', (RX, 3.0, 1.5), (7, 0.1, 3.0)); box('#d6e2ec', (RX - 3.5, 0, 1.5), (0.1, 6, 3.0)); box('#d6e2ec', (RX + 3.5, 0, 1.5), (0.1, 6, 3.0))
box('#d7ecff', (RX + 1.6, 2.94, 1.8), (1.4, 0.04, 1.0), emit=0.6)
box('#f3efe6', (RX + 1.6, 2.92, 1.8), (1.5, 0.03, 0.07)); box('#f3efe6', (RX + 1.6, 2.92, 1.8), (0.07, 0.03, 1.1))
cyl('#ffffff', (RX - 1.8, 2.93, 2.1), 0.25, 0.05, rot=(90, 0, 0), v=16); cyl('#2b2b2b', (RX - 1.8, 2.9, 2.1), 0.27, 0.02, rot=(90, 0, 0), v=16)
box('#2b2b2b', (RX - 1.8, 2.88, 2.17), (0.02, 0.01, 0.14)); box('#2b2b2b', (RX - 1.74, 2.88, 2.1), (0.1, 0.01, 0.02))
BEDX, BEDY = RX - 0.3, 1.4
box('#8a5a36', (BEDX, BEDY, 0.2), (2.3, 1.3, 0.4)); box('#f2f0ea', (BEDX, BEDY, 0.45), (2.2, 1.2, 0.12))
box('#8a5a36', (BEDX + 1.15, BEDY, 0.6), (0.1, 1.3, 1.2))
box('#ffffff', (BEDX + 0.8, BEDY, 0.56), (0.45, 0.8, 0.14))
BLANKET = box('#e0a0a8', (BEDX - 0.3, BEDY, 0.62), (1.6, 1.25, 0.18))
LUMP = ico('#e0a0a8', (BEDX - 0.35, BEDY, 0.8), 0.5, scl=(1.3, 0.95, 0.5))
box('#6e4730', (RX + 2.3, 2.3, 0.35), (0.8, 0.6, 0.7)); box('#f0c23a', (RX + 2.3, 2.3, 0.75), (0.3, 0.2, 0.1))
bpy.ops.object.light_add(type='AREA', location=(RX + 1.6, 2.3, 1.9)); WINL = bpy.context.object; WINL.data.energy = 250; WINL.data.size = 1.5
R(WINL, (-90, 0, 0)); WINL.data.color = (1, 0.92, 0.8)

# ---- surau (SX) ----
SX = 360.0
box('#2f7f5a', (SX, 0, -0.01), (9, 9, 0.02))
for i in range(6): box('#3f9a6e', (SX, -3.4 + i * 1.3, 0.003), (9, 0.08, 0.01))
box('#f6f1e4', (SX, 4.0, 2.0), (9, 0.1, 4.0)); box('#efe8d8', (SX - 4.5, 0, 2.0), (0.1, 9, 4.0)); box('#efe8d8', (SX + 4.5, 0, 2.0), (0.1, 9, 4.0))
box('#d8c89c', (SX, 3.93, 1.3), (1.4, 0.06, 2.6)); cyl('#d8c89c', (SX, 3.93, 2.6), 0.7, 0.06, rot=(90, 0, 0), v=16)
box('#b89a5a', (SX, 3.9, 1.3), (1.1, 0.06, 2.4)); cyl('#b89a5a', (SX, 3.9, 2.55), 0.55, 0.06, rot=(90, 0, 0), v=16)
for x in (-3, 3): box('#e8dcc0', (SX + x, 3.92, 2.2), (0.7, 0.05, 1.6), emit=0.3)
bpy.ops.object.light_add(type='POINT', location=(SX, 0, 3.5)); SURL = bpy.context.object; SURL.data.energy = 0

# ---- laluan hutan (tadabbur) di Al-Hijrah: x -34..-22, y -16..-4 ----
FX, FY = -28.0, -10.0
box('#c9a86a', (FX, FY, 0.005), (1.6, 14, 0.02), rot=(0, 0, 12))
random.seed(21)
for i in range(16):
    s_ = random.choice((-1, 1)); tree((FX + s_ * random.uniform(1.6, 4.5), FY + random.uniform(-7, 7), 0), random.uniform(1.0, 1.8),
                                    random.choice(('#3f6b2c', '#4f8236', '#5a8a3a')))
for i in range(8): bush((FX + random.choice((-1, 1)) * random.uniform(1.2, 2.2), FY + random.uniform(-6, 6), 0), random.uniform(0.5, 0.9))
FBIRD = bird('fbird', (FX - 1.6, FY + 2.6, 3.4), 200, 0.6, 'fold')

# ---- prop KKM: batang kayu (latihan kumpulan) ----
LOG = cyl('#8a5a36', (CX + 60, CY, 1.0), 0.13, 3.2, rot=(0, 90, 0), v=8)

# ---- watak tambahan ----
MAK = V('makjah', 'kurung', (LX + 60, 0, 0), 0, '#d0607e', 0.96, skirt='#7a2f4a', hat='tudung', hatc='#5b3d78', skin='#d9a57e',
        shoe='#4a2a1e', hair='#3a2418')
def build_makjah(P, tud='#5b3d78', tud2='#4a3066'):
    h, hp = P['head'], P['hip']
    # bingkai muka tudung (supaya muka jelas, bukan bola kosong)
    bpy.ops.mesh.primitive_torus_add(major_segments=12, minor_segments=5, major_radius=0.112, minor_radius=0.022)
    _fin(bpy.context.object, tud, (0, -0.085, 0.175), (90, 0, 0), (0.95, 1.0, 1.18), h, None)
    ico(tud, (0, 0.045, 0.215), 0.15, sub=2, scl=(1.02, 0.95, 1.08), parent=h)            # belakang kepala
    # tudung labuh: tutup bahu & dada, hujung depan meruncing
    cyl(tud, (0, 0.0, 0.47), 0.13, 0.12, parent=hp, r2=0.17, v=10, scl=(1, 0.85, 1))
    cyl(tud, (0, 0.01, 0.33), 0.17, 0.22, parent=hp, r2=0.3, v=10, scl=(1, 0.78, 1))
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.16, radius2=0.0, depth=0.22)
    _fin(bpy.context.object, tud2, (0, -0.17, 0.2), (-90 + 8, 0, 0), (1.0, 1.0, 0.25), hp, None)
    ico('#e8c45a', (0, -0.15, 0.52), 0.016, sub=1, parent=hp)                                 # kerongsang
    for s_ in (-1, 1): ico('#e48a7a', (0.062 * s_, -0.1, 0.15), 0.018, sub=1, scl=(1, 0.3, 0.7), parent=h)  # pipi
build_makjah(MAK)
DANISH2 = V('danish2', 'melayu', (LX + 60, 0, 0), 0, '#f3efe6', 0.82, pants='#f3efe6', hat='kopiah', hatc='#ffffff', skin='#d39c74', sampin='#2f5a8a')
DPHONE = box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=DANISH['foreR'])
box('#7fd0ff', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=DPHONE, emit=2.0)
bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); PGLOW = bpy.context.object; PGLOW.parent = DPHONE
PGLOW.location = (0, -2.0, 0.0); PGLOW.data.energy = 0; PGLOW.data.color = (0.5, 0.75, 1.0); PGLOW.data.shadow_soft_size = 0.05
RPHONE = box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=RAJA['foreR'])
box('#2f8a4a', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=RPHONE, emit=1.5)
DFLAG = flag((0, 0, 0), parent=DANISH['foreR']); DFLAG.location = (0, -0.05, -1.1); DFLAG.scale = (0.7,) * 3
TAG = box('#ffd84a', (0, -0.15, 0.25), (0.16, 0.02, 0.1), parent=DANISH['hip'])
SNACK = None

PEOPLE = [RAJA, AMENG, AISYAH, DANISH, UMAR, KEEPER, MAK, DANISH2, USTAZ, USTAZAH] + CROWD + PESERTA

# ======================= ASAS SETIAP FRAME =======================
GLBS = set(o.name for o in GLB_OBJS)
REST = [o for o in bpy.data.objects if o.name not in GLBS and (o.type == 'EMPTY' or o.type == 'LIGHT' or o.parent is None)]
REST += [DPHONE, RPHONE, DFLAG, TAG, LOG, BAKUL, LUMP, BLANKET]
REST0 = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale), (o.data.energy if o.type == 'LIGHT' else None)) for o in REST}
def restore():
    for o in REST:
        l, r, s_, e = REST0[o.name]; o.location = l; o.rotation_euler = r; o.scale = s_
        if e is not None: o.data.energy = e
OFF = (0, -60, -80)
def hide_p(*ps):
    for p in ps: p['root'].location = OFF
def hide_o(*os_):
    for o in os_: o.scale = (0, 0, 0)

NIGHT = ('#2a3550', 0.6, '#8aa0ff', (60, 0, 30), 0.38)
INDOOR = ('#cfe3f2', 3.2, '#fff0dc', (50, 8, 30), 0.85)
MORN = ('#ffd9b0', 2.6, '#ffd2a0', (70, 0, 20), 0.7)

def base_common():
    restore()
    hide_p(AISYAH, UMAR, MAK, DANISH2, RAJA, AMENG, DANISH)
    hide_o(DPHONE, RPHONE, DFLAG, TAG, PHONE, BAKUL)
    DANISH['root'].scale = (0.82,) * 3
    for p in PEOPLE: face(p, 'smile'); mouth(p, 0)
    env(*PAGI)

SHOT = {}
def shoot(pos, target, lens=30, focus=None, f=2.8, roll=0):
    SHOT.update(pos=Vector(pos), target=Vector(target), lens=lens, focus=None if focus is None else Vector(focus), f=f, roll=roll)
def apply_cam(pos, target, lens, focus, f, roll):
    cd.lens = lens; CAM.location = pos
    q = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    q.rotate_axis('Z', math.radians(roll)); CAM.rotation_euler = q
    cd.dof.use_dof = True
    if focus is not None:
        cd.dof.focus_distance = (Vector(focus) - Vector(pos)).length; cd.dof.aperture_fstop = f
    else:
        cd.dof.focus_distance = (Vector(target) - Vector(pos)).length; cd.dof.aperture_fstop = 64
def finish_cam(p, tg, l, r, focus=None, f=None):
    apply_cam(p, tg, l, focus if focus is not None else SHOT['focus'], f if f is not None else SHOT['f'], r)

def lie(p, loc, rotz=0):
    """baring: kepala ke +x (rotz memusing paksi)"""
    p['root'].location = loc; R(p['root'], (0, 90, rotz))

def night_room():
    env(*NIGHT); LAMP.data.energy = 90; ROOML.data.energy = 15
    WIN.data.materials[0] = mat('#1d2640') if False else WIN.data.materials[0]
def day_room():
    env(*INDOOR); LAMP.data.energy = 0; ROOML.data.energy = 120

# ---- syot asas (pose & kamera permulaan) ----
def b01():  # 2 pagi: Danish baring main phone, Ameng intai di pintu
    base_common(); night_room()
    lie(DANISH, (LX - 1.55, 1.85, 0.80)); DPHONE.scale = (0.085, 0.015, 0.16); PGLOW.data.energy = 6
    pose(DANISH, None, None, armR=(-100, 0, -10), foreR=-60, armL=(-90, 0, 15), foreL=-70, head=(0, 0, 0))
    R(DANISH['root'], (0, 90, 0))
    pose(AMENG, (LX + 4.3, 0.95, 0), -80, armL=(-80, 0, 20), foreL=-30); face(AMENG, 'surprised')
    shoot((LX + 1.2, -4.6, 1.4), (LX - 0.4, 1.8, 0.8), 26, focus=(LX - 0.8, 1.85, 0.8), f=2.8)
def b02():  # bilik: Danish bawah selimut, Ameng goyang
    base_common(); env(*MORN)
    lie(DANISH, (BEDX - 0.45, BEDY, 0.76)); hide_o(DPHONE)
    pose(AMENG, (BEDX - 0.5, BEDY - 0.95, 0), 35, armR=(-70, 0, -10), foreR=-20); face(AMENG, 'guilty')
    shoot((BEDX + 0.05, BEDY - 3.6, 1.7), (BEDX + 0.05, BEDY - 0.3, 0.95), 26, focus=(BEDX + 0.3, BEDY - 0.3, 0.9), f=4.5)
def b03():  # Mak Jah minta tolong
    base_common(); day_room()
    lie(DANISH, (LX - 1.55, 1.85, 0.80)); DPHONE.scale = (0.085, 0.015, 0.16)
    pose(DANISH, None, None, armR=(-100, 0, -10), foreR=-60, armL=(-90, 0, 15), foreL=-70); R(DANISH['root'], (0, 90, 0))
    pose(MAK, (LX + 1.0, 0.75, 0), -50, armL=(-55, 0, 25), foreL=-55, armR=(-55, 0, -25), foreR=-55); face(MAK, 'sincere')
    BAKUL.location = (LX + 0.72, 0.5, 0.5); BAKUL.scale = (1, 1, 1)
    shoot((LX - 0.6, -3.7, 1.45), (LX + 0.1, 1.2, 1.05), 24, focus=H(MAK), f=3.5)
def b04():  # problem statement: Ameng ke kamera
    base_common(); day_room()
    lie(DANISH, (LX - 1.55, 1.85, 0.80)); DPHONE.scale = (0.085, 0.015, 0.16)
    pose(DANISH, None, None, armR=(-100, 0, -10), foreR=-60, armL=(-90, 0, 15), foreL=-70); R(DANISH['root'], (0, 90, 0))
    pose(AMENG, (LX + 0.9, 1.0, 0), -8, armL=(-35, 0, 40), foreL=-110, armR=(-35, 0, -40), foreR=-110); face(AMENG, 'guilty')
    shoot((LX + 0.7, -3.0, 1.45), (LX + 0.3, 1.2, 1.15), 30, focus=H(AMENG), f=2.4)
def b05():  # Raja masuk ikut pintu
    base_common(); day_room()
    lie(DANISH, (LX - 1.55, 1.85, 0.80)); DPHONE.scale = (0.085, 0.015, 0.16)
    pose(DANISH, None, None, armR=(-100, 0, -10), foreR=-60, armL=(-90, 0, 15), foreL=-70); R(DANISH['root'], (0, 90, 0))
    pose(AMENG, (LX + 0.6, 0.6, 0), -10, armL=(-20, 0, 10)); face(AMENG, 'surprised')
    pose(RAJA, (LX + 3.4, 0.9, 0), -90, armR=(-60, 0, 0), foreR=-40); face(RAJA, 'smile')
    R(DOOR, (0, 0, -80))
    shoot((LX - 1.2, -4.0, 1.5), (LX + 1.6, 0.9, 1.1), 24, focus=H(RAJA), f=3.5)
def b06():  # Raja tunjuk telefon (poster KKM)
    base_common(); day_room()
    pose(RAJA, (LX + 1.6, 0.4, 0), -15, armR=(-95, 0, -5), foreR=-40); face(RAJA, 'excited'); RPHONE.scale = (0.085, 0.015, 0.16)
    R(RPHONE, (90, 0, 0))
    pose(AMENG, (LX + 0.4, 0.9, 0), 40); face(AMENG, 'curious')
    shoot((LX + 1.3, -1.9, 1.45), (LX + 1.55, 0.3, 1.35), 32, focus=H(RAJA), f=2.4)
def b07():  # Asas Kepimpinan: Danish ketua pimpin kumpulan
    base_common(); env(*PAGI)
    pose(DANISH, (CX - 0.6, CY - 3.0, 0), -10, armR=(-150, 0, 15), foreR=-5); face(DANISH, 'excited')
    DFLAG.scale = (0.7,) * 3; TAG.scale = (0.16, 0.02, 0.1)
    for i, p in enumerate(PESERTA): pose(p, (CX - 0.6 + (i % 2) * 0.9 - 0.45, CY - 1.8 + (i // 2) * 1.0, 0), 0)
    shoot((CX + 0.3, CY - 8.0, 0.8), (CX - 0.4, CY - 1.8, 1.5), 26, focus=H(DANISH), f=3.5)
def b08():  # Latihan kumpulan: angkat kayu
    base_common(); env(*PAGI)
    LOG.location = (CX - 0.2, CY - 2.5, 1.0)
    xs = (-1.3, -0.45, 0.4, 1.25)
    for i, p in enumerate(PESERTA[:4]): pose(p, (CX - 0.2 + xs[i], CY - 2.5 - 0.28, 0), 0, armL=(-160, 0, 0), armR=(-160, 0, 0), foreL=0, foreR=0)
    pose(DANISH, (CX - 0.2 + 2.1, CY - 2.5 - 0.28, 0), 0, armL=(-160, 0, 0), armR=(-160, 0, 0), foreL=0, foreR=0)
    for p in PESERTA[4:]: pose(p, None, 0, armR=(-160, 0, 10), foreR=0)
    shoot((CX + 3.8, CY - 7.0, 1.3), (CX + 0.2, CY - 2.5, 1.0), 30)
def b09():  # Asas solat: saf di surau
    base_common(); env(*INDOOR); SURL.data.energy = 300
    pose(USTAZ, (SX, 2.6, 0), 180, armL=(-55, 0, -35), foreL=-85, armR=(-55, 0, 35), foreR=-85)
    hide_p(USTAZAH)
    for i, p in enumerate(PESERTA[:6]):
        pose(p, (SX - 1.6 + (i % 3) * 1.6 if i < 3 else SX - 2.4 + (i % 3) * 1.6, 1.2 if i < 3 else -0.1, 0), 180,
             armL=(-55, 0, -35), foreL=-85, armR=(-55, 0, 35), foreR=-85)
    pose(DANISH, (SX + 2.4, -0.1, 0), 180, armL=(-55, 0, -35), foreL=-85, armR=(-55, 0, 35), foreR=-85)
    hide_p(*PESERTA[6:])
    shoot((SX + 0.4, -4.2, 2.2), (SX, 1.8, 1.0), 26)
def b10():  # Tadabbur alam
    base_common(); env(*PAGI)
    pose(DANISH, (FX + 0.2, FY - 1.0, 0), 150, armR=(-140, 0, 25), foreR=-5, head=(-20, 0, 0)); face(DANISH, 'excited')
    pose(PESERTA[0], (FX - 0.7, FY - 0.2, 0), 170, head=(-15, 0, 0)); pose(PESERTA[2], (FX + 0.8, FY + 0.3, 0), 190, head=(-18, 0, 0))
    shoot((FX + 0.8, FY - 5.0, 0.9), (FX - 0.3, FY + 0.5, 1.9), 28, focus=H(DANISH), f=3.5)
def b11():  # info kem: Raja & Ameng di ruang tamu
    base_common(); day_room()
    lie(DANISH, (LX - 1.55, 1.85, 0.80)); DPHONE.scale = (0.085, 0.015, 0.16)
    pose(DANISH, None, None, armR=(-100, 0, -10), foreR=-60, armL=(-90, 0, 15), foreL=-70); R(DANISH['root'], (0, 90, 0))
    pose(AMENG, (LX + 0.3, 0.2, 0), 22, armL=(-15, 0, 6), foreL=-20, armR=(-15, 0, -6), foreR=-20); face(AMENG, 'happy')
    pose(RAJA, (LX + 1.5, 0.3, 0), -20, armR=(-70, 0, -15), foreR=-40); face(RAJA, 'happy')
    shoot((LX + 0.9, -4.4, 1.5), (LX + 0.8, 0.6, 1.2), 30, focus=H(RAJA), f=3.5)
def b12():  # twist: Danish (baju melayu) kejut Ameng
    base_common(); env(*MORN)
    lie(AMENG, (BEDX - 0.85, BEDY, 0.82)); LUMP.scale = (1.35, 1.0, 0.62); LUMP.location = (BEDX - 0.4, BEDY, 0.85)
    pose(DANISH2, (BEDX - 0.5, BEDY - 0.95, 0), 35, armR=(-75, 0, -10), foreR=-20); face(DANISH2, 'happy')
    shoot((BEDX + 0.05, BEDY - 3.6, 1.7), (BEDX + 0.05, BEDY - 0.3, 0.95), 26, focus=(BEDX + 0.3, BEDY - 0.3, 0.9), f=4.5)
def b13():  # CTA: depan banner KKM, petang keemasan
    base_common(); env(*EMAS)
    pose(RAJA, (CX - 1.3, CY - 3.0, 0), 0, armR=(-160, 0, 20), foreR=-5); face(RAJA, 'happy')
    pose(AMENG, (CX + 0.4, CY - 3.0, 0), 0, armL=(-160, 0, -20), foreL=-5); face(AMENG, 'excited')
    pose(DANISH2, (CX - 0.45, CY - 3.3, 0), 0, armR=(-160, 0, 0), foreR=0); face(DANISH2, 'happy')
    for i, p in enumerate(PESERTA): pose(p, None, 0, armR=(-160, 0, 10), foreR=0)
    pose(USTAZ, None, 0, armR=(-150, 0, 10))
    shoot((CX - 0.3, CY - 8.0, 1.8), (CX - 0.4, CY - 1.0, 1.5), 30)
BASE = dict(s01=b01, s02=b02, s03=b03, s04=b04, s05=b05, s06=b06, s07=b07, s08=b08, s09=b09, s10=b10, s11=b11, s12=b12, s13=b13)

# ======================= ANIMASI =======================
def ss(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def vl(a, b, u): return Vector(a).lerp(Vector(b), u)
rng = random.Random(11)
BLINKS = {}
for p in PEOPLE:
    t, bl = rng.uniform(0.2, 1.5), []
    while t < T['total']: bl.append(t); t += rng.uniform(2.2, 4.2)
    BLINKS[p['name']] = bl
def blink(nm, t):
    for b in BLINKS.get(nm, []):
        if 0 <= t - b < 0.16: return 1 - abs((t - b) / 0.08 - 1)
    return 0.0
VOW = set('aeiouAEIOU')
def syl(w):
    n, prev = 0, False
    for ch in w:
        v = ch in VOW
        if v and not prev: n += 1
        prev = v
    return max(1, n)
def talk(sc, who, t):
    for ln in sc['lines']:
        if ln['who'] != who: continue
        for w in ln['words']:
            if w['tag']: continue
            if w['t0'] - 0.03 <= t <= w['t1']:
                d = max(0.06, w['t1'] - w['t0']); k = syl(w['text'])
                ph = (t - w['t0']) / d * k
                return 0.25 + 0.75 * abs(math.sin(math.pi * ph)) * (0.8 + 0.2 * math.sin(7 * w['t0']))
    return 0.0
def speaking(sc, who, t):
    return any(ln['who'] == who and ln['words'] and ln['start'] - 0.1 <= t <= ln['start'] + ln['dur'] + 0.1 for ln in sc['lines'])
def line_start(sc, who, default):
    return next((ln['start'] for ln in sc['lines'] if ln['who'] == who), default)
def add_rot(o, d):
    o.rotation_euler = [o.rotation_euler[i] + math.radians(d[i]) for i in range(3)]
def idle(p, who, t, sc, amp=1.0):
    nm = p['name']; tg_ = sc['start'] + t
    add_rot(p['hip'], (0.8 * math.sin(t * 1.7 + len(nm)), 0, 1.2 * math.sin(t * 0.9 + len(nm))))
    op = talk(sc, who, tg_) if who else 0.0
    mouth(p, op * amp)
    if who and speaking(sc, who, tg_):
        add_rot(p['head'], (3.5 * math.sin(t * 4.1) + 3 * op, 0, 4 * math.sin(t * 1.3)))
    else:
        add_rot(p['head'], (1.0 * math.sin(t * 1.1 + len(nm)), 0, 2 * math.sin(t * 0.7 + len(nm))))
    b = blink(nm, tg_)
    if b:
        for e in (p['eyeL'], p['eyeR']): e.scale = (e.scale[0], e.scale[1], e.scale[2] * (1 - 0.9 * b))
def eyes_closed(p):
    for e in (p['eyeL'], p['eyeR']): e.scale = (e.scale[0], e.scale[1], 0.12)
def walk(p, t, sp=7.0, a=22):
    s = math.sin(t * sp)
    R(p['armL'], (a * s, 0, 4)); R(p['armR'], (-a * s, 0, -4)); add_rot(p['hip'], (0, 0, 3 * s))
    p['root'].location.z = 0.02 * abs(math.cos(t * sp))
def cam_move(kind, u, amt=0.15, **kw):
    p, tg = SHOT['pos'].copy(), SHOT['target'].copy(); lens = SHOT['lens']; roll = SHOT['roll']
    d = tg - p
    if kind == 'push': p = p + d * (amt * u)
    elif kind == 'pull': p = p - d * (amt * u)
    elif kind == 'crane': p = p + Vector(kw['frm']) * (1 - u)
    elif kind == 'drone': p = p + Vector(kw['to']) * u
    elif kind == 'orbit':
        a = math.radians(amt * (u - 0.5)); v = p - tg
        v = Vector((v.x * math.cos(a) - v.y * math.sin(a), v.x * math.sin(a) + v.y * math.cos(a), v.z)); p = tg + v
    elif kind == 'truck': p = p + Vector(kw['by']) * u; tg = tg + Vector(kw['by']) * u * kw.get('tgk', 0.6)
    return p, tg, lens, roll
def thumbs(p, t, side='R'):   # ibu jari main game: gerak kecil lengan bawah
    add_rot(p['fore' + side], (6 * math.sin(t * 17), 0, 0)); add_rot(p['foreL' if side == 'R' else 'foreR'], (5 * math.sin(t * 13 + 1), 0, 0))
CROWD_PH = [rng.uniform(0, 6) for _ in CROWD + PESERTA]
def crowd_idle(t, who=None):
    for i, c_ in enumerate(who if who is not None else CROWD + PESERTA):
        ph = CROWD_PH[i % len(CROWD_PH)]
        add_rot(c_['head'], (2 * math.sin(t * 0.8 + ph), 0, 10 * math.sin(t * 0.35 + ph)))
        add_rot(c_['hip'], (0, 0, 2 * math.sin(t * 0.5 + ph)))

def a01(t, D, sc):
    k = ss(t / 1.1)                                  # zoom laju ke muka Danish
    p, tg, l, r = cam_move('push', k, 0.35); tg = tg.lerp(Vector((LX - 0.55, 1.85, 0.85)), k * 0.4)
    finish_cam(p, tg, l, r, focus=Vector((LX - 0.6, 1.85, 0.85)), f=2.2)
    thumbs(DANISH, t); idle(DANISH, None, t, sc); face(DANISH, 'happy')
    PGLOW.data.energy = 6 + 1.5 * math.sin(t * 9) * math.sin(t * 5)
    idle(AMENG, 'ameng', t, sc)
    ts = line_start(sc, 'ameng', sc['start'] + 1.2) - sc['start']
    if t > ts:
        DANISH_shock = ss((t - ts) / 0.3); add_rot(DANISH['head'], (0, 0, -25 * DANISH_shock))
def a02(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.12); finish_cam(p, tg, l, r)
    idle(AMENG, 'ameng', t, sc); face(AMENG, 'guilty')
    shake = math.sin(t * 14) * ss((t - 0.2) / 0.3) * (1 - ss((t - 2.6) / 0.4))
    R(AMENG['armR'], (-70 + 8 * shake, 0, -10)); R(AMENG['foreR'], (-20 + 12 * shake, 0, 0))
    if speaking(sc, 'danish', sc['start'] + t): face(DANISH, 'guilty')
    eyes_closed(DANISH); mouth(DANISH, talk(sc, 'danish', sc['start'] + t))
def a03(t, D, sc):
    p, tg, l, r = cam_move('truck', ss(t / D), by=(0.5, 0.4, 0), tgk=0.3); finish_cam(p, tg, l, r, focus=H(MAK) if t < D * 0.5 else Vector((LX - 0.6, 1.85, 0.8)), f=2.8)
    idle(MAK, 'mak', t, sc); thumbs(DANISH, t); idle(DANISH, 'danish', t, sc)
    td = line_start(sc, 'danish', sc['start'] + D * 0.5) - sc['start']
    if t > td:   # Danish kibas tangan kiri tanpa pandang
        k = ss((t - td) / 0.3); R(DANISH['armL'], (lerp(-90, -150, k) + 15 * math.sin(t * 12) * k, 0, 15)); face(DANISH, 'guilty')
        face(MAK, 'guilty')
def a04(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.28); finish_cam(p, tg, l, r, focus=H(AMENG), f=2.4)
    idle(AMENG, 'ameng', t, sc); thumbs(DANISH, t); idle(DANISH, None, t, sc)
    add_rot(AMENG['head'], (0, 0, -12 * ss(t / 0.8) * (1 - ss((t - 1.2) / 0.5))))   # jeling Danish dulu
    add_rot(AMENG['hip'], (0, -4 * ss((t - 0.4) / 0.5) * (1 - ss((t - 1.5) / 0.6)), 0))  # bahu jatuh (mengeluh)
def a05(t, D, sc):
    walk_u = ss(t / 1.2)
    RAJA['root'].location = vl((LX + 4.3, 0.9, 0), (LX + 2.0, 0.7, 0), walk_u)
    if walk_u < 0.99: walk(RAJA, t)
    R(DOOR, (0, 0, -80 * ss(t / 0.5)))
    p, tg, l, r = cam_move('truck', ss(t / D), by=(0.8, 0.3, 0), tgk=0.4); finish_cam(p, tg, l, r, focus=H(RAJA), f=3.0)
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc); thumbs(DANISH, t); idle(DANISH, None, t, sc)
    turn = ss((t - 0.4) / 0.6); R(AMENG['root'], (0, 0, lerp(-10, 50, turn)))
    R(RAJA['root'], (0, 0, lerp(-90, -62, ss((t - 1.0) / 0.5))))      # habis jalan: pusing hadap Ameng & kamera
    tr = line_start(sc, 'raja', sc['start'] + 1.3) - sc['start']
    if t > tr: R(RAJA['armR'], (lerp(-60, -100, ss((t - tr) / 0.4)), 0, -10)); R(RAJA['foreR'], (-30, 0, 0))   # tunjuk Danish
    if speaking(sc, 'ameng', sc['start'] + t): face(AMENG, 'curious'); R(AMENG['armL'], (-35, 0, 25)); R(AMENG['foreL'], (-60, 0, 0))
def a06(t, D, sc):
    k = ss(t / D); p, tg, l, r = cam_move('push', k, 0.45)
    hand = Vector((LX + 1.5, 0.05, 1.3))
    tg = tg.lerp(hand, k * 0.5)
    finish_cam(p, tg, l, r, focus=H(RAJA).lerp(hand, k), f=2.4)
    idle(RAJA, 'raja', t, sc); idle(AMENG, None, t, sc)
    add_rot(RAJA['armR'], (-6 * ss(t / 0.4), 0, 0))
def a07(t, D, sc):
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(0, 0.6, -0.25)); finish_cam(p, tg, l, r, focus=H(DANISH), f=2.8)
    idle(DANISH, None, t, sc); face(DANISH, 'excited')
    add_rot(DANISH['armR'], (8 * math.sin(t * 4), 0, 0))
    mv = Vector((0, -0.35, 0)) * t
    DANISH['root'].location = Vector(DANISH['root'].location) + mv; walk(DANISH, t * 0.8, a=8); R(DANISH['armR'], (-150 + 8 * math.sin(t * 4), 0, 15))
    for i, p_ in enumerate(PESERTA):
        p_['root'].location = Vector(p_['root'].location) + mv; walk(p_, t + i * 0.4, a=18); face(p_, 'happy')
def a08(t, D, sc):
    p, tg, l, r = cam_move('truck', ss(t / D), by=(-1.0, 0, 0), tgk=1.0); finish_cam(p, tg, l, r)
    lift = 0.12 * ss(t / 0.5) + 0.04 * math.sin(t * 6)
    LOG.location = (CX - 0.2 - 0.3 * t, CY - 2.5, 1.0 + lift)
    for p_ in PESERTA[:4] + [DANISH]:
        p_['root'].location = Vector(p_['root'].location) + Vector((-0.3 * t, 0, lift * 0.2)); face(p_, 'excited'); mouth(p_, 0.6)
    crowd_idle(t, PESERTA[4:])
    for p_ in PESERTA[4:]: add_rot(p_['armR'], (15 * math.sin(t * 8), 0, 0))
def a09(t, D, sc):
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(0, 0, -0.8)); finish_cam(p, tg, l, r)
    for p_ in PESERTA[:6] + [DANISH, USTAZ]: add_rot(p_['head'], (6 * ss((t - 0.4) / 0.5), 0, 0))
def a10(t, D, sc):
    p, tg, l, r = cam_move('orbit', ss(t / D), -20); finish_cam(p, tg, l, r, focus=H(DANISH), f=3.5)
    idle(DANISH, None, t, sc); mouth(DANISH, 0.6)
    FBIRD.location = Vector((FX - 1.6, FY + 2.6, 3.4 + 0.05 * math.sin(t * 3)))
    crowd_idle(t, [PESERTA[0], PESERTA[2]])
def a11(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.15); finish_cam(p, tg, l, r, focus=H(RAJA), f=3.5)
    idle(AMENG, None, t, sc); idle(RAJA, 'raja', t, sc); thumbs(DANISH, t); idle(DANISH, None, t, sc)
    add_rot(AMENG['head'], (0, 0, 14))                                           # pandang Raja
    if speaking(sc, 'raja', sc['start'] + t):                                    # Ameng angguk-angguk, senyum
        add_rot(AMENG['head'], (11 * max(0.0, math.sin(t * 5.0)), 0, 0)); face(AMENG, 'happy')
    R(RAJA['armR'], (-80 + 10 * math.sin(t * 3), 0, -15)); R(RAJA['foreR'], (-50 + 8 * math.sin(t * 2.3), 0, 0))
    R(RAJA['armL'], (-35 + 8 * math.sin(t * 2.1 + 1), 0, 12)); R(RAJA['foreL'], (-45, 0, 0))
def a12(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.12); finish_cam(p, tg, l, r)
    idle(DANISH2, 'danish', t, sc)
    shake = math.sin(t * 12) * ss(t / 0.3) * (1 - ss((t - 1.8) / 0.3))
    R(DANISH2['armR'], (-75 + 8 * shake, 0, -10)); R(DANISH2['foreR'], (-20 + 12 * shake, 0, 0))
    ta = line_start(sc, 'ameng', sc['start'] + D * 0.55) - sc['start']
    if t < ta: eyes_closed(AMENG)
    else:
        k = ss((t - ta) / 0.4); face(AMENG, 'surprised'); add_rot(AMENG['head'], (0, 0, 25 * k))
    mouth(AMENG, talk(sc, 'ameng', sc['start'] + t))
def a13(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('drone', u, to=(0, -5, 3.5)); tg = tg + Vector((0, 0, -0.5)) * u
    finish_cam(p, tg, l, r)
    idle(RAJA, 'raja', t, sc); idle(AMENG, 'ameng', t, sc); idle(DANISH2, None, t, sc)
    R(RAJA['armR'], (-150 + 12 * math.sin(t * 6), 0, 20 + 10 * math.sin(t * 6)))
    R(AMENG['armL'], (-150 + 12 * math.sin(t * 6 + 1), 0, -20 - 10 * math.sin(t * 6 + 1)))
    R(DANISH2['armR'], (-155 + 12 * math.sin(t * 7 + 2), 0, 0))
    for i, p_ in enumerate(PESERTA): R(p_['armR'], (-155 + 12 * math.sin(t * 6 + i), 0, 10))
    crowd_idle(t)
ANIM = dict(s01=a01, s02=a02, s03=a03, s04=a04, s05=a05, s06=a06, s07=a07, s08=a08, s09=a09, s10=a10, s11=a11, s12=a12, s13=a13)

def state_at(f):
    t = (f - 1) / FPS
    sc = next((s for s in SCENES if s['start'] <= t < s['end']), SCENES[-1])
    BASE[sc['id']]()
    tl = t - sc['start']; D = sc['end'] - sc['start']
    if sc['id'] in ('s07', 's08', 's13'): crowd_idle(t, CROWD)
    ANIM[sc['id']](tl, D, sc)
    return sc['id']

# ======================= BAKE ke fcurves =======================
def snap(objs):
    return {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in objs}
CAND = [o for o in bpy.data.objects if o.name not in GLBS]
probe = sorted(set([1, NF] + [int(s['start'] * FPS) + 2 for s in SCENES] + [int((s['start'] + s['end']) / 2 * FPS) for s in SCENES] + list(range(1, NF, 5))))
ref = None; dyn = set()
for f in probe:
    state_at(f); cur = snap(CAND)
    if ref is None: ref = cur; continue
    for k, v in cur.items():
        if v != ref[k]: dyn.add(k)
dyn = [bpy.data.objects[n] for n in sorted(dyn)] + [CAM]
dyn = list({o.name: o for o in dyn}.values())
print('DYN objects', len(dyn), flush=True)
LIGHTS = [SUN.data, LAMP.data, ROOML.data, PGLOW.data, SURL.data, WINL.data]
EXTRA = [
    (cd, 'lens', lambda: cd.lens), (cd, 'dof.focus_distance', lambda: cd.dof.focus_distance),
    (cd, 'dof.aperture_fstop', lambda: cd.dof.aperture_fstop),
    (SUN.data, 'color', lambda: tuple(SUN.data.color)),
    (world.node_tree, 'nodes["Background"].inputs[0].default_value', lambda: tuple(BG.inputs[0].default_value)),
    (world.node_tree, 'nodes["Background"].inputs[1].default_value', lambda: BG.inputs[1].default_value),
] + [(L_, 'energy', (lambda L_=L_: L_.energy)) for L_ in LIGHTS]
cd.dof.use_dof = True
frames = list(range(1, NF + 1))
data = {o.name: {'location': [], 'rotation_euler': [], 'scale': []} for o in dyn}
xdata = [[] for _ in EXTRA]
cuts = set(); prev = None
for f in frames:
    sid = state_at(f)
    if sid != prev: cuts.add(f); prev = sid
    for o in dyn:
        d = data[o.name]; d['location'].append(tuple(o.location)); d['rotation_euler'].append(tuple(o.rotation_euler)); d['scale'].append(tuple(o.scale))
    for i, (_, _, g) in enumerate(EXTRA): xdata[i].append(g())
print('SAMPLED', len(frames), flush=True)

def exec_set(idb, path, v, i):
    if '[' in path: return
    obj = idb; parts = path.split('.')
    for p_ in parts[:-1]: obj = getattr(obj, p_)
    if i is None: setattr(obj, parts[-1], v)
    else:
        arr = list(getattr(obj, parts[-1])); arr[i] = v; setattr(obj, parts[-1], arr)
def write_curves(idb, path, vals):
    single = not isinstance(vals[0], (tuple, list))
    if single: vals = [(v,) for v in vals]
    n = len(vals[0])
    if idb.animation_data is None: idb.animation_data_create()
    ad = idb.animation_data
    if ad.action is None: ad.action = bpy.data.actions.new(idb.name + '_act')
    act = ad.action
    for i in range(n):
        col = [v[i] for v in vals]
        if max(col) - min(col) < 1e-6:
            try: exec_set(idb, path, col[0], None if single else i)
            except Exception: pass
            continue
        fc = act.fcurve_ensure_for_datablock(idb, path, index=0 if single else i)
        keep = [0]
        for j in range(1, len(col) - 1):
            a, b, c = col[keep[-1]], col[j], col[j + 1]; jj = keep[-1]
            pred = a + (c - a) * (j - jj) / (j + 1 - jj)
            if abs(pred - b) > 1e-4 or (j + 1) in cuts or (j + 2) in cuts: keep.append(j)
        keep.append(len(col) - 1)
        fc.keyframe_points.add(len(keep))
        co = []
        for j in keep: co += [frames[j], col[j]]
        fc.keyframe_points.foreach_set('co', co)
        fc.keyframe_points.foreach_set('interpolation', [1] * len(keep))
        fc.update()
for o in dyn:
    for pth, ser in data[o.name].items(): write_curves(o, pth, ser)
for (idb, pth, _), ser in zip(EXTRA, xdata): write_curves(idb, pth, ser)
print('KEYED', flush=True)

# ======================= RENDER =======================
scn.render.engine = 'BLENDER_EEVEE'
try: scn.eevee.taa_render_samples = int(arg('--samples', 32)); scn.eevee.use_shadows = True
except Exception: pass
scn.view_settings.view_transform = 'AgX'
try: scn.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
scn.render.image_settings.file_format = 'PNG'
if arg('--save'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(arg('--save')))
OUT = arg('--render')
if OUT:
    OUT = os.path.abspath(OUT); os.makedirs(OUT, exist_ok=True)
    st = arg('--stills')
    if st:
        for f in [int(x) for x in st.split(',')]:
            scn.frame_set(f); scn.render.filepath = os.path.join(OUT, f'f{f:05d}.png')
            bpy.ops.render.render(write_still=True); print('STILL', f, flush=True)
    else:
        fr = arg('--frames')
        if fr: a, b = fr.split('-'); scn.frame_start, scn.frame_end = int(a), int(b)
        scn.render.filepath = os.path.join(OUT, '')
        scn.render.use_overwrite = False; scn.render.use_placeholder = True
        bpy.ops.render.render(animation=True)
print('ANIM OK', NF, 'frames')
