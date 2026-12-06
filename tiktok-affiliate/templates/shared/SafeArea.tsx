import React from 'react';
import {AbsoluteFill} from 'remotion';
import {SAFE} from './theme';
import {FONT} from './fonts';

/** Semua teks diletak dalam kotak ini — jauh dari UI TikTok */
export const SafeArea: React.FC<{
  children: React.ReactNode;
  justify?: React.CSSProperties['justifyContent'];
  gap?: number;
  style?: React.CSSProperties;
}> = ({children, justify = 'center', gap = 40, style}) => (
  <AbsoluteFill
    style={{
      paddingTop: SAFE.top,
      paddingLeft: SAFE.left,
      paddingRight: SAFE.right,
      paddingBottom: SAFE.bottom,
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: justify,
      gap,
      fontFamily: FONT,
      color: 'white',
      textAlign: 'center',
      ...style,
    }}
  >
    {children}
  </AbsoluteFill>
);

/** Panduan visual kawasan yang dilindungi UI TikTok (props showSafeZone: true) */
export const SafeZoneGuide: React.FC = () => {
  const zone: React.CSSProperties = {
    position: 'absolute',
    background: 'rgba(255,0,0,0.28)',
    border: '3px dashed rgba(255,80,80,0.9)',
    color: 'white',
    fontFamily: FONT,
    fontSize: 28,
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    textAlign: 'center',
  };
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{...zone, left: 0, right: 0, bottom: 0, height: SAFE.bottom}}>UI TikTok (250px bawah)</div>
      <div style={{...zone, top: 0, right: 0, bottom: SAFE.bottom, width: SAFE.right, writingMode: 'vertical-rl'}}>
        Butang TikTok (150px kanan)
      </div>
      <div style={{...zone, top: 0, left: 0, right: SAFE.right, height: SAFE.top, background: 'rgba(255,160,0,0.2)', border: '3px dashed orange'}}>
        Tab atas
      </div>
    </AbsoluteFill>
  );
};
