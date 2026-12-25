// Papan cerita EP8: satu gambar bagi setiap babak, guna enjin, watak dan set asas EP7.
import * as THREE from 'three';
import { Engine, v3, mat, RIM, RIMK, rng, noise, ss, lerp } from '../../ep7-tempayan-emas/anim/engine.js';
import { CAST } from '../../ep7-tempayan-emas/anim/people.js';
import * as S from '../../ep7-tempayan-emas/anim/sets.js';
const q = new URLSearchParams(location.search), w = +(q.get('w') || 720), h = +(q.get('h') || 1280), PI = Math.PI, C = s => new THREE.Color(s);
await document.fonts.load('800 40px "Baloo 2"');
const E = new Engine(document.getElementById('c'), w, h);
const add = (g, geo, m, p = [0, 0, 0], r = [0, 0, 0], s = 1) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.rotation.set(...r); Array.isArray(s) ? o.scale.set(...s) : o.scale.setScalar(s); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
const box = (...a) => new THREE.BoxGeometry(...a), cyl = (...a) => new THREE.CylinderGeometry(...a), ico = (r, d = 0) => new THREE.IcosahedronGeometry(r, d);

// ---- cahaya
const day = { expo: 1.0, bloom: .15, sat: 1.05, con: .3, gain: [1.035, 1, .94], lift: [.02, .01, .03] };
const LOOK = {
  now: { sun: [-3.2, 5, 4.4], sc: '#ffe3bd', si: 3.1, hs: '#c4dcf5', hg: '#8f9a5e', hi: 1.25, fog: ['#dfe6dc', 30, 200], env: ['#9cc4e8', '#8a9a5a', '#ffd9a0'], rim: ['#ffe0b0', .5], pp: { ...day, bloom: .1 } },
  gurun: { sun: [-3.6, 3.6, 3], sc: '#ffd49a', si: 3.2, hs: '#c0d8ea', hg: '#c08a55', hi: 1.05, fog: ['#ffe2b4', 18, 130], env: ['#a9cfe0', '#c08a50', '#ffcf86'], rim: ['#ffcf90', .8], pp: day },
  harrah: { sun: [3.8, 3.6, 2.4], sc: '#ffdcae', si: 2.3, hs: '#a9c3d8', hg: '#5f5a58', hi: 1.05, fog: ['#b9c4c6', 14, 100], env: ['#8fb0c6', '#4a4646', '#ffd6a0'], rim: ['#cfe6ff', .8], pp: { ...day, gain: [.98, 1, 1.03], bloom: .2, expo: 1.08 } },
  kebun: { sun: [-3.6, 4, 3.4], sc: '#ffe0a6', si: 3.3, hs: '#c8e2ea', hg: '#7d9a4e', hi: 1.1, fog: ['#f4ecc0', 18, 120], env: ['#a9d6e4', '#6f8f45', '#ffd98a'], rim: ['#ffe39a', .8], pp: { ...day, sat: 1.1 } },
};

// ---- prop
const water = () => mat('#3fa9bd', { rough: .08, env: 1.5, emissive: '#1b6f86', ei: .35, side: 2, rim: .6 });
function ribbon(pts, wd, m, y) { const c = new THREE.CatmullRomCurve3(pts.map(p => v3(p[0], 0, p[1]))), n = 90, p = [], ix = []; for (let i = 0; i <= n; i++) { const a = c.getPoint(i / n), t = c.getTangent(i / n), k = wd * (1 + .16 * Math.sin(i * .9)); p.push(a.x - t.z * k, y, a.z + t.x * k, a.x + t.z * k, y, a.z - t.x * k); if (i < n) { const b = i * 2; ix.push(b, b + 1, b + 2, b + 1, b + 3, b + 2); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); const o = new THREE.Mesh(g, m); o.receiveShadow = true; return o; }
function channel(g, pts, wd, bank, r) { m2.side = 2; g.add(ribbon(pts, wd * 1.75, bank, .018), ribbon(pts, wd, water(), .034)); const c = new THREE.CatmullRomCurve3(pts.map(p => v3(p[0], 0, p[1]))); for (let i = 0; i < 90; i++) { const u = r(), a = c.getPoint(u), t = c.getTangent(u), s = r() < .5 ? 1 : -1, k = wd * (1.35 + r() * .5); add(g, ico(1), stone[i % 3], [a.x - t.z * k * s, .03, a.z + t.x * k * s], [r() * 3, r() * 6, 0], [.05 + r() * .07, .04 + r() * .03, .05 + r() * .05]); } for (let i = 0; i < 60; i++) { const u = r(), a = c.getPoint(u), t = c.getTangent(u), k = (r() - .5) * wd * 1.4; add(g, box(.012, .003, .16 + r() * .2), foam, [a.x - t.z * k, .042, a.z + t.x * k], [0, Math.atan2(t.x, t.z), 0]).castShadow = false; } }
const m2 = mat('#7a5232', { flat: true, side: 2 }), stone = ['#b99f78', '#a48a66', '#cbb28a'].map(c => mat(c, { flat: true })), foam = mat('#e8fbff', { emissive: '#bfeeff', ei: .5 });
function bigCloud(seed, col, em, ei) { const r = rng(seed), g = new THREE.Group(), m = mat(col, { flat: true, rim: 1, emissive: em, ei }); for (let i = 0; i < 26; i++) { const a = r() * PI * 2, d = Math.sqrt(r()), s = (1 - d * .55) * (.7 + r() * .4); const o = add(g, ico(1, 1), m, [Math.cos(a) * d * 2.5, Math.max(0, (1 - d) * .8 * r()) + s * .25, Math.sin(a) * d * 1.1], [r() * 3, r() * 3, 0], [s * 1.15, s * .8, s]); o.castShadow = false; } return g; }
function rays(g, p, n, L, wd, a, col = '#ffe7a8') { const r = rng(4); for (let i = 0; i < n; i++) { const geo = new THREE.PlaneGeometry(1, 1, 1, 8), c = [], P = geo.attributes.position; for (let j = 0; j < P.count; j++) { const v = P.getY(j) + .5, k = Math.pow(v, 1.4) * a; c.push(k, k, k); P.setX(j, P.getX(j) * lerp(2.3, 1, v)); } geo.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); const t = (i / (n - 1) - .5) * 2, m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, vertexColors: true, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: 2, fog: false })); m.scale.set(wd * (.25 + r() * .4), L, 1); m.position.set(p[0] + t * wd * 1.9, p[1] - L / 2, p[2] + r() * .4); m.rotation.z = t * .32; g.add(m); } }
function rain(g, n, c, sz, seed = 5) { const r = rng(seed), I = new THREE.InstancedMesh(box(.011, .34, .011), new THREE.MeshBasicMaterial({ color: '#dff4ff', transparent: true, opacity: .62, depthWrite: false }), n), T = new THREE.Object3D(); for (let i = 0; i < n; i++) { T.position.set(c[0] + (r() - .5) * sz[0], c[1] + (r() - .5) * sz[1], c[2] + (r() - .5) * sz[2]); T.rotation.z = -.1; T.scale.y = .6 + r() * .9; T.updateMatrix(); I.setMatrixAt(i, T.matrix); } I.frustumCulled = false; g.add(I); }
function note(v = 'RM10', a = '#d8584a', b = '#f2988a') { const n = S.rm50(), c = document.createElement('canvas'); c.width = 512; c.height = 256; const x = c.getContext('2d'), G = x.createLinearGradient(0, 0, 512, 256); G.addColorStop(0, a); G.addColorStop(1, b); x.fillStyle = G; x.fillRect(0, 0, 512, 256); x.strokeStyle = '#fff3ea'; x.lineWidth = 10; x.strokeRect(16, 16, 480, 224); x.globalAlpha = .35; x.lineWidth = 3; for (let i = 0; i < 9; i++) { x.beginPath(); x.arc(385, 128, 12 + i * 11, 0, 7); x.stroke(); } x.globalAlpha = 1; x.fillStyle = '#fff'; x.font = '800 118px "Baloo 2"'; x.textBaseline = 'middle'; x.fillText(v, 40, 138); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; n.material.map = t; n.castShadow = true; return n; }
const fry = [mat('#e39a35', { flat: true, rough: .7, rim: .8 }), mat('#cf7f26', { flat: true, rough: .7, rim: .8 }), mat('#efb04c', { flat: true, rough: .7, rim: .8 })];
const pisang = (g, i, p, r, s = 1) => add(g, ico(1, 1), fry[i % 3], p, r, [.03 * s, .024 * s, .085 * s]);
function basket(fruit, seed) { const g = new THREE.Group(), r = rng(seed), a = mat('#b98247', { flat: true, side: 2 }), b = mat('#8f5f31', { flat: true }); add(g, new THREE.CylinderGeometry(.21, .155, .24, 18, 3, true), a, [0, .12, 0]); add(g, cyl(.155, .155, .02, 18), a, [0, .01, 0]); for (const y of [.05, .12, .19, .24]) add(g, new THREE.TorusGeometry(.157 + y * .225, .011, 6, 26), b, [0, y, 0], [PI / 2, 0, 0]); for (let i = 0; i < 34; i++) { const t = r() * 7, d = Math.sqrt(r()) * .17; add(g, ico(1, 1), fruit[i % fruit.length], [Math.cos(t) * d, .21 + (1 - d / .17) * .1 + r() * .02, Math.sin(t) * d], [r() * 3, r() * 3, 0], .043 + r() * .014); } return g; }
const fr = { delima: ['#c93b34', '#d9553f', '#b22d2f'], tin: ['#7a4a8a', '#8d5b9b', '#643b75'], hijau: ['#9cb83f', '#b4cb52', '#e2b93b'] }; for (const k in fr) fr[k] = fr[k].map(c => mat(c, { flat: true, rough: .5, rim: .9 }));
const GR = ['#4f9a3a', '#63b045', '#3f8534', '#7cc255'];
function lush(g, r, o) {   // rumput, sayur, pokok buah
  const t = S.terrain(o.w, o.d, 60, 40, (x, z) => { const k = Math.hypot(x / o.w * 2, z / o.d * 2); return k > .97 ? -.3 : .012; }, (x, z, i) => C(['#6fae48', '#7dbb52', '#64a142'][i % 3])); t.position.set(o.x, 0, o.z); t.receiveShadow = true; g.add(t);
  const lm = GR.map(c => mat(c, { flat: true, rim: 1.2, side: 2 })), soil = mat('#80552f', { flat: true });
  for (const [x, z, L, rot] of o.beds || []) { const b = new THREE.Group(); add(b, box(L, .1, .5), soil, [0, .04, 0]); for (let i = 0; i < L / .3; i++) for (const s of [-.12, .13]) { const X = -L / 2 + .16 + i * .3, k = .8 + r() * .5; for (let j = 0; j < 6; j++) { const a = j / 6 * 7 + r(), f = add(b, ico(1), lm[(i + j) % 4], [X + Math.cos(a) * .06, .15 + r() * .05, s + Math.sin(a) * .06], [Math.sin(a) * .8, 0, -Math.cos(a) * .8], [.035 * k, .11 * k, .06 * k]); } if ((i * 7 + (s > 0 ? 3 : 0)) % 4 === 0) add(b, ico(.04, 1), fr.delima[i % 3], [X, .24, s + .06]); } b.position.set(x, 0, z); b.rotation.y = rot || 0; g.add(b); }
  for (const [x, z, s] of o.trees || []) { const p = S.tree(r, { h: 1.5, s: 1.05, n: 8, trunk: '#7a5236', leaf: GR }); p.position.set(x, 0, z); p.scale.setScalar(s); g.add(p); for (let i = 0; i < 16; i++) { const a = r() * 7, y = r() * .9; add(p, ico(.085, 1), (i % 2 ? fr.delima : fr.hijau)[i % 3], [Math.cos(a) * 1.35, 1.3 + y, Math.sin(a) * 1.35]); } }
  for (const [x, z, s] of o.palms || []) { const p = S.palm(r, 3.4); p.position.set(x, 0, z); p.scale.setScalar(s || 1); g.add(p); }
  g.add(S.tufts(1100, r, () => { const a = r() * 7, d = Math.sqrt(r()) * .47; return [o.x + Math.cos(a) * d * o.w, .01, o.z + Math.sin(a) * d * o.d, .7 + r()]; }, GR));
}

// ---- set
function world(L, g) { const s = new THREE.Scene(), sun = new THREE.DirectionalLight(L.sc, L.si), k = L.sh || 5.5; sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -k, right: k, top: k, bottom: -k, near: .5, far: 40 }); sun.shadow.radius = 3.5; sun.shadow.normalBias = .018; sun.shadow.bias = -.0004; s.add(sun, sun.target, new THREE.HemisphereLight(L.hs, L.hg, L.hi), g); s.environment = E.env(...L.env, v3(...L.sun)); s.fog = new THREE.Fog(...L.fog); return { s, sun, L, g }; }
const skyc = (g, a, b, c) => { const u = g.children[0].material.uniforms; u.a.value = C(a); u.b.value = C(b); u.c.value = C(c); };
const mk = {
  now() {
    const g = new THREE.Group(), r = rng(12); g.add(S.sky({ top: '#3f86cf', mid: '#8cc3ea', hor: '#f3e6cc', sun: '#ffd996', dir: [-.75, .55, .5], glow: .8 }));
    g.add(S.terrain(160, 160, 120, 120, (x, z) => noise(x * .1, z * .1) * .25 * ss(6, 16, Math.hypot(x, z)), (x, z, i) => Math.abs(z - 1.6 - Math.sin(x * .1)) < 1.9 ? C(['#dcb98a', '#e3c396'][i % 2]) : C(['#82ad4e', '#8cb556', '#7aa548'][i % 3])));
    for (let i = 0; i < 7; i++) { const k = S.hill(70 + r() * 40, 10 + r() * 12, 36, mat(['#6f9f63', '#7eae72', '#8bb98a'][i % 3], { flat: true, rim: .2 }), i + 2); k.position.set(-100 + i * 34, -1, -62 - (i % 3) * 12); g.add(k); }
    const cm = mat('#fff', { flat: true, rim: .4, emissive: '#cfe0f0', ei: .25 }); for (let i = 0; i < 7; i++) { const c = S.cloud(r, cm); c.position.set(-60 + i * 20, 20 + r() * 14, -80); c.scale.setScalar(3 + r() * 2.5); g.add(c); }
    for (const [x, z, s] of [[-4.6, -6, 1], [4.8, -5, 1.1], [-8, -10, 1.3], [8.4, -10, 1.3], [1.5, -13, 1.3], [-2.6, -12, 1.1], [13, -9, 1.2], [-13, -7, 1.2]]) { const t = S.tree(r, { h: 2.2, s: 1.5 }); t.position.set(x, 0, z); t.scale.setScalar(s); g.add(t); }
    g.add(S.tufts(900, r, () => { let x = (r() - .5) * 24, z = -1 - r() * 14; return [x, 0, z, .8 + r()]; }, ['#7fb04a', '#93c25a', '#6a9c40']));
    // gerai
    const wd = mat('#b87b47', { flat: true, rough: .6 }), dk = mat('#7a4d2c', { flat: true }), cr = mat('#fff1d2', { flat: true, side: 2 }), rd = mat('#d8563c', { flat: true, side: 2 });
    add(g, box(1.9, .06, .66), wd, [0, .8, .62]); for (let i = 0; i < 9; i++) add(g, box(.2, .62, .04), i % 2 ? wd : mat('#c98d55', { flat: true }), [-.84 + i * .21, .47, .92]); for (const x of [-.9, .9]) { add(g, box(.05, .8, .05), dk, [x, .4, .34]); add(g, cyl(.028, .028, 2.25, 8), dk, [x, 1.15, .34]); }
    for (let i = 0; i < 10; i++) { const m = i % 2 ? cr : rd; add(g, box(.21, .02, 1.05), m, [-.945 + i * .21, 2.3, .72], [.26, 0, 0]); add(g, cyl(.105, .105, .02, 12, 1, false, -PI / 2, PI), m, [-.945 + i * .21, 2.165, 1.225], [PI / 2, 0, 0]); }
    const sg = S.sign('GORENG PISANG\nAMENG', 1.25, .4, { bg: '#1f6a3a', fg: '#fff3c9', fs: 135 }); sg.position.set(0, .5, .945); g.add(sg);
    add(g, box(.62, .03, .36), mat('#c9d2d4', { metal: .6, rough: .35 }), [-.52, .845, .66]); for (let i = 0; i < 26; i++) pisang(g, i, [-.76 + (i % 7) * .08, .885 + (i / 14 | 0) * .035, .57 + ((i / 7 | 0) % 2) * .17], [r() * .3, (r() - .5) * .9, r()], .95);
    g.tin = new THREE.Group(); add(g.tin, box(.24, .11, .17), mat('#2f6f8f', { rough: .5 }), [0, .055, 0]); g.tin.position.set(.74, .83, .52); g.add(g.tin); return g;
  },
  gurun() { const g = S.story({ seed: 41, village: false, spots: [[-7, -13, 'p', 1.1], [9, -17, 't'], [-15, -22, 't'], [13, -24, 'p']] }); g.children.filter(c => c.isGroup).forEach(c => { if (g.cl.some(x => x[0] === c)) c.visible = false; }); const c = g.cd = bigCloud(7, '#fff6e2', '#ffd98a', .42); g.add(c); return g; },
  harrah() {
    const g = S.story({ seed: 43, village: false, spots: [[-9, -15, 't'], [10, -18, 't']] }), r = rng(6); skyc(g, '#4d7894', '#8fb0bf', '#e9dcc0');
    g.add(S.terrain(34, 26, 70, 54, (x, z) => .03 + Math.abs(noise(x * 1.3, z)) * .05 - (Math.hypot(x / 17, z / 13) > .94 ? .4 : 0), (x, z, i) => C(['#4a4442', '#544d49', '#3f3a39', '#5d544e'][(i * 7 + (x * 5 | 0) & 3)])));
    const bk = ['#3a3636', '#4b4543', '#2f2c2d', '#5a504a'].map(c => mat(c, { flat: true, rough: .55, rim: .9 })), P = [[-3.6, -7], [-1.2, -4.6], [.6, -2.8], [-.2, -1], [.5, .8], [.1, 3.4]], cv = new THREE.CatmullRomCurve3(P.map(p => v3(p[0], 0, p[1]))).getPoints(60);
    for (let i = 0; i < 330; i++) { const x = (r() - .5) * 17, z = 3.4 - r() * 14, s = .08 + r() ** 2 * .42; if (cv.some(p => Math.hypot(p.x - x, p.z - z) < .34 + s)) continue; add(g, ico(1), bk[i % 4], [x, s * .3, z], [r() * 3, r() * 6, r()], [s, s * .7, s * .9]); }
    const ch = new THREE.Group(); ch.position.y = .1; g.add(ch); channel(ch, P, .3, mat('#5b4a3c', { flat: true, side: 2 }), r); for (const [a, b] of [[[-4, -1.4], [-.2, -1.1]], [[4, -4], [.5, -2.6]], [[3.4, .2], [.45, .5]]]) g.add(ribbon([a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .3], b], .09, water(), .11));
    const c = bigCloud(9, '#c9d3d8', '#8fa6b4', .22); c.position.set(-.2, 4.6, -5); c.scale.set(1.9, 1.5, 1.6); g.add(c); rain(g, 1500, [-.3, 2.3, -4], [8.4, 4.8, 5]);
    const sp = mat('#e8fbff', { emissive: '#cfefff', ei: .6 }); for (let i = 0; i < 130; i++) add(g, ico(.014 + r() * .016), sp, [(r() - .5) * 6, .08 + r() * .22, -1.4 - r() * 5]).castShadow = false; return g;
  },
  kebun() {
    const g = S.story({ seed: 47, village: false, spots: [[-14, -20, 't'], [15, -22, 't']] }), r = rng(8); skyc(g, '#4a9bd0', '#a7dbe6', '#fdf0c4');
    lush(g, r, { x: 0, z: -5.2, w: 17, d: 15, beds: [[-2.7, -2.1, 2.6], [2.9, -1.9, 2.8], [-2.8, -3.6, 2.8], [3, -3.5, 2.8], [-2.9, -5.2, 2.8], [3.1, -5.2, 2.8]], trees: [[-5.4, -4.4, 1.05], [5.7, -4.6, 1.1], [-3.4, -7.6, 1.15], [3.8, -7.8, 1.1], [0, -9.4, 1.2], [-6.6, -7.8, 1.2], [6.9, -8, 1.2]], palms: [[-4.5, -9.4], [2, -10.4, 1.1], [6, -10.4, .95], [-1.9, -11, 1.05]] });
    channel(g, [[1.6, 9], [.7, 5.4], [-.5, 2.8], [.1, .5], [0, -2], [.1, -7]], .24, m2, r); g.add(ribbon([[.05, -2.75], [2, -2.72], [4.4, -2.7]], .1, water(), .035), ribbon([[.05, -2.85], [-2, -2.82], [-4.4, -2.8]], .1, water(), .035), ribbon([[.05, -4.4], [2, -4.36], [4.6, -4.35]], .09, water(), .035), ribbon([[.05, -4.45], [-2, -4.4], [-4.6, -4.4]], .09, water(), .035)); return g;
  },
};
const sets = {}, set = n => sets[n] || (sets[n] = world(LOOK[n], mk[n]()));

// ---- watak: pelakon EP7, dua lelaki kisah ditukar warna supaya jadi orang baharu
function robe(base, a, b, c, d, t1, t2, sk) { const p = CAST[base](), [A, B, G, D] = [a, b, c, d].map(C); p.o.color = (i, an, r) => r.u < -.93 ? G : r.u > .02 && r.u < .18 ? D : Math.min(an, 2 * PI - an) < .16 ? B : A; for (const x of p.arms) x.l.mesh.material.color = A.clone(); for (const x of p.cuffs) x.mesh.material.color = G.clone(); p.hat.children.forEach((o, i) => o.material && o.material.color.set(i % 2 ? t2 : t1)); if (sk) p.skin.color.set(sk); return p; }
const kid = (c, d) => { const p = CAST.tamu3(), k = C(c); p.o.color = () => k; for (const a of p.arms) a.l.mesh.material.color.set(c); for (const l of p.legs) l.l.mesh.material.color.set(d); return p; };
const mkP = { raja: CAST.raja, ameng: CAST.ameng, musafir: () => robe('beli', '#c98a3c', '#f2e2bd', '#7d4a2a', '#5f3a24', '#f4ead2', '#d9a860'), tani: () => robe('jual', '#4f8a78', '#f1e6c9', '#e6c377', '#a5492f', '#fbf3df', '#e3cf9d', '#a5683f'), k1: CAST.tamu3, k2: () => kid('#4f9fb8', '#5a4a3f'), k3: () => kid('#d9604a', '#3f4f6a'), k4: () => kid('#7fae52', '#4a4458') };
const cast = {}, cam = new THREE.PerspectiveCamera(40, w / h, .08, 420); let tmp = [];
const T = 1.3;   // masa tetap; elak kelip mata
function act(st, n, P) { const p = cast[n] || (cast[n] = mkP[n]()); st.s.add(p.root); p.root.visible = true; p.update(P, P.t ?? T); p.root.updateMatrixWorld(true); tmp.push(p.root); return p; }
const put = (st, o, p = [0, 0, 0], r = [0, 0, 0], s = 1) => { st.s.add(o); o.position.set(...p); o.rotation.set(...r); o.scale.setScalar(s); tmp.push(o); return o; };
const hand = (p, i, o = [0, 0, 0]) => { const v = p.arms[i].h.g.getWorldPosition(v3()); return [v.x + o[0], v.y + o[1], v.z + o[2]]; };
const walk = (s, a = .2) => ({ fL: [.08, Math.max(0, -s) * .05, s * a, s < 0 ? .5 : 0], fR: [-.08, Math.max(0, s) * .05, -s * a, s > 0 ? .5 : 0] });
const pile = (st, x, z, n = 3) => { for (let i = 0; i < n; i++) put(st, note(), [x + (i - 1) * .012, .838 + i * .007, z + i * .012], [-PI / 2, 0, (i - 1) * .13]).bend(.03); };
import { SHOTS } from './babak.js';
window.ids = Object.keys(SHOTS);
window.draw = id => {
  for (const o of tmp) { o.visible = false; o.removeFromParent(); } tmp = []; const st0 = n => { const s = set(n); return s; };
  const c = SHOTS[id]({ st: st0, act, put, hand, walk, pile, note, basket, fr, pisang, rays, rain, bigCloud, ribbon, water, S, THREE, v3, mat, PI, lerp }); const st = c.st, L = st.L;
  RIM.value.set(L.rim[0]); RIMK.value = L.rim[1]; cam.position.set(...c.p); cam.fov = c.f; cam.up.set(0, 1, 0); cam.lookAt(...c.l); cam.rotateZ(c.roll || 0); cam.updateMatrixWorld(true);
  const f = v3(...c.foc); st.sun.target.position.copy(f); st.sun.position.copy(f).add(v3(...(c.sun || L.sun)).normalize().multiplyScalar(18)); const fd = f.clone().sub(cam.position).dot(v3(0, 0, -1).applyQuaternion(cam.quaternion));
  E.render(st.s, cam, { focus: fd, apt: c.apt ?? .5, seed: 7, vig: .3, ...L.pp, ...(c.pp || {}) });
};
window.ready = 1;
