import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {AudioTracks} from './shared/AudioTracks';
import {Background} from './shared/Background';
import {CTA} from './shared/CTA';
import {Price} from './shared/Price';
import {ProductImage} from './shared/ProductImage';
import {SafeArea, SafeZoneGuide} from './shared/SafeArea';
import {fadeInOut, lerp, pop} from './shared/anim';
import {TEXT_STROKE} from './shared/fonts';
import {clamp, makeCalculateMetadata} from './shared/load';
import {COLORS} from './shared/theme';
import type {ProductInfo, TemplateProps} from './shared/types';

/** Lalai 18s. Jika ada voiceover, ikut panjang voiceover (15-20s). */
export const calculateProductShowcase = makeCalculateMetadata('ProductShowcase', (m) =>
  m.voiceoverDuration ? clamp(m.voiceoverDuration + 0.8, 15, 20) : 18,
);

// Garis masa asas (saat) untuk video 18s — diskala ikut panjang sebenar
const BASE = 18;
const SCENES = {hook: [0, 2], product: [2, 6], benefits: [6, 12], price: [12, 15], cta: [15, 18]} as const;

export const ProductShowcase: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const {fps, durationInFrames} = useVideoConfig();
  if (!info || !media) return null;
  const k = durationInFrames / (BASE * fps);
  const at = (s: number) => Math.round(s * fps * k);
  const seq = (key: keyof typeof SCENES) => ({from: at(SCENES[key][0]), durationInFrames: at(SCENES[key][1]) - at(SCENES[key][0])});
  const accent = info.warna ?? COLORS.defaultAccent;

  return (
    <AbsoluteFill style={{backgroundColor: COLORS.dark}}>
      <Background accent={accent} />
      <Sequence {...seq('hook')} name="Hook">
        <Hook text={info.hook ?? `Jangan scroll! ${info.nama} ni viral gila 🔥`} />
      </Sequence>
      <Sequence {...seq('product')} name="Produk zoom">
        <ProductReveal info={info} image={media.image} />
      </Sequence>
      <Sequence {...seq('benefits')} name="3 kelebihan">
        <Benefits info={info} image={media.image} accent={accent} />
      </Sequence>
      <Sequence {...seq('price')} name="Harga">
        <PriceScene info={info} image={media.image} />
      </Sequence>
      <Sequence from={seq('cta').from} name="CTA">
        <CtaScene info={info} image={media.image} />
      </Sequence>
      <AudioTracks media={media} />
      {showSafeZone && <SafeZoneGuide />}
    </AbsoluteFill>
  );
};

const Hook: React.FC<{text: string}> = ({text}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const words = text.split(/\s+/);
  return (
    <SafeArea style={{opacity: fadeInOut(frame, durationInFrames, 1, 6)}}>
      <div style={{fontSize: 118, lineHeight: 1.08, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '0 26px'}}>
        {words.map((w, i) => {
          const s = pop(frame, fps, i * 3, 9);
          return (
            <span key={i} style={{display: 'inline-block', transform: `scale(${s}) rotate(${(1 - s) * -8}deg)`, color: i % 3 === 1 ? COLORS.yellow : 'white', ...TEXT_STROKE}}>
              {w}
            </span>
          );
        })}
      </div>
    </SafeArea>
  );
};

const ProductReveal: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const enter = pop(frame, fps, 0, 12);
  const rotate = (1 - enter) * -25 + Math.sin(frame / 12) * 4;
  const zoom = enter * lerp(frame, [0, durationInFrames], [0.9, 1.1]);
  const nameIn = pop(frame, fps, 14);
  return (
    <SafeArea style={{opacity: fadeInOut(frame, durationInFrames, 1, 8)}}>
      <ProductImage src={image} size={760} scale={zoom} rotate={rotate} />
      <div style={{fontSize: 84, lineHeight: 1.1, transform: `translateY(${(1 - nameIn) * 80}px)`, opacity: nameIn, ...TEXT_STROKE}}>{info.nama}</div>
    </SafeArea>
  );
};

const Benefits: React.FC<{info: ProductInfo; image: string; accent: string}> = ({info, image, accent}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const items = info.kelebihan.slice(0, 3);
  const step = Math.floor((durationInFrames - 20) / items.length);
  return (
    <SafeArea gap={36} style={{opacity: fadeInOut(frame, durationInFrames, 6, 8)}}>
      <ProductImage src={image} size={480} rotate={Math.sin(frame / 15) * 5} scale={pop(frame, fps, 0)} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 28, width: '100%'}}>
        {items.map((t, i) => {
          const s = pop(frame, fps, 8 + i * step, 10);
          return (
            <div
              key={i}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 26,
                textAlign: 'left',
                background: 'rgba(255,255,255,0.96)',
                color: '#111',
                borderRadius: 32,
                padding: '26px 30px',
                fontSize: 54,
                lineHeight: 1.15,
                border: `6px solid ${accent}`,
                boxShadow: '0 10px 0 rgba(0,0,0,0.5)',
                transform: `translateX(${(1 - Math.min(s, 1)) * -900}px) rotate(${(1 - Math.min(s, 1)) * -6}deg)`,
                opacity: Math.min(1, s * 1.5),
              }}
            >
              <span style={{fontSize: 64, flexShrink: 0}}>✅</span>
              <span>{t}</span>
            </div>
          );
        })}
      </div>
    </SafeArea>
  );
};

const PriceScene: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  return (
    <SafeArea gap={50} style={{opacity: fadeInOut(frame, durationInFrames, 4, 6)}}>
      <div style={{fontSize: 72, transform: `scale(${pop(frame, fps, 0)})`, ...TEXT_STROKE}}>Harga hari ni 😱</div>
      <ProductImage src={image} size={460} scale={pop(frame, fps, 4)} rotate={Math.sin(frame / 10) * 4} />
      <Price harga={info.harga} hargaAsal={info.hargaAsal} mataWang={info.mataWang} />
    </SafeArea>
  );
};

const CtaScene: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <SafeArea gap={40}>
      <ProductImage src={image} size={440} scale={pop(frame, fps, 0) * (1 + Math.sin(frame / 8) * 0.03)} />
      <CTA text={info.cta} sub="Stok terhad! ⏰" />
    </SafeArea>
  );
};
