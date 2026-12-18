// "Membesar vs Bertumbuh" — promo Kem Khalifah Muda
// 1080x1920, 30fps, 58s. Deterministic: renderFrame(i) draws frame i.
'use strict';
const W = 1080, H = 1920, FPS = 30; let DUR = 66;
// optional retiming (set by render.js from timing.json): segs [[newStart,newEnd,oldStart,oldEnd],...]
let TL = null;
const CT = { date: 2.1, umur: 4.4, daftar: 6.6, price: 9.0, terhad: 11.6, wa: 12.5 };
function warp(tn) { if (!TL) return tn; for (const [a, b, oa, ob] of TL.segs) if (tn < b) return oa + (ob - oa) * clamp((tn - a) / (b - a)); const l = TL.segs[TL.segs.length - 1]; return l[3] + (tn - l[1]); }
window.setTiming = o => { TL = o; DUR = o.dur; Object.assign(CT, o.cta || {}); if (o.subs) { SUBS.length = 0; o.subs.forEach(x => SUBS.push(x)); } window.TOTAL = Math.round(DUR * FPS); };
const cv = document.getElementById('cv');
const ctx = cv.getContext('2d');
const mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
const worldC = mk(), wctx = worldC.getContext('2d');
const tmpC = mk(), tctx = tmpC.getContext('2d');
const fxC = mk(), fctx = fxC.getContext('2d');

// ---------- palette ----------
const P = {
  cream: '#F7EFDD', cream2: '#EFE2C6', paper: '#FFFBF2',
  green: '#8DBA7F', green2: '#6E9E64', greenD: '#4F7F4B', greenL: '#BBD9A8',
  gold: '#E9B24A', goldL: '#F7D88C', goldD: '#C98E2C',
  brown: '#4A3A2A', wood: '#B98557', woodD: '#8E6040',
  skin: '#E6B089', skin2: '#C98F62', skin3: '#F0C49E', skin4: '#B97E55',
  blush: '#E8967F', sky: '#F4E9D2'
};

// ---------- math ----------
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const eio = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const eout = t => 1 - Math.pow(1 - t, 3);
const eback = t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const prog = (t, a, b, e = eio) => e(clamp((t - a) / (b - a)));
// piecewise with smooth ease per segment
function kf(pts, x, e = eio) {
  if (x <= pts[0][0]) return pts[0][1];
  for (let i = 1; i < pts.length; i++) {
    if (x <= pts[i][0]) {
      const [x0, y0] = pts[i - 1], [x1, y1] = pts[i];
      return lerp(y0, y1, e((x - x0) / (x1 - x0)));
    }
  }
  return pts[pts.length - 1][1];
}
const kfl = (pts, x) => kf(pts, x, t => t);
function hex(c) { const n = parseInt(c.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function mix(a, b, t) { const A = hex(a), B = hex(b); return 'rgb(' + A.map((v, i) => Math.round(lerp(v, B[i], clamp(t)))).join(',') + ')'; }
function kfc(pts, x) { // colour keyframes
  if (x <= pts[0][0]) return mix(pts[0][1], pts[0][1], 0);
  for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) return mix(pts[i - 1][1], pts[i][1], eio((x - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0])));
  const l = pts[pts.length - 1][1]; return mix(l, l, 0);
}
function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
const rgba = (c, a) => { const [r, g, b] = hex(c); return `rgba(${r},${g},${b},${a})`; };

// ---------- lantern registry ----------
let lanterns = [];
let alphaMul = 1;
function pushLantern(c, x, y, r, B, extra = {}) {
  const m = c.getTransform();
  lanterns.push({ x: m.a * x + m.c * y + m.e, y: m.b * x + m.d * y + m.f, r: r * m.a, B, a: alphaMul, ...extra });
}
function drawLanterns(c, t) {
  for (const L of lanterns) {
    if (L.a <= 0.001 || L.r <= 0) continue;
    const fl = 1 + 0.06 * Math.sin(t * 7.3 + L.x * .01) + 0.04 * Math.sin(t * 13.1 + L.y * .02);
    const B = clamp(L.B * (L.flicker ? (0.75 + 0.5 * Math.abs(Math.sin(t * 9 + 1.3)) * Math.abs(Math.sin(t * 3.7))) : 1));
    c.save(); c.globalAlpha = L.a;
    // wide light that touches surroundings
    if (L.spill) {
      const R = L.spill;
      const g = c.createRadialGradient(L.x, L.y, 0, L.x, L.y, R);
      g.addColorStop(0, `rgba(255,214,130,${0.42 * B})`); g.addColorStop(.5, `rgba(255,205,120,${0.16 * B})`); g.addColorStop(1, 'rgba(255,205,120,0)');
      c.globalCompositeOperation = 'screen'; c.fillStyle = g; c.fillRect(L.x - R, L.y - R, 2 * R, 2 * R);
      c.globalCompositeOperation = 'source-over';
    }
    const gr = L.r * (2.2 + 4.5 * B) * fl;
    const g = c.createRadialGradient(L.x, L.y, L.r * .3, L.x, L.y, gr);
    g.addColorStop(0, `rgba(255,214,120,${0.75 * B})`);
    g.addColorStop(.35, `rgba(255,200,100,${0.30 * B})`);
    g.addColorStop(1, 'rgba(255,190,90,0)');
    c.fillStyle = g; c.beginPath(); c.arc(L.x, L.y, gr, 0, 7); c.fill();
    const core = c.createRadialGradient(L.x - L.r * .25, L.y - L.r * .3, L.r * .1, L.x, L.y, L.r);
    core.addColorStop(0, mix('#9B917E', '#FFF8E1', B));
    core.addColorStop(.6, mix('#8E8471', '#FFD772', B));
    core.addColorStop(1, mix('#7D735F', '#F0AE3C', B));
    c.globalAlpha = L.a * (0.55 + 0.45 * clamp(B * 2));
    c.fillStyle = core; c.beginPath(); c.arc(L.x, L.y, L.r, 0, 7); c.fill();
    c.restore();
  }
}

// ---------- shapes ----------
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function ell(c, x, y, rx, ry) { c.beginPath(); c.ellipse(x, y, Math.abs(rx), Math.abs(ry), 0, 0, 7); }
function line(c, x1, y1, x2, y2, w, col) { c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); }

// ---------- person ----------
const HP = [[0, 300], [3, 400], [5, 470], [10, 610], [12, 650], [16, 790], [25, 830], [60, 820], [70, 790]];
const HR = [[0, .23], [5, .175], [10, .155], [16, .135], [25, .128], [70, .13]];
const BWt = [[0, .44], [5, .31], [10, .28], [16, .26], [25, .28], [70, .30]];
const LLt = [[0, .20], [5, .34], [10, .39], [16, .43], [25, .44], [70, .42]];

function mainStyle(age) {
  return {
    top: kfc([[0, '#FFF4E2'], [3.5, '#86B97F'], [12, '#86B97F'], [15, '#5F94A6'], [18, '#5F94A6'], [21, '#BFD6EA'], [45, '#BFD6EA'], [62, '#E2D6C1']], age),
    bottom: kfc([[0, '#FFF4E2'], [3.5, '#C9A56A'], [10, '#C9A56A'], [11.5, '#6F88A9'], [18, '#56708F'], [21, '#5B5E69'], [45, '#5B5E69'], [62, '#E2D6C1']], age),
    shorts: kfl([[0, 1], [3.5, .5], [9.5, .5], [10.5, 1]], age),
    sleeve: kfl([[0, 1], [3.5, .45], [18, .45], [21, 1]], age),
    tunic: kfl([[45, 0], [62, 1]], age),
    sampin: '#5E8F5A', sampinA: kfl([[45, 0], [62, 1]], age),
    tie: kfl([[19, 0], [21.5, 1], [45, 1], [55, 0]], age),
    kopiah: '#FFFFFF', kopiahA: kfl([[3, 0], [4, 1]], age),
    beard: kfl([[35, 0], [60, 1]], age), beardCol: kfc([[30, '#4B3A2B'], [60, '#F1ECE2']], age),
    skin: P.skin, hair: age < 3 ? '#5A4030' : null, shoe: kfc([[0, '#FFF4E2'], [3.5, '#F2F2F2'], [15, '#E9E4DA'], [21, '#4A3A2A']], age),
    baby: kfl([[0, 1], [3, 0]], age)
  };
}
function sty(o) {
  return Object.assign({ top: '#9BB7D4', bottom: '#5B6475', shorts: 1, sleeve: .45, tunic: 0, sampin: P.gold, sampinA: 0, tie: 0,
    kopiah: '#FFFFFF', kopiahA: 1, beard: 0, beardCol: '#4B3A2B', skin: P.skin, hair: null, shoe: '#EDE8DD', baby: 0, tudung: null, dress: null }, o);
}

// arm spec: number (straight angle) or [upper, fore]; angle 0 = down, + = outward
function drawArm(c, sx, sy, side, spec, len, w, st, sleeveCol, holding) {
  let a1, a2; if (Array.isArray(spec)) { a1 = spec[0]; a2 = spec[1]; } else { a1 = a2 = spec; }
  const l1 = len * .5, l2 = len * .5;
  const ex = sx + Math.sin(a1) * l1 * side, ey = sy + Math.cos(a1) * l1;
  const hx = ex + Math.sin(a2) * l2 * side, hy = ey + Math.cos(a2) * l2;
  const sl = st.sleeve;
  // skin full
  line(c, sx, sy, ex, ey, w, st.skin); line(c, ex, ey, hx, hy, w, st.skin);
  // sleeve
  if (sl <= .5) { const f = sl / .5; line(c, sx, sy, lerp(sx, ex, f), lerp(sy, ey, f), w * 1.12, sleeveCol); }
  else { line(c, sx, sy, ex, ey, w * 1.1, sleeveCol); const f = (sl - .5) / .5; if (f > 0) line(c, ex, ey, lerp(ex, hx, f * .85), lerp(ey, hy, f * .85), w * 1.08, sleeveCol); }
  c.fillStyle = st.skin; ell(c, hx, hy, w * .62, w * .62); c.fill();
  return [hx, hy];
}

// p: {x, gy, s, age, st, sit, seatH, armL, armR, back, bow, L, B, lift, cane, phone, lanternExtra}
function person(c, p) {
  const age = p.age, s = p.s || 1, st = p.st || mainStyle(age);
  const Ht = kfl(HP, age) * s, hr = Ht * kfl(HR, age), bw = Ht * kfl(BWt, age) * (p.wide || 1);
  const legLen = Ht * kfl(LLt, age);
  const x = p.x, gy = p.gy - (p.lift || 0);
  const sit = p.sit || 0, bow = p.bow || 0;
  let hipY = gy - legLen;
  const seatY = gy - (p.seatH !== undefined ? p.seatH * s : legLen * .55);
  const drop = sit * (seatY - hipY);
  hipY += drop;
  const top = gy - Ht + drop;
  let shoulderY = top + 2 * hr * .93;
  let torso = hipY - shoulderY;
  // bow (rukuk from behind): torso shortens, head sinks
  const tShrink = torso * .38 * bow; shoulderY += tShrink; torso -= tShrink;
  const headCY = top + hr + tShrink + bow * hr * 1.25;
  const armW = bw * .27, legW = bw * .33;
  const baby = st.baby;
  const female = !!st.tudung;

  // legs
  const lx = bw * .21;
  const shoeH = Ht * .035 + 4 * s, shoeW = Ht * kfl([[0, .045], [5, .05], [10, .058], [25, .066]], age);
  if (st.dress) {
    // long dress covers legs
  }
  for (const sd of [-1, 1]) {
    const fx = x + sd * lx * (1 + sit * .25);
    if (sit > .01) {
      // thigh foreshortened (towards viewer) + shin down
      const kneeY = hipY + legW * .4;
      const shinTop = kneeY;
      const fy = gy - shoeH * .5;
      if (!st.dress) { c.fillStyle = st.bottom; ell(c, fx, hipY + legW * .1, legW * .62, legW * .55 + legLen * .12 * sit); c.fill(); }
      if (fy - shinTop > 2 && !st.dress) {
        const sh = st.shorts < 1 ? mix(st.skin, st.skin, 0) : st.bottom;
        line(c, fx, shinTop, fx, fy, legW, st.shorts < .99 ? st.skin : st.bottom);
      }
      if (st.dress && fy - shinTop > 2) line(c, fx, shinTop, fx, fy, legW * .9, st.dress);
      c.fillStyle = st.shoe; ell(c, fx, gy - shoeH * .45, shoeW * .55, shoeH * .62); c.fill();
    } else {
      const fy = gy - shoeH * .55;
      if (!st.dress) {
        line(c, fx, hipY, fx, fy, legW, st.shorts < .99 ? st.skin : st.bottom);
        if (st.shorts < .99) line(c, fx, hipY, fx, lerp(hipY, fy, st.shorts), legW * 1.15, st.bottom);
      } else line(c, fx, hipY, fx, fy, legW * .8, st.skin);
      c.fillStyle = st.shoe; ell(c, fx + sd * shoeW * .08, gy - shoeH * .5, shoeW * .55, shoeH * .62); c.fill();
    }
  }
  // dress
  if (st.dress) {
    const dTop = shoulderY - armW * .2, dBot = sit > .5 ? hipY + legW * .9 : gy - shoeH * .7;
    c.fillStyle = st.dress; c.beginPath();
    c.moveTo(x - bw * .48, dTop + bw * .2); c.quadraticCurveTo(x - bw * .5, dTop, x - bw * .3, dTop);
    c.lineTo(x + bw * .3, dTop); c.quadraticCurveTo(x + bw * .5, dTop, x + bw * .48, dTop + bw * .2);
    c.lineTo(x + bw * (.62 + sit * .1), dBot - 8); c.quadraticCurveTo(x + bw * .62, dBot, x + bw * .5, dBot);
    c.lineTo(x - bw * .5, dBot); c.quadraticCurveTo(x - bw * .62, dBot, x - bw * (.62 + sit * .1), dBot - 8); c.closePath(); c.fill();
  }
  // torso
  const tunicExtra = st.tunic * legLen * .38 * (1 - sit * .6);
  if (!st.dress) {
    c.fillStyle = st.top;
    const bTop = shoulderY - armW * .35;
    rr(c, x - bw / 2, bTop, bw, torso + armW * .35 + legW * .25 + tunicExtra, [bw * .38, bw * .38, bw * .14, bw * .14]); c.fill();
    if (baby > 0) { c.fillStyle = rgba('#FFFFFF', .0); }
    if (st.sampinA > 0.01) {
      c.globalAlpha = st.sampinA; c.fillStyle = st.sampin;
      rr(c, x - bw * .52, hipY - torso * .1, bw * 1.04, torso * .32 + tunicExtra * .5, bw * .08); c.fill();
      c.fillStyle = rgba('#FFFFFF', .25); for (let i = 1; i < 3; i++) c.fillRect(x - bw * .52, hipY - torso * .1 + i * (torso * .32 + tunicExtra * .5) / 3, bw * 1.04, 2 * s);
      c.globalAlpha = 1;
    }
    if (st.tie > .01 && !p.back) {
      c.globalAlpha = st.tie; c.fillStyle = '#4F7F4B';
      c.beginPath(); c.moveTo(x, shoulderY - armW * .1); c.lineTo(x + bw * .07, shoulderY + torso * .1); c.lineTo(x + bw * .05, shoulderY + torso * .6);
      c.lineTo(x, shoulderY + torso * .7); c.lineTo(x - bw * .05, shoulderY + torso * .6); c.lineTo(x - bw * .07, shoulderY + torso * .1); c.closePath(); c.fill();
      c.globalAlpha = 1;
    }
  }
  // arms
  const sY = shoulderY + armW * .25, sxo = bw / 2 - armW * .25;
  const armLen = torso * .98 + legLen * .1;
  const sleeveCol = st.dress || st.top;
  const handL = drawArm(c, x - sxo, sY, -1, p.armL ?? .12, armLen, armW, st, sleeveCol);
  const handR = drawArm(c, x + sxo, sY, 1, p.armR ?? .12, armLen, armW, st, sleeveCol);
  if (p.phone) {
    const [hx, hy] = handR, pw = armW * 1.25, ph = armW * 2.1;
    c.save(); c.globalAlpha = p.phone;
    c.fillStyle = '#2F3440'; rr(c, hx - pw / 2, hy - ph * .75, pw, ph, pw * .2); c.fill();
    c.fillStyle = '#7FC6E8'; rr(c, hx - pw * .38, hy - ph * .68, pw * .76, ph * .82, pw * .12); c.fill();
    c.restore();
  }
  if (p.cane) {
    const [hx, hy] = handR; line(c, hx, hy - armW * .3, hx + bw * .15, gy, armW * .35, P.woodD);
    c.strokeStyle = P.woodD; c.lineWidth = armW * .35; c.beginPath(); c.arc(hx - armW * .35, hy - armW * .3, armW * .35, Math.PI * 1.1, 0); c.stroke();
  }
  // head
  if (female) {
    c.fillStyle = st.tudung; c.beginPath();
    c.moveTo(x - hr * 1.2, shoulderY + hr * .55); c.quadraticCurveTo(x - hr * 1.3, headCY - hr * 1.25, x, headCY - hr * 1.18);
    c.quadraticCurveTo(x + hr * 1.3, headCY - hr * 1.25, x + hr * 1.2, shoulderY + hr * .55);
    c.quadraticCurveTo(x, shoulderY + hr * 1.0, x - hr * 1.2, shoulderY + hr * .55); c.fill();
    if (!p.back) { c.fillStyle = st.skin; ell(c, x, headCY + hr * .08, hr * .74, hr * .82); c.fill(); }
  } else {
    c.fillStyle = st.skin; ell(c, x, headCY, hr, hr); c.fill();
    if (st.hair) { c.fillStyle = st.hair; ell(c, x, headCY - hr * .78, hr * .32, hr * .2); c.fill(); }
    if (st.beard > .01 && !p.back) {
      c.globalAlpha = clamp(st.beard * 1.2); c.fillStyle = st.beardCol;
      c.beginPath(); c.ellipse(x, headCY + hr * (.55 - .3 * st.beard), hr * (.55 + .23 * st.beard), hr * (.18 + .67 * st.beard * st.beard), 0, 0, Math.PI); c.fill(); c.globalAlpha = 1;
    }
    if (st.kopiahA > .01) {
      c.globalAlpha = st.kopiahA; c.fillStyle = st.kopiah;
      rr(c, x - hr * .97, headCY - hr * 1.04, hr * 1.94, hr * .62, [hr * .5, hr * .5, hr * .08, hr * .08]); c.fill();
      c.fillStyle = 'rgba(0,0,0,0.07)'; c.fillRect(x - hr * .97, headCY - hr * .5, hr * 1.94, hr * .08);
      c.globalAlpha = 1;
    }
  }
  if (!p.back && !female) { c.fillStyle = rgba(P.blush, .45); ell(c, x - hr * .48, headCY + hr * .22, hr * .14, hr * .1); c.fill(); ell(c, x + hr * .48, headCY + hr * .22, hr * .14, hr * .1); c.fill(); }
  if (!p.back && female) { c.fillStyle = rgba(P.blush, .45); ell(c, x - hr * .38, headCY + hr * .3, hr * .12, hr * .09); c.fill(); ell(c, x + hr * .38, headCY + hr * .3, hr * .12, hr * .09); c.fill(); }
  // lantern
  if (p.L !== undefined && p.L > 0) {
    const ly = shoulderY + torso * .32;
    pushLantern(c, x, ly, (9 + 46 * p.L) * s, p.B ?? 1, p.lanternExtra || {});
  }
  return { handL, handR, headCY, hr, shoulderY, Ht };
}

// ---------- props ----------
function ground(c, y, col, a = 1) { c.globalAlpha = a; c.fillStyle = col; c.beginPath(); c.moveTo(-400, y); c.quadraticCurveTo(540, y - 26, 1480, y); c.lineTo(1480, 3000); c.lineTo(-400, 3000); c.fill(); c.globalAlpha = 1; }
function shadow(c, x, y, w) { c.fillStyle = 'rgba(80,60,30,0.13)'; ell(c, x, y, w, w * .16); c.fill(); }
function tree(c, x, y, s, col = P.green, col2 = P.green2) {
  c.fillStyle = P.woodD; rr(c, x - 14 * s, y - 220 * s, 28 * s, 222 * s, 10 * s); c.fill();
  c.fillStyle = col2; ell(c, x - 60 * s, y - 250 * s, 85 * s, 80 * s); c.fill(); ell(c, x + 62 * s, y - 245 * s, 80 * s, 76 * s); c.fill();
  c.fillStyle = col; ell(c, x, y - 320 * s, 105 * s, 100 * s); c.fill(); ell(c, x - 45 * s, y - 280 * s, 70 * s, 62 * s); c.fill();
}
function bareTree(c, x, y, s, leaves = 0) {
  c.strokeStyle = P.woodD; c.lineCap = 'round';
  const br = (x1, y1, a, l, w, d) => {
    if (d === 0) return;
    const x2 = x1 + Math.sin(a) * l, y2 = y1 - Math.cos(a) * l;
    c.lineWidth = w; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke();
    if (leaves > 0 && d <= 2) { c.fillStyle = rgba(P.green, leaves); ell(c, x2, y2, 46 * s * leaves + 6, 40 * s * leaves + 6); c.fill(); }
    br(x2, y2, a - .45, l * .72, w * .66, d - 1); br(x2, y2, a + .4, l * .7, w * .66, d - 1);
  };
  br(x, y, 0, 230 * s, 30 * s, 5);
}
function bench(c, x, y, s, a = 1) {
  c.globalAlpha = a;
  c.fillStyle = P.woodD; c.fillRect(x - 170 * s, y - 120 * s, 18 * s, 120 * s); c.fillRect(x + 152 * s, y - 120 * s, 18 * s, 120 * s);
  c.fillStyle = P.wood; rr(c, x - 200 * s, y - 150 * s, 400 * s, 30 * s, 8 * s); c.fill();
  rr(c, x - 200 * s, y - 300 * s, 400 * s, 26 * s, 8 * s); c.fill(); rr(c, x - 200 * s, y - 250 * s, 400 * s, 26 * s, 8 * s); c.fill();
  c.fillStyle = P.woodD; c.fillRect(x - 175 * s, y - 300 * s, 14 * s, 160 * s); c.fillRect(x + 161 * s, y - 300 * s, 14 * s, 160 * s);
  c.globalAlpha = 1;
}
function car(c, x, y, s, col = '#D9735B') {
  c.fillStyle = col; rr(c, x - 200 * s, y - 120 * s, 400 * s, 80 * s, 34 * s); c.fill();
  rr(c, x - 120 * s, y - 185 * s, 230 * s, 90 * s, [40 * s, 50 * s, 6 * s, 6 * s]); c.fill();
  c.fillStyle = '#CFE6EE'; rr(c, x - 100 * s, y - 170 * s, 90 * s, 62 * s, [26 * s, 8 * s, 4 * s, 4 * s]); c.fill(); rr(c, x + 2 * s, y - 170 * s, 90 * s, 62 * s, [8 * s, 30 * s, 4 * s, 4 * s]); c.fill();
  c.fillStyle = '#3D3A3A'; ell(c, x - 115 * s, y - 38 * s, 40 * s, 40 * s); c.fill(); ell(c, x + 115 * s, y - 38 * s, 40 * s, 40 * s); c.fill();
  c.fillStyle = '#BDB6AA'; ell(c, x - 115 * s, y - 38 * s, 16 * s, 16 * s); c.fill(); ell(c, x + 115 * s, y - 38 * s, 16 * s, 16 * s); c.fill();
  c.fillStyle = P.goldL; ell(c, x + 188 * s, y - 92 * s, 12 * s, 9 * s); c.fill();
}
function desk(c, x, y, s) {
  c.fillStyle = '#7A6656'; c.fillRect(x - 160 * s, y - 230 * s, 16 * s, 230 * s); c.fillRect(x + 144 * s, y - 230 * s, 16 * s, 230 * s);
  c.fillStyle = P.wood; rr(c, x - 190 * s, y - 250 * s, 380 * s, 28 * s, 8 * s); c.fill();
  c.fillStyle = '#3F4450'; rr(c, x - 95 * s, y - 420 * s, 190 * s, 130 * s, 12 * s); c.fill();
  c.fillStyle = '#8FC9DE'; rr(c, x - 83 * s, y - 408 * s, 166 * s, 106 * s, 8 * s); c.fill();
  c.fillStyle = '#3F4450'; c.fillRect(x - 10 * s, y - 292 * s, 20 * s, 42 * s);
  c.fillStyle = '#F3EFE6'; rr(c, x + 110 * s, y - 300 * s, 50 * s, 50 * s, 6 * s); c.fill(); // mug
  c.fillStyle = '#E9E2D2'; for (let i = 0; i < 3; i++) { rr(c, x - 175 * s, y - 266 * s - i * 14 * s, 80 * s, 12 * s, 3 * s); c.fill(); }
}
function tent(c, x, y, s, col = '#E59A52', col2 = '#C97B38', rise = 1) {
  c.save(); c.translate(x, y); c.scale(1, rise);
  c.fillStyle = col; c.beginPath(); c.moveTo(-190 * s, 0); c.quadraticCurveTo(-20 * s, -250 * s, 0, -270 * s); c.quadraticCurveTo(20 * s, -250 * s, 190 * s, 0); c.closePath(); c.fill();
  c.fillStyle = col2; c.beginPath(); c.moveTo(-60 * s, 0); c.quadraticCurveTo(-5 * s, -150 * s, 0, -170 * s); c.quadraticCurveTo(5 * s, -150 * s, 60 * s, 0); c.closePath(); c.fill();
  c.restore();
}
function hills(c, y, a = 1) {
  c.globalAlpha = a;
  c.fillStyle = P.greenL; c.beginPath(); c.moveTo(-100, y); c.quadraticCurveTo(250, y - 200, 600, y - 40); c.quadraticCurveTo(900, y - 210, 1200, y - 60); c.lineTo(1200, y + 400); c.lineTo(-100, y + 400); c.fill();
  c.globalAlpha = 1;
}
function sun(c, x, y, r, col = P.goldL) { const g = c.createRadialGradient(x, y, r * .2, x, y, r * 2.4); g.addColorStop(0, rgba(col, .9)); g.addColorStop(.4, rgba(col, .35)); g.addColorStop(1, rgba(col, 0)); c.fillStyle = g; c.beginPath(); c.arc(x, y, r * 2.4, 0, 7); c.fill(); c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
function cloud(c, x, y, s, col = '#FFFFFF', a = .8) { c.globalAlpha = a; c.fillStyle = col; ell(c, x, y, 80 * s, 34 * s); c.fill(); ell(c, x - 50 * s, y + 6 * s, 50 * s, 26 * s); c.fill(); ell(c, x + 30 * s, y - 20 * s, 50 * s, 36 * s); c.fill(); c.globalAlpha = 1; }
function mat(c, x, y, w, h, col) { c.fillStyle = col; rr(c, x - w / 2, y - h / 2, w, h, 8); c.fill(); c.fillStyle = rgba(P.goldL, .7); rr(c, x - w / 2 + 8, y - h / 2 + 6, w - 16, 10, 4); c.fill(); }
function popScale(t, t0, d = .45) { return t < t0 ? 0 : eback(clamp((t - t0) / d)); }
function withScale(c, x, y, k, fn) { if (k <= 0.001) return; c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); fn(); c.restore(); }
function cam(c, z, px = 540, py = 1320, dx = 0, dy = 0) { c.translate(px + dx, py + dy); c.scale(z, z); c.translate(-px, -py); }

// ---------- SCENES ----------
const GY = 1330; // ground line
// growth timeline (scenes 1-4), parameter tg
function ageAt(tg) { return kf([[0, 0], [4.7, 0], [6.0, 5], [11.6, 10], [12.2, 10], [15.2, 16], [15.7, 16], [18.9, 25], [20.0, 25], [21.3, 70]], tg); }
function satAt(tg) { return kfl([[0, 1], [12, 1], [20, .16], [25, .1]], tg); }

function sceneGrowth(c, tg, t) {
  const age = ageAt(tg);
  c.fillStyle = P.cream; c.fillRect(0, 0, W, H);
  // soft bg blobs
  c.fillStyle = rgba(P.goldL, .18 * (1 - prog(tg, 12, 20))); ell(c, 540, 1000, 520, 520); c.fill();
  c.save();
  const z = kf([[0, 1.45], [4.7, 1.5], [6, 1.18], [11.6, 1.02], [15, .97], [19, .8], [20.2, .8], [21.4, .98]], tg);
  cam(c, z);
  // ground
  ground(c, GY, P.cream2, prog(tg, 4.8, 6));
  // height chart on wall
  const hcA = prog(tg, 5.4, 6.4) * (1 - prog(tg, 12, 12.8));
  if (hcA > 0) {
    c.globalAlpha = hcA; c.fillStyle = '#F2E6CC'; rr(c, 300, GY - 900, 70, 900, 12); c.fill();
    c.fillStyle = P.green2; for (let i = 1; i < 18; i++) { const yy = GY - i * 50; c.fillRect(300, yy, i % 2 ? 22 : 40, 5); }
    // mark lines at each age
    c.fillStyle = P.goldD; for (const a of [5, 7, 10]) { if (age >= a - .05) { const hh = kfl(HP, a) * 1; c.fillRect(300, GY - hh, 90, 6); } }
    c.globalAlpha = 1;
  }
  // props scene 3
  const fadeP = 1 - prog(tg, 20, 20.7);
  if (fadeP > 0) {
    c.globalAlpha = fadeP;
    const kc = popScale(tg, 16.1); withScale(c, 175, GY, kc, () => car(c, 175, GY + 8, 1.05, '#D97A5E'));
    const kd = popScale(tg, 17.9); withScale(c, 905, GY, kd, () => desk(c, 905, GY, 1.0));
    c.globalAlpha = 1;
  }
  // bench + bare tree scene 4
  const bA = prog(tg, 20.2, 21.2);
  if (bA > 0) {
    c.globalAlpha = bA; bareTree(c, 880, GY + 10, 1.15);
    // falling grey leaves
    const r = rng(7);
    for (let i = 0; i < 9; i++) { const ph = (t * .12 + r()) % 1; const lx = 640 + r() * 420 + Math.sin(t * 1.5 + i) * 30; const ly = GY - 700 + ph * 700; c.fillStyle = rgba('#9E8A6A', .8 * (1 - ph)); ell(c, lx, ly, 12, 6); c.fill(); }
    bench(c, 540, GY, 1.0); c.globalAlpha = 1;
  }
  shadow(c, 540, GY, kfl(HP, age) * .22 + (bA * 140));
  // character
  const sit = prog(tg, 20.6, 21.5);
  const babyBob = age < 1 ? Math.sin(t * 2.4) * 6 : 0;
  let armR = .12, armL = .12, phone = 0;
  const ph = prog(tg, 13.5, 14) * fadeP; // phone in hand
  if (ph > 0) { armR = [lerp(.12, .25, ph), lerp(.12, 2.6, ph)]; phone = ph; }
  if (age < 1) { armL = .7 + Math.sin(t * 2.4) * .2; armR = .7 + Math.sin(t * 2.4 + 1) * .2; }
  const cane = bA > .5 ? 1 : 0;
  if (sit > 0.01) { armL = lerp(armL instanceof Array ? .12 : armL, .35, sit); }
  const L = .12;
  const B = kf([[0, .42], [12, .42], [20, .16], [21.5, .06]], tg);
  person(c, { x: 540, gy: GY, s: 1, age, sit, seatH: 150, armL, armR, phone, lift: babyBob, cane: sit > .6, L, B, lanternExtra: { flicker: tg > 20.5 } });
  c.restore();
  return { age, sat: satAt(tg) };
}

// camp background
function campBG(c, t, dusk = 0) {
  const g = c.createLinearGradient(0, 0, 0, GY);
  g.addColorStop(0, mix('#F6EBD3', '#F3D3A6', dusk)); g.addColorStop(1, mix('#FBF4E4', '#F7E2BF', dusk));
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  sun(c, 820, 520 + dusk * 160, 60, P.goldL);
  cloud(c, 240, 420, 1.1); cloud(c, 700, 330, .8);
  hills(c, GY - 260);
  tree(c, 90, GY - 150, .9); tree(c, 990, GY - 170, 1.0, P.green, P.green2);
  ground(c, GY - 140, P.green);
}
function friendSt(i) {
  const tops = ['#7FA9D6', '#E39A5C', '#B5677A', '#E8C65A', '#86B97F', '#9C88C9'];
  const bots = ['#56708F', '#5B5E69', '#6F88A9', '#56708F', '#5B5E69', '#6F88A9'];
  const skins = [P.skin2, P.skin3, P.skin, P.skin4, P.skin3, P.skin2];
  return sty({ top: tops[i % 6], bottom: bots[i % 6], skin: skins[i % 6], shoe: '#EDE8DD' });
}

function sceneCamp(c, t) {
  const u = t - 26;
  const Lm = kf([[0, .16], [1.0, .3], [3.2, .3], [4.0, .52], [6.6, .52], [7.4, .74], [9.6, .74], [10.4, .92], [12, .95]], u, eback);
  const Bm = kfl([[0, .4], [3, .6], [6.6, .78], [10, 1]], u);
  const sat = kfl([[0, .3], [3, .55], [6.6, .8], [10, 1]], u);
  const parts = [[0, 3.2, campA], [3.2, 6.6, campB], [6.6, 12.1, campC]];
  drawParts(c, u, parts, { Lm, Bm, t });
  return { sat };
}
function drawParts(c, u, parts, ctxp) {
  const X = .35;
  for (let i = 0; i < parts.length; i++) {
    const [a, b, fn] = parts[i];
    if (u < a - X || u > b + X) continue;
    let al = 1;
    if (i > 0 && u < a + X) al = prog(u, a - X, a + X);
    if (al >= .999 || i === 0) { alphaMul = 1; fn(c, u - a, ctxp); }
    else {
      tctx.setTransform(1, 0, 0, 1, 0, 0); tctx.clearRect(0, 0, W, H);
      const keep = lanterns.length;
      // scale down previous lanterns
      for (let k = 0; k < keep; k++) lanterns[k].a *= (1 - al);
      alphaMul = al; fn(tctx, u - a, ctxp); alphaMul = 1;
      c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = al; c.drawImage(tmpC, 0, 0); c.restore();
    }
  }
}
function campA(c, v, { Lm, Bm, t }) {
  campBG(c, t, 0);
  c.save(); cam(c, kfl([[0, .98], [3.6, .9]], v));
  tent(c, 300, GY - 120, .85, '#E59A52', '#C97B38'); tent(c, 790, GY - 135, .7, '#7FAE8A', '#5E8F68');
  // friends walk in
  const fr = [[-1, 330, 0], [1, 760, 1], [1, 950, 2], [-1, 135, 3]];
  for (const [side, tx, i] of fr) {
    const k = prog(v, .1 + i * .15, 1.3 + i * .15, eout);
    const xx = lerp(side < 0 ? -150 : 1230, tx, k);
    const bob = Math.abs(Math.sin(v * 9 + i)) * 10 * (1 - k);
    shadow(c, xx, GY, 70);
    person(c, { x: xx, gy: GY - 30, s: .78, age: 12, st: friendSt(i), lift: bob, armR: k > .9 && i === 1 ? [2.2 + Math.sin(v * 8) * .3, 2.6] : .15, L: .12, B: .3 });
  }
  shadow(c, 540, GY, 80);
  const wave = prog(v, .6, 1.0);
  person(c, { x: 540, gy: GY + 20, s: .95, age: 12, armR: [lerp(.12, 2.4, wave) + Math.sin(v * 8) * .25 * wave, lerp(.12, 2.8, wave)], L: Lm, B: Bm });
  c.restore();
}
function campB(c, v, { Lm, Bm, t }) {
  // congregation prayer, seen from behind
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#F4DDB4'); g.addColorStop(1, '#FAF0DC'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  sun(c, 540, 700, 70, '#F8D79A');
  hills(c, 980);
  tree(c, 80, 1000, .8); tree(c, 1010, 1000, .85);
  ground(c, 990, P.green);
  c.save(); cam(c, kfl([[0, 1.04], [3.8, 1.0]], v), 540, 1300);
  // imam ahead
  mat(c, 540, 1035, 140, 56, '#C9A45C');
  const ruk = prog(v, 1.7, 2.3) * (1 - prog(v, 3.1, 3.4));
  const qiyam = [[.55, 2.3], [.55, 2.3]];
  person(c, { x: 540, gy: 1045, s: .55, age: 30, back: true, st: sty({ top: '#FFFFFF', bottom: '#FFFFFF', sleeve: 1, tunic: 1, sampin: P.greenD, sampinA: 1, shoe: P.skin }), armL: [.45 - ruk * .3, 1.5 - ruk * 1.4], armR: [.45 - ruk * .3, 1.5 - ruk * 1.4], bow: ruk, L: .3, B: .7 });
  // saf of kids
  const xs = [150, 345, 540, 735, 930];
  for (let i = 0; i < 5; i++) mat(c, xs[i], 1388, 170, 70, i % 2 ? '#8FB98A' : '#6E9E64');
  for (let i = 0; i < 5; i++) {
    const main = i === 2;
    const k = ruk;
    const arm = [.5 - k * .32, 1.6 - k * 1.5];
    person(c, { x: xs[i], gy: 1400, s: .74, age: 12, back: true, st: main ? mainStyle(12) : friendSt(i), armL: arm, armR: arm, bow: k, L: main ? Lm : .12 + v * .05, B: main ? Bm : .35 + v * .06 });
  }
  c.restore();
}
function campC(c, v, { Lm, Bm, t }) {
  campBG(c, t, prog(v, 2, 5) * .7);
  c.save(); cam(c, kfl([[0, 1.0], [5.4, 1.08]], v), 540, 1330);
  tent(c, 860, GY - 130, .62, '#7FAE8A', '#5E8F68');
  // tent being raised
  const rise = prog(v, .3, 2.4, eback);
  tent(c, 600, GY - 60, 1.45, '#E59A52', '#C97B38', Math.max(.05, rise));
  // pole/ropes
  if (rise < .98) { line(c, 600, GY - 60, 600, GY - 60 - 392 * rise, 10, P.woodD); }
  line(c, 300, GY - 330, 600, GY - 60 - 392 * rise, 5, rgba("#7A5A3A", .8));
  line(c, 905, GY - 300, 600, GY - 60 - 392 * rise, 5, rgba("#7A5A3A", .8));
  const cheer = prog(v, 2.8, 3.2);
  const jump = (i) => Math.max(0, Math.sin((v - 2.8 - i * .1) * 6)) * 40 * cheer * (v < 5 ? 1 : 0);
  // friends pulling ropes
  const pull = Math.sin(v * 5) * .08 * (1 - cheer);
  const upA = (base) => cheer > 0 ? [lerp(base[0], 2.6, cheer), lerp(base[1], 2.9, cheer)] : base;
  person(c, { x: 150, gy: GY + 60, s: .72, age: 12, st: friendSt(0), armL: upA([.3, 1.2]), armR: upA([.9 + pull, 1.6 + pull]), lift: jump(0), L: .22 + .25 * prog(v, 1, 3), B: .55 });
  person(c, { x: 920, gy: GY + 10, s: .78, age: 12, st: friendSt(1), armL: upA([.9 + pull, 1.6 + pull]), armR: upA([.3, 1.2]), lift: jump(2), L: .22 + .25 * prog(v, 1, 3), B: .55 });
  person(c, { x: 1010, gy: GY + 90, s: .66, age: 12, st: friendSt(2), armL: upA([.6, 1.0]), armR: upA([.6, 1.0]), lift: jump(3), L: .2 + .2 * prog(v, 1.5, 3.5), B: .5 });
  person(c, { x: 40, gy: GY + 100, s: .66, age: 12, st: friendSt(4 + 1), armL: upA([.6, 1.0]), armR: upA([.6, 1.0]), lift: jump(4), L: .2 + .2 * prog(v, 1.5, 3.5), B: .5 });
  // main char in front holding pole
  shadow(c, 310, GY + 40, 75);
  person(c, { x: 310, gy: GY + 40, s: .86, age: 12, armL: upA([.3, 1.0]), armR: upA([1.2 - pull, 1.8 - pull]), lift: jump(1), L: Lm, B: Bm, lanternExtra: { spill: 260 * prog(v, 3.5, 5) } });
  c.restore();
}

// scene 6 montage
function sceneMontage(c, t) {
  const u = t - 38;
  drawParts(c, u, [[0, 3.3, monA], [3.3, 6.6, monB], [6.6, 10.1, monC]], { t });
  return { sat: 1 };
}
function warmBG(c, top, bot) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); c.fillStyle = g; c.fillRect(0, 0, W, H); }
function monA(c, v, { t }) {
  warmBG(c, '#F7EAD0', '#FBF3E3');
  sun(c, 230, 560, 56); cloud(c, 800, 420, 1);
  hills(c, GY - 240); tree(c, 960, GY - 150, 1);
  ground(c, GY - 140, P.green);
  // football
  c.fillStyle = '#FFFFFF'; ell(c, 150, GY - 40, 34, 34); c.fill(); c.fillStyle = '#4A3A2A'; ell(c, 150, GY - 40, 10, 10); c.fill();
  c.save(); cam(c, kfl([[0, 1.0], [3.6, 1.07]], v), 540, 1330);
  const up = prog(v, 1.0, 2.2);
  // fallen friend
  const fx = 420;
  person(c, { x: fx, gy: GY + 40, s: .95, age: 16, st: friendSt(1), sit: 1 - up, seatH: 0, armR: [lerp(1.4, .5, up), lerp(2.0, .5, up)], armL: lerp(.6, .15, up), L: .14 + .3 * up, B: .3 + .5 * up });
  // teen helping
  const reach = 1 - prog(v, 2.2, 2.8) * .7;
  person(c, { x: 680, gy: GY + 40, s: .95, age: 16, armL: [lerp(.9, .7, up) * reach + .12 * (1 - reach), lerp(1.3, .8, up) * reach + .12 * (1 - reach)], armR: .15, L: 1, B: 1, lanternExtra: { spill: 380 } });
  c.restore();
}
function monB(c, v, { t }) {
  warmBG(c, '#F6E7C9', '#FBF2DF');
  // surau-like hall wall
  c.fillStyle = '#EAD9B6'; c.fillRect(0, 300, W, GY - 300);
  c.fillStyle = '#E2CDA3'; for (let i = 0; i < 4; i++) { rr(c, 80 + i * 250, 420, 170, 330, [85, 85, 6, 6]); c.fill(); }
  c.fillStyle = rgba(P.goldL, .6); for (let i = 0; i < 4; i++) { rr(c, 100 + i * 250, 440, 130, 290, [65, 65, 4, 4]); c.fill(); }
  ground(c, GY - 40, '#D8C49C');
  // flip chart
  c.fillStyle = P.woodD; c.fillRect(818, 760, 10, 420); c.fillRect(950, 760, 10, 420);
  c.fillStyle = '#FFFFFF'; rr(c, 790, 640, 200, 250, 8); c.fill();
  c.fillStyle = P.green2; for (let i = 0; i < 4; i++) { rr(c, 815, 680 + i * 45, 150 - i * 20, 14, 7); c.fill(); }
  c.save(); cam(c, kfl([[0, 1.05], [3.6, 1.0]], v), 540, 1330);
  const gest = Math.sin(v * 3) * .2;
  person(c, { x: 560, gy: 1200, s: .9, age: 25, armR: [1.6 + gest, 2.1 + gest], armL: [.4, 1.2], L: 1, B: 1, lanternExtra: { spill: 520 } });
  // group from behind, seated
  const grp = [
    [160, sty({ top: '#9BB7D4', bottom: '#5B6475', sleeve: 1, tunic: 1, sampinA: 1, sampin: P.gold })],
    [400, sty({ tudung: '#B9A6CC', dress: '#9C88C9', skin: P.skin3 })],
    [650, sty({ top: '#E39A5C', bottom: '#5B5E69', skin: P.skin4 })],
    [900, sty({ tudung: '#8FB98A', dress: '#6E9E64', skin: P.skin })]
  ];
  grp.forEach(([gx, st], i) => {
    const lit = prog(v, .8 + i * .35, 1.6 + i * .35);
    person(c, { x: gx, gy: 1560, s: .85, age: 28, st, back: true, sit: 1, seatH: 0, L: .15 + .25 * lit, B: .25 + .6 * lit });
  });
  c.restore();
}
function monC(c, v, { t }) {
  warmBG(c, '#F7E5C0', '#FBF1DC');
  sun(c, 860, 640, 70, '#F8D08A');
  hills(c, GY - 240);
  bareTree(c, 900, GY - 120, 1.15, 1);
  ground(c, GY - 140, P.green);
  c.save(); cam(c, kfl([[0, 1.0], [3.5, 1.12]], v), 540, 1150);
  // family behind
  person(c, { x: 270, gy: GY - 40, s: .92, age: 40, st: sty({ top: '#7FA9D6', bottom: '#7FA9D6', sleeve: 1, tunic: 1, sampinA: 1, sampin: P.greenD, beard: .5 }), armR: .3, L: .4 * prog(v, .5, 1.5) + .1, B: .9 });
  person(c, { x: 820, gy: GY - 40, s: .9, age: 38, st: sty({ tudung: '#E7B9A6', dress: '#D9907A', skin: P.skin3 }), armL: .3, L: .4 * prog(v, .7, 1.7) + .1, B: .9 });
  bench(c, 540, GY + 20, 1.0);
  // wife on bench
  person(c, { x: 660, gy: GY + 20, s: 1, age: 68, sit: 1, seatH: 150, st: sty({ tudung: '#F2EBDD', dress: '#B8A5C8', skin: P.skin }), armL: .3, L: .35 * prog(v, .3, 1.3) + .1, B: .9 });
  // old man
  person(c, { x: 430, gy: GY + 20, s: 1, age: 70, sit: 1, seatH: 150, armL: [.4, .9], armR: .35, cane: true, L: 1, B: 1, lanternExtra: { spill: 700 + 200 * Math.sin(v * 1.5) } });
  // grandkids
  person(c, { x: 250, gy: GY + 190, s: 1, age: 7, st: sty({ top: '#E8C65A', bottom: '#C9A56A', shorts: .5, skin: P.skin }), armR: [1.0, 1.6], L: .3 * prog(v, .9, 1.9) + .1, B: .9 });
  person(c, { x: 820, gy: GY + 200, s: 1, age: 6, st: sty({ tudung: '#F3A6B4', dress: '#E7849A', skin: P.skin3 }), armL: [1.0, 1.6], L: .3 * prog(v, 1.1, 2.1) + .1, B: .9 });
  person(c, { x: 560, gy: GY + 230, s: 1, age: 4, st: sty({ top: '#86B97F', bottom: '#C9A56A', shorts: .5, skin: P.skin2 }), armL: [2.2, 2.6], armR: [2.2, 2.6], L: .25 * prog(v, 1.3, 2.3) + .1, B: .9 });
  c.restore();
}

// ---------- CTA ----------
function sceneCTA(c, t) {
  const u = t - 48;
  c.fillStyle = P.cream; c.fillRect(0, 0, W, H);
  const g = c.createRadialGradient(540, 330, 50, 540, 330, 900); g.addColorStop(0, rgba(P.goldL, .45)); g.addColorStop(1, rgba(P.goldL, 0)); c.fillStyle = g; c.fillRect(0, 0, W, H);
  const r = rng(11);
  for (let i = 0; i < 26; i++) { const ph = (u * .05 + r()) % 1; const x = r() * W + Math.sin(u + i) * 20; const y = H - ph * H * 1.1; c.fillStyle = rgba(P.gold, .35 * Math.sin(ph * Math.PI)); ell(c, x, y, 5 + r() * 6, 5 + r() * 6); c.fill(); }
  const LX = 540, LY = 300;
  const kl = popScale(u, .1, .6);
  withScale(c, LX, LY, kl, () => {
    c.strokeStyle = rgba(P.gold, .9); c.lineWidth = 7; c.beginPath(); c.arc(LX, LY, 112, 0, 7); c.stroke();
    c.strokeStyle = rgba(P.green2, .8); c.lineWidth = 4; c.beginPath(); c.arc(LX, LY, 130, 0, 7); c.stroke();
    for (const sd of [-1, 1]) for (let i = 0; i < 4; i++) {
      const a = Math.PI / 2 + sd * (.55 + i * .32); const lx = LX + Math.cos(a) * 156, ly = LY + Math.sin(a) * 156;
      c.save(); c.translate(lx, ly); c.rotate(a + sd * .9); c.fillStyle = P.green; ell(c, 0, 0, 19, 9); c.fill(); c.restore();
    }
    pushLantern(c, LX, LY, 62, 1);
  });
  const txt = (s, y, size, col, font = 'Baloo', a = 1, k = 1, ls = 0, wt = 800) => {
    if (a <= 0 || k <= 0) return; c.save(); c.globalAlpha = clamp(a); c.translate(540, y); c.scale(k, k);
    c.font = `${wt} ${size}px ${font}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.letterSpacing = ls + 'px'; c.fillStyle = col; c.fillText(s, 0, 0); c.restore();
  };
  const k1 = popScale(u, .4, .5), k2 = popScale(u, .7, .5);
  txt('KEM KHALIFAH', 525, 118, P.greenD, 'Baloo', k1 * 2, k1, 2);
  txt('MUDA', 645, 150, P.goldD, 'Baloo', k2 * 2, k2, 8);
  txt('"Taat kepada Allah, memimpin dengan amanah"', 738, 36, rgba(P.brown, .8), 'Nun', prog(u, 1.2, 1.8), 1, 0, 700);
  const pill = (s, y, t0, style) => {
    const k = prog(u, t0, t0 + .4, eout); if (k <= 0) return;
    const yy = y + (1 - k) * 36;
    c.save(); c.globalAlpha = k; c.font = '800 46px Nun'; const w = c.measureText(s).width + 90;
    c.fillStyle = style === 'g' ? P.green2 : P.paper; rr(c, 540 - w / 2, yy - 40, w, 80, 40); c.fill();
    if (style !== 'g') { c.strokeStyle = rgba(P.gold, .7); c.lineWidth = 3; rr(c, 540 - w / 2, yy - 40, w, 80, 40); c.stroke(); }
    c.fillStyle = style === 'g' ? '#FFFFFF' : P.brown; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 540, yy + 3);
    c.restore();
  };
  pill('25-27 Disember 2026 (Jumaat-Ahad)', 835, CT.date);
  pill('Umur 10-16 tahun • Lelaki & Perempuan', 930, CT.umur);
  pill('3 Hari 2 Malam • RM280', 1025, CT.price);
  pill('Makan disediakan • Terhad 130 peserta', 1120, CT.terhad);
  pill('Daftar sebelum 24 Disember', 1225, CT.daftar, 'g');
  // WhatsApp button
  const kw = popScale(u, CT.wa, .5);
  if (kw > 0) withScale(c, 540, 1360, kw, () => {
    const pk = (Math.sin((u - CT.wa) * 4) + 1) / 2;
    c.font = '800 60px Baloo'; const s = 'WhatsApp 018-2767116'; const w = c.measureText(s).width + 150;
    c.save(); c.globalAlpha = .3 * pk; c.fillStyle = P.gold; rr(c, 540 - w / 2 - 10 * pk, 1360 - 56 - 10 * pk, w + 20 * pk, 112 + 20 * pk, 66); c.fill(); c.restore();
    c.fillStyle = '#2FA35A'; rr(c, 540 - w / 2, 1360 - 56, w, 112, 56); c.fill();
    // phone icon
    const ix = 540 - w / 2 + 62; c.fillStyle = '#FFFFFF'; ell(c, ix, 1360, 32, 32); c.fill();
    c.fillStyle = '#2FA35A'; c.save(); c.translate(ix, 1360); c.rotate(-.6); rr(c, -7, -17, 14, 34, 5); c.fill(); rr(c, -11, -20, 22, 10, 4); c.fill(); rr(c, -11, 10, 22, 10, 4); c.fill(); c.restore();
    c.fillStyle = '#FFFFFF'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(s, ix + 50, 1364);
  });
  txt('Perkampungan Al-Hijrah', 1800, 42, rgba(P.brown, .85), 'Nun', prog(u, 1.8, 2.4), 1, 1);
  return { sat: 1 };
}

// ---------- overlays ----------
const SUBS = [
  [3.1, 4.95, 'Setiap kita lahir kecil.'],
  [5.45, 11.9, 'Badan membesar sendiri. Tak perlu diajar.'],
  [12.6, 19.9, 'Tapi hati tak membesar dengan sendirinya.'],
  [20.25, 24.95, 'Kalau yang membesar hanya luaran, apa yang tinggal bila luaran pudar?'],
  [26.8, 37.85, 'Ilmu, adab dan akhlak perlu dipupuk. Dari kecil.'],
  [38.8, 47.4, 'Yang membezakan kita bukan setinggi mana kita membesar, tapi apa yang kita bawa dalam diri.'],
  [48.35, 50.0, 'Kem Khalifah Muda!'],
  [50.05, 52.3, '25-27 Disember.'],
  [52.35, 54.5, 'Umur 10-16 tahun.'],
  [54.55, 56.9, 'Daftar sekarang.'],
  [56.95, 60.4, '3 hari 2 malam, RM280 je. Tempat terhad!'],
  [60.45, 65.9, 'WhatsApp 018-2767116']
];
function wrap(c, text, maxW) {
  const words = text.split(' '); const out = []; let cur = '';
  for (const w of words) { const tst = cur ? cur + ' ' + w : w; if (c.measureText(tst).width > maxW && cur) { out.push(cur); cur = w; } else cur = tst; }
  if (cur) out.push(cur); return out;
}
function subtitle(c, t) {
  for (const [a, b, s] of SUBS) {
    if (t < a || t > b) continue;
    const al = Math.min(prog(t, a, a + .22), 1 - prog(t, b - .22, b));
    c.save(); c.globalAlpha = al;
    c.font = '800 62px Nun'; const lines = wrap(c, s, 900); const lh = 80;
    const bw = Math.max(...lines.map(l => c.measureText(l).width)) + 70, bh = lines.length * lh + 44;
    const cy = 1585 + (1 - al) * 14;
    c.fillStyle = 'rgba(255,251,242,0.9)'; rr(c, 540 - bw / 2, cy - bh / 2, bw, bh, 34); c.fill();
    c.fillStyle = '#3E3226'; c.textAlign = 'center'; c.textBaseline = 'middle';
    lines.forEach((l, i) => c.fillText(l, 540, cy - (lines.length - 1) * lh / 2 + i * lh + 3));
    c.restore();
  }
}
function hook(c, t) {
  if (t > 5.3) return;
  const al = 1 - prog(t, 4.75, 5.3);
  c.save(); c.globalAlpha = al; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.font = '800 74px Baloo'; c.fillStyle = P.brown; c.fillText('Semua orang membesar.', 540, 250);
  // second line with emphasis
  const k = clamp(t / .5);
  c.font = '800 74px Baloo';
  const a = 'Tak semua orang ', b = 'bertumbuh.';
  const wa = c.measureText(a).width, wb = c.measureText(b).width; const x0 = 540 - (wa + wb) / 2;
  c.textAlign = 'left'; c.fillStyle = P.brown; c.fillText(a, x0, 355);
  c.fillStyle = P.greenD; c.fillText(b, x0 + wa, 355);
  c.fillStyle = rgba(P.gold, .85); rr(c, x0 + wa, 398, wb * eout(clamp((t - .6) / .6)), 12, 6); c.fill();
  c.restore();
}
function ageTag(c, t, age, show) {
  if (show <= 0) return;
  c.save(); c.globalAlpha = show;
  const s = Math.round(age) + ' tahun';
  c.font = '800 46px Nun'; const w = c.measureText(s).width + 64;
  c.fillStyle = 'rgba(255,251,242,0.85)'; rr(c, 540 - w / 2, 150, w, 76, 38); c.fill();
  c.strokeStyle = rgba(P.gold, .8); c.lineWidth = 3; rr(c, 540 - w / 2, 150, w, 76, 38); c.stroke();
  c.fillStyle = P.brown; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 540, 190);
  c.restore();
}
function vhs(c, f, t, inten, label) {
  fctx.setTransform(1, 0, 0, 1, 0, 0); fctx.clearRect(0, 0, W, H); fctx.drawImage(cv, 0, 0);
  const r = rng(1000 + f * 13);
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  // band shift
  for (let y = 0; y < H; y += 32) { const off = (r() - .5) * 30 * inten + (r() < .08 ? (r() - .5) * 160 * inten : 0); c.drawImage(fxC, 0, y, W, 32, off, y, W, 32); }
  // chroma ghosts
  c.globalAlpha = .22 * inten; c.globalCompositeOperation = 'screen';
  c.filter = 'sepia(1) saturate(8) hue-rotate(-40deg)'; c.drawImage(fxC, 14 * inten, 0);
  c.filter = 'sepia(1) saturate(8) hue-rotate(160deg)'; c.drawImage(fxC, -14 * inten, 0);
  c.filter = 'none'; c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  // scanlines
  c.fillStyle = `rgba(0,0,0,${.13 * inten})`; for (let y = 0; y < H; y += 6) c.fillRect(0, y, W, 2);
  // tracking noise band
  const by = ((t * 2.3) % 1) * H;
  for (let i = 0; i < 140 * inten; i++) { c.fillStyle = `rgba(255,255,255,${r() * .5})`; c.fillRect(r() * W, by + (r() - .5) * 90, 20 + r() * 120, 2 + r() * 4); }
  c.fillStyle = `rgba(255,255,255,${.06 * inten})`; c.fillRect(0, by - 50, W, 100);
  // label
  if (label) {
    c.font = 'bold 62px DejaVu Sans Mono'; c.textAlign = 'left'; c.textBaseline = 'top';
    c.fillStyle = 'rgba(0,0,0,.45)'; c.fillText(label, 74, 274); c.fillStyle = '#FFFFFF'; c.fillText(label, 70, 270);
    c.font = 'bold 40px DejaVu Sans Mono'; const tc = '00:' + String(Math.floor(t)).padStart(2, '0') + ':' + String(f % 30).padStart(2, '0');
    c.fillStyle = '#FFFFFF'; c.fillText(tc, 72, 355);
  }
  c.restore();
}

// ---------- frame ----------
function renderFrame(f) {
  const tn = f / FPS, t = warp(tn);
  lanterns = []; alphaMul = 1;
  wctx.setTransform(1, 0, 0, 1, 0, 0); wctx.clearRect(0, 0, W, H);
  let info, tagAge = null, tagShow = 0, vhsI = 0, vhsLabel = null;
  if (t < 25) {
    info = sceneGrowth(wctx, t, t);
    tagAge = info.age; tagShow = prog(t, 5.3, 5.8);
  } else if (t < 26) {
    // freeze then rewind
    let tg;
    if (t < 25.35) { tg = 25; vhsI = .35; vhsLabel = '❚❚ PAUSE'; }
    else { const k = (t - 25.35) / .65; tg = lerp(25, 13.3, eio(k)); vhsI = 1; vhsLabel = '◀◀ REWIND'; }
    info = sceneGrowth(wctx, tg, t);
    tagAge = info.age; tagShow = 1;
  } else if (t < 38) {
    info = sceneCamp(wctx, t);
    tagAge = 12; tagShow = 1 - prog(t, 27.5, 28);
    if (t < 26.45) { vhsI = 1 - prog(t, 26, 26.45); vhsLabel = t < 26.25 ? '▶ PLAY' : null; }
  } else if (t < 48) {
    info = sceneMontage(wctx, t);
    const u = t - 38; tagAge = u < 3.3 ? 16 : u < 6.6 ? 25 : 70;
    tagShow = Math.max(prog(u, .15, .45) * (1 - prog(u, 1.6, 1.9)), prog(u, 3.4, 3.7) * (1 - prog(u, 4.9, 5.2)), prog(u, 6.7, 7) * (1 - prog(u, 8.2, 8.5)));
  } else {
    info = sceneCTA(wctx, t);
  }
  // compose with saturation
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  const sat = info.sat;
  const bri = lerp(.93, 1, sat);
  ctx.filter = `saturate(${sat.toFixed(3)}) brightness(${bri.toFixed(3)})`;
  ctx.drawImage(worldC, 0, 0); ctx.filter = 'none';
  // warm tint wash when grey (subtle cool)
  if (sat < .9) { ctx.fillStyle = `rgba(120,125,135,${(.9 - sat) * .12})`; ctx.fillRect(0, 0, W, H); }
  drawLanterns(ctx, t);
  // light flash into CTA
  if (t > 46.9 && t < 48.9) {
    const a = t < 48 ? prog(t, 46.9, 48, t => t * t) : 1 - prog(t, 48, 48.9);
    const g = ctx.createRadialGradient(540, 1100, 0, 540, 1100, 1500 * (t < 48 ? prog(t, 46.9, 48) : 1));
    g.addColorStop(0, `rgba(255,246,222,${a})`); g.addColorStop(.6, `rgba(255,236,190,${a * .95})`); g.addColorStop(1, `rgba(255,236,190,${a * .0})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = `rgba(250,242,222,${a * prog(t, 47.4, 48)})`; ctx.fillRect(0, 0, W, H);
  }
  // freeze flash
  if (t >= 25 && t < 25.12) { ctx.fillStyle = `rgba(255,255,255,${.7 * (1 - (t - 25) / .12)})`; ctx.fillRect(0, 0, W, H); }
  if (vhsI > 0) vhs(ctx, f, t, vhsI, vhsLabel);
  hook(ctx, t);
  if (tagAge !== null) ageTag(ctx, t, tagAge, tagShow);
  subtitle(ctx, tn);
  // gentle vignette
  const vg = ctx.createRadialGradient(540, 960, 600, 540, 960, 1250); vg.addColorStop(0, 'rgba(60,40,20,0)'); vg.addColorStop(1, 'rgba(60,40,20,0.12)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
}
window.renderFrame = renderFrame;
window.TOTAL = DUR * FPS;
window.ready = (async () => { await document.fonts.load('800 80px Baloo'); await document.fonts.load('800 60px Nun'); await document.fonts.load('700 60px Nun'); renderFrame(0); return true; })();
