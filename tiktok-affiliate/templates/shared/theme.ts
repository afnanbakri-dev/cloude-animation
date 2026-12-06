export const WIDTH = 1080;
export const HEIGHT = 1920;
export const FPS = 30;

/** Kawasan selamat: jauh dari UI TikTok (bawah 250px, kanan 150px) */
export const SAFE = {
  top: 160,
  left: 60,
  right: 150,
  bottom: 250,
};
export const SAFE_W = WIDTH - SAFE.left - SAFE.right; // 870
export const SAFE_H = HEIGHT - SAFE.top - SAFE.bottom; // 1510

export const COLORS = {
  yellow: '#FFD60A',
  dark: '#0B0B12',
  white: '#FFFFFF',
  red: '#FF3B30',
  green: '#34C759',
  defaultAccent: '#FF2D55',
};

export const formatPrice = (n: number, cur = 'RM') =>
  `${cur}${n.toLocaleString('en-MY', {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;

export const discountPct = (harga: number, asal: number) =>
  asal > harga ? Math.round(((asal - harga) / asal) * 100) : 0;
