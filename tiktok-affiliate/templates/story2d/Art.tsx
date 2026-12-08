import React from 'react';

// ------------------------------------------------------------------
// Watak & prop 2D (SVG). Semua dilukis berpusat pada (0,0).
// ------------------------------------------------------------------
export const INK = '#2B2140';
export const C = {
  skin: '#E2A97F',
  skinShade: '#C98C66',
  tud: '#9C8ADE',
  tudDark: '#7A68C2',
  tudLight: '#BBAEF2',
  top: '#7FC8B8',
  topDark: '#5FAE9D',
  sskin: '#F0BE98',
  hair: '#2A2238',
  hairShine: '#4A3F66',
  card: '#F28C6B',
  cardDark: '#D86F4F',
  tee: '#FFF6E8',
  jeans: '#4F6FB0',
  blush: '#F08A80',
  fur: '#FF5A36',
  furDark: '#B8321A',
  furLine: '#3A0F0A',
};

export type Eyes = 'open' | 'closed' | 'squeeze' | 'tired' | 'happy' | 'wide' | 'side';
export type Mouth = 'smile' | 'o' | 'wavy' | 'scream' | 'flat' | 'grin' | 'small';
export type Brows = 'none' | 'worried' | 'angry' | 'up' | 'calm';

const Eye: React.FC<{x: number; y: number; kind: Eyes; blink: number; look: number; flip?: boolean}> = ({x, y, kind, blink, look, flip}) => {
  const s = flip ? -1 : 1;
  switch (kind) {
    case 'closed':
      return <path d={`M${x - 22} ${y - 2} Q${x} ${y + 14} ${x + 22} ${y - 2}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
    case 'happy':
      return <path d={`M${x - 22} ${y + 8} Q${x} ${y - 16} ${x + 22} ${y + 8}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
    case 'squeeze':
      return (
        <path
          d={`M${x - 18 * s} ${y - 16} L${x + 16 * s} ${y} L${x - 18 * s} ${y + 16}`}
          stroke={INK}
          strokeWidth={7}
          fill="none"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      );
    case 'wide':
      return (
        <g>
          <ellipse cx={x} cy={y} rx={25} ry={29} fill="#fff" stroke={INK} strokeWidth={5} />
          <circle cx={x + look * 6} cy={y + 2} r={8} fill={INK} />
        </g>
      );
    case 'tired':
      return (
        <g>
          <ellipse cx={x} cy={y + 4} rx={17} ry={14} fill={INK} />
          <path d={`M${x - 22} ${y - 2} L${x + 22} ${y - 2}`} stroke={INK} strokeWidth={6} strokeLinecap="round" />
          <path d={`M${x - 16} ${y + 26} Q${x} ${y + 34} ${x + 16} ${y + 26}`} stroke="#9E6E8E" strokeWidth={4} fill="none" strokeLinecap="round" />
        </g>
      );
    default: {
      const sy = Math.max(0.08, 1 - blink);
      return (
        <g transform={`translate(${x + look * 5} ${y}) scale(1 ${sy})`}>
          <ellipse cx={0} cy={0} rx={18} ry={25} fill={INK} />
          <circle cx={6} cy={-9} r={7} fill="#fff" />
          <circle cx={-6} cy={9} r={3.5} fill="#fff" opacity={0.85} />
          <path d={`M${12 * s} -22 l${10 * s} -8`} stroke={INK} strokeWidth={5} strokeLinecap="round" />
        </g>
      );
    }
  }
};

const BrowPair: React.FC<{kind: Brows; y: number; dx?: number}> = ({kind, y, dx = 45}) => {
  if (kind === 'none') return null;
  const tilt = {worried: -14, angry: 16, up: -4, calm: 0}[kind];
  const lift = kind === 'up' ? -10 : 0;
  return (
    <g stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none">
      <path d={`M${-dx - 18} ${y + lift + tilt * 0.3} Q${-dx} ${y + lift - 6} ${-dx + 18} ${y + lift - tilt * 0.5}`} />
      <path d={`M${dx + 18} ${y + lift + tilt * 0.3} Q${dx} ${y + lift - 6} ${dx - 18} ${y + lift - tilt * 0.5}`} />
    </g>
  );
};

const MouthShape: React.FC<{kind: Mouth; y: number; open?: number}> = ({kind, y, open = 0}) => {
  switch (kind) {
    case 'o':
      return <ellipse cx={0} cy={y + 4} rx={11 + open * 4} ry={14 + open * 6} fill={INK} />;
    case 'wavy':
      return <path d={`M-26 ${y} q6.5 -10 13 0 t13 0 t13 0 t13 0`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
    case 'scream':
      return (
        <g>
          <path d={`M-30 ${y - 8} Q0 ${y - 22} 30 ${y - 8} Q34 ${y + 40 + open * 10} 0 ${y + 46 + open * 12} Q-34 ${y + 40 + open * 10} -30 ${y - 8} Z`} fill={INK} />
          <ellipse cx={0} cy={y + 32 + open * 8} rx={16} ry={9} fill="#E36F6F" />
        </g>
      );
    case 'flat':
      return <path d={`M-16 ${y} L16 ${y}`} stroke={INK} strokeWidth={6} strokeLinecap="round" />;
    case 'grin':
      return (
        <g>
          <path d={`M-34 ${y - 6} Q0 ${y + 44} 34 ${y - 6} Z`} fill={INK} />
          <path d={`M-28 ${y - 4} L28 ${y - 4} L24 ${y + 6} L-24 ${y + 6} Z`} fill="#fff" />
          <ellipse cx={0} cy={y + 20} rx={13} ry={6} fill="#E36F6F" />
        </g>
      );
    case 'small':
      return <path d={`M-10 ${y} Q0 ${y + 7} 10 ${y}`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
    default:
      return <path d={`M-22 ${y - 4} Q0 ${y + 18} 22 ${y - 4}`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
  }
};

export type FaceProps = {eyes?: Eyes; mouth?: Mouth; brows?: Brows; blink?: number; look?: number; mouthOpen?: number; blushOn?: boolean};

/** Kepala Aina (tudung bawal lavender). ~ 380 x 420 */
export const AinaHead: React.FC<FaceProps> = ({eyes = 'open', mouth = 'smile', brows = 'calm', blink = 0, look = 0, mouthOpen = 0, blushOn = true}) => (
  <g>
    {/* drape belakang */}
    <path d="M-170 10 C-175 120 -205 200 -215 250 Q0 290 215 250 C205 200 175 120 170 10 Z" fill={C.tudDark} />
    <path d="M0 -190 C-120 -190 -178 -100 -172 20 C-168 120 -150 175 -120 205 Q0 245 120 205 C150 175 168 120 172 20 C178 -100 120 -190 0 -190 Z" fill={C.tud} />
    {/* muka */}
    <ellipse cx={0} cy={25} rx={114} ry={122} fill={C.skin} />
    <path d="M-96 95 Q0 168 96 95 Q60 150 0 150 Q-60 150 -96 95 Z" fill={C.skinShade} opacity={0.35} />
    {/* bingkai tudung atas dahi */}
    <path d="M-124 15 C-120 -100 120 -100 124 15 C96 -45 -96 -45 -124 15 Z" fill={C.tud} />
    <path d="M-104 -30 C-60 -70 60 -70 104 -30" stroke={C.tudLight} strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.8} />
    <path d="M-150 -40 C-140 -130 -60 -175 10 -178" stroke={C.tudLight} strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.55} />
    <path d="M-150 150 C-120 190 -60 210 0 212" stroke={C.tudDark} strokeWidth={6} fill="none" opacity={0.6} />
    <circle cx={86} cy={196} r={13} fill="#F2C14E" stroke={INK} strokeWidth={3} />
    {blushOn && (
      <g opacity={0.55}>
        <ellipse cx={-72} cy={75} rx={22} ry={12} fill={C.blush} />
        <ellipse cx={72} cy={75} rx={22} ry={12} fill={C.blush} />
      </g>
    )}
    <BrowPair kind={brows} y={-8} />
    <Eye x={-45} y={30} kind={eyes} blink={blink} look={look} />
    <Eye x={45} y={30} kind={eyes} blink={blink} look={look} flip />
    <MouthShape kind={mouth} y={92} open={mouthOpen} />
  </g>
);

/** Kepala Sofea (rambut bob, cermin mata bulat). */
export const SofeaHead: React.FC<FaceProps> = ({eyes = 'open', mouth = 'smile', brows = 'calm', blink = 0, look = 0, mouthOpen = 0}) => (
  <g>
    <path d="M-168 30 C-180 -150 180 -150 168 30 L160 150 Q130 175 104 140 L-104 140 Q-130 175 -160 150 Z" fill={C.hair} />
    <ellipse cx={0} cy={28} rx={112} ry={120} fill={C.sskin} />
    <path d="M-122 10 C-110 -112 112 -126 126 -12 C88 -48 30 -62 -6 -40 C-40 -26 -84 -16 -122 10 Z" fill={C.hair} />
    <path d="M-120 -60 C-90 -110 -20 -128 40 -122" stroke={C.hairShine} strokeWidth={10} fill="none" strokeLinecap="round" />
    <g opacity={0.55}>
      <ellipse cx={-74} cy={82} rx={22} ry={12} fill={C.blush} />
      <ellipse cx={74} cy={82} rx={22} ry={12} fill={C.blush} />
    </g>
    <BrowPair kind={brows} y={-6} />
    <Eye x={-45} y={34} kind={eyes} blink={blink} look={look} />
    <Eye x={45} y={34} kind={eyes} blink={blink} look={look} flip />
    <g stroke={INK} strokeWidth={6} fill="none">
      <circle cx={-46} cy={34} r={36} />
      <circle cx={46} cy={34} r={36} />
      <path d="M-10 30 Q0 22 10 30" />
    </g>
    <circle cx={-118} cy={92} r={8} fill="#F2C14E" />
    <circle cx={118} cy={92} r={8} fill="#F2C14E" />
    <MouthShape kind={mouth} y={98} open={mouthOpen} />
  </g>
);

/** Badan Aina duduk (baju tidur). armL/armR = sudut darjah dari bahu. */
export const AinaTorso: React.FC<{armL?: number; armR?: number; handR?: React.ReactNode}> = ({armL = 10, armR = -10, handR}) => (
  <g>
    <g transform={`translate(-150 40) rotate(${armL})`}>
      <path d="M-30 0 Q-44 120 -26 210 L22 210 Q30 110 30 0 Z" fill={C.topDark} />
      <circle cx={-2} cy={222} r={30} fill={C.skin} />
    </g>
    <g transform={`translate(150 40) rotate(${armR})`}>
      <path d="M30 0 Q44 120 26 210 L-22 210 Q-30 110 -30 0 Z" fill={C.topDark} />
      <circle cx={2} cy={222} r={30} fill={C.skin} />
      {handR}
    </g>
    <path d="M-160 20 Q-170 -10 -120 -24 L120 -24 Q170 -10 160 20 L180 360 Q0 400 -180 360 Z" fill={C.top} />
    <path d="M-60 -24 L0 50 L60 -24" stroke="#fff" strokeWidth={8} fill="none" strokeLinejoin="round" />
    {[[-90, 120], [70, 90], [-30, 240], [100, 250], [-120, 300], [20, 160]].map(([x, y], i) => (
      <circle key={i} cx={x} cy={y} r={10} fill="#fff" opacity={0.75} />
    ))}
  </g>
);

/** Sofea berdiri penuh (pusat kaki = 0,0; tinggi ~ 900). */
export const SofeaBody: React.FC<{armR?: number; children?: React.ReactNode} & FaceProps> = ({armR = 0, children, ...face}) => (
  <g>
    <rect x={-80} y={-260} width={66} height={260} rx={28} fill={C.jeans} />
    <rect x={14} y={-260} width={66} height={260} rx={28} fill={C.jeans} />
    <ellipse cx={-48} cy={-6} rx={56} ry={26} fill="#F4F1EA" />
    <ellipse cx={48} cy={-6} rx={56} ry={26} fill="#F4F1EA" />
    <g transform={`translate(-150 -560) rotate(12)`}>
      <path d="M-30 0 Q-44 130 -26 230 L22 230 Q30 120 30 0 Z" fill={C.cardDark} />
      <circle cx={-2} cy={244} r={30} fill={C.sskin} />
    </g>
    <path d="M-160 -560 Q-170 -600 -110 -612 L110 -612 Q170 -600 160 -560 L180 -230 Q0 -200 -180 -230 Z" fill={C.card} />
    <path d="M-50 -612 L-40 -230 L40 -230 L50 -612 Z" fill={C.tee} />
    <g transform={`translate(150 -560) rotate(${armR})`}>
      <path d="M30 0 Q44 130 26 230 L-22 230 Q-30 120 -30 0 Z" fill={C.cardDark} />
      <circle cx={2} cy={244} r={30} fill={C.sskin} />
      <g transform="translate(2 244)">{children}</g>
    </g>
    <g transform="translate(0 -800)">
      <SofeaHead {...face} />
    </g>
  </g>
);

/** Bentuk berbulu Si Gatal (duri bergoyang ikut frame). */
const fuzzPath = (r: number, frame: number, spikes = 26, amp = 22) => {
  const pts: string[] = [];
  for (let i = 0; i < spikes * 2; i++) {
    const a = (Math.PI * 2 * i) / (spikes * 2);
    const wob = Math.sin(frame * 0.35 + i * 1.7) * 5;
    const rr = i % 2 === 0 ? r + amp + wob : r - 4;
    pts.push(`${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr * 0.92).toFixed(1)}`);
  }
  return `M${pts.join(' L')} Z`;
};

export type GatalMood = 'sneaky' | 'attack' | 'panic' | 'wave' | 'dizzy' | 'happy';

/** Si Gatal: bebola bulu merah. Pusat badan (0,0), jejari ~110. */
export const Gatal: React.FC<{frame: number; mood?: GatalMood; night?: boolean; id?: string; armSwing?: number}> = ({frame, mood = 'sneaky', night = false, id = 'g', armSwing = 0}) => {
  const swing = Math.sin(frame * 0.5) * 18 + armSwing;
  const pupil = mood === 'panic' ? 5 : 11;
  const eyeGlow = night ? '#FFFFFF' : '#FFFFFF';
  return (
    <g>
      <defs>
        <radialGradient id={`${id}-fur`} cx="40%" cy="35%" r="70%">
          <stop offset="0%" stopColor="#FF8A5C" />
          <stop offset="60%" stopColor={C.fur} />
          <stop offset="100%" stopColor={C.furDark} />
        </radialGradient>
      </defs>
      {/* kaki */}
      <path d="M-40 95 L-48 140 M40 95 L48 140" stroke={C.furDark} strokeWidth={18} strokeLinecap="round" />
      {/* tangan & kuku */}
      <g transform={`translate(-112 10) rotate(${mood === 'wave' ? -40 + swing : mood === 'attack' ? -60 + swing : 20 + swing * 0.4})`}>
        <path d="M0 0 L-62 -10" stroke={C.furDark} strokeWidth={16} strokeLinecap="round" />
        <path d="M-62 -10 l-20 -16 M-62 -10 l-24 0 M-62 -10 l-20 14" stroke={C.furLine} strokeWidth={6} strokeLinecap="round" />
      </g>
      <g transform={`translate(112 10) rotate(${mood === 'wave' ? 60 - swing * 1.5 : mood === 'attack' ? 60 - swing : -20 - swing * 0.4})`}>
        <path d="M0 0 L62 -10" stroke={C.furDark} strokeWidth={16} strokeLinecap="round" />
        <path d="M62 -10 l20 -16 M62 -10 l24 0 M62 -10 l20 14" stroke={C.furLine} strokeWidth={6} strokeLinecap="round" />
      </g>
      <path d={fuzzPath(110, frame)} fill={`url(#${id}-fur)`} stroke={C.furLine} strokeWidth={6} strokeLinejoin="round" />
      <ellipse cx={0} cy={45} rx={58} ry={38} fill="#FF9D72" opacity={0.55} />
      {/* mata */}
      {mood === 'dizzy' ? (
        <g stroke={INK} strokeWidth={7} strokeLinecap="round">
          <path d="M-58 -30 l26 26 M-32 -30 l-26 26 M32 -30 l26 26 M58 -30 l-26 26" />
        </g>
      ) : mood === 'happy' ? (
        <g stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round">
          <path d="M-62 -10 Q-45 -34 -28 -10 M28 -10 Q45 -34 62 -10" />
        </g>
      ) : (
        <g>
          <ellipse cx={-45} cy={-18} rx={30} ry={mood === 'panic' ? 38 : 32} fill={eyeGlow} stroke={INK} strokeWidth={5} />
          <ellipse cx={45} cy={-18} rx={30} ry={mood === 'panic' ? 38 : 32} fill={eyeGlow} stroke={INK} strokeWidth={5} />
          <circle cx={-40 + Math.sin(frame * 0.07) * 6} cy={-14} r={pupil} fill={INK} />
          <circle cx={40 + Math.sin(frame * 0.07) * 6} cy={-14} r={pupil} fill={INK} />
          {mood !== 'panic' && (
            <g stroke={C.furLine} strokeWidth={10} strokeLinecap="round">
              <path d="M-78 -58 L-18 -40" />
              <path d="M78 -58 L18 -40" />
            </g>
          )}
        </g>
      )}
      {/* mulut */}
      {mood === 'panic' ? (
        <ellipse cx={0} cy={48} rx={22} ry={28} fill={INK} />
      ) : (
        <g>
          <path d="M-46 30 Q0 86 46 30 Z" fill={INK} />
          <path d="M-34 33 l9 15 9 -15 M-6 35 l9 15 9 -15 M18 33 l9 15 9 -15" fill="#fff" />
        </g>
      )}
      {mood === 'panic' && <path d="M104 -80 q12 20 0 34 q-12 -14 0 -34 Z" fill="#8FD3F4" stroke={INK} strokeWidth={3} />}
    </g>
  );
};

/** Lengan Aina terdedah (prop close-up). panjang ~ 700 */
export const Arm: React.FC<{scratch?: number; lotion?: number; dots?: number}> = ({scratch = 0, lotion = 0, dots = 0}) => (
  <g>
    <path d="M-420 -80 L-200 -86 L-200 86 L-420 80 Z" fill={C.topDark} />
    <path d="M-210 -76 Q120 -96 330 -50 Q400 -30 400 0 Q400 30 330 50 Q120 96 -210 76 Z" fill={C.skin} />
    <path d="M-200 40 Q100 74 330 42" stroke={C.skinShade} strokeWidth={10} fill="none" opacity={0.5} />
    <ellipse cx={380} cy={0} rx={70} ry={64} fill={C.skin} />
    {[0, 1, 2, 3, 4].map((i) => (
      <path
        key={i}
        d={`M${-40 + i * 46} -50 l-26 100`}
        stroke="#D9453A"
        strokeWidth={9}
        strokeLinecap="round"
        opacity={Math.min(1, Math.max(0, scratch * 5 - i))}
      />
    ))}
    {[[60, -20], [150, 20], [-90, 10], [210, -30], [20, 40], [120, -45]].map(([x, y], i) => (
      <circle key={i} cx={x} cy={y} r={9} fill="#FF5A4A" opacity={Math.min(1, Math.max(0, dots * 6 - i))} />
    ))}
    {lotion > 0 && (
      <g opacity={lotion}>
        <path d="M-150 -40 Q60 -70 300 -30" stroke="#FFFFFF" strokeWidth={22} fill="none" strokeLinecap="round" opacity={0.75} />
        <path d="M-120 10 Q90 -8 280 12" stroke="#FFFFFF" strokeWidth={12} fill="none" strokeLinecap="round" opacity={0.55} />
        {[[-60, -54], [120, -60], [240, -20]].map(([x, y], i) => (
          <path key={i} d={`M${x} ${y - 18} l5 13 13 5 -13 5 -5 13 -5 -13 -13 -5 13 -5 Z`} fill="#FFFDE8" />
        ))}
      </g>
    )}
  </g>
);
