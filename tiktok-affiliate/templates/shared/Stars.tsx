import React from 'react';
import {COLORS} from './theme';

/** 5 bintang; progress 0-1 untuk animasi isian */
export const Stars: React.FC<{rating: number; progress?: number; size?: number}> = ({rating, progress = 1, size = 90}) => {
  const filled = Math.max(0, Math.min(5, rating)) * progress;
  return (
    <div style={{display: 'flex', gap: size * 0.12}}>
      {[0, 1, 2, 3, 4].map((i) => {
        const fill = Math.max(0, Math.min(1, filled - i));
        return (
          <div key={i} style={{position: 'relative', width: size, height: size}}>
            <Star size={size} color="rgba(255,255,255,0.25)" />
            <div style={{position: 'absolute', inset: 0, width: `${fill * 100}%`, overflow: 'hidden'}}>
              <Star size={size} color={COLORS.yellow} />
            </div>
          </div>
        );
      })}
    </div>
  );
};

const Star: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{display: 'block'}}>
    <path
      d="M12 2l2.9 6.9 7.1.6-5.4 4.7 1.6 7.3L12 17.8 5.8 21.5l1.6-7.3L2 9.5l7.1-.6z"
      fill={color}
      stroke="#000"
      strokeWidth={0.8}
    />
  </svg>
);
