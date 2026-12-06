import React from 'react';
import {Img} from 'remotion';

export const ProductImage: React.FC<{
  src: string;
  size: number;
  scale?: number;
  rotate?: number;
  y?: number;
  opacity?: number;
}> = ({src, size, scale = 1, rotate = 0, y = 0, opacity = 1}) => (
  <div
    style={{
      width: size,
      height: size,
      transform: `translateY(${y}px) scale(${scale}) rotate(${rotate}deg)`,
      opacity,
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      flexShrink: 0,
    }}
  >
    <Img
      src={src}
      style={{
        maxWidth: '100%',
        maxHeight: '100%',
        objectFit: 'contain',
        filter: 'drop-shadow(0 30px 40px rgba(0,0,0,0.55))',
      }}
    />
  </div>
);
