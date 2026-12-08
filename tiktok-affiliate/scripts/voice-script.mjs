// Skrip voiceover lalai untuk setiap template, dibina dari info.json.
// Boleh ganti terus dalam info.json: "skrip": { "ProductShowcase": { "hook": "...", ... } }
// Setiap "id" ialah babak dalam template, jadi animasi ikut masa suara.
export const TEMPLATES = ['ProductShowcase', 'ProblemSolution', 'ClipOverlay'];
/** Tidak dijana bila tiada nama template diberi: npm run voice -- <produk> StoryHorror */
export const EXTRA_TEMPLATES = ['StoryHorror', 'Story2D'];

/** 19.79 -> "19 ringgit 79 sen" supaya TTS sebut dengan betul */
export const sayPrice = (n) => {
  const rm = Math.floor(n);
  const sen = Math.round((n - rm) * 100);
  return sen ? `${rm} ringgit ${sen} sen` : `${rm} ringgit`;
};

// Buang emoji & simbol yang TTS tak boleh sebut
const clean = (s) =>
  String(s ?? '')
    .replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}]/gu, '')
    .replace(/&/g, 'dan')
    .replace(/\s+/g, ' ')
    .trim();

/** Tukar harga & singkatan supaya disebut betul: "RM19.79" -> "19 ringgit 79 sen", "1.6K+" -> "1600 lebih" */
const speakify = (s) =>
  s
    .replace(/RM\s?(\d+(?:\.\d+)?)/gi, (_, n) => sayPrice(parseFloat(n)))
    .replace(/(\d+(?:\.\d+)?)\s?[kK]\+?/g, (_, n) => `${Math.round(parseFloat(n) * 1000)} lebih`)
    .replace(/(\d)\+/g, '$1 lebih');

const sentence = (s) => {
  const c = clean(s);
  return /[.!?]$/.test(c) ? c : `${c}.`;
};

export const buildScript = (template, info) => {
  const k = info.kelebihan ?? [];
  const cta = info.ctaSuara ?? 'Tekan beg kuning sekarang, sebelum stok habis!';
  const harga = `Harga asal ${sayPrice(info.hargaAsal)}, sekarang cuma ${sayPrice(info.harga)} je!`;
  let segs;
  if (template === 'ProductShowcase') {
    segs = [
      {id: 'hook', text: info.hook ?? `Jangan scroll! ${info.nama} ni tengah viral!`},
      {id: 'product', text: `Ni dia, ${info.nama}.`},
      {id: 'benefit1', text: k[0]},
      {id: 'benefit2', text: k[1]},
      {id: 'benefit3', text: k[2]},
      {id: 'price', text: harga},
      {id: 'cta', text: cta},
    ];
  } else if (template === 'ProblemSolution') {
    const m = info.masalah?.length ? info.masalah : [{teks: 'Ada masalah ni?'}];
    segs = [
      ...m.slice(0, 3).map((x, i) => ({id: `problem${i + 1}`, text: i === 0 ? `Korang pernah tak? ${x.teks}` : x.teks})),
      {id: 'solution', text: `Ni penyelesaian dia. ${info.nama}. ${info.penyelesaian ?? k[0] ?? ''}`},
      {
        id: 'proof',
        text: [
          `Rating ${String(info.rating).replace('.', ' perpuluhan ')} bintang`,
          info.terjual ? `dan dah ${info.terjual} terjual` : '',
        ].join(' '),
      },
      {id: 'cta', text: `Sekarang cuma ${sayPrice(info.harga)}. ${cta}`},
    ];
  } else if (template === 'StoryHorror') {
    // Sama dengan STORY_LINES dalam templates/StoryHorror.tsx (s3 senyap).
    // [tag] = arahan emosi untuk ElevenLabs v3 (dibuang automatik untuk model lain).
    const model = info.modelSuaraCerita ?? 'eleven_v3';
    segs = [
      {id: 's1', watak: 'Aina', text: '[whispers] Jam dua empat puluh tujuh pagi... [pause] Setiap malam... benda yang sama.'},
      {id: 's2', watak: 'Aina', text: '[nervously] Mula-mula... rasa macam ada benda... merayap atas kulit.'},
      {id: 's4', watak: 'Aina', text: '[scared] Makin aku garu... [shaky breath] makin dia suka!'},
      {id: 's5', watak: 'Aina', text: '[exhausted] Dah tiga minggu... aku tak tidur betul-betul.'},
      {id: 's6', watak: 'Sofea', text: '[annoyed] Kau ni kenapa garu macam kena rasuk?! [sighs] Nah, sapu ni.'},
      {id: 's7', watak: 'Aina', text: `[relieved] ${info.nama}. Sapu... dan rasa lebih selesa.`},
      {id: 's8', watak: 'Aina', text: '[calm] Malam ni aku tidur lena. [whispers] Tekan beg kuning... sebelum dia jumpa bilik kau.'},
    ].map((x) => ({...x, model}));
  } else if (template === 'Story2D') {
    // Cerita "Kamera 2:47" (found-footage + twist). Sama dengan LINES dalam templates/story2d/Story2D.tsx
    const model = info.modelSuaraCerita ?? 'eleven_v3';
    segs = [
      {id: 'k1', watak: 'Aina', text: '[whispers] Setiap pagi... badan aku penuh kesan garu. [pause] Jadi malam tadi... aku pasang kamera.'},
      {id: 'k2', watak: 'Aina', text: '[nervously] Jam dua empat puluh tujuh pagi... selimut aku... bergerak sendiri.'},
      {id: 'k3', watak: 'Aina', text: '[terrified whisper] Ada benda... keluar dari bawah selimut aku.'},
      {id: 'k4', watak: 'Aina', text: '[panicked] Dia garu aku... dan aku langsung tak sedar!'},
      {id: 'k5', watak: 'Sofea', text: '[screams] Weh! [laughs] Tu bukan hantu la... tu kulit kering kau! Sebab tu kau gatal.'},
      {id: 'k6', watak: 'Sofea', text: `[confident] Nah. Sapu ${info.nama} ni sebelum tidur. Lembap, tak melekit.`},
      {id: 'k7', watak: 'Aina', text: '[amused] Malam kedua... dia datang lagi. [giggles] Tapi kali ni... dia tergelincir!'},
      {id: 'k8', watak: 'Aina', text: '[relieved] Akhirnya... aku tidur lena sampai pagi.'},
      {id: 'k9', watak: 'Aina', text: '[whispers] Tapi semalam... kamera bilik Sofea pulak... rakam sesuatu.'},
      {id: 'k10', watak: 'Sofea', text: '[excited] Tekan beg kuning sekarang, sebelum dia datang bilik korang!'},
    ].map((x) => ({...x, model}));
  } else {
    segs = [
      {id: 'caption', text: info.caption ?? `${info.nama}. ${k.join('. ')}. ${harga}`},
      {id: 'cta', text: cta},
    ];
  }
  const custom = info.skrip?.[template] ?? {};
  return segs
    .map((s) => ({...s, text: custom[s.id] ?? s.text}))
    .filter((s) => clean(s.text))
    .map((s) => ({...s, text: sentence(speakify(clean(s.text)))}));
};
