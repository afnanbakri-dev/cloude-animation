# Orang low-poly berparameter: Raja, Ameng dan pengunjung latar (lelaki, wanita bertudung, budak).
# Kunci pulangan sama dengan person() lama (EP3/EP4) + foreL/foreR.
PEOPLE = {
    'raja':  dict(kind='melayu', skin='#c48a5f', top='#b5532b', top2='#9a4422', pants='#b5532b', sampin='#1f4a3d',
                  gold='#d4a53a', shoe='#6e4730', hat='kopiah', hatc='#f3efe6', beard=True),
    'ameng': dict(kind='hoodie', skin='#d39c74', top='#2f7f7a', top2='#256863', pants='#34465e', shoe='#f0f0ea',
                  hat='cap', hatc='#1d1d22'),
}
def person(name, *a, loc=(0, 0, 0), face=0, spec=None, scale=1.0, **kw):
    c = dict(PEOPLE.get(name, {})); c.update(spec or {})
    c.setdefault('hair', '#1a120d'); c.setdefault('sole', '#c9c9c0'); c.setdefault('top2', c.get('top'))
    c.setdefault('gold', '#d4a53a'); c.setdefault('shoe', '#3a2a20'); c.setdefault('pants', '#34465e')
    kind = c['kind']; sk = c['skin']; top = c['top']
    root = emp(loc, name=name, rot=(0, 0, face)); root.scale = (scale,) * 3
    hip = emp((0, 0, 0.86), root, name + '_hip')
    V = 8
    # kaki
    for s in (-1, 1):
        lx = 0.092 * s
        if kind == 'kurung':
            box(c['shoe'], (lx, -0.04, -0.84), (0.1, 0.22, 0.05), parent=hip)
        else:
            cyl(c['pants'], (lx, 0, -0.39), 0.088, 0.8, parent=hip, r2=0.072, v=V)
            if kind == 'melayu':
                box(sk, (lx, -0.035, -0.825), (0.085, 0.2, 0.06), parent=hip)
                box(c['shoe'], (lx, -0.04, -0.855), (0.105, 0.25, 0.025), parent=hip)
            else:
                box(c['shoe'], (lx, -0.04, -0.825), (0.11, 0.27, 0.08), parent=hip)
                box(c['sole'], (lx, -0.04, -0.86), (0.116, 0.28, 0.022), parent=hip)
    # badan
    if kind == 'melayu':
        cyl(top, (0, 0, 0.08), 0.215, 0.76, parent=hip, r2=0.185, v=V, scl=(1, 0.68, 1))
        ico(top, (0, 0, 0.44), 0.2, sub=2, scl=(1.1, 0.66, 0.3), parent=hip)
        if c.get('sampin'):
            cyl(c['sampin'], (0, 0, -0.08), 0.228, 0.3, parent=hip, r2=0.205, v=V, scl=(1, 0.71, 1))
            for zz in (-0.17, 0.0): cyl(c['gold'], (0, 0, zz), 0.229, 0.018, parent=hip, v=V, scl=(1, 0.72, 1))
        cyl(top, (0, 0, 0.53), 0.06, 0.05, parent=hip, v=V)
        for zz in (0.45, 0.39, 0.33): ico(c['gold'], (0, -0.13, zz), 0.011, sub=1, parent=hip)
    elif kind == 'kurung':
        cyl(c['skirt'], (0, 0, -0.42), 0.25, 0.86, parent=hip, r2=0.2, v=V, scl=(1, 0.75, 1))
        cyl(top, (0, 0, 0.1), 0.24, 0.72, parent=hip, r2=0.18, v=V, scl=(1, 0.72, 1))
        ico(top, (0, 0, 0.44), 0.19, sub=2, scl=(1.08, 0.66, 0.3), parent=hip)
    else:  # hoodie / tshirt
        cyl(top, (0, 0, 0.2), 0.205, 0.5, parent=hip, r2=0.188, v=V, scl=(1, 0.68, 1))
        ico(top, (0, 0, 0.44), 0.2, sub=2, scl=(1.1, 0.66, 0.3), parent=hip)
        cyl(c['top2'], (0, 0, -0.04), 0.207, 0.06, parent=hip, v=V, scl=(1, 0.69, 1))
        if kind == 'hoodie':
            ico(c['top2'], (0, 0.09, 0.53), 0.15, sub=2, scl=(1.2, 0.75, 0.48), parent=hip)
            box(c['top2'], (0, -0.125, 0.1), (0.2, 0.025, 0.12), parent=hip)
            for s in (-1, 1): cyl('#f3efe6', (0.04 * s, -0.133, 0.4), 0.007, 0.13, parent=hip, v=6)
        else:
            cyl(c['top2'], (0, 0, 0.52), 0.06, 0.03, parent=hip, v=V)
    # kepala
    head = emp((0, 0, 0.45), hip, name + '_head'); head.scale = (1.2, 1.2, 1.2)
    cyl(sk, (0, 0, 0.04), 0.046, 0.1, parent=head, v=V)
    ico(sk, (0, 0, 0.19), 0.128, sub=2, scl=(0.88, 0.95, 1.08), parent=head)
    ico(sk, (0, -0.02, 0.12), 0.085, sub=2, scl=(0.95, 0.95, 0.7), parent=head)
    for s in (-1, 1):
        ico(sk, (0.112 * s, 0.0, 0.18), 0.03, sub=1, scl=(0.4, 0.75, 1.0), parent=head)
    eyes, brows = [], []
    for s in (-1, 1):
        ey = emp((0.042 * s, -0.113, 0.205), head, f'{name}_eye{s}')
        ico('#f4efe8', (0, 0.002, 0), 0.017, sub=2, scl=(1.1, 0.3, 0.72), parent=ey)
        ico('#2a1810', (0, -0.004, -0.001), 0.0115, sub=2, scl=(1, 0.3, 1.05), parent=ey)
        ico('#ffffff', (-0.004, -0.008, 0.004), 0.003, sub=1, parent=ey)
        box(sk, (0, -0.001, 0.0145), (0.042, 0.02, 0.012), rot=(15, 0, 0), parent=ey)
        eyes.append(ey)
        bw = emp((0.043 * s, -0.116, 0.238), head, f'{name}_brow{s}')
        box(c['hair'], (0, 0, 0), (0.04, 0.01, 0.008), rot=(0, 6 * s, 0), parent=bw)
        brows.append(bw)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.02, radius2=0.0, depth=0.04)
    _fin(bpy.context.object, sk, (0, -0.127, 0.175), (80, 0, 45), (1, 1, 1), head, None)
    mo = emp((0, -0.122, 0.142), head, name + '_mouth')
    mc = emp((0, 0, 0), mo, name + '_mc')
    box('#4a1812', (0, 0, 0), (0.034, 0.012, 0.7), parent=mc)
    mc.scale = (1, 1, 0.014)
    box('#a8665a', (0, 0.002, 0.008), (0.042, 0.01, 0.006), parent=mo)
    corners = []
    for s in (-1, 1):
        cn = emp((0.022 * s, 0, 0), mo, f'{name}_mcorner{s}')
        box('#8a4a3a', (0.005 * s, 0, 0), (0.012, 0.012, 0.006), parent=cn)
        corners.append(cn)
    hat = c.get('hat')
    if hat != 'tudung':
        ico(c['hair'], (0, 0.014, 0.228), 0.124, sub=2, scl=(0.93, 0.98, 0.78), parent=head)
    if c.get('beard'):
        ico('#1f1712', (0, -0.012, 0.1), 0.1, sub=2, scl=(1.02, 0.97, 0.52), parent=head)
        box('#1f1712', (0, -0.126, 0.152), (0.055, 0.014, 0.012), parent=head)
        for s in (-1, 1): ico('#1f1712', (0.092 * s, -0.035, 0.155), 0.035, sub=1, scl=(0.5, 1, 1.4), parent=head)
    if hat == 'kopiah':
        cyl(c['hatc'], (0, 0.004, 0.282), 0.117, 0.09, parent=head, v=12)
        cyl('#e2dccd', (0, 0.004, 0.326), 0.112, 0.006, parent=head, v=12)
    elif hat == 'cap':
        ico(c['hatc'], (0, 0.006, 0.255), 0.126, sub=2, scl=(0.95, 1.02, 0.6), parent=head)
        box(c['hatc'], (0, 0.14 * c.get('capdir', 1), 0.235), (0.16, 0.11, 0.012), rot=(-10 * c.get('capdir', 1), 0, 0), parent=head)
    elif hat == 'tudung':
        ico(c['hatc'], (0, 0.03, 0.205), 0.14, sub=2, scl=(1.0, 0.95, 1.1), parent=head)        # tudung kepala
        cyl(c['hatc'], (0, 0.0, -0.02), 0.08, 0.2, parent=head, r2=0.2, v=V, scl=(1, 0.85, 1), rot=(180, 0, 0))  # labuh ke bahu
    # tangan
    arms, fores = [], []
    for s in (-1, 1):
        sh = emp((0.228 * s, 0, 0.44), hip, f'{name}_arm{s}')
        ico(top, (0, 0, -0.03), 0.062, sub=2, parent=sh)
        cyl(top, (0, 0, -0.135), 0.064, 0.26, parent=sh, r2=0.056, v=V)
        fo = emp((0, 0, -0.265), sh, f'{name}_fore{s}')
        ico(top, (0, 0, 0), 0.057, sub=2, parent=fo)
        cyl(top, (0, 0, -0.11), 0.056, 0.22, parent=fo, r2=0.048, v=V)
        cyl(c['top2'], (0, 0, -0.215), 0.05, 0.03, parent=fo, v=V)
        ico(sk, (0, 0, -0.275), 0.05, sub=2, scl=(0.55, 0.9, 1.15), parent=fo)
        ico(sk, (0.01 * -s, -0.035, -0.255), 0.018, sub=1, scl=(0.8, 0.8, 1.4), rot=(30, 0, 0), parent=fo)
        arms.append(sh); fores.append(fo)
    return dict(root=root, hip=hip, head=head, armL=arms[1], armR=arms[0], foreL=fores[1], foreR=fores[0],
                eyeL=eyes[1], eyeR=eyes[0], browL=brows[1], browR=brows[0], mc=mc, cL=corners[1], cR=corners[0],
                name=name, bz=0.238)
