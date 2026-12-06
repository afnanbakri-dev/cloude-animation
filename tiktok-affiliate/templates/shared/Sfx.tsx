import React from 'react';
import {Audio, Sequence, staticFile} from 'remotion';

export type SfxName = 'whoosh' | 'pop' | 'ding' | 'kaching' | 'rise';

/** Mainkan kesan bunyi dari /sfx pada frame tertentu */
export const Sfx: React.FC<{name: SfxName; at: number; volume?: number; on?: boolean}> = ({name, at, volume = 0.5, on = true}) =>
  on ? (
    <Sequence from={Math.max(0, Math.round(at))} durationInFrames={60} layout="none" name={`SFX ${name}`}>
      <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
    </Sequence>
  ) : null;
