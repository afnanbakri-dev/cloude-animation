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
import {Sfx} from './shared/Sfx';
import {useScenes} from './shared/timeline';
import {COLORS} from './shared/theme';
import type {ProductInfo, TemplateProps} from './shared/types';

/** Lalai 18s. Dengan voiceover: ikut panjang suara (+0.9s). */
export const calculateProductShowcase = makeCalculateMetadata('ProductShowcase', (m) =>
  m.timing ? clamp(m.timing.jumlah + 0.9, 10, 30) : m.voiceoverDuration ? clamp(m.voiceoverDuration + 0.8, 10, 30) : 18,
);

// Masa mula lalai (saat) untuk video 18s — diganti masa suara jika ada
const BASE = 18;
const FALLBACK = {hook: 0, product: 2, benefit1: 6, benefit2: 8, benefit3: 10, price: 12, cta: 15};

export const ProductShowcase: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const sc = useScenes(FALLBACK, BASE, media?.timing);
  if (!info || !media) return null;
  const accent = info.warna ?? COLORS.defaultAccent;
  const on = media.sfx;
  const bStart = sc.benefit1.from;
  const benefitDelays = [0, sc.benefit2.from - bStart, sc.benefit3.from - bStart];

  return (
    <AbsoluteFill style={{backgroundColor: COLORS.dark}}>
      <Background accent={accent} />
      <Sequence from={sc.hook.from} durationInFrames={sc.hook.dur} name="Hook">
        <Hook text={info.hook ?? `Jangan scroll! ${info.nama} ni viral gila 🔥`} />
      </Sequence>
      <Sequence from={sc.product.from} durationInFrames={sc.product.dur} name="Produk zoom">
        <ProductReveal info={info} image={media.image} />
      </Sequence>
      <Sequence from={bStart} durationInFrames={sc.price.from - bStart} name="3 kelebihan">
        <Benefits info={info} image={media.image} accent={accent} delays={benefitDelays} />
      </Sequence>
      <Sequence from={sc.price.from} durationInFrames={sc.price.dur} name="Harga">
        <PriceScene info={info} image={media.image} />
      </Sequence>
      <Sequence from={sc.cta.from} name="CTA">
        <CtaScene info={info} image={media.image} />
      </Sequence>

      <Sfx on={on} name="pop" at={sc.hook.from} volume={0.35} />
      <Sfx on={on} name="whoosh" at={sc.product.from - 4} />
      {benefitDelays.map((d, i) => (
        <Sfx key={i} on={on} name="pop" at={bStart + 8 + d} />
      ))}
      <Sfx on={on} name="whoosh" at={sc.price.from - 4} volume={0.4} />
      <Sfx on={on} name="kaching" at={sc.price.from + 24} />
      <Sfx on={on} name="rise" at={sc.cta.from - 6} volume={0.4} />
      <Sfx on={on} name="ding" at={sc.cta.from + 6} volume={0.45} />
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

const Benefits: React.FC<{info: ProductInfo; image: string; accent: string; delays: number[]}> = ({info, image, accent, delays}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const items = info.kelebihan.slice(0, 3);
  return (
    <SafeArea gap={36} style={{opacity: fadeInOut(frame, durationInFrames, 6, 8)}}>
      <ProductImage src={image} size={480} rotate={Math.sin(frame / 15) * 5} scale={pop(frame, fps, 0)} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 28, width: '100%'}}>
        {items.map((t, i) => {
          const s = pop(frame, fps, 8 + (delays[i] ?? i * 60), 10);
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
