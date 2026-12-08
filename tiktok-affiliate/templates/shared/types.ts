/** Isi products/<folder>/info.json */
export type ProductInfo = {
  nama: string;
  harga: number;
  hargaAsal: number;
  /** Tepat 3 kelebihan utama */
  kelebihan: string[];
  /** 0 - 5 */
  rating: number;
  /** Nama fail gambar dalam folder produk, cth "produk.png" */
  gambar: string;

  // ---- Pilihan (ada nilai lalai) ----
  mataWang?: string;
  jumlahUlasan?: number;
  terjual?: string;
  /** Teks hook 0-2s (ProductShowcase) */
  hook?: string;
  /** ProblemSolution: senarai masalah */
  masalah?: {teks: string; emoji: string}[];
  /** ProblemSolution: ayat penyelesaian */
  penyelesaian?: string;
  /** ProblemSolution: petikan ulasan pembeli */
  testimoni?: string;
  /** ClipOverlay: teks caption (perkataan di-highlight satu-satu) */
  caption?: string;
  /** ClipOverlay: masa setiap perkataan (saat) jika mahu ikut voiceover tepat */
  captionMasa?: {perkataan: string; mula: number; tamat: number}[];
  /** ClipOverlay: laluan klip, cth "clips/botol.mp4" */
  klip?: string;
  /** StoryHorror: animasi cerita dari Blender. Lalai "clips/<folder-produk>-cerita.mp4" */
  klipCerita?: string;
  /** Bunyi asal klip (0-1). Lalai 0 jika ada voiceover, 1 jika tiada */
  klipBunyi?: number;
  /** Voiceover: satu fail untuk semua template, atau ikut nama template */
  voiceover?: string | Partial<Record<TemplateName, string>>;
  /** Muzik latar, cth "audio/muzik.mp3" */
  muzik?: string;
  /** Teks CTA. Lalai "Tekan beg kuning 🛒" */
  cta?: string;
  /** Suara TTS untuk `npm run voice` (lalai ms-MY-YasminNeural, atau ms-MY-OsmanNeural) */
  suara?: string;
  /** Ganti ayat voiceover ikut babak, cth {"ProductShowcase": {"hook": "..."}} */
  skrip?: Partial<Record<TemplateName, Record<string, string>>>;
  /** Kesan bunyi (whoosh, pop, ka-ching). Lalai true */
  sfx?: boolean;
  /** Warna utama (hex) */
  warna?: string;
};

export type TemplateName = 'ProductShowcase' | 'ProblemSolution' | 'ClipOverlay' | 'StoryHorror' | 'Story2D';

export type VoiceTiming = {
  segments: {id: string; mula: number; tamat: number}[];
  words: {perkataan: string; mula: number; tamat: number}[];
  jumlah: number;
};

export type ResolvedMedia = {
  image: string;
  clip: string | null;
  clipDuration: number | null;
  voiceover: string | null;
  voiceoverDuration: number | null;
  music: string | null;
  /** Masa babak & perkataan dari `npm run voice` (audio/<produk>-<Template>.timing.json) */
  timing: VoiceTiming | null;
  sfx: boolean;
};

export type TemplateProps = {
  /** Nama folder dalam /products */
  product: string;
  /** Tunjuk kawasan yang dilindungi UI TikTok (untuk semakan sahaja) */
  showSafeZone?: boolean;
  /** Diisi automatik oleh calculateMetadata — jangan isi sendiri */
  info?: ProductInfo;
  media?: ResolvedMedia;
};
