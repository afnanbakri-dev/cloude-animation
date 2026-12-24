// Enjin render EP7: Three.js + pasca-proses filem (AO, DOF, bloom, gred warna). Semua ditentukan oleh masa t sahaja.
import * as THREE from 'three';
export const v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export function rng(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const E = { io: x => x * x * (3 - 2 * x), io5: x => x < .5 ? 16 * x ** 5 : 1 - (-2 * x + 2) ** 5 / 2, o: x => 1 - (1 - x) ** 3, i: x => x ** 3, l: x => x, back: x => 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2, h: () => 0 };
// K(t, [[t0, nilai], [t1, nilai, ease], ...]) : nilai nombor atau tatasusunan
export function K(t, ks) {
  if (t <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) {
    const a = ks[i - 1], b = ks[i], k = E[b[2] || 'io']((t - a[0]) / (b[0] - a[0]));
    return Array.isArray(a[1]) ? a[1].map((v, j) => lerp(v, b[1][j], k)) : lerp(a[1], b[1], k);
  }
  return ks[ks.length - 1][1];
}
export const noise = (t, s = 0) => (Math.sin(t * 1.7 + s * 12.9) + Math.sin(t * 2.9 + s * 4.1) * .6 + Math.sin(t * 4.3 + s * 7.7) * .3) / 1.9;

// ---- bahan: standard + cahaya tepi (rim) + pantulan hangat dari bawah
export const RIM = { value: new THREE.Color(1, .8, .55) }, RIMK = { value: .5 };
export function mat(color, o = {}) {
  const m = new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? .82, metalness: o.metal ?? 0, flatShading: o.flat ?? false, side: o.side ?? THREE.FrontSide, vertexColors: !!o.vc, map: o.map ?? null, transparent: !!o.transparent, opacity: o.opacity ?? 1, emissive: o.emissive ?? 0, emissiveIntensity: o.ei ?? 1, envMapIntensity: o.env ?? .55 });
  if (o.alphaTest) m.alphaTest = o.alphaTest;
  const rim = o.rim ?? 1, skin = o.skin ? 1 : 0;
  const fc = o.vc && o.flat;   // warna rata setiap muka: tepi kain tajam
  m.onBeforeCompile = s => {
    if (fc) { s.vertexShader = s.vertexShader.replace('#include <color_pars_vertex>', 'flat varying vec3 vColor;'); s.fragmentShader = s.fragmentShader.replace('#include <color_pars_fragment>', 'flat varying vec3 vColor;'); }
    s.uniforms.uRim = RIM; s.uniforms.uRimK = RIMK;
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uRim; uniform float uRimK;')
      .replace('#include <opaque_fragment>', `float nv = 1.0 - clamp(dot(normalize(normal), normalize(vViewPosition)), 0.0, 1.0);
        vec3 wn = inverseTransformDirection(normal, viewMatrix);
        outgoingLight += uRim * uRimK * ${rim.toFixed(2)} * pow(nv, 3.0) * (0.35 + 0.65 * clamp(wn.y * .6 + .5, 0., 1.)) * (diffuseColor.rgb * .7 + .12);
        ${skin ? 'outgoingLight += diffuseColor.rgb * vec3(.07,.02,.012) * (1.0 - nv) ;' : ''}
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'r' + rim + skin + (fc ? 'f' : '');
  return m;
}

const VS = 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const COM = `precision highp float; varying vec2 u; uniform sampler2D tC, tD, tA, tB; uniform vec2 px; uniform float near, far, tanH, asp;
float lin(float d){ float z = d * 2. - 1.; return 2. * near * far / (far + near - z * (far - near)); }
float ign(vec2 p){ return fract(52.9829189 * fract(dot(p, vec2(.06711056, .00583715)))); }`;
const AO = COM + `uniform float rad; vec3 P(vec2 c){ float z = lin(texture2D(tD, c).x); return vec3((c * 2. - 1.) * vec2(tanH * asp, tanH) * z, z); }
void main(){ vec3 p = P(u); if (p.z > far * .9) { gl_FragColor = vec4(1.); return; }
 vec3 r = P(u + vec2(px.x, 0.)) - p, l = p - P(u - vec2(px.x, 0.)), t = P(u + vec2(0., px.y)) - p, b = p - P(u - vec2(0., px.y));
 vec3 dx = abs(r.z) < abs(l.z) ? r : l, dy = abs(t.z) < abs(b.z) ? t : b; vec3 n = normalize(cross(dy, dx)); if (n.z > 0.) n = -n;
 float a = ign(gl_FragCoord.xy) * 6.2831, o = 0.;
 for (int i = 0; i < 14; i++) { float f = (float(i) + .5) / 14.; float R = rad * (f * f * .9 + .06); float th = a + float(i) * 2.39996; vec2 d = vec2(cos(th), sin(th)) * R / (p.z * tanH) * .5; d.x /= asp; d = clamp(d, -.12, .12);
  vec3 q = P(u + d) - p; float L = length(q); o += max(0., dot(q, n) / (L + 1e-4) - .12) * smoothstep(rad * 1.6, rad * .5, L); }
 o = clamp(1. - o / 14. * 2.1, 0., 1.); gl_FragColor = vec4(o, o, o, 1.); }`;
const BLUR = COM + `void main(){ float z = lin(texture2D(tD, u).x), s = 0., w = 0.; for (int x = -2; x <= 2; x++) for (int y = -2; y <= 2; y++) { vec2 c = u + vec2(x, y) * px * 1.0; float k = exp(-abs(lin(texture2D(tD, c).x) - z) * 12. / (z * .15 + .2)); s += texture2D(tC, c).x * k; w += k; } gl_FragColor = vec4(vec3(s / w), 1.); }`;
const DOF = COM + `uniform float focus, apt, fr; float coc(float z){ return clamp(apt * abs(z - focus) * (1. - 0.) / max(z, .1) - fr, 0., 1.); }
void main(){ float z = lin(texture2D(tD, u).x), c = coc(z); vec3 s = min(texture2D(tC, u).rgb * mix(1., texture2D(tA, u).x, .9), 12.); float w = 1.; float mx = c, a = ign(gl_FragCoord.xy) * 6.28;
 for (int i = 0; i < 40; i++) { float r = sqrt((float(i) + .5) / 40.), th = a + float(i) * 2.39996; vec2 o = vec2(cos(th) / asp, sin(th)) * r * .016; vec2 q = u + o; float zz = lin(texture2D(tD, q).x), cc = coc(zz); if (zz > z) cc = min(cc, c * 1.6); float k = smoothstep(r - .12, r + .06, cc); vec3 t = min(texture2D(tC, q).rgb * mix(1., texture2D(tA, q).x, .9), 12.); k *= 1. + dot(t, vec3(.1)); s += t * k; w += k; mx = max(mx, k * cc); }
 gl_FragColor = vec4(s / w, smoothstep(.05, .3, mx)); }`;
const DOWN = COM + `uniform float thr; void main(){ vec3 s = vec3(0.); for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) { vec3 c = min(texture2D(tC, u + vec2(x, y) * px).rgb, 20.); s += c * (x == 0 ? 2. : 1.) * (y == 0 ? 2. : 1.); } s /= 16.; if (thr > 0.) { float l = max(s.r, max(s.g, s.b)); s *= smoothstep(thr, thr * 2.2, l); } gl_FragColor = vec4(s, 1.); }`;
const UP = COM + `void main(){ vec3 s = vec3(0.); for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) s += texture2D(tB, u + vec2(x, y) * px).rgb * (x == 0 ? 2. : 1.) * (y == 0 ? 2. : 1.); gl_FragColor = vec4(texture2D(tC, u).rgb + s / 16. * .85, 1.); }`;
const FIN = COM + `uniform sampler2D tF; uniform float bloom, expo, vig, sat, con, seed, fade; uniform vec3 lift, gain, fadeC; uniform vec3 fogC; uniform vec2 fogR; uniform float fogK;
vec3 aces(vec3 x){ x *= .72; return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
void main(){ vec3 c = texture2D(tC, u).rgb * mix(1., texture2D(tA, u).x, .9); vec4 d = texture2D(tF, u) * .28; for (int i = 0; i < 4; i++) { vec2 o = vec2(i < 2 ? -1. : 1., (i == 0 || i == 2) ? -1. : 1.); d += texture2D(tF, u + o * px * 1.6) * .12 + texture2D(tF, u + vec2(o.x + o.y, o.y - o.x) * px * 1.5) * .06; } c = mix(c, d.rgb, d.a); c += texture2D(tB, u).rgb * bloom; c *= expo; c = aces(c); c = pow(c, vec3(1. / 2.2));
 float l = dot(c, vec3(.299, .587, .114)); c = mix(vec3(l), c, sat); c = mix(c, c * c * (3. - 2. * c), con); c = c * gain + lift * (1. - c);
 vec2 q = (u - .5) * vec2(.95, 1.05); c *= 1. - vig * smoothstep(.25, .95, dot(q, q) * 2.1); c += (ign(gl_FragCoord.xy + seed * 17.) - .5) * .018; c = mix(c, fadeC, fade); gl_FragColor = vec4(c, 1.); }`;

export class Engine {
  constructor(canvas, w, h, q = 1) {
    this.w = w; this.h = h; const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
    r.setPixelRatio(1); r.setSize(w, h, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace;
    const F = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false };
    this.main = new THREE.WebGLRenderTarget(w, h, { ...F, depthBuffer: true, samples: 4, depthTexture: new THREE.DepthTexture(w, h, THREE.UnsignedIntType) });
    const hw = w >> 1, hh = h >> 1; this.ao1 = new THREE.WebGLRenderTarget(hw, hh, F); this.ao2 = new THREE.WebGLRenderTarget(hw, hh, F); this.dof = new THREE.WebGLRenderTarget(hw, hh, F);
    this.b = []; for (let i = 0, a = hw, b = hh; i < 6; i++) { this.b.push([new THREE.WebGLRenderTarget(a, b, F), new THREE.WebGLRenderTarget(a, b, F)]); a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); }
    this.U = { tC: { value: null }, tD: { value: this.main.depthTexture }, tA: { value: this.ao2.texture }, tB: { value: null }, tF: { value: this.dof.texture }, px: { value: new THREE.Vector2() }, near: { value: .1 }, far: { value: 400 }, tanH: { value: 1 }, asp: { value: w / h }, rad: { value: .35 }, focus: { value: 3 }, apt: { value: 1 }, fr: { value: .02 }, thr: { value: 0 }, bloom: { value: .1 }, expo: { value: 1 }, vig: { value: .35 }, sat: { value: 1.1 }, con: { value: .35 }, seed: { value: 0 }, fade: { value: 0 }, lift: { value: v3() }, gain: { value: v3(1, 1, 1) }, fadeC: { value: v3() }, fogC: { value: v3() }, fogR: { value: new THREE.Vector2() }, fogK: { value: 0 } };
    const M = f => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: f, uniforms: this.U, depthTest: false, depthWrite: false });
    this.m = { ao: M(AO), blur: M(BLUR), dof: M(DOF), down: M(DOWN), up: M(UP), fin: M(FIN) };
    this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.m.fin); this.q.frustumCulled = false; this.qs = new THREE.Scene(); this.qs.add(this.q); this.qc = new THREE.Camera();
    this.pm = new THREE.PMREMGenerator(r);
  }
  pass(m, rt, tC, w, h) { this.q.material = m; if (tC !== undefined) this.U.tC.value = tC; this.U.px.value.set(1 / w, 1 / h); m.uniformsNeedUpdate = true; this.r.setRenderTarget(rt); this.r.render(this.qs, this.qc); }
  render(scene, cam, o) {
    const U = this.U, r = this.r, hw = this.w >> 1, hh = this.h >> 1; cam.aspect = this.w / this.h; cam.updateProjectionMatrix();
    U.near.value = cam.near; U.far.value = cam.far; U.tanH.value = Math.tan(cam.fov * Math.PI / 360);
    U.focus.value = o.focus ?? 3; U.apt.value = o.apt ?? .5; U.bloom.value = o.bloom ?? .12; U.expo.value = o.expo ?? 1; U.vig.value = o.vig ?? .35; U.sat.value = o.sat ?? 1.12; U.con.value = o.con ?? .3; U.seed.value = o.seed ?? 0; U.fade.value = o.fade ?? 0; U.rad.value = o.aoR ?? .3;
    U.lift.value.fromArray(o.lift ?? [.012, .008, .02]); U.gain.value.fromArray(o.gain ?? [1.02, 1, .97]); U.fadeC.value.fromArray(o.fadeC ?? [0, 0, 0]);
    r.setRenderTarget(this.main); r.render(scene, cam);
    this.pass(this.m.ao, this.ao1, null, hw, hh); this.pass(this.m.blur, this.ao2, this.ao1.texture, hw, hh);
    this.pass(this.m.dof, this.dof, this.main.texture, hw, hh);
    U.thr.value = o.thr ?? 1.25; let src = this.main.texture, W = this.w, H = this.h;
    for (let i = 0; i < 6; i++) { this.pass(this.m.down, this.b[i][0], src, W, H); src = this.b[i][0].texture; W = this.b[i][0].width; H = this.b[i][0].height; U.thr.value = 0; }
    let up = this.b[5][0].texture; for (let i = 4; i >= 0; i--) { U.tB.value = up; this.pass(this.m.up, this.b[i][1], this.b[i][0].texture, this.b[i + 1][0].width, this.b[i + 1][0].height); up = this.b[i][1].texture; }
    U.tB.value = up; this.pass(this.m.fin, null, this.main.texture, this.w, this.h);
  }
  env(sky, ground, sun, dir) {   // peta persekitaran kecil untuk emas dan pantulan
    const s = new THREE.Scene(), g = new THREE.SphereGeometry(10, 32, 16), c = [], A = new THREE.Color(sky), B = new THREE.Color(ground), S = new THREE.Color(sun), p = g.attributes.position, t = new THREE.Color(), d = dir.clone().normalize();
    for (let i = 0; i < p.count; i++) { const n = v3().fromBufferAttribute(p, i).normalize(); t.copy(B).lerp(A, ss(-.25, .3, n.y)); const k = Math.pow(Math.max(0, n.dot(d)), 24) * 7; c.push(t.r + S.r * k, t.g + S.g * k, t.b + S.b * k); }
    g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide }))); return this.pm.fromScene(s, .03).texture;
  }
}
