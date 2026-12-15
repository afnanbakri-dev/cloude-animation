def shadowfig(loc, rotz, parent=None, length=2.2, col='#6e4428'):
    # bayang orang di atas tanah (tiada figura)
    r = emp(loc, parent, rot=(0, 0, rotz))
    box(col, (length * 0.55, 0, 0.02), (length * 0.7, 0.34, 0.02), parent=r)
    box(col, (length * 0.12, 0.09, 0.02), (length * 0.3, 0.1, 0.02), parent=r)
    box(col, (length * 0.12, -0.09, 0.02), (length * 0.3, 0.1, 0.02), parent=r)
    cyl(col, (length * 0.98, 0, 0.02), 0.16, 0.02, parent=r, v=8)
    return r

if '--real' in ARGS:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chars.py')).read())

# ---------- aset baru EP4 ----------
def bird(name, loc, face=0, s=1.0, wings='open'):
    """Burung humarah kecil kemerahan. wings: open / up / fold"""
    root = emp(loc, name=name, rot=(0, 0, face)); root.scale = (s,) * 3
    ico('#c4553a', (0, 0, 0), 0.16, scl=(1.35, 0.85, 0.85), sub=1, parent=root)
    ico('#e8b08a', (0.04, 0, -0.06), 0.11, scl=(1.1, 0.8, 0.6), parent=root)
    ico('#c4553a', (0.19, 0, 0.11), 0.1, sub=1, parent=root)
    cyl('#e0b84a', (0.31, 0, 0.1), 0.035, 0.1, rot=(0, 90, 0), parent=root, r2=0, v=5)
    for sy in (-1, 1): ico('#1a110d', (0.25, 0.07 * sy, 0.14), 0.02, parent=root)
    box('#8a3420', (-0.24, 0, 0.02), (0.22, 0.12, 0.03), rot=(0, -15, 0), parent=root)
    for sy in (-1, 1): cyl('#7a4c2c', (0.02, 0.05 * sy, -0.2), 0.012, 0.12, parent=root, v=4)
    for sy in (-1, 1):
        pv = emp((0, 0.1 * sy, 0.05), root)
        box('#a8452a', (-0.03, 0.17 * sy, 0), (0.24, 0.34, 0.025), parent=pv)
        box('#7a3020', (-0.12, 0.22 * sy, 0.005), (0.1, 0.26, 0.026), parent=pv)
        a = {'open': 8, 'up': 55, 'fold': -70}[wings]
        R(pv, (a * sy, 0, 0))
    return root

def chick(loc, face=0, s=1.0, parent=None):
    r = emp(loc, parent, rot=(0, 0, face)); r.scale = (s,) * 3
    ico('#e9c9a2', (0, 0, 0), 0.07, sub=2, scl=(1.1, 1, 0.95), parent=r)
    ico('#f0d6b4', (0.03, 0, 0.07), 0.05, sub=2, parent=r)
    cyl('#e0761f', (0.085, 0, 0.075), 0.018, 0.04, rot=(0, 90, 0), parent=r, r2=0, v=5)
    for sy in (-1, 1): ico('#1a110d', (0.065, 0.025 * sy, 0.09), 0.009, parent=r)
    return r

def nest(loc, parent=None):
    r = emp(loc, parent)
    cyl('#8a5a36', (0, 0, 0), 0.24, 0.12, parent=r, r2=0.32, v=9)
    cyl('#5d3a1f', (0, 0, 0.055), 0.24, 0.02, parent=r, v=9)
    for i in range(10):
        a = i * 36
        box('#a06a3e', (math.cos(math.radians(a)) * 0.29, math.sin(math.radians(a)) * 0.29, 0.05), (0.2, 0.02, 0.02), rot=(0, 10, a + 90), parent=r)
    return r

def bush(loc, s=1.0, col='#56722f'):
    r = emp(loc); r.scale = (s,) * 3
    cyl('#6e4730', (0, 0, 0.5), 0.08, 1.0, parent=r, v=5)
    cyl('#6e4730', (0.25, 0, 1.0), 0.04, 0.6, rot=(0, 50, 0), parent=r, v=4)
    for p, rr in (((-0.3, 0.1, 1.2), 0.5), ((0.1, 0.2, 1.45), 0.55), ((0.45, 0.25, 1.15), 0.4), ((-0.05, 0.35, 0.9), 0.45)):
        ico(col, p, rr, sub=1, scl=(1, 1, 0.8), parent=r)
    return r

def hand(loc, rot, parent=None):
    """Tangan sahabat: lengan jubah putih + tangan berjari, tiada wajah."""
    r = emp(loc, parent, rot=rot)
    cyl('#f3efe6', (0, 0, 0.3), 0.062, 0.5, parent=r, v=18, r2=0.085)
    ico('#c99067', (0, 0, 0.02), 0.045, sub=2, scl=(0.5, 1, 1.15), parent=r)
    for i, yy in enumerate((-0.022, -0.007, 0.008, 0.022)):
        cyl('#c99067', (0, yy, -0.045), 0.0105, 0.07, parent=r, v=8)
    cyl('#c99067', (0.012, -0.03, 0.025), 0.011, 0.06, rot=(40, 0, 0), parent=r, v=8)
    return r

def orb(loc, e=150):
    r = emp(loc)
    ico('#ffd27a', (0, 0, 0), 0.2, sub=2, parent=r, emit=2.5)
    for i in range(18):
        ico('#ffe9a8', (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1)), random.uniform(0.02, 0.05), parent=r, emit=5)
    bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); L = bpy.context.object
    L.parent = r; L.data.energy = e; L.data.color = (1, 0.88, 0.6); L.data.shadow_soft_size = 0.5
    return r

def tent(loc, rotz=0, col='#7a5233'):
    r = emp(loc, rot=(0, 0, rotz))
    cyl(col, (0, 0, 0.75), 1.3, 1.5, parent=r, r2=0.05, v=4)
    box('#2b1d14', (0, -0.95, 0.4), (0.4, 0.05, 0.8), rot=(-35, 0, 0), parent=r)
    return r

