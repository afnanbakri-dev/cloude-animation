// Pose, kamera dan prop bagi 13 babak EP8. Unit meter; +z ke arah kamera.
const cart = { hLr: [0, -.2, 1, 0, -1, 0], hRr: [0, -.2, 1, 0, -1, 0] };
export const SHOTS = {
  s01({ st, act, put, rays, THREE }) {
    const s = st('gurun'); s.g.cd.position.set(.1, 4.3, -5.4); s.g.cd.scale.set(1.35, 1.25, 1.2); const R = put(s, new THREE.Group()); rays(R, [.1, 4.2, -5], 7, 5.4, 1.1, .5);
    act(s, 'musafir', { x: -.1, z: 0, ry: .3, headY: .25, headP: -.3, lean: -.12, look: [1.6, 4.2, 3], wide: 1, brow: 1, open: .6, smile: -.1, hL: [.36, 1.3, .3], hR: [-.3, 1.08, .34], hLr: [.2, 1, .2, -.3, 0, 1], hRr: [-.3, .8, .5, 0, .2, 1], hLc: .08, hRc: .08, fL: [.13, 0, .1], fR: [-.13, 0, -.1] });
    return { st: s, p: [.45, .62, 3.0], l: [.02, 1.72, 0], f: 56, foc: [0, 1.3, .2], apt: .3, pp: { bloom: .24 } };
  },
  s02({ st, act, put, hand, note }) {
    const s = st('now'); const a = act(s, 'ameng', { x: .1, z: .05, ry: .05, headY: -.1, headP: .04, headR: .07, look: [.36, 1.28, .6], wide: .5, brow: .9, smile: 1, open: .55, hLw: [.36, 1.2, .42], hLr: [0, 1, .1, 0, 0, 1], hLc: .5, hRw: [-.2, 1.13, .42], hRr: [.5, .9, 0, 0, 0, 1], hRc: .12, shrug: .3 });
    const q = hand(a, 0, [0, .13, .03]); for (let i = 0; i < 7; i++) { const t = (i - 3) * .23; put(s, note(), [q[0] + Math.sin(t) * .085, q[1] + Math.cos(t) * .05 - .03, q[2] + i * .005], [0, 0, Math.PI / 2 - t], .95).bend(.1); }
    return { st: s, p: [-.12, 1.42, 2.55], l: [.08, 1.27, 0], f: 36, foc: [.14, 1.34, .22], apt: .75 };
  },
  s03({ st, act, put, hand, pisang, THREE, pile }) {
    const s = st('now'); const r = act(s, 'raja', { x: -.78, z: 1.3, ry: 1.0, headY: .1, look: [.35, 1.45, .3], brow: .3, browAs: .6, smile: .35, squint: .3, open: .22, hLw: [-.36, 1.16, 1.4], hLr: [.4, .9, .1, 0, 0, 1], hLc: .7, hR: [-.22, .74, .08] });
    act(s, 'ameng', { x: .24, z: .05, ry: -.35, headY: -.2, look: [-.7, 1.4, 1.3], brow: .8, wide: .5, smile: -.15, open: .25, headR: -.1, hLw: [.34, 1.1, .4], hRw: [.09, 1.08, .4], hLr: [-1, .4, .1, 0, 0, -1], hRr: [1, .4, .1, 0, 0, -1], hLc: .3, hRc: .3, shrug: .5 });
    const q = hand(r, 0, [0, .07, .03]), g = put(s, new THREE.Group()); pisang(g, 0, [q[0], q[1] + .02, q[2]], [Math.PI / 2 - .3, 0, .3], 1.15); for (let i = 0; i < 1; i++) pile(s, .3, .62, 5);
    return { st: s, p: [.3, 1.5, 5.3], l: [-.24, 1.15, .5], f: 40, foc: [-.35, 1.35, .9], apt: .45 };
  },
  s04({ st, act, put, rays, THREE }) {
    const s = st('gurun'); s.g.cd.position.set(.6, 5.4, -9); s.g.cd.scale.set(1.8, 1.7, 1.5); const R = put(s, new THREE.Group()); rays(R, [.6, 5.4, -8.6], 8, 6.2, 1.6, .5);
    act(s, 'musafir', { x: -.35, z: 0, ry: 2.75, headP: -.4, headY: .15, look: [.6, 5, -9], lean: -.06, hL: [.24, .74, .1], hR: [-.34, 1.2, .26], hRr: [0, 1, .3, 0, 0, 1], hRc: .1, fL: [.1, 0, .12], fR: [-.1, 0, -.1], wind: 3 });
    return { st: s, p: [.9, .75, 5.6], l: [.1, 2.35, -2], f: 52, foc: [-.35, 1.2, 0], apt: .3, pp: { bloom: .24 } };
  },
  s05({ st, act, put, walk }) {
    const s = st('gurun'); s.g.cd.position.set(.95, 3.15, -3.4); s.g.cd.scale.set(.62, .7, .6);
    act(s, 'musafir', { x: -.45, z: 0, ry: 1.2, ...walk(1, .34), hip: .7, lean: .22, headP: -.3, headY: .1, look: [2, 3.4, .5], wide: .7, brow: .7, open: .35, smile: .35, hL: [.25, .98, -.2], hR: [-.24, 1.12, .3], hLc: .7, hRc: .7, drag: 1, wind: 4 });
    return { st: s, p: [1.0, .8, 4.7], l: [.12, 1.6, 0], f: 48, foc: [-.4, 1.25, .1], apt: .35, roll: -.05 };
  },
  s06({ st, act }) {
    const s = st('harrah'); act(s, 'musafir', { x: 1.02, z: -.3, ry: -2.6, look: [-.3, .1, -3], headP: .1, hL: [.24, .74, .1], hR: [-.3, 1.0, .3], brow: .5 });
    return { st: s, p: [.5, 2.1, 5.2], l: [.1, 1.35, -3], f: 56, foc: [.4, .6, -1.2], apt: .3 };
  },
  s07({ st, act, walk, put, S }) {
    const s = st('kebun'); act(s, 'musafir', { x: .55, z: 3.4, ry: 2.95, ...walk(.8, .2), look: [0, 1, -4], headP: -.05, hL: [.38, 1.02, .22], hR: [-.38, 1.02, .22], hLr: [.4, .5, .8, 0, .7, .3], hRr: [-.4, .5, .8, 0, .7, .3], hLc: .08, hRc: .08, wind: 2 });
    act(s, 'tani', { x: -1.25, z: -1.3, ry: .7, lean: .15, look: [0, .3, -.6], headP: .2, smile: .5, hLw: [-1.0, .82, -.95], hRw: [-1.14, 1.05, -.98], hLc: .9, hRc: .9 }); put(s, S.hoe(), [-1.05, .93, -.95], [.3, 0, -.45]);
    return { st: s, p: [1.5, 2.5, 8.2], l: [-.05, 1.15, -1.5], f: 46, foc: [.5, 1, 1.8], apt: .3 };
  },
  s08({ st, act, put, S }) {
    const s = st('kebun'); const h = S.hoe(), a = .42;
    act(s, 'tani', { x: .62, z: -.1, ry: -.55, lean: .18, headY: -.3, headP: .02, look: [-.75, 1.4, .6], smile: .7, brow: .5, open: .2, squint: .2, hLw: [.47, .82, .36], hRw: [.3, 1.08, .3], hLc: .9, hRc: .9, fL: [.13, 0, .12], fR: [-.13, 0, -.08] });
    put(s, h, [.36, .88, .38], [.25, -.3, .5]);
    act(s, 'musafir', { x: -.68, z: .5, ry: .95, look: [.6, 1.4, 0], brow: .5, smile: .3, open: .35, hLw: [-.32, 1.1, .72], hLr: [.8, .5, 0, 0, 1, .3], hLc: .1, hR: [-.22, .74, .1] });
    return { st: s, p: [-.12, 1.5, 5.1], l: [-.05, 1.0, 0], f: 42, foc: [0, 1.3, .4], apt: .45 };
  },
  s09({ st, act }) {
    const s = st('kebun'); act(s, 'tani', { x: .62, z: 1.35, ry: 2.75, hL: [.24, .74, .1], hR: [-.24, .74, .1], look: [0, 1.4, 0] });
    act(s, 'musafir', { x: -.08, z: 0, ry: .22, headY: .05, look: [.5, 1.42, 1.3], wide: 1, brow: 1, open: .7, smile: .05, headP: -.04, lean: .06, hRw: [-.28, 1.3, .3], hRr: [-.1, 1, .1, 0, 0, 1], hRc: [.02, .85, .95, .95], hLw: [.13, 1.02, .3], hLr: [-1, .3, 0, 0, 0, -1], hLc: .1 });
    return { st: s, p: [-.12, 1.42, 2.45], l: [-.02, 1.3, 0], f: 36, foc: [-.05, 1.38, .2], apt: .75 };
  },
  s10({ st, act, put, basket, fr, THREE, S, PI }) {
    const s = st('kebun'); act(s, 'tani', { x: 1.4, z: .55, ry: 0, look: [1.45, 1.4, 6], smile: .8, brow: .5, open: .35, headR: .05, hLw: [1.8, 1.0, .95], hRw: [1.0, 1.0, .95], hLr: [.5, .1, 1, 0, 1, 0], hRr: [-.5, .1, 1, 0, 1, 0], hLc: .1, hRc: .1 });
    [fr.delima, fr.tin, fr.hijau].forEach((f, i) => { const b = put(s, basket(f, i + 3), [1.4 + (i - 1) * .47, .02, 1.4 + (i === 1 ? .12 : 0)]); });
    return { st: s, p: [1.45, 1.5, 5.2], l: [1.4, .84, .8], f: 42, foc: [1.4, 1.0, 1.05], apt: .35 };
  },
  s11({ st, act, pile }) {
    const s = st('now'); act(s, 'ameng', { x: .02, z: .02, ry: 0, lean: .16, headP: .05, look: [.1, .85, .65], brow: .5, smile: .5, lid: .22, hLw: [.42, .9, .5], hRw: [-.14, .98, .52], hLr: [0, -.6, 1, 0, -1, -.4], hRr: [.2, -.7, 1, 0, -1, -.4], hLc: .35, hRc: .4 });
    act(s, 'raja', { x: -.62, z: -.02, ry: .5, headY: .1, headP: .1, look: [.05, .9, .6], smile: .7, brow: .4, hL: [.12, .95, .28], hR: [-.12, .95, .28], hLr: [-1, .2, .2, 0, 0, -1], hRr: [1, .2, .2, 0, 0, -1] });
    pile(s, -.16, .78); pile(s, .08, .78); pile(s, .32, .78);
    return { st: s, p: [.3, 1.85, 3.3], l: [-.12, 1.17, .3], f: 38, foc: [.1, 1.1, .5], apt: .35 };
  },
  s12({ st, act, put, hand, pisang, THREE, walk }) {
    const s = st('now'); const a = act(s, 'ameng', { x: .28, z: .02, ry: -.2, headY: -.1, look: [-.9, 1.15, 2.2], wide: 1, brow: 1, open: .65, smile: .1, shrug: .5, hRw: [-.12, 1.14, .82], hRr: [-.7, .1, .7, 0, 1, 0], hRc: .4, hLw: [.56, 1.28, .3], hLr: [0, 1, 0, -.3, 0, 1], hLc: .08 });
    act(s, 'raja', { x: .82, z: -.05, ry: -.35, look: [.2, 1.4, .3], smile: 1, open: .5, squint: .6, lid: .35, brow: .7, headR: -.12, hL: [.12, .98, .26], hR: [-.1, .92, .27], hLr: [-1, .1, .1, 0, 0, -1], hRr: [1, .1, .1, 0, 0, -1] });
    const q = hand(a, 1, [0, .06, .05]), g = put(s, new THREE.Group()); pisang(g, 0, q, [.2, .4, 0], 1.2);
    [['k1', -.3, 1.3, 2.6, -1], ['k2', -.62, 1.75, 2.5, 0], ['k3', -.9, 1.25, 2.2, 0], ['k4', -1.12, 1.95, 2.3, 1]].forEach(([n, x, z, ry, w], i) => act(s, n, { x, z, ry: ry - .5, headP: -.18, headY: -.1, look: [.2, 1.3, .5], smile: 1, brow: .8, open: .5, hL: i % 2 ? [.3, 1.35, .2] : [.16, 1.05, .34], hR: i % 2 ? [-.24, .74, .1] : [-.2, 1.3, .3], hLr: [0, 1, .3, 0, 0, 1], hRr: [0, 1, .3, 0, 0, 1], hLc: .1, hRc: .1 }));
    return { st: s, p: [-.3, 1.7, 5.9], l: [-.1, 1.05, .5], f: 43, foc: [0, 1.2, .8], apt: .35 };
  },
  s13({ st, act, put, hand, note }) {
    const s = st('now'); const a = act(s, 'ameng', { x: .4, z: 1.6, ry: -.12, look: [0, 1.45, 6], smile: .9, brow: .7, open: .4, headR: .06, hL: [.33, 1.15, .32], hLr: [0, 1, .1, 0, 0, 1], hLc: .5, hR: [-.2, 1.0, .34], hRr: [0, .2, 1, 0, 1, 0], hRc: .1 });
    act(s, 'raja', { x: -.4, z: 1.6, ry: .12, look: [0, 1.45, 6], smile: .8, brow: .5, headR: -.05, hR: [-.33, 1.14, .32], hRr: [0, .4, 1, 0, -.4, 1], hRc: [.02, .9, .95, .95], hL: [.22, .74, .1] });
    const q = hand(a, 0, [0, .12, .03]); for (let i = 0; i < 3; i++) { const t = (i - 1) * .3; put(s, note(), [q[0] + Math.sin(t) * .08, q[1], q[2] + i * .005], [0, 0, Math.PI / 2 - t]).bend(.1); }
    return { st: s, p: [0, 1.45, 6.0], l: [.03, 1.2, 1.5], f: 41, foc: [0, 1.35, 1.75], apt: .55 };
  },
  s14({ st, act }) {   // atas bingkai dibiar kosong untuk kad infaq
    const s = st('now'); const up = { smile: 1, brow: .8, wide: .2 };
    act(s, 'ameng', { x: .43, z: 1.75, ry: -.16, look: [0, 1.6, 6], open: .5, headR: .06, ...up, hL: [.22, .74, .1], hR: [-.3, 1.42, .22], hRr: [.15, 1, .1, 0, 0, 1], hRc: [.02, .9, .95, .95] });
    act(s, 'raja', { x: -.43, z: 1.75, ry: .16, look: [0, 1.6, 6], open: .2, headR: -.06, ...up, hL: [.3, 1.42, .22], hLr: [-.15, 1, .1, 0, 0, 1], hLc: [.02, .9, .95, .95], hR: [-.22, .74, .1] });
    return { st: s, p: [0, 1.5, 6.1], l: [0, 2.08, 1.6], f: 43, foc: [0, 1.4, 1.9], apt: .5 };
  },
};
