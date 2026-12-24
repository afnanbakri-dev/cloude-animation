// Filem EP7: bina dunia sekali, lepas itu seek(t) lukis satu frame.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { Engine, v3, mat, RIM, RIMK, ss, lerp, rng, noise } from './engine.js';
import { CAST } from './people.js';
import * as S from './sets.js';
import { SCN, SC, TOTAL } from './shots.js';
const q = new URLSearchParams(location.search), w = +(q.get('w') || 1080), h = +(q.get('h') || 1920), PI = Math.PI;
const cv = document.getElementById('c'); cv.style.width = w + 'px';
await Promise.all([document.fonts.load('800 40px "Baloo 2"')]);
const E = new Engine(cv, w, h), load = u => new Promise((a, b) => new GLTFLoader().load(u, g => a(g.scene), null, b));
const [gk, gm] = await Promise.all([load('glb/06_Kafe_Kampong_Kito.glb'), load('glb/05_Masjid_Al_Hijrah.glb')]);
for (const g of [gk, gm]) for (const c of g.children) c.scale.setScalar(1);   // model v2 dieksport kecil; pulangkan ke skala meter

const LOOK = {
  kafe: { sun: [-4.2, 5.2, 4.6], sc: '#ffe3bd', si: 3.0, hs: '#c4dcf5', hg: '#b28a62', hi: 1.25, fog: ['#dfe6dc', 40, 260], env: ['#9cc4e8', '#a98f6a', '#ffd9a0'], rim: ['#ffe0b0', .45], sh: 5.5, pp: { expo: 1.02, bloom: .1, sat: 1.04, con: .28, gain: [1.02, 1, .97], lift: [.012, .012, .026] } },
  field: { sun: [-3.6, 3.4, 2.6], sc: '#ffd49a', si: 3.3, hs: '#c0d8ea', hg: '#c08a55', hi: 1.05, fog: ['#ffe2b4', 16, 130], env: ['#a9cfe0', '#c08a50', '#ffcf86'], rim: ['#ffcf90', .75], sh: 4.2, pp: { expo: 1.0, bloom: .15, sat: 1.03, con: .3, gain: [1.035, 1, .94], lift: [.02, .01, .03] } },
  wed: { sun: [-3.2, 2.6, 3.4], sc: '#ffc596', si: 2.4, hs: '#a9a2cf', hg: '#a57a58', hi: 1.0, fog: ['#e88e6a', 12, 120], env: ['#6a5a98', '#8a4a34', '#ffae60'], rim: ['#ffb070', .9], sh: 5, pp: { expo: 1.12, bloom: .24, sat: .92, con: .26, gain: [1.02, 1.01, .98], lift: [.018, .008, .04] } },
};
LOOK.pit = LOOK.field; LOOK.house = LOOK.field; LOOK.court = { ...LOOK.field, sun: [-3.4, 4.4, 2.2], hi: 1.1 };
const jarO = () => S.jar();
function world(name, group) { const s = new THREE.Scene(), L = LOOK[name], sun = new THREE.DirectionalLight(L.sc, L.si); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -L.sh, right: L.sh, top: L.sh, bottom: -L.sh, near: .5, far: 40 }); sun.shadow.radius = 3.5; sun.shadow.normalBias = .018; sun.shadow.bias = -.0004; s.add(sun, sun.target, new THREE.HemisphereLight(L.hs, L.hg, L.hi)); s.environment = E.env(...L.env, v3(...L.sun)); s.fog = new THREE.Fog(L.fog[0], L.fog[1], L.fog[2]); s.add(group); return { s, sun, L, g: group }; }
const sets = {}, mk = {
  kafe: () => world('kafe', S.kafe(gk, gm)),
  field: () => world('field', S.story({ furrow: 1, wall: 0 })),
  pit: () => { const g = S.story({ pit: .5, furrow: 0, seed: 24, spots: [[-3.4, -5, 'p'], [4.4, -8, 'p'], [-9, -10, 't'], [8.8, -11, 't'], [2.2, -6.5, 't'], [12, -18, 'p'], [-3, -22, 't'], [-6, -14, 't']] }); g.add(S.pit(.62)); return world('pit', g); },
  house: () => { const g = S.story({ seed: 27, back: 1, spots: [[-3.4, .6, 'p'], [4.6, -1, 't'], [-9, -10, 't'], [6, 8, 'p'], [-4.5, 9, 't'], [-1.5, 13, 'p'], [3, 12, 't'], [8, 14, 'p'], [-9, 8, 'p']] }); g.add(S.houseSet()); return world('house', g); },
  court: () => { const g = S.story({ seed: 29, village: false, spots: [[-5, -6, 'p'], [5.4, -6.4, 'p'], [0, -9, 't', 2.2], [-9, -9, 't'], [9, -10, 'p']] }); g.add(S.court()); return world('court', g); },
  wed: () => { const g = S.story({ dusk: 1, seed: 33 }); g.add(g.wd = S.wedding()); return world('wed', g); },
}; const setOf = n => sets[n] || (sets[n] = mk[n]());

const cast = {}, person = n => cast[n] || (cast[n] = CAST[n]()), used = new Set();
const cam = new THREE.PerspectiveCamera(32, w / h, .08, 420);
const jar = S.jar(), hoe = S.hoe(), cups = [S.cup(), S.cup()], note = S.rm50(), tabung = S.tabung(), props = [jar, hoe, ...cups, note, tabung]; note.castShadow = true;
const cloth = new THREE.Group(); { const m = mat('#f0dcae', { side: 2, flat: true }), c = new THREE.Mesh(new THREE.SphereGeometry(.2, 18, 8, 0, 7, 0, PI * .56), m); c.scale.y = .62; c.castShadow = true; const p = c.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), f = 1 + .07 * Math.sin(a * 7) * (1 - p.getY(i) / .2); p.setX(i, p.getX(i) * f); p.setZ(i, p.getZ(i) * f); } c.geometry.computeVertexNormals(); cloth.add(c); } props.push(cloth);
const gold = mat('#ffc13a', { metal: 1, rough: .26, env: 1.35, rim: .6 }), flyC = Array.from({ length: 14 }, () => S.coin(gold)); props.push(...flyC);
const dustM = mat('#d8a86c', { flat: true, rim: .3 }), dust = Array.from({ length: 34 }, (_, i) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(.022 + (i % 4) * .008, 0), dustM); m.castShadow = true; return m; }); props.push(...dust);
const spk = Array.from({ length: 16 }, () => { const s = new THREE.Shape(); for (let i = 0; i < 8; i++) { const a = i * PI / 4, r = i % 2 ? .012 : .06; s[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); } return new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 2.3, 1.0), transparent: true, depthWrite: false, fog: false })); }); props.push(...spk);
const ring = new THREE.Group(); { const m = mat('#a5552f', { side: 2, flat: true, rim: .3 }), T = new THREE.Mesh(new THREE.TorusGeometry(.33, .075, 10, 40), m), C = new THREE.Mesh(new THREE.CylinderGeometry(.30, .42, .5, 32, 1, true), mat('#6e3519', { side: 2, flat: true, rim: 0 })); C.rotation.x = PI / 2; C.position.z = .25; T.scale.y = C.scale.x = 1; ring.add(T, C); const r = rng(3); for (let i = 0; i < 64; i++) { const c = S.coin(gold), a = r() * PI * 2, q = .2 + r() * .13, low = Math.sin(a) < 0 ? 1 : .0; c.position.set(Math.cos(a) * q, Math.sin(a) * q - low * .0, .12 + r() * .2); if (!low) { c.position.set((r() - .5) * .5, -.2 - r() * .12, .12 + r() * .2); } c.rotation.set(r() * 6, r() * 6, 0); c.scale.setScalar(.9); c.castShadow = false; ring.add(c); } const L = new THREE.PointLight('#ffb53a', 2.2, 2.4, 1.4); L.position.set(0, -.05, .12); ring.add(L); } props.push(ring);
const R = rng(9), RN = Array.from({ length: 80 }, () => [R(), R(), R()]);

const W = { jar, hoe, cups, note, tabung, cloth, get house() { return sets.house.g.children.find(c => c.door); }, get kafe() { return sets.kafe.g; }, jarLight: .5,
  hold(n, i, p, r, b) { W.held = [n, i, p, r, b]; },
  put(o, p, r) { o.visible = true; o.position.set(...p); o.rotation.set(...r); },
  act(n, P) { const p = person(n); p.root.visible = true; used.add(p); p.P = P; },
  fly(t, ev, o) { let k = 0; for (const [t0, a] of ev) for (let i = 0; i < 7; i++, k++) { const c = flyC[k], u = t - t0, [x, y, z] = RN[k]; if (u < 0 || u > 1.1) { c.visible = false; continue; } c.visible = true; c.position.set(o[0] * 0 + (x - .5) * 1.7 * u * a, o[1] + (1.5 + y * 1.4) * a * u - 5.2 * u * u, o[2] + (z * 1.8) * u * a); c.rotation.set(u * 12 + x * 6, u * 9, y * 6); } },
  dust(t, ev, o) { let k = 0; for (const t0 of ev) for (let i = 0; i < 17; i++, k++) { const c = dust[k], u = t - t0, [x, y, z] = RN[k]; if (u < 0 || u > .9) { c.visible = false; continue; } c.visible = true; c.position.set(o[0] + (x - .5) * 1.8 * u, Math.max(-.9, o[1] + (.9 + y * 1.7) * u - 4.6 * u * u), o[2] + (z - .4) * 1.1 * u); c.rotation.set(u * 9, u * 7, x); } },
  sparkle(t, o, a, sp = .8) { spk.forEach((s, i) => { const [x, y, z] = RN[i + 20], per = .9 + x * .7, u = ((t + y * 3) % per) / per, k = Math.sin(u * PI) * a; s.visible = k > .02; s.position.set(o[0] + (x - .5) * sp, o[1] + (y - .4) * sp * .8 + u * .08, o[2] + (z - .5) * .3); s.quaternion.copy(cam.quaternion); s.scale.setScalar(k * (.5 + z * .7)); s.material.opacity = k; }); },
  pour(t, t0, a, b) { flyC.forEach((c, i) => { const u = (t - t0 - i * .09) / .3; if (u < 0) { c.visible = false; return; } c.visible = true; const k = Math.min(1, u), [x, y, z] = RN[i]; c.position.set(lerp(a[0], b[0] + (x - .5) * .07, k), lerp(a[1], b[1] + (i % 5) * .009, k * k), lerp(a[2], b[2] + (z - .5) * .1, k)); c.rotation.set(k < 1 ? u * 6 + x * 6 : (x - .5) * .6, y * 6, k < 1 ? u * 5 : (z - .5) * .6); }); },
  petals(T, zMax) { for (const p of sets.wed.g.wd.pet) { const [x, y, z, a, v] = p.d; let Y = (y - T * v) % 4; if (Y < 0) Y += 4; p.position.set(x + Math.sin(T * 1.2 + a) * .25, Y, z + Math.cos(T + a) * .15); p.rotation.set(T * 2 + a, T * 1.4 + a, a); p.visible = p.position.z < zMax; } },
  mouthRing(t) { ring.visible = true; W.ringOn = true; },
  extras(T) { const seat = (n, x, z, ry, o = {}) => W.act(n, { x, y: .28, z, ry, hip: .6, sit: 1, fL: [.1, 0, .28], fR: [-.1, 0, .26], smile: .6, brow: .3, hL: [.16, .86, .34], hR: [-.16, .86, .34], hLr: [0, -.2, 1, 0, -1, 0], hRr: [0, -.2, 1, 0, -1, 0], headY: Math.sin(T * .8 + x) * .2, open: Math.max(0, Math.sin(T * 9 + x)) * .3 * (Math.sin(T * 1.3 + x) > 0 ? 1 : 0), ...o }); seat('tamu1', -4.6, 12.9, .9, { y: .15 }); seat('tamu2', -3.35, 12.9, -.9, { y: .15 }); const u = (T * .55) % 14, x = 7 - u, s = Math.sin(T * 7); W.act('tamu3', { x, y: .0, z: 12.0, ry: -PI / 2, y: .15, hip: .7, fL: [.08, Math.max(0, Math.cos(T * 7)) * .07, s * .16], fR: [-.08, Math.max(0, -Math.cos(T * 7)) * .07, -s * .16], hL: [.25, .78, -s * .16], hR: [-.25, .78, s * .16], smile: .7 }); },
};
let cur = null; const lookM = new THREE.Vector3();
function seek(T) {
  T = Math.max(0, Math.min(TOTAL - 1e-3, T)); let sc = SC[0]; for (const s of SC) if (T >= s.t0 - 1e-6) sc = s; const t = T - sc.t0;
  for (const p of used) p.root.visible = false; used.clear(); for (const p of props) p.visible = false; W.jarLight = .5; W.ringOn = false; W.held = null;
  const pre = { s01: 'field', s04: 'pit', s05: 'field', s06: 'house', s07: 'house', s09: 'court', s10: 'wed' }[sc.id] || 'kafe', st = setOf(pre), L = st.L, g = st.g;
  const c = SCN[sc.id](W, t, T);
  if (cur !== st) { cur = st; for (const p of props) st.s.add(p); }
  for (const p of used) { if (p.root.parent !== st.s) st.s.add(p.root); }
  RIM.value.set(L.rim[0]); RIMK.value = L.rim[1];
  cam.position.set(c.p[0] + noise(T * .5, 1) * .008, c.p[1] + noise(T * .45, 2) * .008, c.p[2]); cam.fov = c.f * (c.z || 1.2); cam.up.set(0, 1, 0); cam.lookAt(lookM.set(...c.l)); cam.rotateZ((c.roll || 0) + noise(T * .3, 4) * .002); cam.updateMatrixWorld(true);
  if (W.ringOn) { ring.position.copy(cam.position); ring.quaternion.copy(cam.quaternion); ring.translateZ(-.62); ring.scale.set(.86, 1.12, 1); }
  for (const p of used) { p.update(p.P, T); p.root.visible = !(c.hide || []).some(n => cast[n] === p); }
  if (W.held) { const [n, i, p, r, b] = W.held, h = cast[n].arms[i].h.g.getWorldPosition(v3()); note.visible = true; note.position.set(h.x + p[0], h.y + p[1], h.z + p[2]); note.rotation.set(...r); note.bend(b, T); }
  jar.L.intensity = W.jarLight; for (const x of g.trees || []) { x.sw.rotation.z = noise(T * .9, x.ph) * .035; x.sw.rotation.x = noise(T * .7, x.ph + 2) * .03; } for (const [o, x] of g.cl || []) o.position.x = x + T * .12; if (g.st) for (const s of g.st) s.visible = !c.hideStool; if (g.table) g.table.visible = !c.hideStool;
  if (g.wd) for (const [i, l] of g.wd.lan.entries()) l.rotation.z = noise(T * .9, i) * .12;
  const f = v3(...c.foc); st.sun.target.position.copy(f); st.sun.position.copy(f).add(v3(...L.sun).normalize().multiplyScalar(16)); // kunci pada grid texel supaya bayang tak bergetar
  const tx = L.sh * 2 / 2048 * 8; for (const v of [st.sun.target.position, st.sun.position]) { v.x = Math.round(v.x / tx) * tx; v.y = Math.round(v.y / tx) * tx; v.z = Math.round(v.z / tx) * tx; }
  const fd = f.sub(cam.position).dot(v3(0, 0, -1).applyQuaternion(cam.quaternion)); const D = { ...L.pp }; if (c.glow) { D.fade = c.glow * .85; D.fadeC = [1, .9, .7]; } if (sc.id === 's04' && t < .45) { D.fade = (1 - t / .45) * .85; D.fadeC = [1, .9, .7]; } if (sc.id === 's13') { D.fade = ss(6.55, 6.8, t) * .0; }
  E.render(st.s, cam, { focus: fd, apt: (c.apt ?? .5) * 1.0, seed: Math.round(T * 30) % 97, vig: .3, ...D });
}
window.TOTAL = TOTAL; window.SC = SC.map(s => [s.id, s.t0, s.t1]); window.seek = seek; window.W = W; window.setOf = setOf; window.THREE = THREE; window.gk = gk; window.ready = 1;
