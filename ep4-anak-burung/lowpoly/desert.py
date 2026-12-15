# ---------- set 2: Padang pasir senja (x=200) ----------
HX = 200
lowground('#d2a26a', (HX, 10, 0), 90, seg=22, amp=0.35, seed=5)
lowground('#c48f58', (HX, 0, 0.05), 16, seg=10, amp=0.06, seed=6)
for p in ((-30, 50, 16), (-6, 60, 22), (22, 55, 18), (42, 45, 12), (-46, 40, 10)):
    cyl('#b67a48', (HX + p[0], p[1], p[2] / 2), p[2] * 1.1, p[2], r2=0, v=5)
for i in range(16):
    ico('#8a5a36', (HX + random.uniform(-12, 12), random.uniform(-2, 20), 0.1), random.uniform(0.2, 0.6), scl=(1, 1, 0.6))
ico('#fff0c0', (HX - 12, 70, 14), 4, emit=3)
for p, rz, c in (((-5, 8), 20, '#7a5233'), ((-1.5, 11), -10, '#e8dcc8'), ((4.5, 9), 15, '#8a5a36'), ((8, 13), -25, '#e8dcc8')):
    tent((HX + p[0], p[1], 0), rz, c)
FIRE = emp((HX + 1.2, 6, 0.1))
for i in range(5): cyl('#5d3a1f', (0, 0, 0.05), 0.04, 0.6, rot=(0, 90, i * 36), parent=FIRE, v=4)
cyl('#ff9a3a', (0, 0, 0.25), 0.2, 0.45, parent=FIRE, r2=0, v=5, emit=6)
bpy.ops.object.light_add(type='POINT', location=(HX + 1.2, 6, 0.8)); FL = bpy.context.object; FL.data.energy = 200; FL.data.color = (1, 0.6, 0.3)
for p, rz in (((0, 5.2), 10), ((2.4, 5.4), 160), ((1.0, 7.4), -80), ((-0.8, 6.6), 40)):
    shadowfig((HX + p[0], p[1], 0.06), rz, length=1.6)
DBUSH = bush((HX - 0.6, 1.6, 0), 1.0)
DNEST = nest((HX - 0.35, 1.45, 1.05))
DCH = [chick((HX - 0.42, 1.4, 1.15), -90), chick((HX - 0.26, 1.52, 1.15), -110)]
DMOM = bird('dmom', (HX, -40, -50), 0, 1.2, 'up')
HANDS = [hand((HX, -40, -50), (0, 0, 0)), hand((HX, -40, -50), (0, 0, 0))]
DORB = orb((HX + 9, 4, 1.4), 0)
# busut semut, tanah hangus
ANT = emp((HX - 6, -1, 0.07))
cyl('#2b1d14', (0, 0, 0), 1.3, 0.02, parent=ANT, v=12, scl=(1.3, 1, 1))
cyl('#3b2a20', (0.9, 0.5, 0), 0.6, 0.025, parent=ANT, v=9)
cyl('#a06a3e', (0, 0, 0.22), 0.45, 0.45, parent=ANT, r2=0.12, v=8)
cyl('#5d3a1f', (0, 0, 0.45), 0.09, 0.03, parent=ANT, v=8)
for i in range(26):
    a = random.uniform(0, 6.28); d = random.uniform(0.5, 1.9)
    ico('#1a110d', (math.cos(a) * d, math.sin(a) * d * 0.8, 0.03), 0.025, scl=(1.6, 1, 0.8), rot=(0, 0, math.degrees(a)), parent=ANT)
for i in range(8):
    box('#3b2a20', (random.uniform(-1.4, 1.4), random.uniform(-1, 1), 0.03), (0.4, 0.05, 0.05), rot=(0, 0, random.uniform(0, 180)), parent=ANT)

# ---------- set 3: Set gelap (x=600) untuk tajuk & sabda ----------
DX = 600
box('#2a1c16', (DX, 0, -0.05), (40, 40, 0.1))
TNEST = nest((DX, 0, 0.6))
box('#3b2a20', (DX, 0, 0.27), (0.9, 0.9, 0.54))
TCH = [chick((DX - 0.1, -0.03, 0.72), -80, 1.4), chick((DX + 0.1, 0.05, 0.72), -100, 1.4)]
bpy.ops.object.light_add(type='SPOT', location=(DX, -2.5, 4)); SP = bpy.context.object
SP.data.energy = 600; SP.data.spot_size = math.radians(40); SP.data.color = (1, 0.75, 0.45)
SP.rotation_euler = (math.radians(32), 0, 0)
SORB = orb((DX + 20, 0, 2.4), 300)

