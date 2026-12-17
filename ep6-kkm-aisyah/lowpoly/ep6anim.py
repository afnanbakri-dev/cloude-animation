# Promo KKM 2 "Aisyah Tak Berani?" - ANIMASI PENUH low-poly (sambungan EP5).
# Guna set + watak EP5 (ep5anim.py: rumah LX, surau SX, hutan FX/FY, padang KKM CX/CY) dan tambah:
# Aisyah 14 thn (tudung bingkai muka), dapur (KX), kenduri atas lantai (KDX), anak sungai, khemah, mikrofon.
# Duduk bersila: kaki tenggelam bawah lantai + riba (lap) di atas lantai, supaya tiada watak terapung.
# Guna:
#   blender -b -P ep6anim.py -- --glb "<folder 3D MODEL GLB>" --timing timing.json --render <folder frames>
#           [--res 1.0] [--samples 32] [--frames a-b] [--stills 1,40,300]
import os, sys, json, math, random
HERE6 = os.path.dirname(os.path.abspath(__file__))
EP5 = os.path.join(HERE6, '..', '..', 'ep5-kem-khalifah-muda', 'lowpoly')
_a5 = open(os.path.join(EP5, 'ep5anim.py'), encoding='utf-8').read()
_set5 = _a5.split('# ---- syot asas')[0]
_bake5 = '# ======================= BAKE' + _a5.split('# ======================= BAKE')[1]
_set5 = _set5.replace("HERE = os.path.dirname(os.path.abspath(__file__))", f"HERE = {os.path.abspath(EP5)!r}")
exec(_set5)
import bpy
from mathutils import Vector

# ======================= TUDUNG (bingkai muka, bukan bola) =======================
def build_tudung(P, tud, labuh=0.9):
    h, hp = P['head'], P['hip']
    bpy.ops.mesh.primitive_torus_add(major_segments=12, minor_segments=5, major_radius=0.112, minor_radius=0.022)
    _fin(bpy.context.object, tud, (0, -0.085, 0.175), (90, 0, 0), (0.95, 1.0, 1.18), h, None)
    ico(tud, (0, 0.045, 0.215), 0.15, sub=2, scl=(1.02, 0.95, 1.08), parent=h)
    cyl(tud, (0, 0.0, 0.47), 0.13, 0.12, parent=hp, r2=0.17, v=10, scl=(1, 0.85, 1))
    cyl(tud, (0, 0.0, 0.47 - 0.17 * labuh), 0.17, 0.28 * labuh, parent=hp, r2=0.17 + 0.095 * labuh, v=10, scl=(1, 0.8, 1))
    for s_ in (-1, 1): ico('#e48a7a', (0.062 * s_, -0.1, 0.15), 0.016, sub=1, scl=(1, 0.3, 0.7), parent=h)

# ======================= WATAK BARU =======================
PEOPLE5 = PEOPLE; PEOPLE = {}   # ep5anim tindih dict lp_people.PEOPLE dengan senarai
AISYAH14 = V('aisyah14', 'kurung', (LX + 60, 0, 0), 0, '#7fb7c9', 0.88, skirt='#4f8aa0', hat='tudung', hatc='#f2d4de',
             skin='#d6a07a', shoe='#f2f2ea', hair='#2a1810')
build_tudung(AISYAH14, '#f2d4de', 0.6)
TOKWAN = V('tokwan', 'melayu', (LX + 60, 0, 0), 0, '#f3efe6', 0.97, pants='#f3efe6', hat='kopiah', hatc='#ffffff', beard=True,
           skin='#c08a62', sampin='#6a4a2a')
GUESTS = [V('g_lelaki1', 'melayu', (LX + 60, 0, 0), 0, '#5a8a6a', pants='#5a8a6a', hat='kopiah', hatc='#1d1d22'),
          V('g_wanita1', 'kurung', (LX + 60, 0, 0), 0, '#c88a5a', skirt='#8a5a3a', hat='tudung', hatc='#e8d8c0'),
          V('g_lelaki2', 'melayu', (LX + 60, 0, 0), 0, '#6a6aa8', pants='#6a6aa8', hat='kopiah', hatc='#ffffff'),
          V('g_wanita2', 'kurung', (LX + 60, 0, 0), 0, '#a85a7a', skirt='#5a3a4a', hat='tudung', hatc='#3a5a7a'),
          V('g_budak', 'tshirt', (LX + 60, 0, 0), 0, '#e0a040', 0.62, pants='#3a5a8a')]
build_tudung(GUESTS[1], '#e8d8c0'); build_tudung(GUESTS[3], '#3a5a7a')
GIRLS = []
for i in range(5):
    g = V(f'girl{i}', 'kurung', (LX + 60, 0, 0), 0, '#2f8a4a', 0.84 + 0.03 * (i % 3), skirt='#2a4a3a', hat='tudung', hatc='#f2f2ea',
          skin=['#c48a5f', '#d6a07a', '#b47a52', '#e0b08a', '#a8704a'][i])
    build_tudung(g, '#f2f2ea', 0.7); GIRLS.append(g)
for g in [AISYAH14] + GIRLS + GUESTS + [TOKWAN]: face(g, 'smile')

# riba (untuk duduk bersila)
LAPS = {}
def make_lap(P, col):
    LAPS[P['name']] = ico(col, (0, -0.14, -0.24), 0.3, sub=2, scl=(1.3, 1.05, 0.32), parent=P['hip'])
for P, col in [(AISYAH14, '#4f8aa0'), (MAK, '#7a2f4a'), (TOKWAN, '#f3efe6'), (AMENG, '#34465e'), (DANISH2, '#f3efe6')] + \
              [(GUESTS[0], '#5a8a6a'), (GUESTS[1], '#8a5a3a'), (GUESTS[2], '#6a6aa8'), (GUESTS[3], '#5a3a4a'), (GUESTS[4], '#3a5a8a')]:
    make_lap(P, col)

# ======================= PROP =======================
MAKPHONE = box('#1a110d', (0, -0.06, -0.31), (0.085, 0.015, 0.16), parent=MAK['foreR'])
box('#f2f2ea', (0, -0.6, 0), (0.8, 0.5, 0.85), parent=MAKPHONE, emit=1.2)
MIC = emp((0, 0, 0), parent=AISYAH14['foreR'])
cyl('#2b2b2b', (0, -0.05, -0.3), 0.022, 0.2, rot=(70, 0, 0), parent=MIC, v=8); ico('#777777', (0, -0.15, -0.27), 0.045, sub=2, parent=MIC)
POSTER = emp((0, 0, 0), parent=RAJA['foreR'])
box('#1f6a3a', (0, -0.08, -0.42), (0.42, 0.02, 0.56), parent=POSTER); box('#f2c230', (0, -0.092, -0.42), (0.38, 0.01, 0.12), parent=POSTER)
box('#ffffff', (0, -0.092, -0.58), (0.3, 0.01, 0.05), parent=POSTER); box('#ffffff', (0, -0.092, -0.25), (0.3, 0.01, 0.06), parent=POSTER)
CUP = cyl('#e05a3a', (0, -0.05, -0.33), 0.045, 0.1, parent=AMENG['foreR'], v=10)
SCHOOLBAG = emp((LX + 60, 0, 0))
box('#3a6ea8', (0, 0, 0.22), (0.42, 0.2, 0.44), parent=SCHOOLBAG); box('#2f5a8a', (0, -0.11, 0.15), (0.3, 0.04, 0.2), parent=SCHOOLBAG)
box('#f2c230', (0, -0.105, 0.4), (0.38, 0.02, 0.02), parent=SCHOOLBAG)
TELEKUNG = emp((LX + 60, 0, 0)); box('#ffffff', (0, 0, 0.04), (0.4, 0.3, 0.08), parent=TELEKUNG)

# ---- dapur / meja makan (KX) ----
KX = 390.0
box('#b8875a', (KX, 0, -0.01), (8, 7, 0.02))
box('#f2e6cc', (KX, 3.5, 1.5), (8, 0.1, 3.0)); box('#ead9b6', (KX - 4.0, 0, 1.5), (0.1, 7, 3.0)); box('#ead9b6', (KX + 4.0, 0, 1.5), (0.1, 7, 3.0))
box('#8a5a36', (KX, 1.0, 0.76), (2.4, 1.1, 0.06))
for a in (-1.05, 1.05):
    for b in (-0.45, 0.45): box('#6e4730', (KX + a, 1.0 + b, 0.37), (0.07, 0.07, 0.74))
for i, xx in enumerate((-0.7, 0.0, 0.7)): cyl('#ffffff', (KX + xx, 0.75, 0.8), 0.14, 0.02, v=14)
box('#e8c48a', (KX - 0.7, 0.75, 0.83), (0.14, 0.14, 0.03)); box('#e8c48a', (KX, 0.75, 0.83), (0.14, 0.14, 0.03))
cyl('#c0703a', (KX + 0.75, 1.25, 0.88), 0.08, 0.2, v=10)                                # teko
box('#dcdcd0', (KX - 2.6, 3.1, 0.45), (2.4, 0.6, 0.9)); box('#9fa6a8', (KX - 2.6, 3.1, 0.92), (2.4, 0.62, 0.05))  # kabinet
box('#d7ecff', (KX + 1.8, 3.44, 1.8), (1.5, 0.04, 1.0), emit=0.6)
box('#f3efe6', (KX + 1.8, 3.42, 1.8), (1.6, 0.03, 0.07)); box('#f3efe6', (KX + 1.8, 3.42, 1.8), (0.07, 0.03, 1.1))
cyl('#ffffff', (KX - 1.0, 3.43, 2.2), 0.25, 0.05, rot=(90, 0, 0), v=16); cyl('#2b2b2b', (KX - 1.0, 3.4, 2.2), 0.27, 0.02, rot=(90, 0, 0), v=16)
box('#2b2b2b', (KX - 1.0, 3.38, 2.27), (0.02, 0.01, 0.14)); box('#2b2b2b', (KX - 0.94, 3.38, 2.2), (0.1, 0.01, 0.02))
bpy.ops.object.light_add(type='AREA', location=(KX + 1.8, 2.8, 1.9)); KWIN = bpy.context.object; KWIN.data.energy = 0; KWIN.data.size = 1.6
R(KWIN, (-90, 0, 0)); KWIN.data.color = (1, 0.92, 0.8)

# ---- kenduri atas lantai (KDX): saprah panjang, tetamu bersila ----
KDX = 420.0
box('#a8784a', (KDX, 0, -0.01), (10, 8, 0.02))
box('#8a3a3a', (KDX, 0.2, 0.002), (5.6, 3.6, 0.006))                                     # permaidani
box('#f6f1e4', (KDX, 0.2, 0.008), (4.4, 0.8, 0.006))                                     # kain saprah
random.seed(4)
for i in range(7):
    x = KDX - 1.9 + i * 0.63
    cyl('#ffffff', (x, 0.2, 0.03), 0.17, 0.03, v=14)
    ico(random.choice(('#e8c45a', '#c84a3a', '#7aa84a', '#f0e0c0')), (x, 0.2, 0.07), 0.1, sub=1, scl=(1, 1, 0.45))
for x in (-1.6, 0.0, 1.6): cyl('#d4a53a', (KDX + x, 0.45, 0.09), 0.2, 0.16, r2=0.14, v=12); ico('#f2e2b0', (KDX + x, 0.45, 0.18), 0.17, sub=1, scl=(1, 1, 0.4))
for x in (-2.0, -0.8, 0.6, 1.9): cyl('#bfe0f0', (KDX + x, -0.05, 0.07), 0.04, 0.12, v=8)
box('#f2e6cc', (KDX, 4.0, 1.6), (10, 0.1, 3.2)); box('#ead9b6', (KDX - 5.0, 0, 1.6), (0.1, 8, 3.2)); box('#ead9b6', (KDX + 5.0, 0, 1.6), (0.1, 8, 3.2))
box('#e8dcc0', (KDX - 2.2, 3.93, 2.0), (1.2, 0.05, 0.8), emit=0.3); box('#7a4c2c', (KDX - 2.2, 3.9, 2.0), (1.3, 0.03, 0.9))   # bingkai khat
for x in (-3.8, 3.8): cyl('#f2d9a6', (KDX + x, 3.6, 2.6), 0.18, 0.22, r2=0.1, v=8, emit=0.6)
bpy.ops.object.light_add(type='POINT', location=(KDX, 0, 3.0)); KDL = bpy.context.object; KDL.data.energy = 0; KDL.data.color = (1, 0.88, 0.7)

# ---- anak sungai + batu loncatan di laluan hutan ----
STREAM = box('#7fc4e6', (FX - 0.3, FY + 1.2, 0.012), (9, 1.3, 0.02), rot=(0, 0, 8), emit=0.15)
for i, (dx, dy) in enumerate([(-0.5, 0.75), (-0.2, 1.2), (0.15, 1.65)]):
    ico('#8a8a82', (FX + dx, FY + dy, 0.05), 0.2, sub=1, scl=(1.2, 1, 0.45))

# ---- khemah (latihan kumpulan) ----
TENT = tent((CX + 1.2, CY - 1.0, 0), 20, '#e0a040')

XLIGHTS = [KWIN.data, KDL.data]
PEOPLE = PEOPLE5
PEOPLE6 = PEOPLE + [AISYAH14, TOKWAN] + GUESTS + GIRLS
MAINS = [AISYAH, UMAR, MAK, DANISH2, RAJA, AMENG, DANISH, AISYAH14, TOKWAN] + GUESTS + GIRLS + [USTAZ, USTAZAH] + PESERTA

# kemas kini senarai objek yang di-reset setiap frame
GLBS = set(o.name for o in GLB_OBJS)
REST = [o for o in bpy.data.objects if o.name not in GLBS and (o.type == 'EMPTY' or o.type == 'LIGHT' or o.parent is None)]
REST += [DPHONE, RPHONE, DFLAG, TAG, LOG, BAKUL, LUMP, BLANKET, MAKPHONE, CUP] + list(LAPS.values())
REST = list({o.name: o for o in REST}.values())
REST0 = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale), (o.data.energy if o.type == 'LIGHT' else None)) for o in REST}

def base6(envd=None):
    restore()
    hide_p(*MAINS)
    hide_o(DPHONE, RPHONE, DFLAG, TAG, PHONE, BAKUL, MAKPHONE, MIC, POSTER, CUP, SCHOOLBAG, TELEKUNG, TENT, *LAPS.values())
    for p in PEOPLE6: face(p, 'smile'); mouth(p, 0)
    env(*(envd or PAGI))
def sit(p, loc, rotz=0, s=None):
    """duduk bersila: pinggul 0.28*s atas lantai, kaki bawah lantai, riba di lantai"""
    s = s or p['root'].scale[0]
    p['root'].location = (loc[0], loc[1], loc[2] - 0.58 * s if len(loc) > 2 else -0.58 * s)
    R(p['root'], (0, 0, rotz)); LAPS[p['name']].scale = (1, 1, 1)
    R(p['armL'], (-28, 0, 12)); R(p['armR'], (-28, 0, -12)); R(p['foreL'], (-45, 0, 0)); R(p['foreR'], (-45, 0, 0))
def doa(p):
    R(p['armL'], (-48, 0, 22)); R(p['armR'], (-48, 0, -22)); R(p['foreL'], (-75, 0, 0)); R(p['foreR'], (-75, 0, 0))
def kenduri_room():
    env(*INDOOR); KDL.data.energy = 220
def kenduri_guests():
    # seberang saprah: hadap -y (ke saprah & kamera); rotz 0 = hadap kamera
    sit(TOKWAN, (KDX - 0.3, 1.05), 0); face(TOKWAN, 'happy')
    sit(GUESTS[0], (KDX - 1.6, 1.05), 10); sit(GUESTS[2], (KDX + 1.0, 1.05), -10)
    sit(GUESTS[1], (KDX + 2.1, 1.0), -25); sit(GUESTS[4], (KDX - 2.4, 0.95), 25)
    sit(GUESTS[3], (KDX - 2.6, -0.55), -60)
    for g in [TOKWAN] + GUESTS: face(g, 'smile')

# ======================= SYOT ASAS =======================
def b01():  # ruang tamu siang: Mak Jah baca mesej cikgu, Aisyah panik
    base6(); day_room()
    pose(MAK, (LX + 0.9, 0.6, 0), -25, armR=(-70, 0, -10), foreR=-70, armL=(-30, 0, 15), foreL=-50); face(MAK, 'excited')
    MAKPHONE.scale = (0.085, 0.015, 0.16); R(MAKPHONE, (90, 0, 0))
    pose(AISYAH14, (LX - 0.25, 1.1, 0), 20); face(AISYAH14, 'smile')
    shoot((LX + 0.5, -3.4, 1.35), (LX + 0.2, 0.9, 1.2), 28, focus=H(MAK), f=2.8)
def b02():  # dapur pagi: Mak kemas beg, Aisyah mamai, Ameng lalu bawa cawan
    base6(); env(*MORN); KWIN.data.energy = 300
    pose(MAK, (KX + 0.6, 0.15, 0), 15, armL=(-60, 0, 15), foreL=-50, armR=(-60, 0, -15), foreR=-50); face(MAK, 'sincere')
    SCHOOLBAG.location = (KX + 0.45, 0.85, 0.79); SCHOOLBAG.scale = (1, 1, 1)
    TELEKUNG.location = (KX + 0.0, 1.1, 0.79); TELEKUNG.scale = (1, 1, 1)
    pose(AISYAH14, (KX - 0.75, 0.2, 0), -15, head=(14, 0, 0)); face(AISYAH14, 'guilty'); eyes_closed(AISYAH14)
    pose(AMENG, (KX - 2.6, 0.0, 0), -70, armR=(-50, 0, 0), foreR=-70); CUP.scale = (1, 1, 1); face(AMENG, 'smile')
    shoot((KX - 0.55, -3.9, 1.45), (KX - 0.45, 0.6, 1.1), 24, focus=H(AISYAH14), f=3.2)
def b03():  # kenduri: Mak bisik, Aisyah sorok belakang Mak
    base6(); kenduri_room(); kenduri_guests()
    sit(MAK, (KDX + 0.4, -0.55), 0); face(MAK, 'sincere')
    sit(AISYAH14, (KDX + 0.95, -1.05), 10); face(AISYAH14, 'guilty')
    sit(DANISH2, (KDX - 0.6, -0.55), 0, s=0.82); face(DANISH2, 'curious')
    shoot((KDX + 0.75, -4.2, 1.25), (KDX + 0.55, -0.5, 0.55), 30, focus=H(AISYAH14), f=2.8)
def b04():  # malam: Mak Jah ke kamera (problem statement)
    base6(); night_room(); ROOML.data.energy = 160
    pose(MAK, (LX + 0.3, 1.2, 0), -5, armL=(-35, 0, 30), foreL=-95, armR=(-35, 0, -30), foreR=-95); face(MAK, 'guilty')
    shoot((LX + 0.25, -2.0, 1.45), (LX + 0.3, 1.2, 1.32), 34, focus=H(MAK), f=2.0)
def b05():  # Danish tunjuk gambar kem pada Aisyah (duduk atas permaidani)
    base6(); day_room()
    sit(AISYAH14, (LX - 0.05, 0.75), -25); face(AISYAH14, 'curious')
    pose(DANISH, (LX - 0.95, 0.6, 0), 30, armR=(-75, 0, 30), foreR=-25); DANISH['root'].scale = (0.82,) * 3; face(DANISH, 'excited')
    DPHONE.scale = (0.085, 0.015, 0.16); R(DPHONE, (90, 0, 90))
    shoot((LX - 0.4, -2.9, 1.2), (LX - 0.45, 0.7, 0.8), 30, focus=H(DANISH), f=2.6)
def b06():  # Raja masuk bawa poster KKM
    base6(); day_room()
    pose(RAJA, (LX + 3.4, 0.9, 0), -90, armR=(-80, 0, 0), foreR=-30); face(RAJA, 'excited'); POSTER.scale = (1, 1, 1)
    sit(AISYAH14, (LX - 0.05, 0.75), 30); face(AISYAH14, 'curious')
    pose(DANISH, (LX - 0.95, 0.6, 0), 40); DANISH['root'].scale = (0.82,) * 3; face(DANISH, 'happy')
    R(DOOR, (0, 0, -80))
    shoot((LX - 0.8, -3.9, 1.45), (LX + 1.2, 0.8, 1.1), 24, focus=H(RAJA), f=3.5)
def b07():  # Asas Kepimpinan: Aisyah cakap guna mikrofon depan kumpulan
    base6(); env(*PAGI)
    pose(AISYAH14, (CX - 0.4, CY - 3.2, 0), -8, armR=(-95, 0, -20), foreR=-75, armL=(-10, 0, 8)); MIC.scale = (1, 1, 1); face(AISYAH14, 'guilty')
    for i, g in enumerate(GIRLS + PESERTA[:3]):
        sd = -1 if i % 2 else 1; k = i // 2
        pose(g, (CX - 0.4 + sd * (1.3 + 0.55 * k), CY - 4.4 - 0.45 * k, 0), 180 + sd * (55 - 6 * k)); face(g, 'happy')
    pose(USTAZAH, (CX + 1.6, CY - 2.6, 0), -40)
    shoot((CX + 0.4, CY - 6.6, 0.7), (CX - 0.4, CY - 3.0, 1.5), 26, focus=H(AISYAH14), f=2.8)
def b08():  # Latihan kumpulan: dirikan khemah
    base6(); env(*PAGI)
    TENT.location = (CX + 0.2, CY - 2.2, 0); TENT.scale = (1, 1, 0.2)
    pose(AISYAH14, (CX - 0.75, CY - 3.7, 0), -15, armR=(-120, 0, -30), foreR=-10); face(AISYAH14, 'excited')
    for i, g in enumerate(GIRLS[:4]):
        pose(g, (CX + [-0.9, 1.3, 1.6, -0.6][i], CY - [3.4, 3.2, 1.3, 1.2][i], 0), [-15, 30, 140, 200][i],
             armL=(-150, 0, 0), armR=(-150, 0, 0), foreL=-10, foreR=-10); face(g, 'happy')
    shoot((CX - 0.75, CY - 7.2, 1.5), (CX - 0.6, CY - 2.6, 0.95), 28)
def b09():  # Asas solat: Aisyah imam saf perempuan (sudut depan serong)
    base6(); env(*INDOOR); SURL.data.energy = 300
    pose(AISYAH14, (SX, 2.3, 0), 180, armL=(-55, 0, -35), foreL=-85, armR=(-55, 0, 35), foreR=-85)
    for i, g in enumerate(GIRLS):
        pose(g, (SX - 2.0 + i * 1.0, 0.9, 0), 180, armL=(-55, 0, -35), foreL=-85, armR=(-55, 0, 35), foreR=-85)
    shoot((SX + 2.2, 3.6, 2.1), (SX - 0.7, 1.3, 0.85), 24)
def b10():  # Tadabbur alam: Aisyah pimpin seberang anak sungai, jalan ke arah kamera
    base6(); env(*PAGI)
    pose(AISYAH14, (FX - 0.2, FY + 1.0, 0.05), 8, armR=(-120, 0, -35), foreR=-5); face(AISYAH14, 'excited')
    for i, g in enumerate(GIRLS[:3]): pose(g, (FX + 0.1 + i * 0.35, FY + 2.1 + i * 0.7, 0), 5 + i * 5, armL=(-30, 0, 0)); face(g, 'happy')
    shoot((FX - 0.6, FY - 3.4, 1.0), (FX - 0.1, FY + 1.6, 1.25), 28, focus=H(AISYAH14), f=3.2)
def b11():  # info kem: Mak Jah & Raja di ruang tamu, Aisyah dengar
    base6(); day_room()
    pose(MAK, (LX - 0.4, 0.5, 0), 25, armL=(-40, 0, 20), foreL=-70, armR=(-40, 0, -20), foreR=-70); face(MAK, 'curious')
    pose(RAJA, (LX + 0.9, 0.45, 0), -25, armR=(-70, 0, -15), foreR=-40); face(RAJA, 'happy')
    pose(AISYAH14, (LX - 1.4, 1.6, 0), 15); face(AISYAH14, 'curious')
    shoot((LX + 0.2, -3.7, 1.45), (LX + 0.15, 0.6, 1.2), 30, focus=H(RAJA), f=3.2)
def b12():  # cermin kenduri: Aisyah sendiri angkat tangan & baca doa
    base6(); kenduri_room(); kenduri_guests()
    sit(MAK, (KDX + 1.25, -0.6), -10); face(MAK, 'happy')
    sit(AISYAH14, (KDX + 0.4, -0.55), 0); face(AISYAH14, 'happy')
    sit(AMENG, (KDX - 0.75, -0.6), 15); face(AMENG, 'surprised')
    shoot((KDX + 0.4, -4.2, 1.25), (KDX + 0.35, -0.5, 0.6), 30, focus=H(AISYAH14), f=2.8)
def b13():  # CTA: depan banner KKM, petang keemasan
    base6(); env(*EMAS)
    pose(AISYAH14, (CX - 0.45, CY - 3.3, 0), 0, armR=(-160, 0, 0), foreR=0); face(AISYAH14, 'excited')
    pose(RAJA, (CX + 1.4, CY - 2.9, 0), -10); face(RAJA, 'happy')
    pose(AMENG, (CX - 2.0, CY - 2.9, 0), 10); face(AMENG, 'excited')
    pose(DANISH2, (CX + 0.5, CY - 3.1, 0), 0); face(DANISH2, 'happy')
    for i, g in enumerate(GIRLS): pose(g, (CX - 2.2 + i * 1.1, CY - 1.0 + (i % 2) * 0.3, 0), 0, armR=(-160, 0, 10), foreR=0); face(g, 'happy')
    for i, p in enumerate(PESERTA[:4]): pose(p, (CX - 1.6 + i * 1.1, CY + 0.2, 0), 0, armR=(-160, 0, 10), foreR=0)
    pose(USTAZ, (CX - 3.0, CY - 1.6, 0), 15, armR=(-150, 0, 10)); pose(USTAZAH, (CX + 3.0, CY - 1.6, 0), -15)
    shoot((CX - 0.3, CY - 6.3, 1.6), (CX - 0.4, CY - 2.0, 1.4), 30)
BASE = dict(s01=b01, s02=b02, s03=b03, s04=b04, s05=b05, s06=b06, s07=b07, s08=b08, s09=b09, s10=b10, s11=b11, s12=b12, s13=b13)

# ======================= ANIMASI (helper dari EP5) =======================
_anim5 = _a5.split('# ======================= ANIMASI =======================')[1].split('def a01(')[0]
exec(_anim5.replace('for p in PEOPLE:', 'for p in PEOPLE6:'))

def hide_face(p, k):   # tarik tudung / tutup muka dengan dua tangan
    R(p['armL'], (lerp(0, -125, k), 0, lerp(0, -28, k))); R(p['foreL'], (lerp(-8, -105, k), 0, 0))
    R(p['armR'], (lerp(0, -125, k), 0, lerp(0, 28, k))); R(p['foreR'], (lerp(-8, -105, k), 0, 0))
    add_rot(p['head'], (14 * k, 0, 0))
def a01(t, D, sc):
    ta = line_start(sc, 'aisyah', sc['start'] + 3.4) - sc['start']
    if t < ta - 0.15:   # close-up skrin Mak -> muka Mak
        p, tg, l, r = cam_move('push', ss(t / ta), 0.25); finish_cam(p, tg, l, r, focus=H(MAK), f=2.4)
    else:               # whip pan ke Aisyah
        k = ss((t - ta + 0.15) / 0.3)
        pa = Vector((LX - 0.35, -1.6, 1.3)); ta_ = H(AISYAH14) - Vector((0, 0, 0.12))
        p0, tg0 = SHOT['pos'], SHOT['target']
        finish_cam(p0.lerp(pa, k), tg0.lerp(ta_, k), 34, 0, focus=H(AISYAH14), f=2.2)
    idle(MAK, 'mak', t, sc); idle(AISYAH14, 'aisyah', t, sc)
    add_rot(MAK['armR'], (4 * math.sin(t * 2), 0, 0))
    if t > ta - 0.4:
        face(AISYAH14, 'surprised')
        k = ss((t - ta - 0.6) / 0.35); hide_face(AISYAH14, k)
        if k > 0.01: face(AISYAH14, 'guilty')
        add_rot(AISYAH14['hip'], (0, 0, 6 * math.sin(t * 22) * (1 - k)))    # menggeletar
def a02(t, D, sc):
    p, tg, l, r = cam_move('truck', ss(t / D), by=(-0.4, 0.3, 0), tgk=0.4); finish_cam(p, tg, l, r)
    idle(MAK, None, t, sc); idle(AISYAH14, 'aisyah', t, sc); idle(AMENG, 'ameng', t, sc)
    # Mak kemas beg & lipat telekung laju
    add_rot(MAK['armL'], (14 * math.sin(t * 9), 0, 0)); add_rot(MAK['armR'], (14 * math.sin(t * 9 + 1.5), 0, 0))
    SCHOOLBAG.location = Vector((KX + 0.45, 0.85, 0.79 + 0.02 * abs(math.sin(t * 9))))
    if not speaking(sc, 'aisyah', sc['start'] + t): eyes_closed(AISYAH14)
    add_rot(AISYAH14['head'], (6 * math.sin(t * 1.2), 0, 0))
    wk = ss(t / 1.4); AMENG['root'].location = vl((KX - 2.6, 0.0, 0), (KX - 1.55, -0.2, 0), wk)
    if wk < 0.99: walk(AMENG, t, a=14); R(AMENG['armR'], (-50, 0, 0)); R(AMENG['foreR'], (-70, 0, 0))
    R(AMENG['root'], (0, 0, lerp(-70, -25, ss((t - 1.2) / 0.4))))
    if speaking(sc, 'ameng', sc['start'] + t): face(AMENG, 'happy')
def a03(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.3); finish_cam(p, tg, l, r)
    for g in [TOKWAN] + GUESTS: idle(g, None, t, sc)
    idle(MAK, 'mak', t, sc, 0.5); idle(AISYAH14, 'aisyah', t, sc, 0.5); idle(DANISH2, None, t, sc)
    add_rot(TOKWAN['head'], (0, 0, 15)); add_rot(DANISH2['head'], (0, 0, -25))
    add_rot(MAK['head'], (0, 0, -32 * ss(t / 0.4)))                                # Mak toleh bisik ke Aisyah
    k = ss((t - 0.8) / 0.5)
    add_rot(AISYAH14['hip'], (-6 * k, 0, 0))
    add_rot(AISYAH14['head'], (18 * k, 0, 10 * k))                                  # tunduk, sorok
    R(AISYAH14['armL'], (-60 * k - 28 * (1 - k), 0, 12)); R(AISYAH14['foreL'], (-60, 0, 0))
def a04(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.22); finish_cam(p, tg, l, r, focus=H(MAK), f=2.0)
    idle(MAK, 'mak', t, sc)
    add_rot(MAK['hip'], (0, -3 * ss((t - 0.2) / 0.6), 0)); add_rot(MAK['head'], (0, 0, 6 * math.sin(t * 0.9)))
def a05(t, D, sc):
    p, tg, l, r = cam_move('orbit', ss(t / D), 14); finish_cam(p, tg, l, r, focus=H(DANISH) if t < D * 0.6 else H(AISYAH14), f=2.6)
    idle(DANISH, 'danish', t, sc); idle(AISYAH14, 'aisyah', t, sc)
    add_rot(DANISH['armR'], (5 * math.sin(t * 3), 0, 0))
    if speaking(sc, 'aisyah', sc['start'] + t): add_rot(AISYAH14['head'], (0, 0, -15)); face(AISYAH14, 'curious')
def a06(t, D, sc):
    wk = ss(t / 1.2); RAJA['root'].location = vl((LX + 3.4, 0.9, 0), (LX + 1.5, 0.6, 0), wk)
    if wk < 0.99: walk(RAJA, t); R(RAJA['armR'], (-80, 0, 0)); R(RAJA['foreR'], (-30, 0, 0))
    R(RAJA['root'], (0, 0, lerp(-90, -30, ss((t - 1.0) / 0.5))))
    R(DOOR, (0, 0, -80 * ss(t / 0.4)))
    k = ss((t - 1.6) / (D - 1.6))                                                   # zoom ke poster
    p, tg, l, r = cam_move('truck', ss(t / 1.4), by=(0.9, 0.4, 0), tgk=0.5)
    post = Vector((LX + 1.45, 0.25, 1.15))
    finish_cam(p.lerp(Vector((LX + 1.2, -1.1, 1.3)), k), tg.lerp(post, k), lerp(24, 34, k), 0, focus=H(RAJA).lerp(post, k), f=2.8)
    idle(RAJA, 'raja', t, sc); idle(AISYAH14, None, t, sc); idle(DANISH, None, t, sc)
    add_rot(AISYAH14['head'], (0, 0, 20 * ss((t - 0.4) / 0.5))); add_rot(DANISH['head'], (0, 0, 15))
    if t > 1.2: R(RAJA['armR'], (-95, 0, -5)); R(RAJA['foreR'], (-40, 0, 0))
def a07(t, D, sc):
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(0, 0.5, -0.3)); finish_cam(p, tg, l, r, focus=H(AISYAH14), f=2.8)
    idle(AISYAH14, None, t, sc); mouth(AISYAH14, 0.3 + 0.5 * abs(math.sin(t * 9)))
    k = ss((t - 0.6) / 0.6); face(AISYAH14, 'excited' if k > 0.5 else 'guilty')
    add_rot(AISYAH14['armL'], (-60 * k + 6 * math.sin(t * 5) * k, 0, 10 * k))
    for i, g in enumerate(GIRLS + PESERTA[:3]):
        idle(g, None, t, sc)
        if t > 1.2: R(g['armL'], (-70 + 15 * math.sin(t * 14 + i), 0, -20)); R(g['armR'], (-70 - 15 * math.sin(t * 14 + i), 0, 20)); R(g['foreL'], (-60, 0, 0)); R(g['foreR'], (-60, 0, 0))
    idle(USTAZAH, None, t, sc)
def a08(t, D, sc):
    p, tg, l, r = cam_move('truck', ss(t / D), by=(0.8, 0.4, 0), tgk=0.6); finish_cam(p, tg, l, r)
    TENT.scale = (1, 1, lerp(0.2, 1.0, ss(t / (D * 0.8))))
    idle(AISYAH14, None, t, sc); mouth(AISYAH14, 0.4 + 0.4 * abs(math.sin(t * 8)))
    add_rot(AISYAH14['armR'], (10 * math.sin(t * 6), 0, 0))
    for i, g in enumerate(GIRLS[:4]): idle(g, None, t, sc); add_rot(g['hip'], (0, 0, 0)); g['root'].location.z = 0.03 * abs(math.sin(t * 5 + i))
    if t > D * 0.8:   # high-five
        for g in GIRLS[:2]: R(g['armR'], (-170, 0, 0))
def a09(t, D, sc):
    p, tg, l, r = cam_move('crane', ss(t / D), frm=(0, 0, -0.7)); finish_cam(p, tg, l, r)
    for i, g in enumerate([AISYAH14] + GIRLS): add_rot(g['head'], (6 * ss((t - 0.4) / 0.5), 0, 0))
def a10(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('pull', u, 0.25); finish_cam(p, tg, l, r, focus=H(AISYAH14), f=3.2)
    AISYAH14['root'].location = vl((FX - 0.2, FY + 1.0, 0.05), (FX - 0.35, FY - 0.3, 0), u); walk(AISYAH14, t, a=12)
    R(AISYAH14['armR'], (-120 + 8 * math.sin(t * 3), 0, -35)); R(AISYAH14['foreR'], (-5, 0, 0))
    idle(AISYAH14, None, t, sc); mouth(AISYAH14, 0.5 * abs(math.sin(t * 7)))
    for i, g in enumerate(GIRLS[:3]):
        g['root'].location = Vector(g['root'].location) + Vector((0, -1.1 * u, 0)); walk(g, t + i, a=14)
        R(g['armL'], (-35, 0, 0)); idle(g, None, t, sc)
    FBIRD.location = Vector((FX - 1.6, FY + 2.6, 3.4 + 0.05 * math.sin(t * 3)))
def a11(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.15); finish_cam(p, tg, l, r, focus=H(MAK) if speaking(sc, 'mak', sc['start'] + t) else H(RAJA), f=3.2)
    idle(MAK, 'mak', t, sc); idle(RAJA, 'raja', t, sc); idle(AISYAH14, None, t, sc)
    if speaking(sc, 'raja', sc['start'] + t):
        R(RAJA['armR'], (-80 + 10 * math.sin(t * 3), 0, -15)); R(RAJA['foreR'], (-50 + 8 * math.sin(t * 2.3), 0, 0))
        add_rot(MAK['head'], (9 * max(0.0, math.sin(t * 4.5)), 0, 0)); face(MAK, 'happy')
    add_rot(AISYAH14['head'], (0, 0, 12 * math.sin(t * 0.7)))
def a12(t, D, sc):
    p, tg, l, r = cam_move('push', ss(t / D), 0.32); finish_cam(p, tg, l, r)
    for g in [TOKWAN] + GUESTS: idle(g, None, t, sc)
    idle(MAK, None, t, sc); idle(AISYAH14, 'aisyah', t, sc); idle(AMENG, 'ameng', t, sc)
    ta = line_start(sc, 'ameng', sc['start'] + D * 0.55) - sc['start']
    k = ss(t / 0.4)
    if t < ta - 0.3: R(AISYAH14['armR'], (lerp(-28, -165, k), 0, -10)); R(AISYAH14['foreR'], (lerp(-45, -5, k), 0, 0))   # angkat tangan
    else: doa(AISYAH14); eyes_closed(AISYAH14); mouth(AISYAH14, 0.25 + 0.2 * abs(math.sin(t * 8)))
    add_rot(TOKWAN['head'], (0, 0, -15)); add_rot(MAK['head'], (6, 0, 28)); add_rot(AMENG['head'], (0, 0, 30))
    if t > ta - 0.3: face(AMENG, 'surprised'); add_rot(AMENG['head'], (-8, 0, 0))
    if t > ta + 0.8: face(MAK, 'happy'); eyes_closed(MAK)                          # Mak sebak
def a13(t, D, sc):
    u = ss(t / D); p, tg, l, r = cam_move('drone', u, to=(0, -5, 3.5)); tg = tg + Vector((0, 0, -0.5)) * u
    finish_cam(p, tg, l, r)
    idle(AISYAH14, 'aisyah', t, sc); idle(RAJA, 'raja', t, sc); idle(AMENG, None, t, sc); idle(DANISH2, None, t, sc)
    R(AISYAH14['armR'], (-160 + 10 * math.sin(t * 6), 0, 10 * math.sin(t * 6)))
    R(RAJA['armR'], (-150 + 12 * math.sin(t * 6), 0, 20 + 10 * math.sin(t * 6)))
    R(AMENG['armL'], (-150 + 12 * math.sin(t * 6 + 1), 0, -20 - 10 * math.sin(t * 6 + 1)))
    R(DANISH2['armR'], (-155 + 12 * math.sin(t * 7 + 2), 0, 0))
    for i, g in enumerate(GIRLS + PESERTA[:4]): R(g['armR'], (-155 + 12 * math.sin(t * 6 + i), 0, 10))
    crowd_idle(t, GIRLS + PESERTA[:4])
ANIM = dict(s01=a01, s02=a02, s03=a03, s04=a04, s05=a05, s06=a06, s07=a07, s08=a08, s09=a09, s10=a10, s11=a11, s12=a12, s13=a13)

def state_at(f):
    t = (f - 1) / FPS
    sc = next((s for s in SCENES if s['start'] <= t < s['end']), SCENES[-1])
    BASE[sc['id']]()
    tl = t - sc['start']; D = sc['end'] - sc['start']
    ANIM[sc['id']](tl, D, sc)
    return sc['id']

if arg('--quick'):   # semak stills cepat tanpa bake (cloud)
    scn.render.engine = 'BLENDER_EEVEE'; scn.eevee.taa_render_samples = int(arg('--samples', 16)); scn.view_settings.view_transform = 'AgX'
    OUT = os.path.abspath(arg('--render')); os.makedirs(OUT, exist_ok=True)
    for f in [int(x) for x in arg('--stills').split(',')]:
        state_at(f); bpy.context.view_layer.update(); scn.render.filepath = os.path.join(OUT, f'f{f:05d}.png')
        bpy.ops.render.render(write_still=True); print('STILL', f, flush=True)
    sys.exit(0)
exec(_bake5.replace('LIGHTS = [SUN.data, LAMP.data, ROOML.data, PGLOW.data, SURL.data, WINL.data]',
                    'LIGHTS = [SUN.data, LAMP.data, ROOML.data, PGLOW.data, SURL.data, WINL.data] + XLIGHTS'))
