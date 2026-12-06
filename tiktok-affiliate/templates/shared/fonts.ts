import {loadFont as loadMontserrat} from '@remotion/google-fonts/Montserrat';
import {loadFont as loadEmoji} from '@remotion/google-fonts/NotoColorEmoji';

const montserrat = loadMontserrat('normal', {weights: ['800', '900'], subsets: ['latin']});
const emoji = loadEmoji('normal', {subsets: ['emoji']});

/** Font tebal & mudah dibaca + emoji berwarna */
export const FONT = `${montserrat.fontFamily}, ${emoji.fontFamily}, sans-serif`;

/** Garis luar hitam supaya teks jelas atas apa-apa latar */
export const TEXT_STROKE = {
  WebkitTextStroke: '0px',
  textShadow:
    '0 6px 0 rgba(0,0,0,0.35), 0 0 24px rgba(0,0,0,0.45), 3px 3px 0 #000, -3px 3px 0 #000, 3px -3px 0 #000, -3px -3px 0 #000',
} as const;
