// Pose, kamera dan prop bagi 15 babak EP9. Unit meter; +z ke arah kamera, laut di -z.
const bag = ({ hand, put, pouch }, s, p, i, o = [0, .02, .03]) => put(s, pouch(), hand(p, i, o));
export const SHOTS = {
  s01({ st, act, put, log, splash, ring, THREE }) {   // lontaran
    const s = st('ribut'), g = put(s, new THREE.Group());
    act(s, 'pinjam', { x: -.42, y: -.3, z: -1.7, ry: .75, lean: .2, headP: -.16, look: [.9, 1.9, -.6], wide: .8, brow: .5, angry: .3, open: .6, smile: .05, hLw: [.16, 1.12, -1.55], hRw: [-.1, .96, -1.12], hLr: [.8, .6, .4, .5, -.6, 0], hRr: [.8, .6, .4, .5, -.6, 0], hLc: .1, hRc: .1, fL: [.16, 0, .2], fR: [-.16, 0, -.2], drag: 1.2, wind: 5 });
    put(s, log('tutup'), [.52, 1.72, -.75], [.3, -.35, .42], 1.05); splash(g, -.42, -.1, -1.45, 1.1, 60); splash(g, 1.0, -.1, -1.9, 1, 40, 3); ring(g, -.42, -.08, -1.6, .42);
    return { st: s, p: [.35, .55, 2.6], l: [.06, 1.12, -1.4], f: 50, foc: [.1, 1.2, -1.2], apt: .35, roll: .06 };
  },
  s02({ st, act, put, hand, rod }) {   // tagih
    const s = st('kolam'); const a = act(s, 'ameng', { x: .42, y: .08, z: .2, ry: -.15, headY: .35, look: [2.6, 1.6, 2.4], brow: .8, smile: .5, open: .15, skew: .5, hLw: [.62, 1.1, .56], hRw: [.38, .98, .6], hLc: .85, hRc: .85 });
    act(s, 'raja', { x: -.46, y: .08, z: .3, ry: .7, headY: .1, look: [.4, 1.5, .4], brow: .3, browAs: .5, smile: -.05, open: .35, hLw: [-.05, 1.1, .78], hLr: [.7, .1, .6, 0, 1, 0], hLc: .06, hRw: [-.72, .95, .42], hRr: [.6, -.3, .4] });
    put(s, rod(), [.5, 1.0, .6], [.55, .55, -.3]);
    return { st: s, p: [-.05, 1.5, 4.5], l: [0, 1.18, 0], f: 38, foc: [0, 1.4, .4], apt: .45 };
  },
  s03({ st, act, put, rod }) {   // alasan
    const s = st('kolam'); act(s, 'ameng', { x: .3, y: .08, z: .35, ry: -.2, headR: .12, headY: -.1, look: [-.5, 1.5, 1.2], brow: 1, angry: -.8, smile: -.1, open: .5, shrug: .8, hLw: [.72, 1.22, .62], hRw: [-.1, 1.22, .78], hLr: [.7, .3, .4, 0, 1, .3], hRr: [-.6, .3, .5, 0, 1, .3], hLc: .06, hRc: .06 });
    act(s, 'raja', { x: -.6, y: .08, z: -.05, ry: .5, look: [.3, 1.5, .5], brow: .1, browAs: .9, lid: .3, smile: .2, skew: .4, hL: [.1, 1.0, .27], hR: [-.12, .97, .26], hLr: [-1, .15, .1, 0, 0, -1], hRr: [1, .15, .1, 0, 0, -1] });
    put(s, rod(), [1.12, .08, .5], [-.12, 0, -.05]);
    return { st: s, p: [.12, 1.42, 3.7], l: [-.06, 1.24, 0], f: 38, foc: [.2, 1.4, .5], apt: .6 };
  },
  s04({ st, act }) {   // minta pinjam
    const s = st('rumah'); act(s, 'pinjam', { x: -.55, z: .1, ry: 1.05, look: [.6, 1.5, 0], brow: .7, angry: -.5, smile: .3, open: .4, headP: .03, hLw: [-.1, 1.08, .42], hRw: [-.26, 1.0, .5], hLr: [.8, .2, .2, 0, 1, 0], hRr: [.8, .2, .3, 0, 1, 0], hLc: .1, hRc: .1 });
    act(s, 'hutang', { x: .58, z: -.05, ry: -.95, look: [-.5, 1.45, .1], brow: .2, browAs: .6, smile: .05, hLw: [.36, 1.28, .3], hLr: [-.2, 1, 0, 0, 0, 1], hLc: .5, hR: [-.16, .98, .28], hRr: [1, 0, .1] });
    return { st: s, p: [-.1, 1.4, 5.3], l: [0, 1.22, 0], f: 40, foc: [0, 1.4, .1], apt: .45 };
  },
  s05(k) {   // saksi dan penjamin
    const { st, act } = k, s = st('rumah'); const h = act(s, 'hutang', { x: .5, z: .1, ry: -.95, look: [-.4, 1.45, .4], headR: -.05, brow: .5, smile: .7, lid: .25, hRw: [.02, 1.08, .52], hRr: [-.8, .1, .4, 0, 1, 0], hRc: .15, hL: [.24, .74, .1] });
    act(s, 'pinjam', { x: -.4, z: .3, ry: .55, headP: -.12, look: [.3, 1.9, 1.6], brow: .6, smile: .45, open: .35, hRw: [-.56, 1.12, .62], hRr: [.7, .7, 0, 0, 0, -1], hRc: .1, hLw: [-.12, 1.0, .72], hLr: [.8, 0, .2, 0, 1, 0], hLc: .1 }); bag(k, s, h, 1, [-.05, .015, .02]);
    return { st: s, p: [-.1, 1.38, 3.35], l: [.02, 1.26, .1], f: 37, foc: [-.1, 1.4, .4], apt: .6 };
  },
  s06({ st, act, put, boat, splash, ring, THREE }) {   // belayar
    const s = st('layar'), y = s.g.Y(0, -1) - .02, g = put(s, new THREE.Group()); put(s, boat(), [.1, y, -1], [.05, -.42, .06], 1);
    act(s, 'pinjam', { x: 1.22, y: y + .22, z: -.45, ry: .7, headP: -.05, look: [6, 1.6, 4], brow: .4, smile: .7, open: .1, hL: [.3, .84, .16], hR: [-.3, .84, .16], drag: 1, wind: 4 });
    splash(g, 1.95, y - .05, -.1, 1.2, 60); for (let i = 0; i < 4; i++) splash(g, 1.1 - i * .75, y - .02, .02 - i * .28, .7, 26, i + 2);
    return { st: s, p: [2.3, .75, 6.6], l: [.35, 1.62, -1], f: 46, foc: [.8, 1.2, -.6], apt: .25, roll: -.04 };
  },
  s07({ st, act }) {   // tiada kapal
    const s = st('senja'); act(s, 'pinjam', { x: -.3, z: .55, ry: 1.75, headY: -.2, headP: -.03, look: [4, 1.3, -.2], brow: .7, angry: -.9, smile: -.35, open: .15, hLw: [.04, 1.0, .3], hLr: [.8, -.2, 0, 0, 1, 0], hLc: .1, hRw: [.06, 1.0, .72], hRr: [.8, -.2, .1, 0, 1, 0], hRc: .1, drag: .6, wind: 3 });
    return { st: s, p: [.6, 1.25, 4.9], l: [.2, 1.4, -1], f: 45, foc: [-.3, 1.3, .5], apt: .28 };
  },
  s08({ st, act, put, log, scroll, coins, THREE, S, F, ico, add, cyl }) {   // tebuk kayu
    const s = st('senja'); const g = put(s, new THREE.Group()); add(g, cyl(.5, .58, .7, 9), F('#a5805f'), [0, .33, 1.3]); add(g, cyl(.47, .5, .04, 9), F('#bf9a75'), [0, .69, 1.3]);
    put(s, log('buka'), [0, .83, 1.32], [.28, .08, 0], 1.08); const c = put(s, scroll(new THREE.Group()), [.16, 1.12, 1.36], [0, .5, .45], 1.15);
    act(s, 'pinjam', { x: 0, z: .78, ry: 0, lean: .2, headP: .12, look: [.02, .85, 1.35], brow: .35, smile: .1, lid: .2, hLw: [.24, 1.12, 1.24], hLr: [-.7, -.2, .4, 0, -1, .2], hLc: .55, hRw: [-.18, 1.06, 1.2], hRr: [.4, -.8, .4, .3, -.3, -1], hRc: .5 }); const m = put(s, new THREE.Group(), [-.13, .97, 1.3]); coins(m, 4, (r, i) => [r() * .06, .06 - i * .03, r() * .05, 4]);
    return { st: s, p: [.3, 1.85, 3.5], l: [0, 1.08, 1.1], f: 38, foc: [0, 1.0, 1.25], apt: .5 };
  },
  s09({ st, act, put, log, rays, THREE }) {   // doa
    const s = st('senja'); rays(put(s, new THREE.Group()), [.7, 5, -5], 7, 5.6, 1.2, .42, '#ffd9a0');
    act(s, 'pinjam', { x: -.02, y: -.1, z: -.95, ry: .45, headP: -.32, headY: .05, look: [1.4, 4, 2], brow: .8, angry: -.7, smile: .15, open: .3, hLw: [.32, .84, -.64], hRw: [-.1, .84, -.44], hLr: [-.3, -.1, 1, 0, 1, 0], hRr: [.3, -.1, 1, 0, 1, 0], hLc: .3, hRc: .3, drag: .4, wind: 2 });
    put(s, log('tutup'), [.14, .97, -.46], [.35, -.42, 0], .92);
    return { st: s, p: [.3, 1.0, 2.35], l: [.08, 1.28, -.9], f: 44, foc: [.06, 1.25, -.6], apt: .5, pp: { bloom: .28 } };
  },
  s10({ st, put, log, ring, splash, THREE }) {   // hanyut
    const s = st('malam'), y = s.g.Y(-.1, 0), g = put(s, new THREE.Group()); put(s, log('tutup'), [-.1, y + .05, 0], [.12, .5, .13], 1.15); ring(g, -.1, y + .02, 0, .62, .07, .012); ring(g, -.1, y, 0, .95, .06, .008); splash(g, .42, y, -.18, .55, 34);
    return { st: s, p: [-.2, .72, 3.3], l: [.02, 1.02, -2], f: 50, sun: [-2.6, 3.4, 2.6], foc: [-.1, 0, .1], apt: .3 };
  },
  s11({ st, act, put, log, ring, THREE }) {   // jumpa kayu
    const s = st('siang'); act(s, 'hutang', { x: -.42, z: -.15, ry: .6, lean: .28, headP: .22, headY: -.05, look: [.42, .1, .75], brow: .8, wide: .4, open: .3, smile: .15, hLw: [.1, .82, .5], hLr: [.5, -.6, .4, 0, -.2, 1], hLc: .1, hRw: [-.62, .82, .2], fL: [.14, 0, .14], fR: [-.14, 0, -.1], wind: 2 });
    put(s, log('tutup'), [.34, .12, .8], [.3, .35, -.04], 1.1);
    return { st: s, p: [.55, 1.05, 4.6], l: [.02, .98, -.2], f: 42, foc: [0, .8, .4], apt: .35 };
  },
  s12({ st, act, put, hand, halves, saw, THREE, add, box, F }) {   // emas!
    const s = st('rumah'), g = put(s, new THREE.Group()); add(g, box(1.3, .07, .6), F('#a5683c'), [0, .7, .95]); for (const x of [-.52, .52]) for (const z of [.74, 1.16]) add(g, box(.08, .68, .08), F('#7a4d2c'), [x, .34, z]);
    put(s, halves(), [0, .735, .95]); const p = act(s, 'hutang', { x: 0, z: .32, ry: .05, headR: .06, lean: -.02, look: [0, .95, 1.1], headP: .06, wide: 1, brow: 1, open: .85, smile: 0, shrug: .6, hLw: [.42, 1.3, .66], hLr: [.2, 1, .1, 0, 0, 1], hLc: .06, hRw: [-.44, 1.18, .62], hRr: [0, .2, 1], hRc: .9 }); const q = hand(p, 1); put(s, saw(), [q[0] - .02, q[1], q[2] + .03], [0, .5, 1.75]);
    return { st: s, p: [.15, 1.6, 3.75], l: [0, 1.15, .4], f: 37, foc: [0, 1.15, .7], apt: .5, pp: { bloom: .2 } };
  },
  s13(k) {   // bawa balik seribu lagi
    const { st, act } = k, s = st('rumah'); const p = act(s, 'pinjam', { x: -.52, z: .25, ry: .95, look: [.5, 1.5, .2], brow: 1, wide: .7, open: .45, smile: .2, hLw: [-.08, 1.05, .6], hLr: [.7, .1, .4, 0, 1, 0], hLc: .15, hRw: [-.3, 1.0, .72], hRr: [.8, .1, 0, 0, 1, 0], hRc: .1 }); bag(k, s, p, 0, [.0, .015, .03]);
    act(s, 'hutang', { x: .55, z: .05, ry: -.8, look: [-.5, 1.45, .3], brow: .6, smile: 1, open: .35, squint: .35, headR: .05, hRw: [.2, 1.18, .5], hRr: [-.15, 1, .1, -1, 0, .3], hRc: .05, hLw: [.72, 1.02, .42], hLr: [.2, .3, .8, 0, 1, 0], hLc: .1 });
    return { st: s, p: [.05, 1.42, 4.2], l: [0, 1.22, .1], f: 38, foc: [0, 1.4, .3], apt: .5 };
  },
  s14({ st, act, put, log, note, hand, add, box, mat, THREE }) {   // kayu Ameng
    const s = st('kolam'); act(s, 'ameng', { x: .4, y: .08, z: .3, ry: -.55, headY: -.1, look: [-.5, 1.55, .5], brow: 1, smile: 1, open: .5, hLw: [.44, .88, .8], hRw: [.0, .88, .6], hLr: [-.3, 0, 1, 0, 1, 0], hRr: [-.3, 0, 1, 0, 1, 0], hLc: .3, hRc: .3 });
    put(s, log('tutup', .62, .1), [.18, 1.0, .86], [.35, -.35, 0]); const n = put(s, note(), [.1, 1.16, .92], [-.1, -.2, .28], 1.15); n.bend(.12);
    const r = act(s, 'raja', { x: -.55, y: .08, z: .15, ry: .6, headR: .14, headP: -.08, look: [.3, 1.3, .8], smile: 1, open: .8, squint: .7, lid: .4, brow: .8, hLw: [-.24, 1.18, .56], hLr: [.1, 1, .1, .2, 0, -1], hLc: .35, hRw: [-.56, .98, .42], hRr: [1, 0, 0, 0, 0, -1] }); const q = hand(r, 0, [.01, .09, .035]), g = put(s, new THREE.Group(), q, [-.1, .35, 0]); add(g, box(.085, .17, .012), mat('#1d2230', { rough: .3 })); add(g, box(.074, .155, .014), mat('#ff4f86', { emissive: '#ff4f86', ei: .3 }));
    return { st: s, p: [.05, 1.45, 4.1], l: [-.05, 1.22, .2], f: 38, foc: [0, 1.35, .55], apt: .5 };
  },
  s15({ st, act, put, hand, note }) {   // ajakan
    const s = st('kolam'); act(s, 'ameng', { x: .4, y: .08, z: 1.1, ry: -.12, look: [0, 1.45, 6], smile: .9, brow: .8, open: .45, headR: .06, hL: [.33, 1.3, .3], hLr: [0, 1, .1, 0, 0, 1], hLc: [.02, .9, .95, .95], hR: [-.22, .74, .1] });
    const r = act(s, 'raja', { x: -.4, y: .08, z: 1.1, ry: .12, look: [0, 1.45, 6], smile: .9, brow: .5, headR: -.05, hR: [-.3, 1.16, .33], hRr: [0, 1, .1, 0, 0, 1], hRc: .5, hL: [.22, .74, .1] }); put(s, note(), hand(r, 1, [-.02, .15, .015]), [0, 0, .12], 1.45).bend(.1);
    return { st: s, p: [0, 1.5, 5.6], l: [.02, 1.3, 1], f: 41, foc: [0, 1.4, 1.25], apt: .5 };
  },
};
