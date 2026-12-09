import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {FONT, TEXT_STROKE} from '../shared/fonts';
import {AinaHead, AinaTorso, Arm, Bedroom, Cam, DayRoom, Gatal, H, SofeaHead, Stage, W} from './Scenes';
import {SofeaBody} from './Art';
import {NightCam, Rays, Title} from './Story2D';

// Storyboard Episod 2 "Perangkap Si Gatal": satu frame = satu panel (render sebagai still).
export const BOARD2_PANELS = 8;
const toon = () => staticFile('products/clearlab-sulfur-lotion/toon.png');

const Cap: React.FC<{text: string; who?: string}> = ({text, who}) => (
  <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 410}}>
    <div style={{maxWidth: 840, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 50, lineHeight: 1.2, color: who ? '#FFE08A' : '#fff', ...TEXT_STROKE}}>
      {who && <div style={{fontSize: 34, color: '#FFB0A0', marginBottom: 4}}>{who}:</div>}
      {text}
    </div>
  </AbsoluteFill>
);

const Bubbles: React.FC<{n?: number; seed?: number}> = ({n = 14, seed = 1}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const x = 200 + ((i * 137 + seed * 61) % 700);
      const y = 900 + ((i * 89 + seed * 31) % 500);
      const r = 14 + ((i * 7) % 26);
      return <circle key={i} cx={x} cy={y} r={r} fill="#E8FBFF" opacity={0.75} stroke="#fff" strokeWidth={4} />;
    })}
  </g>
);

const P1 = () => (
  <AbsoluteFill>
    <NightCam f={12} label="CAM 02 · BILIK SOFEA" time="02:47:03">
      <Cam x={560} y={1120} s={1.05}>
        <Bedroom frame={12} sofea wall={['#3A2440', '#4A2E52']} face={{eyes: 'closed', mouth: 'small', brows: 'calm'}} />
      </Cam>
      <g transform="translate(700 1130) scale(1.1)">
        <Gatal frame={12} mood="wave" id="b1" night />
      </g>
    </NightCam>
    <Title text="EPISOD 2" color="#FF3B30" size={110} top={360} f={30} len={999} />
    <Title text="Perangkap Si Gatal" color="#fff" size={64} top={490} f={30} len={999} />
    <Cap who="Sofea" text="Okay… sekarang dia datang bilik aku pulak." />
  </AbsoluteFill>
);

const P2 = () => (
  <AbsoluteFill>
    <NightCam f={40} label="CAM 02 · BILIK SOFEA" time="02:51:40" shake={10} glitch={0.4}>
      <Cam x={520} y={1150} s={1.3}>
        <Bedroom frame={40} sofea wall={['#3A2440', '#4A2E52']} face={{eyes: 'wide', mouth: 'scream', brows: 'up', mouthOpen: 1}} />
        <g transform="translate(600 1080) scale(0.55) rotate(-8)">
          <Gatal frame={40} mood="panic" id="b2" night />
        </g>
      </Cam>
    </NightCam>
    <Title text="AAAAAA!!" color="#FF3B30" size={130} top={330} f={30} len={999} />
    <Cap text="Sofea terjaga… dua-dua menjerit!" />
  </AbsoluteFill>
);

const Board: React.FC = () => (
  <g transform="translate(540 760)">
    <rect x={-400} y={-300} width={800} height={520} rx={18} fill="#FFFFFF" stroke="#8A8FA3" strokeWidth={16} />
    <text x={0} y={-215} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={58} fill="#E4572E">OPERASI PERANGKAP</text>
    {/* botol */}
    <g transform="translate(-230 20)" stroke="#2638B0" strokeWidth={8} fill="none" strokeLinecap="round">
      <rect x={-50} y={-60} width={100} height={150} rx={30} />
      <rect x={-22} y={-110} width={44} height={50} rx={8} />
      <path d="M-30 10 h60" />
    </g>
    <path d="M-140 30 h120 m-30 -26 l30 26 l-30 26" stroke="#111" strokeWidth={8} fill="none" strokeLinecap="round" />
    {/* lengan berkilat */}
    <g stroke="#2BA84A" strokeWidth={8} fill="none" strokeLinecap="round">
      <path d="M10 60 q90 -40 180 0" />
      <path d="M40 30 l10 -20 M110 15 l0 -24 M170 30 l10 -20" />
    </g>
    {/* gatal dipangkah */}
    <g transform="translate(300 -40)">
      <circle r={44} fill="none" stroke="#E4572E" strokeWidth={8} strokeDasharray="10 8" />
      <path d="M-50 -50 L50 50 M50 -50 L-50 50" stroke="#111" strokeWidth={10} strokeLinecap="round" />
    </g>
    <text x={60} y={150} fontFamily={FONT} fontWeight={800} fontSize={40} fill="#111" textAnchor="middle">licin = dia jatuh!</text>
  </g>
);

const P3 = () => (
  <AbsoluteFill>
    <Stage>
      <DayRoom frame={0} />
      <Board />
      <g transform="translate(270 1500) scale(0.85)">
        <AinaTorso armL={10} armR={-150} />
        <g transform="translate(0 -200)">
          <AinaHead eyes="open" mouth="grin" brows="angry" look={1} />
        </g>
      </g>
      <g transform="translate(800 1840) scale(0.72)">
        <SofeaBody armR={-20} eyes="side" mouth="smile" brows="angry" look={-1} />
      </g>
    </Stage>
    <Cap who="Aina" text="Kita perangkap dia malam ni!" />
  </AbsoluteFill>
);

const P4 = () => (
  <AbsoluteFill>
    <Stage>
      <rect width={W} height={H} fill="#FFB98A" />
      <Rays f={0} />
      <g transform="translate(220 1250) scale(0.55)">
        <AinaHead eyes="happy" mouth="grin" />
      </g>
      <g transform="translate(860 1250) scale(0.55)">
        <SofeaHead eyes="happy" mouth="grin" />
      </g>
    </Stage>
    <AbsoluteFill style={{alignItems: 'center', paddingTop: 300}}>
      <Img src={toon()} style={{height: 820, objectFit: 'contain', transform: 'rotate(-6deg)'}} />
    </AbsoluteFill>
    <Title text="Sapu sebelum tidur ✨" color="#fff" size={70} top={210} f={30} len={999} />
    <Cap who="Sofea" text="Kulit lembap, licin… dia mesti tergelincir." />
  </AbsoluteFill>
);

const P5 = () => (
  <AbsoluteFill>
    <NightCam f={80} label="CAM 02 · MALAM 2" time="02:47:00">
      <Cam x={560} y={1120} s={1.0}>
        <Bedroom frame={80} sofea wall={['#3A2440', '#4A2E52']} face={{eyes: 'closed', mouth: 'smile', brows: 'calm'}} />
      </Cam>
      <g transform="translate(300 1200) scale(0.85)">
        <Gatal frame={80} mood="sneaky" id="b5a" night />
      </g>
      {[0, 1, 2].map((i) => (
        <g key={i} transform={`translate(${540 + i * 150} ${1250 + (i % 2) * 30}) scale(0.5)`}>
          <Gatal frame={80 + i * 9} mood="attack" id={`b5${i}`} night />
        </g>
      ))}
    </NightCam>
    <Title text="DIA BAWA GENG…" color="#FF3B30" size={90} top={360} f={30} len={999} />
    <Cap who="Sofea" text="Alamak… dia bawa kawan-kawan dia!" />
  </AbsoluteFill>
);

const P6 = () => (
  <AbsoluteFill>
    <NightCam f={120} label="CAM 02 · ZOOM x3" time="02:47:31">
      <rect width={W} height={H} fill="#3A2440" />
      <g transform="translate(540 1050) scale(2.4)">
        <Arm lotion={1} />
      </g>
      {[
        [260, 760, -40, 0.7],
        [520, 680, 25, 0.6],
        [760, 820, 70, 0.55],
        [420, 1240, 160, 0.5],
      ].map(([x, y, r, s], i) => (
        <g key={i} transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
          <Gatal frame={120 + i * 7} mood="dizzy" id={`b6${i}`} night />
        </g>
      ))}
      <Bubbles seed={3} />
    </NightCam>
    <Title text="WHOOSH! 🫧" color="#fff" size={110} top={360} f={30} len={999} />
    <Cap text="Satu geng tergelincir atas kulit licin!" />
  </AbsoluteFill>
);

const P7 = () => (
  <AbsoluteFill>
    <Stage>
      <DayRoom frame={0} />
      <g transform="translate(300 1180) scale(1.1)" style={{filter: 'hue-rotate(-40deg) saturate(0.7) brightness(1.25)'}}>
        <Gatal frame={0} mood="happy" id="b7" />
      </g>
      <g transform="translate(790 1640) scale(0.72)">
        <SofeaBody armR={55} eyes="happy" mouth="grin">
          <image href={toon()} x={-70} y={-150} width={140} height={260} transform="rotate(-55)" />
        </SofeaBody>
      </g>
    </Stage>
    <Title text="Si Gatal jadi Si Gebu 💕" color="#FF7AB8" size={76} top={260} f={30} len={999} />
    <Cap who="Sofea" text="Nah, sapu sikit. Kau pun kulit kering rupanya!" />
  </AbsoluteFill>
);

const P8 = () => (
  <AbsoluteFill>
    <Stage>
      <defs>
        <radialGradient id="b8bg" cx="0.5" cy="0.35" r="0.8">
          <stop offset="0" stopColor="#3B2D6E" />
          <stop offset="1" stopColor="#120E26" />
        </radialGradient>
      </defs>
      <rect width={W} height={H} fill="url(#b8bg)" />
      <Rays f={0} color="#9C8ADE" />
      <g transform="translate(170 1560) scale(0.5)" style={{filter: 'hue-rotate(-40deg) saturate(0.7) brightness(1.25)'}}>
        <Gatal frame={0} mood="wave" id="b8" />
      </g>
    </Stage>
    <AbsoluteFill style={{alignItems: 'center', paddingTop: 200, fontFamily: FONT, gap: 20}}>
      <Img src={staticFile('products/clearlab-sulfur-lotion/produk.png')} style={{width: 560, height: 560, objectFit: 'contain'}} />
      <div style={{fontSize: 50, fontWeight: 900, color: '#fff', ...TEXT_STROKE}}>ClearLab Sulfur Body Lotion</div>
      <div style={{fontSize: 46, fontWeight: 900, color: '#111', background: '#FFD60A', padding: '14px 40px', borderRadius: 999}}>Tekan beg kuning 🛒</div>
      <div style={{fontSize: 40, fontWeight: 800, color: '#FFB0A0', marginTop: 30, ...TEXT_STROKE}}>Episod 3: Mak Si Gatal datang? 👀</div>
    </AbsoluteFill>
  </AbsoluteFill>
);

const PANELS = [P1, P2, P3, P4, P5, P6, P7, P8];

export const Board2: React.FC = () => {
  const f = useCurrentFrame();
  const P = PANELS[Math.min(f, PANELS.length - 1)];
  return (
    <AbsoluteFill style={{background: '#000', width: W, height: H}}>
      <P />
    </AbsoluteFill>
  );
};
