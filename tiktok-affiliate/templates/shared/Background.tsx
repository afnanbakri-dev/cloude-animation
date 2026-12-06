import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COLORS} from './theme';

/** Latar gradien bergerak perlahan menggunakan warna produk */
export const Background: React.FC<{accent: string; mood?: 'normal' | 'problem'}> = ({accent, mood = 'normal'}) => {
  const f = useCurrentFrame();
  const a = mood === 'problem' ? '#3A3A48' : accent;
  const x1 = 30 + Math.sin(f / 40) * 20;
  const y1 = 25 + Math.cos(f / 50) * 15;
  const x2 = 70 + Math.cos(f / 45) * 20;
  const y2 = 75 + Math.sin(f / 35) * 15;
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at ${x1}% ${y1}%, ${a}cc 0%, transparent 55%),
          radial-gradient(circle at ${x2}% ${y2}%, ${mood === 'problem' ? '#1c1c28' : COLORS.yellow}66 0%, transparent 50%),
          linear-gradient(160deg, #15151f 0%, ${COLORS.dark} 100%)`,
      }}
    />
  );
};
