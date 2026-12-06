import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {CTA} from './shared/CTA';
import {Price} from './shared/Price';
import {SafeArea, SafeZoneGuide} from './shared/SafeArea';
import {pop} from './shared/anim';
import {FONT, TEXT_STROKE} from './shared/fonts';
import {makeCalculateMetadata} from './shared/load';
import type {TemplateProps} from './shared/types';

// Cerita seram "Jangan Garu Jam 2:47". Animasi watak dirender dalam Blender
// (clips/<produk>-cerita.mp4); template ini tambah teks, sari kata, kesan, bunyi dan CTA.
export const STORY_SECONDS = 1286 / 30;
export const calculateStoryHorror = makeCalculateMetadata('StoryHorror', () => STORY_SECONDS);

/** Frame mula setiap shot (mesti sama dengan story3d.py) */
const SHOT = [0, 198, 388, 478, 586, 700, 890, 1076, 1286];

/** Sari kata = skrip VO. id sama dengan scripts/voice-script.mjs (StoryHorror) */
export const STORY_LINES: {id: string; shot: number; text: string; who?: string}[] = [
  {id: 's1', shot: 0, text: 'Jam 2:47 pagi. Setiap malam… benda yang sama.'},
  {id: 's2', shot: 1, text: 'Mula-mula… rasa macam ada benda merayap atas kulit.'},
  {id: 's4', shot: 3, text: 'Makin aku garu… makin dia suka.'},
  {id: 's5', shot: 4, text: 'Dah tiga minggu aku tak tidur betul-betul.'},
  {id: 's6', shot: 5, text: 'Kau ni kenapa garu macam kena rasuk?! Nah, sapu ni.', who: 'Sofea'},
  {id: 's7', shot: 6, text: 'ClearLab Sulfur Body Lotion. Sapu… dan rasa lebih selesa.'},
  {id: 's8', shot: 7, text: 'Malam ni aku tidur lena.'},
];

const END_CARD = {from: SHOT[7] + 75, to: SHOT[7] + 172};
/** Frame mula setiap baris suara/sari kata (diselaraskan dengan panjang suara ElevenLabs) */
const LINE_AT: Record<string, number> = {s1: 4, s2: SHOT[1] + 4, s4: SHOT[3] + 6, s5: SHOT[4] + 6, s6: SHOT[5] + 14, s7: SHOT[6] + 6, s8: SHOT[7] + 4};
const lineAt = (id: string, shot: number) => LINE_AT[id] ?? SHOT[shot] + 8;
const TAIL = SHOT[7] + 178;

const clampI = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const S: React.FC<{name: string; at: number; volume?: number; dur?: number}> = ({name, at, volume = 0.6, dur = 90}) => (
  <Sequence from={at} durationInFrames={dur} layout="none" name={`SFX ${name}`}>
    <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
  </Sequence>
);

const Subtitle: React.FC<{text: string; who?: string; len: number}> = ({text, who, len}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 6, len - 6, len], [0, 1, 1, 0], clampI);
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 380, opacity: o}}>
      <div style={{maxWidth: 860, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 54, lineHeight: 1.2, color: who ? '#FFE08A' : '#FFFFFF', ...TEXT_STROKE}}>
        {who && <div style={{fontSize: 36, color: '#FFB0A0', marginBottom: 6}}>{who}:</div>}
        {text}
      </div>
    </AbsoluteFill>
  );
};

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const a = interpolate(f, [4, 14, 140, 150], [0, 1, 1, 0], clampI);
  const b = interpolate(f, [40, 46, 142, 150], [0, 1, 1, 0], clampI);
  const shake = f > 40 && f < 56 ? Math.sin(f * 3.1) * 8 : 0;
  return (
    <AbsoluteFill style={{alignItems: 'center', paddingTop: 230, fontFamily: FONT, fontWeight: 900, textAlign: 'center'}}>
      <div style={{fontSize: 64, color: '#FFFFFF', opacity: a, maxWidth: 860, lineHeight: 1.15, ...TEXT_STROKE}}>Kalau kau terjaga jam 2:47 pagi…</div>
      <div style={{fontSize: 104, color: '#FF3B30', opacity: b, marginTop: 24, transform: `translateX(${shake}px) scale(${pop(f, 30, 40, 8)})`, ...TEXT_STROKE}}>
        JANGAN GARU.
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{image: string; nama: string; harga: number; hargaAsal: number; cur?: string; cta?: string}> = (p) => {
  const f = useCurrentFrame();
  const len = END_CARD.to - END_CARD.from;
  const o = interpolate(f, [0, 8, len - 6, len], [0, 1, 1, 0], clampI);
  return (
    <AbsoluteFill style={{opacity: o}}>
      <AbsoluteFill style={{background: 'rgba(10,8,24,0.72)'}} />
      <SafeArea>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26, fontFamily: FONT, paddingTop: 60}}>
          <Img src={p.image} style={{width: 560, height: 560, objectFit: 'contain', transform: `scale(${pop(f, 30, 2, 10)}) rotate(${Math.sin(f / 10) * 2}deg)`}} />
          <div style={{fontSize: 52, fontWeight: 900, color: '#fff', textAlign: 'center', ...TEXT_STROKE}}>{p.nama}</div>
          <div style={{transform: `scale(${pop(f, 30, 8, 9)})`}}>
            <Price harga={p.harga} hargaAsal={p.hargaAsal} mataWang={p.cur} compact />
          </div>
          <div style={{marginTop: 10}}>
            <CTA text={p.cta ?? 'Tekan beg kuning 🛒'} />
          </div>
        </div>
      </SafeArea>
    </AbsoluteFill>
  );
};

export const StoryHorror: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (!info || !media) return null;
  const on = media.sfx;

  // kesan kamera
  const inS4 = frame >= SHOT[3] && frame < SHOT[4];
  const shakeAmt = inS4 ? interpolate(frame, [SHOT[3], SHOT[3] + 20, SHOT[4]], [0, 10, 4], clampI) : 0;
  const shake = `translate(${Math.sin(frame * 2.3) * shakeAmt}px, ${Math.cos(frame * 1.7) * shakeAmt}px) scale(${1 + (inS4 ? 0.03 : 0)})`;
  const redPulse = inS4 ? 0.25 + 0.15 * Math.sin(frame / 3) : 0;
  const flash = interpolate(frame, [SHOT[5] + 30, SHOT[5] + 38, SHOT[5] + 58], [0, 0.85, 0], clampI);
  const warm = interpolate(frame, [SHOT[6] + 93, SHOT[7]], [0, 1], clampI);

  // voiceover: satu fail, setiap babak dipotong & diletak pada shot masing-masing
  const segs = media.timing?.segments ?? [];

  return (
    <AbsoluteFill style={{backgroundColor: '#07060F'}}>
      <AbsoluteFill style={{transform: shake}}>
        {media.clip ? (
          <OffthreadVideo src={media.clip} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
        ) : (
          <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', color: '#fff', fontFamily: FONT, fontSize: 44, textAlign: 'center', padding: 80}}>
            Tiada clips/{'<produk>'}-cerita.mp4. Render animasi Blender dulu.
          </AbsoluteFill>
        )}
      </AbsoluteFill>
      {/* vinyet gelap (malam), reda bila suasana jadi hangat */}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 45%, rgba(0,0,0,0.75) 100%)', opacity: 1 - warm * 0.6}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(255,0,0,0) 40%, rgba(255,20,20,0.9) 100%)', opacity: redPulse}} />
      <AbsoluteFill style={{background: '#FFF4D6', opacity: flash}} />

      <Sequence from={0} durationInFrames={150} layout="none"><Hook /></Sequence>
      {STORY_LINES.map((l) => {
        const from = lineAt(l.id, l.shot);
        const next = STORY_LINES.find((x) => x.shot > l.shot);
        const len = (l.id === 's8' ? END_CARD.from : Math.min(next ? lineAt(next.id, next.shot) : Infinity, SHOT[l.shot + 1])) - from - 2;
        return (
          <Sequence key={l.id} from={from} durationInFrames={len} layout="none">
            <Subtitle text={l.text} who={l.who} len={len} />
          </Sequence>
        );
      })}
      <Sequence from={END_CARD.from} durationInFrames={END_CARD.to - END_CARD.from} layout="none">
        <EndCard image={media.image} nama={info.nama} harga={info.harga} hargaAsal={info.hargaAsal} cur={info.mataWang} cta={info.cta} />
      </Sequence>
      <Sequence from={TAIL} layout="none">
        <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: 300}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 70, color: '#FF3B30', opacity: interpolate(frame - TAIL, [4, 10], [0, 1], clampI), ...TEXT_STROKE}}>
            …bilik kau pulak?
          </div>
        </AbsoluteFill>
      </Sequence>

      {/* suara (jika ada audio/<produk>-StoryHorror.mp3 dari npm run voice) */}
      {media.voiceover &&
        segs.map((s) => {
          const line = STORY_LINES.find((l) => l.id === s.id);
          if (!line) return null;
          const at = lineAt(line.id, line.shot);
          return (
            <Sequence key={s.id} from={at} durationInFrames={Math.ceil((s.tamat - s.mula) * fps) + 2} layout="none" name={`VO ${s.id}`}>
              <Audio src={media.voiceover!} startFrom={Math.floor(s.mula * fps)} endAt={Math.ceil(s.tamat * fps)} />
            </Sequence>
          );
        })}

      {/* bunyi */}
      {on && (
        <>
          <Sequence from={0} durationInFrames={SHOT[5] + 20} layout="none" name="drone">
            <Audio src={staticFile('sfx/drone.wav')} loop volume={(f) => interpolate(f, [0, 20, SHOT[5] - 10, SHOT[5] + 20], [0, 0.55, 0.55, 0], clampI)} />
          </Sequence>
          {[0, 40, 80, 120, 160, 200, 240, 280, 320, 360].map((t) => <S key={`t${t}`} name="tick" at={t} volume={t < SHOT[1] ? 0.5 : 0.3} dur={10} />)}
          {[SHOT[2] + 4, SHOT[2] + 30, SHOT[2] + 56, SHOT[2] + 82].map((t) => <S key={`h${t}`} name="heartbeat" at={t} volume={0.8} dur={30} />)}
          {[0, 18, 36, 54, 72, 90].map((x) => SHOT[3] + 10 + x).map((t) => <S key={`hb${t}`} name="heartbeat" at={t} volume={0.9} dur={30} />)}
          <S name="stinger" at={SHOT[3] + 6} volume={0.8} dur={70} />
          <S name="scratch" at={SHOT[3] + 20} volume={0.7} dur={50} />
          <S name="scratch" at={SHOT[4] + 12} volume={0.6} dur={50} />
          {[SHOT[4] + 6, SHOT[4] + 38, SHOT[4] + 66].map((t) => <S key={`sw${t}`} name="switch" at={t} volume={0.4} dur={6} />)}
          <S name="creak" at={SHOT[5] + 12} volume={0.7} dur={45} />
          <S name="switch" at={SHOT[5] + 36} volume={0.6} dur={6} />
          <S name="pop" at={SHOT[6] + 40} volume={0.5} dur={20} />
          <S name="squeal" at={SHOT[6] + 50} volume={0.6} dur={30} />
          <S name="bubbles" at={SHOT[6] + 96} volume={0.7} dur={50} />
          <S name="musicbox" at={SHOT[6] + 150} volume={0.4} dur={150} />
          <S name="ding" at={END_CARD.from + 6} volume={0.5} dur={40} />
          <S name="kaching" at={END_CARD.from + 14} volume={0.5} dur={40} />
          <S name="tailhit" at={TAIL - 6} volume={0.9} dur={40} />
        </>
      )}
      {showSafeZone && <SafeZoneGuide />}
    </AbsoluteFill>
  );
};
