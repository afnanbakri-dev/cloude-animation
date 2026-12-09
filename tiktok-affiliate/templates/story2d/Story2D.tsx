import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {CTA} from '../shared/CTA';
import {Price} from '../shared/Price';
import {SafeZoneGuide} from '../shared/SafeArea';
import {FONT, TEXT_STROKE} from '../shared/fonts';
import {makeCalculateMetadata} from '../shared/load';
import type {TemplateProps} from '../shared/types';
import {AinaHead, AinaTorso, Arm, Bedroom, Cam, CamOverlay, DayRoom, Gatal, Glitch, H, NIGHT_FILTER, Phone, SofeaHead, Stage, W} from './Scenes';
import {SofeaBody} from './Art';

// "Kamera 2:47" — cerita 2D (found-footage + twist) untuk ClearLab.
// Masa babak ikut suara audio/<produk>-Story2D.mp3 (npm run voice -- <produk> Story2D).
export const STORY2D_FRAMES = 1968;
export const calculateStory2D = makeCalculateMetadata('Story2D', () => STORY2D_FRAMES / 30);

/** Frame mula setiap babak */
const SH = {A: 0, B: 300, C: 505, D: 657, E: 792, F: 1052, G: 1257, Hh: 1482, I: 1607, J: 1803, END: 1968};

export const LINES: {id: string; at: number; to: number; text: string; who?: string}[] = [
  {id: 'k1', at: 6, to: SH.B, text: 'Setiap pagi, badan aku penuh kesan garu. Jadi malam tadi… aku pasang kamera.'},
  {id: 'k2', at: 310, to: SH.C, text: '2:47 pagi… selimut aku bergerak sendiri.'},
  {id: 'k3', at: 511, to: SH.D, text: 'Ada benda… keluar dari bawah selimut aku.'},
  {id: 'k4', at: 663, to: SH.E - 14, text: 'Dia garu aku… dan aku langsung tak sedar!'},
  {id: 'k5', at: 812, to: SH.F, text: 'Weh! Tu bukan hantu la… tu kulit kering kau! Sebab tu kau gatal.', who: 'Sofea'},
  {id: 'k6', at: 1058, to: SH.G, text: 'Nah. Sapu ClearLab Sulfur Body Lotion ni sebelum tidur. Lembap, tak melekit.', who: 'Sofea'},
  {id: 'k7', at: 1262, to: SH.Hh, text: 'Malam kedua… dia datang lagi. Tapi kali ni… dia tergelincir!'},
  {id: 'k8', at: 1487, to: SH.I, text: 'Akhirnya… aku tidur lena sampai pagi.'},
  {id: 'k9', at: 1613, to: SH.J, text: 'Tapi semalam… kamera bilik Sofea pulak rakam sesuatu.'},
  {id: 'k10', at: 1808, to: SH.END, text: 'Tekan beg kuning sekarang, sebelum dia datang bilik korang!', who: 'Sofea'},
];

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const li = (f: number, a: number, b: number, x: number, y: number) => interpolate(f, [a, b], [x, y], cl);
const blinkAt = (f: number, every = 70, off = 0) => {
  const k = (f + off) % every;
  return k < 4 ? [0.5, 1, 1, 0.5][k] : 0;
};

const S: React.FC<{name: string; at: number; volume?: number; dur?: number}> = ({name, at, volume = 0.6, dur = 90}) => (
  <Sequence from={Math.round(at)} durationInFrames={dur} layout="none" name={`SFX ${name}`}>
    <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
  </Sequence>
);

export const Title: React.FC<{text: string; color?: string; size?: number; top?: number; f: number; len: number}> = ({text, color = '#fff', size = 72, top = 200, f, len}) => {
  const {fps} = useVideoConfig();
  const sc = spring({frame: f, fps, config: {damping: 12}});
  const o = li(f, len - 8, len, 1, 0);
  return (
    <AbsoluteFill style={{alignItems: 'center', paddingTop: top}}>
      <div style={{fontFamily: FONT, fontWeight: 900, fontSize: size, color, textAlign: 'center', maxWidth: 860, lineHeight: 1.1, transform: `scale(${sc})`, opacity: o, ...TEXT_STROKE}}>{text}</div>
    </AbsoluteFill>
  );
};

const Subtitle: React.FC<{text: string; who?: string; len: number; top?: boolean; pad?: number}> = ({text, who, len, top, pad = 410}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 5, len - 5, len], [0, 1, 1, 0], cl);
  return (
    <AbsoluteFill style={{justifyContent: top ? 'flex-start' : 'flex-end', alignItems: 'center', paddingBottom: pad, paddingTop: 330, opacity: o}}>
      <div style={{maxWidth: 840, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 50, lineHeight: 1.2, color: who ? '#FFE08A' : '#fff', ...TEXT_STROKE}}>
        {who && <div style={{fontSize: 34, color: '#FFB0A0', marginBottom: 4}}>{who}:</div>}
        {text}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- babak
const ShotA: React.FC<{f: number}> = ({f}) => {
  if (f >= 230) {
    // kamera mula rakam: bilik malam biasa
    return (
      <AbsoluteFill>
        <Stage>
          <Cam x={540} y={1120} s={li(f, 230, 300, 1.0, 1.06)}>
            <Bedroom frame={f} face={{eyes: 'closed', mouth: 'small', brows: 'worried'}} />
          </Cam>
          <rect width={W} height={H} fill="#000" opacity={li(f, 250, 296, 0.15, 0.55)} />
        </Stage>
        <CamOverlay frame={f} label="CAM 01" time="23:58:12" />
        <AbsoluteFill style={{background: '#fff', opacity: li(f, 230, 238, 0.9, 0)}} />
      </AbsoluteFill>
    );
  }
  const armIn = li(f, 40, 70, 900, 0);
  const tap = li(f, 200, 228, 0, 1);
  return (
    <AbsoluteFill>
      <Stage>
        <defs>
          <radialGradient id="bok" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#9C8ADE" stopOpacity={0.5} />
            <stop offset="1" stopColor="#9C8ADE" stopOpacity={0} />
          </radialGradient>
        </defs>
        <rect width={W} height={H} fill="#211C44" />
        {[[180, 300, 120], [880, 420, 160], [300, 1500, 140], [820, 1300, 110], [600, 200, 90]].map(([x, y, r], i) => (
          <circle key={i} cx={x + Math.sin(f / 30 + i) * 10} cy={y} r={r} fill="url(#bok)" />
        ))}
        <g transform={`translate(540 ${880 + Math.sin(f / 20) * 6}) scale(1.75) rotate(${Math.sin(f / 25) * 2})`}>
          <AinaTorso armL={10} armR={-10} />
          <g transform="translate(0 -190)">
            <AinaHead eyes={f > 60 && f < 120 ? 'tired' : 'open'} mouth={f < 60 ? 'wavy' : 'flat'} brows="worried" blink={blinkAt(f, 55)} look={f > 60 && f < 120 ? -1 : 0} />
          </g>
        </g>
        <g transform={`translate(${560} ${1420 + armIn}) rotate(-12) scale(0.95)`}>
          <Arm scratch={1} dots={1} />
        </g>
        {/* jari tekan butang rakam */}
        {tap > 0 && (
          <g transform={`translate(560 ${1900 - tap * 700}) scale(${1 + tap * 1.4})`}>
            <rect x={-60} y={0} width={120} height={400} rx={60} fill="#E2A97F" stroke="#2B2140" strokeWidth={6} />
            <ellipse cx={0} cy={40} rx={40} ry={30} fill="#F5D0B5" />
          </g>
        )}
      </Stage>
      <Sequence from={0} durationInFrames={225} layout="none">
        <Title text="Aku pasang kamera dalam bilik… 📹" size={66} top={210} f={f} len={225} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const NightCam: React.FC<{children: React.ReactNode; f: number; label: string; time: string; shake?: number; glitch?: number}> = ({children, f, label, time, shake = 0, glitch = 0}) => {
  const dx = shake ? (random(`sx${f}`) - 0.5) * shake : 0;
  const dy = shake ? (random(`sy${f}`) - 0.5) * shake : 0;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: NIGHT_FILTER, transform: `translate(${dx}px, ${dy}px)`}}>
        <Stage>{children}</Stage>
      </AbsoluteFill>
      <CamOverlay frame={f} label={label} time={time} />
      <Glitch frame={f} amount={glitch} />
    </AbsoluteFill>
  );
};

export const clock = (base: number, secs: number) => {
  const t = base + Math.floor(secs);
  const hh = Math.floor(t / 3600), mm = Math.floor((t % 3600) / 60), ss = t % 60;
  return `${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`;
};

const ShotB: React.FC<{f: number}> = ({f}) => {
  const ff = f < 50;
  const time = ff ? clock(2 * 3600 + 44 * 60, (f / 50) * 175) : clock(2 * 3600 + 47 * 60, (f - 50) / 30);
  return (
    <AbsoluteFill>
      <NightCam f={f} label={ff ? '▶▶ x32' : 'CAM 01'} time={time}>
        <Cam x={560} y={1150} s={li(f, 0, 190, 1.0, 1.25)}>
          <Bedroom frame={f} face={{eyes: 'closed', mouth: 'small', brows: 'worried'}} wiggle={li(f, 70, 110, 0, 1)} />
        </Cam>
      </NightCam>
      {f >= 50 && f < 110 && (
        <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
          <div style={{fontFamily: 'monospace', fontWeight: 900, fontSize: 210, color: '#FF3030', opacity: Math.floor(f / 5) % 2 ? 0.95 : 0.6, ...TEXT_STROKE}}>02:47</div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

const ShotC: React.FC<{f: number}> = ({f}) => {
  const y = li(f, 10, 75, 1330, 1105);
  return (
    <NightCam f={f} label="CAM 01 · ZOOM x3" time={clock(2 * 3600 + 47 * 60 + 7, f / 30)}>
      <Cam x={650} y={1180} s={li(f, 0, 120, 2.0, 2.3)}>
        <Bedroom
          frame={f}
          face={{eyes: 'closed', mouth: 'small', brows: 'worried'}}
          wiggle={li(f, 0, 70, 1, 0.2)}
          underBlanket={
            <g transform={`translate(${700 + Math.sin(f / 6) * 6} ${y}) scale(0.5)`}>
              <Gatal frame={f} mood="sneaky" id="gc" night />
            </g>
          }
        />
      </Cam>
    </NightCam>
  );
};

const ShotD: React.FC<{f: number}> = ({f}) => {
  const gl = li(f, 70, 110, 0, 1);
  if (f > 108) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <Glitch frame={f} amount={1} />
        <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
          <div style={{fontFamily: 'monospace', fontWeight: 900, fontSize: 60, color: '#fff'}}>SIGNAL HILANG…</div>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  return (
    <NightCam f={f} label="CAM 01" time={clock(2 * 3600 + 47 * 60 + 13, f / 30)} shake={gl * 30} glitch={gl * 0.8}>
      <Cam x={580} y={1160} s={1.9}>
        <Bedroom
          frame={f}
          face={{eyes: 'squeeze', mouth: 'wavy', brows: 'worried'}}
          arm={{scratch: li(f, 0, 90, 0, 1), dots: li(f, 0, 60, 0, 1), twitch: 1}}
          overBlanket={
            <g transform={`translate(620 ${1080 + Math.abs(Math.sin(f / 3)) * -10}) scale(0.38)`}>
              <Gatal frame={f} mood="attack" id="gd" night armSwing={Math.sin(f * 1.2) * 40} />
            </g>
          }
        />
      </Cam>
    </NightCam>
  );
};

const ShotE: React.FC<{f: number}> = ({f}) => {
  const scream = f >= 20 && f < 70;
  const laugh = f >= 80;
  const sh = scream ? 14 : 0;
  const jx = sh ? (random(`ex${f}`) - 0.5) * sh : 0;
  const jy = sh ? (random(`ey${f}`) - 0.5) * sh : 0;
  const bob = laugh ? Math.abs(Math.sin(f / 4)) * -14 : 0;
  const tag = spring({frame: f - 140, fps: 30, config: {damping: 10}});
  return (
    <AbsoluteFill>
      <Stage>
        <DayRoom frame={f} />
        <g transform={`translate(${jx} ${jy})`}>
          {/* Aina */}
          <g transform="translate(320 1080) scale(0.95)">
            <AinaTorso armL={-30} armR={30} />
            <g transform="translate(0 -200)">
              <AinaHead eyes={scream ? 'wide' : laugh ? 'open' : 'open'} mouth={scream ? 'scream' : laugh ? 'o' : 'flat'} brows={scream ? 'up' : laugh ? 'worried' : 'calm'} blink={blinkAt(f, 60)} look={laugh ? 1 : 0} mouthOpen={scream ? Math.abs(Math.sin(f / 3)) : 0} />
            </g>
          </g>
          {/* Sofea */}
          <g transform={`translate(770 ${1080 + bob}) scale(0.95)`}>
            <path d="M-160 20 Q-170 -10 -120 -24 L120 -24 Q170 -10 160 20 L180 360 Q0 400 -180 360 Z" fill="#F28C6B" />
            <path d="M-50 -24 L-40 360 L40 360 L50 -24 Z" fill="#FFF6E8" />
            <g transform="translate(0 -200)">
              <SofeaHead eyes={scream ? 'wide' : laugh ? 'happy' : 'open'} mouth={scream ? 'scream' : laugh ? 'grin' : 'small'} brows={scream ? 'up' : 'calm'} blink={blinkAt(f, 66, 20)} look={-1} mouthOpen={scream ? Math.abs(Math.cos(f / 3)) : 0} />
            </g>
          </g>
          {/* telefon */}
          <g transform="translate(540 1380) rotate(-4) scale(0.8)">
            <Phone frame={f}>
              <g style={{filter: NIGHT_FILTER}}>
                <rect x={-150} y={-270} width={300} height={540} fill="#2B2452" />
                <rect x={-150} y={80} width={300} height={200} fill="#7D73BE" />
                <g transform={`translate(0 ${40 + Math.sin(f / 5) * 6}) scale(0.7)`}>
                  <Gatal frame={f} mood="attack" id="ge" />
                </g>
              </g>
              <circle cx={-110} cy={-230} r={10} fill="#FF3030" />
            </Phone>
          </g>
        </g>
        {f > 140 && (
          <g transform={`translate(800 1180) scale(${tag})`}>
            <path d="M-170 -50 L170 -50 L170 40 L-40 40 L-110 110 L-90 40 L-170 40 Z" fill="#FFD60A" stroke="#111" strokeWidth={6} />
            <text x={0} y={10} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={44} fill="#111">KULIT KERING!</text>
          </g>
        )}
      </Stage>
      {scream && <Title text="AAAAAA!!" color="#FF3B30" size={130} top={230} f={f - 20} len={50} />}
    </AbsoluteFill>
  );
};

export const Rays: React.FC<{f: number; color?: string}> = ({f, color = '#FFE7A8'}) => (
  <g transform={`translate(540 860) rotate(${f * 0.6})`}>
    {Array.from({length: 14}).map((_, i) => (
      <path key={i} d="M0 0 L-70 -1400 L70 -1400 Z" fill={color} opacity={0.22} transform={`rotate(${(i * 360) / 14})`} />
    ))}
  </g>
);

const ShotF: React.FC<{f: number; image: string; toon: string; kelebihan: string[]}> = ({f, image, toon, kelebihan}) => {
  const {fps} = useVideoConfig();
  const hero = spring({frame: f - 70, fps, config: {damping: 11}});
  const sofeaO = li(f, 62, 76, 1, 0);
  const armO = li(f, 150, 162, 0, 1);
  return (
    <AbsoluteFill>
      <Stage>
        <defs>
          <radialGradient id="warmbg" cx="0.5" cy="0.4" r="0.8">
            <stop offset="0" stopColor="#FFD9A0" />
            <stop offset="1" stopColor="#F28C6B" />
          </radialGradient>
        </defs>
        <rect width={W} height={H} fill="url(#warmbg)" />
        <Rays f={f} />
        <g opacity={sofeaO} transform={`translate(520 1760) scale(0.95)`}>
          <SofeaBody armR={li(f, 0, 30, 0, -115)} eyes={f > 20 ? 'happy' : 'open'} mouth="grin" brows="up">
            <image href={toon} x={-70} y={-150} width={140} height={322} transform="rotate(115)" />
          </SofeaBody>
        </g>
      </Stage>
      {f >= 66 && f < 162 && (
        <AbsoluteFill style={{alignItems: 'center', paddingTop: 230}}>
          <Img src={image} style={{width: 620, height: 620, objectFit: 'contain', transform: `scale(${hero}) rotate(${Math.sin(f / 12) * 3}deg)`}} />
          <div style={{display: 'flex', flexDirection: 'column', gap: 18, marginTop: 10, alignItems: 'center'}}>
            {kelebihan.slice(0, 3).map((k, i) => {
              const s = spring({frame: f - 95 - i * 14, fps, config: {damping: 12}});
              return (
                <div key={i} style={{transform: `scale(${s})`, background: '#fff', border: '5px solid #111', borderRadius: 999, padding: '12px 30px', fontFamily: FONT, fontWeight: 800, fontSize: 40, color: '#111', boxShadow: '0 8px 0 #111'}}>
                  {['✨', '💧', '🌸'][i]} {k}
                </div>
              );
            })}
          </div>
        </AbsoluteFill>
      )}
      {armO > 0 && (
        <AbsoluteFill style={{opacity: armO}}>
          <Stage>
            <rect width={W} height={H} fill="#FFE3C4" />
            <g transform="translate(560 960) rotate(-8) scale(1.25)">
              <Arm lotion={li(f, 162, 195, 0, 1)} />
              <g transform={`translate(${li(f, 162, 205, -120, 220) + Math.sin(f / 2.5) * 30} -40)`}>
                <ellipse cx={0} cy={0} rx={70} ry={58} fill="#E2A97F" stroke="#2B2140" strokeWidth={5} />
              </g>
            </g>
          </Stage>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

const ShotG: React.FC<{f: number}> = ({f}) => {
  // keluar -> jalan -> tergelincir -> cair
  const emerge = li(f, 0, 50, 1330, 1105);
  const walkX = li(f, 60, 135, 720, 610);
  const slip = li(f, 165, 200, 0, 1);
  const melt = li(f, 200, 222, 0, 1);
  let x = f < 60 ? 720 : walkX;
  let y = f < 60 ? emerge : 1096 - Math.abs(Math.sin(f / 4)) * 14;
  let rot = 0;
  if (slip > 0) {
    x = 610 + slip * 170;
    y = 1096 - Math.sin(slip * Math.PI) * 90 + slip * 40;
    rot = slip * 620;
  }
  const mood = melt > 0 ? 'dizzy' : slip > 0 ? 'panic' : f > 135 ? 'attack' : 'sneaky';
  const g = (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${0.38 * (1 + melt * 0.4)} ${0.38 * (1 - melt * 0.75)})`}>
      <Gatal frame={f} mood={mood} id="gg" night />
    </g>
  );
  const bubbles = melt > 0 && (
    <g>
      <ellipse cx={780} cy={1150} rx={70 * melt} ry={16 * melt} fill="#F4D2C4" opacity={0.8} />
      {Array.from({length: 8}).map((_, i) => {
        const t = (f - 202 - i * 2) / 25;
        if (t < 0 || t > 1) return null;
        return <circle key={i} cx={740 + i * 12 + Math.sin(i * 3 + f / 4) * 8} cy={1140 - t * 120} r={6 + (i % 3) * 3} fill="none" stroke="#fff" strokeWidth={3} opacity={1 - t} />;
      })}
    </g>
  );
  return (
    <NightCam f={f} label="CAM 01 · MALAM 2" time={clock(2 * 3600 + 47 * 60, f / 30)}>
      <Cam x={640} y={1150} s={1.75}>
        <Bedroom frame={f} face={{eyes: 'closed', mouth: 'smile', brows: 'calm'}} arm={{lotion: 1}} underBlanket={f < 60 ? g : null} overBlanket={<>{f >= 60 ? g : null}{bubbles}</>} />
      </Cam>
    </NightCam>
  );
};

const ShotH: React.FC<{f: number}> = ({f}) => {
  const st = li(f, 10, 45, 0, 1);
  return (
    <AbsoluteFill>
      <Stage>
        <Cam x={520} y={1100} s={1.15}>
          <Bedroom
            frame={f}
            day={1}
            showAina={false}
            underBlanket={
              <g transform="translate(470 1010) scale(0.55)">
                <AinaTorso armL={10 + st * 150} armR={-10 - st * 150} />
                <g transform="translate(0 -200)">
                  <AinaHead eyes={st > 0.5 ? 'happy' : 'closed'} mouth={st > 0.5 ? 'grin' : 'o'} brows="calm" />
                </g>
              </g>
            }
          />
        </Cam>
        {[[300, 500], [820, 640], [620, 380]].map(([x, y], i) => (
          <path key={i} d={`M${x} ${y - 30} l9 21 21 9 -21 9 -9 21 -9 -21 -21 -9 21 -9 Z`} fill="#FFF3A6" opacity={0.6 + 0.4 * Math.sin(f / 5 + i)} />
        ))}
      </Stage>
    </AbsoluteFill>
  );
};

const ShotI: React.FC<{f: number}> = ({f}) => {
  const pop = spring({frame: f - 70, fps: 30, config: {damping: 9}});
  return (
    <AbsoluteFill>
      <NightCam f={f} label="CAM 02 · BILIK SOFEA" time={clock(2 * 3600 + 47 * 60, f / 30)}>
        <Cam x={560} y={1120} s={1.05}>
          <Bedroom frame={f} sofea wall={['#3A2440', '#4A2E52']} face={{eyes: 'closed', mouth: 'small', brows: 'calm'}} />
        </Cam>
        {f >= 70 && (
          <g transform={`translate(700 ${2300 - pop * 820}) scale(1.35)`}>
            <Gatal frame={f} mood={f > 110 ? 'wave' : 'happy'} id="gi" night />
          </g>
        )}
      </NightCam>
      {f > 125 && <Title text="BERSAMBUNG… 👀" color="#FF3B30" size={86} top={360} f={f - 125} len={60} />}
    </AbsoluteFill>
  );
};

const ShotJ: React.FC<{f: number; image: string; nama: string; harga: number; hargaAsal: number; cur?: string; cta?: string}> = ({f, image, nama, harga, hargaAsal, cur, cta}) => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill>
      <Stage>
        <defs>
          <radialGradient id="endbg" cx="0.5" cy="0.35" r="0.8">
            <stop offset="0" stopColor="#3B2D6E" />
            <stop offset="1" stopColor="#120E26" />
          </radialGradient>
        </defs>
        <rect width={W} height={H} fill="url(#endbg)" />
        <Rays f={f} color="#9C8ADE" />
        <g transform={`translate(150 ${1560 - Math.abs(Math.sin(f / 8)) * 16}) scale(0.5)`}>
          <Gatal frame={f} mood="wave" id="gj" />
        </g>
      </Stage>
      <AbsoluteFill style={{alignItems: 'center', paddingTop: 180, fontFamily: FONT, gap: 18}}>
        <Img src={image} style={{width: 560, height: 560, objectFit: 'contain', transform: `scale(${spring({frame: f, fps, config: {damping: 11}})}) rotate(${Math.sin(f / 10) * 2}deg)`}} />
        <div style={{fontSize: 50, fontWeight: 900, color: '#fff', textAlign: 'center', ...TEXT_STROKE}}>{nama}</div>
        <div style={{transform: `scale(${spring({frame: f - 6, fps, config: {damping: 10}})})`}}>
          <Price harga={harga} hargaAsal={hargaAsal} mataWang={cur} compact />
        </div>
        <div style={{marginTop: 6}}>
          <CTA text={cta ?? 'Tekan beg kuning 🛒'} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- komposisi
export const Story2D: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (!info || !media) return null;
  const toon = staticFile(`products/${'clearlab-sulfur-lotion'}/toon.png`);
  const on = media.sfx;
  const segs = media.timing?.segments ?? [];
  const shot = (from: number, to: number, el: (f: number) => React.ReactNode, name: string) => (
    <Sequence from={from} durationInFrames={to - from} name={name}>
      {el(frame - from)}
    </Sequence>
  );
  return (
    <AbsoluteFill style={{backgroundColor: '#07060F'}}>
      {shot(SH.A, SH.B, (f) => <ShotA f={f} />, 'A hook')}
      {shot(SH.B, SH.C, (f) => <ShotB f={f} />, 'B 2:47')}
      {shot(SH.C, SH.D, (f) => <ShotC f={f} />, 'C keluar')}
      {shot(SH.D, SH.E, (f) => <ShotD f={f} />, 'D garu')}
      {shot(SH.E, SH.F, (f) => <ShotE f={f} />, 'E pagi')}
      {shot(SH.F, SH.G, (f) => <ShotF f={f} image={media.image} toon={toon} kelebihan={info.kelebihan} />, 'F produk')}
      {shot(SH.G, SH.Hh, (f) => <ShotG f={f} />, 'G malam 2')}
      {shot(SH.Hh, SH.I, (f) => <ShotH f={f} />, 'H lena')}
      {shot(SH.I, SH.J, (f) => <ShotI f={f} />, 'I cangkuk')}
      {shot(SH.J, SH.END, (f) => <ShotJ f={f} image={media.image} nama={info.nama} harga={info.harga} hargaAsal={info.hargaAsal} cur={info.mataWang} cta={info.cta} />, 'J CTA')}

      {LINES.map((l) => (
        <Sequence key={l.id} from={l.at} durationInFrames={l.to - l.at - 2} layout="none" name={`Sari ${l.id}`}>
          {l.id !== 'k10' && <Subtitle text={l.text} who={l.who} len={l.to - l.at - 2} top={l.id === 'k5'} pad={410} />}
        </Sequence>
      ))}

      {media.voiceover &&
        segs.map((s) => {
          const l = LINES.find((x) => x.id === s.id);
          if (!l) return null;
          return (
            <Sequence key={s.id} from={l.at} durationInFrames={Math.ceil((s.tamat - s.mula) * fps) + 2} layout="none" name={`VO ${s.id}`}>
              <Audio src={media.voiceover!} startFrom={Math.floor(s.mula * fps)} endAt={Math.ceil(s.tamat * fps)} />
            </Sequence>
          );
        })}

      {on && (
        <>
          <Sequence from={SH.A + 230} durationInFrames={SH.E - SH.A - 230} layout="none" name="drone 1">
            <Audio src={staticFile('sfx/drone.wav')} loop volume={(f) => interpolate(f, [0, 20, SH.E - 200, SH.E - 180], [0, 0.4, 0.4, 0], cl)} />
          </Sequence>
          <Sequence from={SH.G} durationInFrames={SH.Hh - SH.G} layout="none" name="drone 2">
            <Audio src={staticFile('sfx/drone.wav')} loop volume={(f) => interpolate(f, [0, 20, 200, 225], [0, 0.3, 0.3, 0], cl)} />
          </Sequence>
          <S name="beep" at={230} volume={0.5} dur={10} />
          {[240, 252, 264, 276, 288].map((t) => <S key={t} name="tick" at={t} volume={0.4} dur={6} />)}
          {[300, 330, 360, 390, 412].map((t) => <S key={t} name="heartbeat" at={t} volume={0.8} dur={30} />)}
          <S name="stinger" at={SH.C + 12} volume={0.75} dur={70} />
          {[SH.C + 60, SH.C + 80, SH.C + 100].map((t) => <S key={t} name="heartbeat" at={t} volume={0.9} dur={22} />)}
          <S name="scratch" at={SH.D + 4} volume={0.7} dur={50} />
          <S name="scratch" at={SH.D + 50} volume={0.7} dur={50} />
          <S name="static" at={SH.D + 80} volume={0.6} dur={40} />
          <S name="whoosh" at={SH.E} volume={0.4} dur={20} />
          <S name="pop" at={SH.E + 140} volume={0.5} dur={20} />
          <S name="whoosh" at={SH.F} volume={0.4} dur={20} />
          <S name="ding" at={SH.F + 70} volume={0.5} dur={40} />
          {[0, 1, 2].map((i) => <S key={i} name="pop" at={SH.F + 95 + i * 14} volume={0.45} dur={20} />)}
          <S name="rise" at={SH.F + 160} volume={0.4} dur={45} />
          <S name="beep" at={SH.G} volume={0.4} dur={10} />
          <S name="slip" at={SH.G + 165} volume={0.6} dur={25} />
          <S name="squeal" at={SH.G + 170} volume={0.5} dur={28} />
          <S name="splat" at={SH.G + 200} volume={0.7} dur={14} />
          <S name="bubbles" at={SH.G + 203} volume={0.6} dur={45} />
          <S name="musicbox" at={SH.Hh} volume={0.45} dur={100} />
          <S name="static" at={SH.I} volume={0.4} dur={18} />
          <S name="tailhit" at={SH.I + 66} volume={0.8} dur={40} />
          <S name="ding" at={SH.J + 4} volume={0.5} dur={40} />
          <S name="kaching" at={SH.J + 30} volume={0.5} dur={40} />
        </>
      )}
      {showSafeZone && <SafeZoneGuide />}
    </AbsoluteFill>
  );
};
