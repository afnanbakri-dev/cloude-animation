import {CalculateMetadataFunction, staticFile} from 'remotion';
import {getAudioDurationInSeconds, getVideoMetadata} from '@remotion/media-utils';
import {FPS} from './theme';
import type {ProductInfo, ResolvedMedia, TemplateName, TemplateProps, VoiceTiming} from './types';

type MediaList = {clips: string[]; audio: string[]};

const fetchJson = async <T,>(path: string): Promise<T> => {
  const res = await fetch(staticFile(path));
  if (!res.ok) {
    throw new Error(
      `Tak jumpa ${path}. Pastikan folder produk betul dan jalankan "npm run sync" (studio/render buat ini automatik).`,
    );
  }
  return res.json();
};

const validate = (info: ProductInfo, folder: string) => {
  const errs: string[] = [];
  if (!info.nama) errs.push('nama');
  if (typeof info.harga !== 'number') errs.push('harga (nombor)');
  if (typeof info.hargaAsal !== 'number') errs.push('hargaAsal (nombor)');
  if (!Array.isArray(info.kelebihan) || info.kelebihan.length < 1) errs.push('kelebihan (senarai 3 teks)');
  if (typeof info.rating !== 'number') errs.push('rating (nombor 0-5)');
  if (!info.gambar) errs.push('gambar (nama fail gambar)');
  if (errs.length) throw new Error(`products/${folder}/info.json tiada/salah medan: ${errs.join(', ')}`);
};

/** Fail media hanya digunakan jika betul-betul wujud; jika tidak, template guna senyap/placeholder */
const pick = (path: string | undefined, available: string[], quiet = false) => {
  if (!path) return null;
  const clean = path.replace(/^\.?\//, '');
  if (!available.includes(clean)) {
    if (!quiet) console.warn(`[tiktok-affiliate] Fail "${clean}" tiada — diabaikan (placeholder/senyap).`);
    return null;
  }
  return staticFile(clean);
};

export const makeCalculateMetadata = (
  template: TemplateName,
  durationFor: (m: ResolvedMedia, info: ProductInfo) => number,
): CalculateMetadataFunction<TemplateProps> => {
  return async ({props}) => {
    const folder = props.product;
    const info = await fetchJson<ProductInfo>(`products/${folder}/info.json`);
    validate(info, folder);
    const list: MediaList = await fetchJson<MediaList>('media.json').catch((): MediaList => ({clips: [], audio: []}));

    // Voiceover: laluan dalam info.json, atau ikut nama dari `npm run voice`: audio/<produk>-<Template>.mp3
    const auto = `audio/${folder}-${template}`;
    const vo = (typeof info.voiceover === 'string' ? info.voiceover : info.voiceover?.[template]) ?? `${auto}.mp3`;
    const clip =
      template === 'ClipOverlay'
        ? pick(info.klip, list.clips)
        : template === 'StoryHorror'
          ? pick(info.klipCerita ?? `clips/${folder}-cerita.mp4`, list.clips)
          : null;
    const voiceover = pick(vo, list.audio, !info.voiceover);
    const music = pick(info.muzik, list.audio);
    const timingPath = vo.replace(/\.[a-z0-9]+$/i, '.timing.json');
    const timing =
      voiceover && list.audio.includes(timingPath) ? await fetchJson<VoiceTiming>(timingPath).catch(() => null) : null;

    const media: ResolvedMedia = {
      image: staticFile(`products/${folder}/${info.gambar}`),
      clip,
      clipDuration: clip ? (await getVideoMetadata(clip)).durationInSeconds : null,
      voiceover,
      voiceoverDuration: voiceover ? await getAudioDurationInSeconds(voiceover) : null,
      music,
      timing,
      sfx: info.sfx !== false,
    };

    const seconds = durationFor(media, info);
    return {
      durationInFrames: Math.round(seconds * FPS),
      props: {...props, info, media},
    };
  };
};

export const clamp = (v: number, min: number, max: number) => Math.min(max, Math.max(min, v));
