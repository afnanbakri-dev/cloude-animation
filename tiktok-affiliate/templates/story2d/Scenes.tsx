import React from 'react';
import {interpolate, interpolateColors, random} from 'remotion';
import {AinaHead, AinaTorso, Arm, C, FaceProps, Gatal, INK, SofeaHead} from './Art';

export const W = 1080;
export const H = 1920;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

/** Bingkai SVG penuh skrin */
export const Stage: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{position: 'absolute', inset: 0, ...style}}>
    {children}
  </svg>
);

/** Kamera: zum ke titik (x,y) dengan skala s */
export const Cam: React.FC<{x: number; y: number; s: number; rot?: number; children: React.ReactNode}> = ({x, y, s, rot = 0, children}) => (
  <g transform={`translate(${W / 2} ${H / 2}) rotate(${rot}) scale(${s}) translate(${-x} ${-y})`}>{children}</g>
);

// ---------------------------------------------------------------- bilik tidur
export type BedroomProps = {
  frame: number;
  day?: number; // 0 malam, 1 pagi
  lamp?: number;
  wiggle?: number; // selimut bergerak
  face?: FaceProps;
  showAina?: boolean;
  arm?: {scratch?: number; lotion?: number; dots?: number; twitch?: number} | null;
  underBlanket?: React.ReactNode;
  overBlanket?: React.ReactNode;
  wall?: [string, string];
  sofea?: boolean;
};

export const Bedroom: React.FC<BedroomProps> = ({frame, day = 0, lamp = 0, wiggle = 0, face, showAina = true, arm = null, underBlanket, overBlanket, wall, sofea}) => {
  const col = (n: string, d: string) => interpolateColors(day, [0, 1], [n, d]);
  const wallTop = wall ? wall[0] : col('#1E1A3E', '#F6DCC4');
  const wallBot = wall ? wall[1] : col('#2B2452', '#F2C9A8');
  const sway = Math.sin(frame / 35) * 12;
  const bump = wiggle * Math.sin(frame / 3.2) * 18;
  const bump2 = wiggle * Math.cos(frame / 2.7) * 14;
  return (
    <g>
      <defs>
        <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={wallTop} />
          <stop offset="1" stopColor={wallBot} />
        </linearGradient>
        <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={col('#2E4596', '#9FD6FF')} />
          <stop offset="1" stopColor={col('#141F52', '#E8F6FF')} />
        </linearGradient>
        <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={col('#BFD0FF', '#FFF4C8')} stopOpacity={0.28} />
          <stop offset="1" stopColor={col('#BFD0FF', '#FFF4C8')} stopOpacity={0} />
        </linearGradient>
        <radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#FFD38A" stopOpacity={0.75} />
          <stop offset="1" stopColor="#FFD38A" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="clockglow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#FF2A2A" stopOpacity={0.55} />
          <stop offset="1" stopColor="#FF2A2A" stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect width={W} height={1520} fill="url(#wall)" />
      {Array.from({length: 12}).map((_, i) => (
        <rect key={i} x={i * 96} y={0} width={4} height={1520} fill="#fff" opacity={0.03} />
      ))}
      {/* tingkap */}
      <g transform="translate(600 220)">
        <rect x={-14} y={-14} width={388} height={488} rx={14} fill={col('#2E2850', '#FFFFFF')} />
        <rect width={360} height={460} fill="url(#glass)" />
        <circle cx={262} cy={110} r={56} fill={col('#F6F1D3', '#FFE680')} />
        {day < 0.5 && <circle cx={280} cy={98} r={10} fill="#DCD6B4" />}
        {day < 0.5 &&
          [[60, 80], [150, 40], [90, 220], [200, 300], [310, 260], [40, 360]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={3 + (i % 2)} fill="#fff" opacity={0.5 + 0.5 * Math.sin(frame / 8 + i)} />
          ))}
        <rect x={176} y={0} width={10} height={460} fill={col('#2E2850', '#FFFFFF')} />
        <rect x={0} y={225} width={360} height={10} fill={col('#2E2850', '#FFFFFF')} />
        {/* langsir */}
        <path d={`M-40 -40 L80 -40 Q${60 + sway} 220 ${70 + sway * 1.4} 520 L-40 520 Z`} fill={col('#4B3F7A', '#E8A0A8')} />
        <path d={`M440 -40 L320 -40 Q${300 - sway} 220 ${310 - sway * 1.4} 520 L440 520 Z`} fill={col('#4B3F7A', '#E8A0A8')} />
        <rect x={-60} y={-56} width={520} height={22} rx={11} fill={col('#2E2850', '#B37A5A')} />
      </g>
      {/* cahaya bulan / matahari */}
      <path d="M640 690 L940 690 L760 1500 L180 1500 Z" fill="url(#beam)" />
      {/* lantai */}
      <rect y={1500} width={W} height={420} fill={col('#2A1F33', '#C99A72')} />
      {Array.from({length: 6}).map((_, i) => (
        <rect key={i} x={0} y={1540 + i * 64} width={W} height={4} fill="#000" opacity={0.12} />
      ))}
      {/* meja sisi + jam + lampu */}
      <g transform="translate(900 1240)">
        <rect x={0} y={0} width={170} height={280} rx={12} fill={col('#4A3550', '#A8714E')} />
        <rect x={14} y={90} width={142} height={10} rx={5} fill="#000" opacity={0.2} />
        <circle cx={85} cy={150} r={9} fill="#E2B33A" />
        <rect x={20} y={-70} width={130} height={64} rx={12} fill="#141225" />
        {day < 0.6 && <ellipse cx={85} cy={-38} rx={120} ry={70} fill="url(#clockglow)" />}
        <text x={85} y={-24} textAnchor="middle" fontFamily="monospace" fontWeight={800} fontSize={42} fill="#FF3030">
          2:47
        </text>
        <rect x={60} y={-108} width={14} height={40} fill="#3B3566" />
        <path d="M30 -110 L114 -110 L96 -170 L48 -170 Z" fill={lamp > 0.1 ? '#FFE3A0' : col('#8C83B8', '#F1E2C0')} />
        {lamp > 0 && <ellipse cx={72} cy={-120} rx={260} ry={220} fill="url(#lampglow)" opacity={lamp} />}
      </g>
      {/* katil */}
      <rect x={40} y={900} width={80} height={620} rx={30} fill={col('#5A3E5E', '#B5805C')} />
      <rect x={90} y={1300} width={800} height={220} rx={20} fill={col('#4E3554', '#A8714E')} />
      <rect x={90} y={1230} width={800} height={110} rx={40} fill={col('#8E87C2', '#FFFFFF')} />
      <ellipse cx={270} cy={1200} rx={150} ry={60} fill={col('#C9C3E8', '#FFFFFF')} stroke={INK} strokeWidth={4} />
      {showAina && (
        <g transform="translate(290 1140) rotate(-72) scale(0.5)">
          {sofea ? <SofeaHead {...face} /> : <AinaHead {...face} />}
        </g>
      )}
      {underBlanket}
      {/* selimut */}
      <path
        d={`M330 1190 C420 ${1110 - bump} 560 ${1118 + bump2} 660 ${1140 - bump * 0.6} C760 ${1160 + bump2 * 0.5} 860 1170 900 1200 L900 1350 Q600 1380 330 1350 Z`}
        fill={col('#7D73BE', '#9C8ADE')}
        stroke={INK}
        strokeWidth={5}
      />
      <path d={`M330 1190 C420 ${1110 - bump} 560 ${1118 + bump2} 660 ${1140 - bump * 0.6}`} stroke={col('#B1A8E6', '#C7BBF5')} strokeWidth={22} fill="none" strokeLinecap="round" />
      {[470, 620, 770].map((x) => (
        <path key={x} d={`M${x} 1190 Q${x + 10} 1270 ${x} 1350`} stroke={INK} strokeWidth={3} opacity={0.25} fill="none" />
      ))}
      {arm && (
        <g transform={`translate(560 ${1168 + (arm.twitch ?? 0) * Math.sin(frame * 1.3) * 6}) rotate(-4) scale(0.36)`}>
          <Arm scratch={arm.scratch} lotion={arm.lotion} dots={arm.dots} />
        </g>
      )}
      {overBlanket}
    </g>
  );
};

// ---------------------------------------------------------------- UI kamera
export const CamOverlay: React.FC<{frame: number; label: string; time: string; night?: boolean}> = ({frame, label, time}) => {
  const rec = Math.floor(frame / 15) % 2 === 0;
  const noise = Array.from({length: 40}).map((_, i) => ({
    x: random(`nx${frame}-${i}`) * W,
    y: random(`ny${frame}-${i}`) * H,
    w: 2 + random(`nw${frame}-${i}`) * 6,
  }));
  return (
    <Stage>
      <defs>
        <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75">
          <stop offset="0.55" stopColor="#000" stopOpacity={0} />
          <stop offset="1" stopColor="#000" stopOpacity={0.75} />
        </radialGradient>
        <pattern id="scan" width="4" height="6" patternUnits="userSpaceOnUse">
          <rect width="4" height="2" fill="#000" opacity={0.22} />
        </pattern>
      </defs>
      <rect width={W} height={H} fill="url(#scan)" />
      {noise.map((n, i) => (
        <rect key={i} x={n.x} y={n.y} width={n.w} height={2} fill="#fff" opacity={0.25} />
      ))}
      <rect width={W} height={H} fill="url(#vig)" />
      <g stroke="#fff" strokeWidth={6} fill="none" opacity={0.85}>
        <path d="M70 230 v-60 h60 M870 170 h60 v60 M70 1580 v60 h60 M930 1580 v60 h-60" />
      </g>
      <g fontFamily="monospace" fontWeight={700} fill="#fff">
        {rec && <circle cx={110} cy={290} r={16} fill="#FF3030" />}
        <text x={140} y={302} fontSize={40}>REC</text>
        <text x={910} y={302} fontSize={34} textAnchor="end">{label}</text>
        <text x={110} y={1560} fontSize={40}>{time}</text>
      </g>
      <g transform="translate(830 1525)" stroke="#fff" strokeWidth={4} fill="none">
        <rect width={80} height={36} rx={6} />
        <rect x={82} y={10} width={8} height={16} fill="#fff" />
        <rect x={8} y={8} width={44} height={20} fill="#fff" stroke="none" />
      </g>
    </Stage>
  );
};

export const NIGHT_FILTER = 'grayscale(1) sepia(1) hue-rotate(55deg) saturate(2.6) brightness(1.25) contrast(1.15)';

/** Jalur glitch rawak */
export const Glitch: React.FC<{frame: number; amount: number}> = ({frame, amount}) => {
  if (amount <= 0) return null;
  const bars = Array.from({length: 7}).map((_, i) => ({
    y: random(`gy${frame}-${i}`) * H,
    h: 10 + random(`gh${frame}-${i}`) * 80,
    c: ['#FF2A6D', '#05D9E8', '#FFFFFF'][i % 3],
  }));
  return (
    <Stage style={{opacity: amount}}>
      {bars.map((b, i) => (
        <rect key={i} x={0} y={b.y} width={W} height={b.h} fill={b.c} opacity={0.35} />
      ))}
    </Stage>
  );
};

// ---------------------------------------------------------------- bilik siang (adegan telefon)
export const DayRoom: React.FC<{frame: number}> = ({frame}) => (
  <g>
    <defs>
      <linearGradient id="dwall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#FFE9D2" />
        <stop offset="1" stopColor="#F7CFAE" />
      </linearGradient>
    </defs>
    <rect width={W} height={H} fill="url(#dwall)" />
    <rect x={640} y={160} width={340} height={420} rx={16} fill="#BFE6FF" stroke="#fff" strokeWidth={18} />
    <path d="M640 160 L980 160 L980 300 Q810 260 640 330 Z" fill="#fff" opacity={0.35} />
    <path d="M640 580 L980 580 L700 1400 L120 1400 Z" fill="#FFF6C8" opacity={0.25} />
    {/* pokok */}
    <g transform="translate(150 520)">
      <rect x={-50} y={120} width={100} height={110} rx={14} fill="#E07A5F" />
      {[-60, -20, 20, 60].map((a, i) => (
        <ellipse key={i} cx={Math.sin((a * Math.PI) / 180) * 70} cy={60 - Math.cos((a * Math.PI) / 180) * 50} rx={26} ry={70} fill={i % 2 ? '#5DB27A' : '#4C9A68'} transform={`rotate(${a + Math.sin(frame / 20) * 3} 0 120)`} />
      ))}
    </g>
    <rect y={1500} width={W} height={420} fill="#E9B98F" />
  </g>
);

/** Telefon dengan rakaman kecil */
export const Phone: React.FC<{frame: number; children?: React.ReactNode}> = ({children}) => (
  <g>
    <rect x={-170} y={-300} width={340} height={600} rx={44} fill="#1A1A22" />
    <rect x={-150} y={-270} width={300} height={540} rx={26} fill="#0E2A12" />
    <g>
      <clipPath id="phoneclip">
        <rect x={-150} y={-270} width={300} height={540} rx={26} />
      </clipPath>
      <g clipPath="url(#phoneclip)">{children}</g>
    </g>
    <rect x={-40} y={-288} width={80} height={10} rx={5} fill="#333" />
  </g>
);

export {AinaHead, AinaTorso, Arm, C, Gatal, INK, SofeaHead};
export const lerpC = (f: number, a: number, b: number, x: number, y: number) => interpolate(f, [a, b], [x, y], cl);
