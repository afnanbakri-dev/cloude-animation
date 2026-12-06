import {interpolate, spring} from 'remotion';

/** Muncul dengan "pop" (0 -> 1, sedikit lebih) */
export const pop = (frame: number, fps: number, delay = 0, damping = 11) =>
  spring({frame: frame - delay, fps, config: {damping, stiffness: 160, mass: 0.7}});

/** Fade masuk di awal & fade keluar di hujung babak */
export const fadeInOut = (frame: number, duration: number, inF = 8, outF = 8) =>
  interpolate(frame, [0, inF, duration - outF, duration], [0, 1, 1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

export const lerp = (frame: number, input: [number, number], output: [number, number]) =>
  interpolate(frame, input, output, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
