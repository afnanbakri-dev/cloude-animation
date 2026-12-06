import {useVideoConfig} from 'remotion';
import type {VoiceTiming} from './types';

export type Scene = {from: number; to: number; dur: number};

/**
 * Masa setiap babak (frame). Tanpa voiceover: guna masa lalai (saat, untuk video `base` saat) diskala
 * ikut panjang video. Dengan timing dari `npm run voice`: babak bermula tepat bila suara sebut ayatnya.
 */
export const useScenes = <K extends string>(
  fallback: Record<K, number>,
  base: number,
  timing: VoiceTiming | null | undefined,
): Record<K, Scene> => {
  const {fps, durationInFrames} = useVideoConfig();
  const ids = Object.keys(fallback) as K[];
  const k = durationInFrames / (base * fps);
  const starts: Record<string, number> = {};
  for (const id of ids) starts[id] = Math.round(fallback[id] * fps * k);
  if (timing) {
    for (const seg of timing.segments) {
      // Masuk 3 frame awal supaya visual & suara serentak
      if (seg.id in starts) starts[seg.id] = Math.max(0, Math.round(seg.mula * fps) - 3);
    }
  }
  const out = {} as Record<K, Scene>;
  ids.forEach((id, i) => {
    const from = starts[id];
    const to = i < ids.length - 1 ? starts[ids[i + 1]] : durationInFrames;
    out[id] = {from, to, dur: Math.max(1, to - from)};
  });
  return out;
};
