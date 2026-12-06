import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {AudioTracks} from './shared/AudioTracks';
import {Background} from './shared/Background';
import {CTA} from './shared/CTA';
import {Price} from './shared/Price';
import {ProductImage} from './shared/ProductImage';
import {SafeArea, SafeZoneGuide} from './shared/SafeArea';
import {Stars} from './shared/Stars';
import {fadeInOut, lerp, pop} from './shared/anim';
import {TEXT_STROKE} from './shared/fonts';
import {clamp, makeCalculateMetadata} from './shared/load';
import {Sfx} from './shared/Sfx';
import {useScenes} from './shared/timeline';
import {COLORS} from './shared/theme';
import type {ProductInfo, TemplateProps} from './shared/types';

export const calculateProblemSolution = makeCalculateMetadata('ProblemSolution', (m) =>
  m.timing ? clamp(m.timing.jumlah + 0.9, 10, 30) : m.voiceoverDuration ? clamp(m.voiceoverDuration + 0.8, 10, 30) : 18,
);

const BASE = 18;
const FALLBACK = {problem1: 0, problem2: 1.9, problem3: 3.3, solution: 5, proof: 10, cta: 14};

export const ProblemSolution: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const frame = useCurrentFrame();
  const sc = useScenes(FALLBACK, BASE, media?.timing);
  if (!info || !media) return null;
  const accent = info.warna ?? COLORS.defaultAccent;
  const on = media.sfx;
  const pStart = sc.problem1.from;
  const nProblems = Math.min(3, info.masalah?.length || 1);
  const problemDelays = [0, sc.problem2.from - pStart, sc.problem3.from - pStart].slice(0, nProblems);
  // Latar kelabu masa "masalah", berwarna bila produk muncul
  const solved = interpolate(frame, [sc.solution.from - 6, sc.solution.from + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  return (
    <AbsoluteFill style={{backgroundColor: COLORS.dark}}>
      <AbsoluteFill style={{opacity: 1 - solved}}>
        <Background accent={accent} mood="problem" />
      </AbsoluteFill>
      <AbsoluteFill style={{opacity: solved}}>
        <Background accent={accent} />
      </AbsoluteFill>
      <Sequence from={pStart} durationInFrames={sc.solution.from - pStart} name="Masalah">
        <Problem info={info} delays={problemDelays} />
      </Sequence>
      <Sequence from={sc.solution.from} durationInFrames={sc.solution.dur} name="Penyelesaian">
        <Solution info={info} image={media.image} />
      </Sequence>
      <Sequence from={sc.proof.from} durationInFrames={sc.proof.dur} name="Bukti / rating">
        <Proof info={info} />
      </Sequence>
      <Sequence from={sc.cta.from} name="CTA">
        <Closing info={info} image={media.image} />
      </Sequence>

      {problemDelays.map((d, i) => (
        <Sfx key={i} on={on} name="pop" at={pStart + (i === 0 ? 10 : d)} />
      ))}
      <Sfx on={on} name="whoosh" at={sc.solution.from - 4} />
      <Sfx on={on} name="ding" at={sc.solution.from + 10} volume={0.4} />
      <Sfx on={on} name="pop" at={sc.proof.from} volume={0.35} />
      <Sfx on={on} name="kaching" at={sc.cta.from + 24} />
      <Sfx on={on} name="rise" at={sc.cta.from + 26} volume={0.35} />
      <AudioTracks media={media} />
      {showSafeZone && <SafeZoneGuide />}
    </AbsoluteFill>
  );
};

const Problem: React.FC<{info: ProductInfo; delays: number[]}> = ({info, delays}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const items = (info.masalah?.length ? info.masalah : [{teks: 'Ada masalah ni?', emoji: '😩'}]).slice(0, 3);
  const shake = Math.sin(frame * 1.3) * lerp(frame, [0, 12], [10, 0]);
  return (
    <SafeArea gap={44} style={{opacity: fadeInOut(frame, durationInFrames, 1, 8)}}>
      <div style={{fontSize: 96, transform: `translateX(${shake}px) scale(${pop(frame, fps, 0)})`, ...TEXT_STROKE}}>
        Korang pernah <span style={{color: COLORS.red}}>macam ni?</span>
      </div>
      <div style={{display: 'flex', flexDirection: 'column', gap: 34, width: '100%'}}>
        {items.map((m, i) => {
          const s = pop(frame, fps, i === 0 ? 10 : (delays[i] ?? 10 + i * 45), 9);
          const wobble = Math.sin((frame - i * 10) / 5) * 8;
          return (
            <div
              key={i}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 28,
                textAlign: 'left',
                background: 'rgba(0,0,0,0.55)',
                border: '4px solid rgba(255,59,48,0.8)',
                borderRadius: 30,
                padding: '24px 30px',
                transform: `scale(${s})`,
                opacity: Math.min(1, s * 1.5),
              }}
            >
              <span style={{fontSize: 110, transform: `rotate(${wobble}deg)`, flexShrink: 0}}>{m.emoji}</span>
              <span style={{fontSize: 58, lineHeight: 1.15, ...TEXT_STROKE}}>{m.teks}</span>
            </div>
          );
        })}
      </div>
    </SafeArea>
  );
};

const Solution: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const enter = pop(frame, fps, 10, 10);
  const burst = lerp(frame, [8, 30], [0, 1]);
  return (
    <SafeArea gap={34} style={{opacity: fadeInOut(frame, durationInFrames, 4, 8)}}>
      <div style={{fontSize: 88, transform: `scale(${pop(frame, fps, 0)})`, ...TEXT_STROKE}}>
        Ni <span style={{color: COLORS.yellow}}>penyelesaian</span> dia 👇
      </div>
      <div style={{position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div
          style={{
            position: 'absolute',
            width: 700,
            height: 700,
            borderRadius: '50%',
            background: `radial-gradient(circle, ${COLORS.yellow}aa 0%, transparent 65%)`,
            transform: `scale(${burst * 1.2})`,
            opacity: 1 - burst * 0.4,
          }}
        />
        <ProductImage src={image} size={640} scale={enter} rotate={(1 - enter) * 30 + Math.sin(frame / 14) * 3} />
      </div>
      <div style={{fontSize: 76, lineHeight: 1.1, opacity: pop(frame, fps, 22), ...TEXT_STROKE}}>{info.nama}</div>
      <div
        style={{
          fontSize: 52,
          lineHeight: 1.2,
          background: COLORS.green,
          color: '#06210f',
          padding: '18px 30px',
          borderRadius: 26,
          transform: `scale(${pop(frame, fps, 34)})`,
        }}
      >
        ✨ {info.penyelesaian ?? info.kelebihan[0]}
      </div>
    </SafeArea>
  );
};

const Proof: React.FC<{info: ProductInfo}> = ({info}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const progress = lerp(frame, [8, 40], [0, 1]);
  const ratingShown = (info.rating * progress).toFixed(1);
  const reviews = info.jumlahUlasan ? Math.round(info.jumlahUlasan * progress).toLocaleString('en-MY') : null;
  return (
    <SafeArea gap={40} style={{opacity: fadeInOut(frame, durationInFrames, 4, 8)}}>
      <div style={{fontSize: 80, transform: `scale(${pop(frame, fps, 0)})`, ...TEXT_STROKE}}>Bukan cakap kosong 💯</div>
      <div style={{fontSize: 220, lineHeight: 1, color: COLORS.yellow, ...TEXT_STROKE}}>{ratingShown}</div>
      <Stars rating={info.rating} progress={progress} size={120} />
      {reviews && <div style={{fontSize: 54, ...TEXT_STROKE}}>daripada {reviews} ulasan</div>}
      {info.terjual && (
        <div style={{fontSize: 58, background: COLORS.red, padding: '14px 32px', borderRadius: 999, transform: `scale(${pop(frame, fps, 30)})`}}>
          🔥 {info.terjual} terjual
        </div>
      )}
      {info.testimoni && (
        <div
          style={{
            fontSize: 46,
            lineHeight: 1.25,
            background: 'rgba(255,255,255,0.95)',
            color: '#111',
            padding: '26px 34px',
            borderRadius: 30,
            fontStyle: 'italic',
            opacity: pop(frame, fps, 45),
            transform: `translateY(${(1 - pop(frame, fps, 45)) * 60}px)`,
          }}
        >
          “{info.testimoni}”
        </div>
      )}
    </SafeArea>
  );
};

const Closing: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <SafeArea gap={30}>
      <ProductImage src={image} size={360} scale={pop(frame, fps, 0)} rotate={Math.sin(frame / 10) * 4} />
      <Price harga={info.harga} hargaAsal={info.hargaAsal} mataWang={info.mataWang} compact />
      {/* Ruang tetap supaya susun atur tak melompat bila CTA muncul */}
      <div style={{height: 400, display: 'flex', alignItems: 'flex-start'}}>
        <Sequence from={30} layout="none">
          <CTA text={info.cta} />
        </Sequence>
      </div>
    </SafeArea>
  );
};
