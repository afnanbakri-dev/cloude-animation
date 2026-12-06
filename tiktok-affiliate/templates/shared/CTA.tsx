import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {pop} from './anim';
import {COLORS} from './theme';
import {TEXT_STROKE} from './fonts';

/** CTA kuning berdenyut + anak panah ke bawah (ke arah beg kuning TikTok) */
export const CTA: React.FC<{text?: string; sub?: string}> = ({text = 'Tekan beg kuning 🛒', sub}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = pop(frame, fps, 0, 9);
  const pulse = 1 + Math.sin(frame / 4) * 0.04;
  const bounce = Math.abs(Math.sin(frame / 6)) * 30;
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 30}}>
      {sub && <div style={{fontSize: 60, ...TEXT_STROKE, transform: `scale(${enter})`}}>{sub}</div>}
      <div
        style={{
          transform: `scale(${enter * pulse})`,
          background: COLORS.yellow,
          color: '#111',
          fontSize: 66,
          lineHeight: 1.1,
          padding: '32px 44px',
          borderRadius: 40,
          border: '6px solid #111',
          boxShadow: '0 14px 0 #111, 0 0 60px rgba(255,214,10,0.6)',
          maxWidth: 860,
        }}
      >
        {text}
      </div>
      <div style={{fontSize: 120, transform: `translateY(${bounce}px) scale(${enter})`, ...TEXT_STROKE}}>👇</div>
    </div>
  );
};
