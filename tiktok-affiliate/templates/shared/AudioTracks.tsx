import React from 'react';
import {Audio, interpolate, useVideoConfig} from 'remotion';
import type {ResolvedMedia} from './types';

/** Voiceover + muzik (muzik diperlahankan bila ada voiceover). Tiada fail = senyap. */
export const AudioTracks: React.FC<{media: ResolvedMedia}> = ({media}) => {
  const {durationInFrames} = useVideoConfig();
  const musicBase = media.voiceover ? 0.18 : 0.6;
  return (
    <>
      {media.voiceover && <Audio src={media.voiceover} />}
      {media.music && (
        <Audio
          src={media.music}
          loop
          volume={(f) =>
            interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, musicBase, musicBase, 0], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            })
          }
        />
      )}
    </>
  );
};
