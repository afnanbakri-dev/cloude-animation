import React from 'react';
import {AbsoluteFill, Img, Loop, OffthreadVideo, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {AudioTracks} from './shared/AudioTracks';
import {Background} from './shared/Background';
import {CTA} from './shared/CTA';
import {Price} from './shared/Price';
import {ProductImage} from './shared/ProductImage';
import {SafeArea, SafeZoneGuide} from './shared/SafeArea';
import {lerp, pop} from './shared/anim';
import {FONT, TEXT_STROKE} from './shared/fonts';
import {clamp, makeCalculateMetadata} from './shared/load';
import {Sfx} from './shared/Sfx';
import {COLORS, SAFE, formatPrice} from './shared/theme';
import type {ProductInfo, ResolvedMedia, TemplateProps} from './shared/types';

const CTA_SECONDS = 3.5;

/** Panjang = panjang klip (atau voiceover jika lebih panjang). Tiada klip & voiceover = 15s. */
export const calculateClipOverlay = makeCalculateMetadata('ClipOverlay', (m) => {
  const vo = m.timing ? m.timing.jumlah + 0.9 : m.voiceoverDuration ? m.voiceoverDuration + 0.8 : 0;
  const clip = m.clipDuration ?? 0;
  const len = Math.max(vo, clip);
  return len > 0 ? clamp(len, 6, 60) : 15;
});

export const ClipOverlay: React.FC<TemplateProps> = ({info, media, showSafeZone}) => {
  const {fps, durationInFrames} = useVideoConfig();
  if (!info || !media) return null;
  // CTA bermula bila suara sebut ayat CTA (jika ada timing), jika tidak 3.5s terakhir
  const ctaSeg = media.timing?.segments.find((x) => x.id === 'cta');
  const ctaFrom = ctaSeg ? Math.round(ctaSeg.mula * fps) - 3 : durationInFrames - Math.round(CTA_SECONDS * fps);
  const voiceWords = media.timing?.words.filter((w) => !ctaSeg || w.mula < ctaSeg.mula - 0.05);
  const on = media.sfx;

  return (
    <AbsoluteFill style={{backgroundColor: COLORS.dark}}>
      <ClipBackground media={media} info={info} />
      {/* Gelapkan bahagian bawah sikit supaya caption jelas */}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.25) 0%, transparent 25%, transparent 50%, rgba(0,0,0,0.45) 100%)'}} />
      <Sequence from={Math.round(0.5 * fps)} durationInFrames={ctaFrom - Math.round(0.5 * fps)} name="Label produk">
        <ProductChip info={info} image={media.image} />
      </Sequence>
      <Sequence durationInFrames={ctaFrom} name="Caption">
        <Captions info={info} voiceWords={voiceWords} />
      </Sequence>
      <Sequence from={ctaFrom} name="CTA">
        <ClosingCta info={info} image={media.image} />
      </Sequence>
      <Sfx on={on} name="whoosh" at={Math.round(0.5 * fps) - 4} volume={0.35} />
      <Sfx on={on} name="rise" at={ctaFrom - 6} volume={0.4} />
      <Sfx on={on} name="kaching" at={ctaFrom + 24} />
      <AudioTracks media={media} />
      {showSafeZone && <SafeZoneGuide />}
    </AbsoluteFill>
  );
};

const ClipBackground: React.FC<{media: ResolvedMedia; info: ProductInfo}> = ({media, info}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  if (media.clip && media.clipDuration) {
    const volume = info.klipBunyi ?? (media.voiceover ? 0 : 1);
    const clipFrames = Math.floor(media.clipDuration * fps);
    const video = <OffthreadVideo src={media.clip} volume={volume} style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
    return clipFrames < durationInFrames ? <Loop durationInFrames={clipFrames}>{video}</Loop> : <AbsoluteFill>{video}</AbsoluteFill>;
  }
  // Placeholder bila tiada klip: gambar produk "Ken Burns" atas latar kabur
  const zoom = lerp(frame, [0, durationInFrames], [1, 1.25]);
  return (
    <AbsoluteFill>
      <Background accent={info.warna ?? COLORS.defaultAccent} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 300}}>
        <ProductImage src={media.image} size={900} scale={zoom} rotate={Math.sin(frame / 30) * 3} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const ProductChip: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = pop(frame, fps, 0, 12);
  return (
    <div
      style={{
        position: 'absolute',
        top: SAFE.top,
        left: SAFE.left,
        maxWidth: 620,
        display: 'flex',
        alignItems: 'center',
        gap: 18,
        background: 'rgba(255,255,255,0.95)',
        borderRadius: 26,
        padding: '14px 26px 14px 14px',
        fontFamily: FONT,
        color: '#111',
        transform: `translateX(${(1 - s) * -700}px)`,
        boxShadow: '0 8px 0 rgba(0,0,0,0.35)',
      }}
    >
      <div style={{width: 96, height: 96, borderRadius: 18, background: '#f2f2f2', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
        <Img src={image} style={{maxWidth: 86, maxHeight: 86, objectFit: 'contain'}} />
      </div>
      <div style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 0}}>
        <div style={{fontSize: 34, lineHeight: 1.1, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis'}}>{info.nama}</div>
        <div style={{fontSize: 38, color: info.warna ?? COLORS.defaultAccent}}>{formatPrice(info.harga, info.mataWang)} 🛒</div>
      </div>
    </div>
  );
};

type Word = {text: string; start: number; end: number};

/** Bina masa setiap perkataan: guna captionMasa jika ada, jika tidak bahagi sama rata */
const buildWords = (info: ProductInfo, totalSec: number, voiceWords?: {perkataan: string; mula: number; tamat: number}[]): Word[] => {
  if (voiceWords?.length) {
    // Teks ikut suara; perkataan dipapar sehingga perkataan seterusnya bermula
    return voiceWords.map((w) => ({text: w.perkataan, start: w.mula, end: w.tamat}));
  }
  if (info.captionMasa?.length) {
    return info.captionMasa.map((w) => ({text: w.perkataan, start: w.mula, end: w.tamat}));
  }
  const text =
    info.caption ??
    `${info.nama}! ${info.kelebihan.slice(0, 3).join('. ')}. Sekarang cuma ${formatPrice(info.harga, info.mataWang)} je!`;
  const tokens = text.split(/\s+/).filter(Boolean);
  const startSec = 0.3;
  const per = Math.max(0.2, (totalSec - startSec - 0.3) / tokens.length);
  return tokens.map((t, i) => ({text: t, start: startSec + i * per, end: startSec + (i + 1) * per}));
};

/** Kumpul perkataan jadi "halaman" pendek (maks 4 perkataan / ~22 aksara, putus selepas tanda baca) */
const toPages = (words: Word[]) => {
  const pages: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    const len = cur.reduce((n, x) => n + x.text.length + 1, 0);
    // Jeda > 0.25s dalam suara = hujung ayat, mulakan halaman baru
    const pause = cur.length > 0 && w.start - cur[cur.length - 1].end > 0.25;
    if (cur.length && (pause || cur.length >= 4 || len + w.text.length > 22)) {
      pages.push(cur);
      cur = [];
    }
    cur.push(w);
    if (/[.!?,]$/.test(w.text)) {
      pages.push(cur);
      cur = [];
    }
  }
  if (cur.length) pages.push(cur);
  return pages;
};

const Captions: React.FC<{info: ProductInfo; voiceWords?: {perkataan: string; mula: number; tamat: number}[]}> = ({info, voiceWords}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const pages = React.useMemo(() => toPages(buildWords(info, durationInFrames / fps, voiceWords)), [info, durationInFrames, fps, voiceWords]);
  const pageIdx = pages.findIndex((p, i) => t < (pages[i + 1]?.[0].start ?? Infinity));
  const page = pages[pageIdx];
  if (!page || t < page[0].start) return null;
  const pageIn = pop(frame - Math.round(page[0].start * fps), fps, 0, 14);

  return (
    <div
      style={{
        // Caption di bahagian bawah kawasan selamat (bukan dalam 250px bawah / 150px kanan)
        position: 'absolute',
        bottom: SAFE.bottom + 120,
        left: SAFE.left,
        right: SAFE.right,
        display: 'flex',
        flexDirection: 'row',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignItems: 'center',
        gap: '6px 18px',
        fontFamily: FONT,
        fontSize: 92,
        lineHeight: 1.2,
        textTransform: 'uppercase',
        transform: `scale(${0.85 + pageIn * 0.15})`,
      }}
    >
      {page.map((w, i) => {
        const active = t >= w.start && t < (page[i + 1]?.start ?? w.end + 0.4);
        const done = !active && t >= w.start;
        const s = active ? pop(frame - Math.round(w.start * fps), fps, 0, 10) : 0;
        return (
          <span
            key={i}
            style={{
              display: 'inline-block',
              padding: '0 14px',
              borderRadius: 18,
              color: active ? '#111' : done ? COLORS.yellow : 'white',
              background: active ? COLORS.yellow : 'transparent',
              transform: `scale(${active ? 1 + s * 0.12 : 1}) rotate(${active ? -2 : 0}deg)`,
              ...(active ? {boxShadow: '0 8px 0 #000'} : TEXT_STROKE),
            }}
          >
            {w.text}
          </span>
        );
      })}
    </div>
  );
};

const ClosingCta: React.FC<{info: ProductInfo; image: string}> = ({info, image}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <>
      <AbsoluteFill style={{background: 'rgba(0,0,0,0.78)', opacity: lerp(frame, [0, 10], [0, 1])}} />
      <SafeArea gap={30}>
        <ProductImage src={image} size={380} scale={pop(frame, fps, 0)} rotate={Math.sin(frame / 10) * 4} />
        <Price harga={info.harga} hargaAsal={info.hargaAsal} mataWang={info.mataWang} compact />
        <CTA text={info.cta} />
      </SafeArea>
    </>
  );
};
