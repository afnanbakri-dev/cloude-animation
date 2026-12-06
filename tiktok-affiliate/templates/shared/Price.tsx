import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {pop, lerp} from './anim';
import {COLORS, discountPct, formatPrice} from './theme';
import {TEXT_STROKE} from './fonts';

/** Harga asal dicoret, kemudian harga baru "hentak" masuk + lencana diskaun */
export const Price: React.FC<{harga: number; hargaAsal: number; mataWang?: string; compact?: boolean}> = ({
  harga,
  hargaAsal,
  mataWang = 'RM',
  compact = false,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const k = compact ? 0.62 : 1;
  const oldIn = pop(frame, fps, 0);
  const strike = lerp(frame, [10, 22], [0, 100]);
  const newIn = pop(frame, fps, 24, 9);
  const badgeIn = pop(frame, fps, 36, 8);
  const pct = discountPct(harga, hargaAsal);

  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 * k}}>
      {hargaAsal > harga && (
        <div style={{position: 'relative', fontSize: 84 * k, color: 'rgba(255,255,255,0.75)', transform: `scale(${oldIn})`, ...TEXT_STROKE}}>
          {formatPrice(hargaAsal, mataWang)}
          <div
            style={{
              position: 'absolute',
              left: -10,
              top: '52%',
              height: 12 * k,
              width: `calc(${strike}% + 20px)`,
              background: COLORS.red,
              borderRadius: 6,
              transform: 'rotate(-6deg)',
              boxShadow: '0 2px 0 #000',
            }}
          />
        </div>
      )}
      <div style={{position: 'relative', transform: `scale(${newIn})`}}>
        <div style={{fontSize: 170 * k, color: COLORS.yellow, lineHeight: 1, ...TEXT_STROKE}}>{formatPrice(harga, mataWang)}</div>
        {pct > 0 && (
          <div
            style={{
              position: 'absolute',
              right: -30 * k,
              top: -70 * k,
              background: COLORS.red,
              color: 'white',
              fontSize: 54 * k,
              padding: `${8 * k}px ${22 * k}px`,
              borderRadius: 999,
              border: `${5 * k}px solid white`,
              transform: `scale(${badgeIn}) rotate(12deg)`,
            }}
          >
            -{pct}%
          </div>
        )}
      </div>
    </div>
  );
};
