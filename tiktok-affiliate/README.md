# TikTok Affiliate — Template Video Remotion

Video menegak **9:16 (1080×1920, 30fps)** untuk TikTok affiliate. Semua template baca data dari
`products/<produk>/info.json`, jadi untuk video baru anda cuma **tambah folder produk**, tak perlu edit kod.

## Struktur folder

```
tiktok-affiliate/
├── products/            # satu folder setiap produk
│   └── contoh-botol-air/
│       ├── info.json    # data produk
│       └── produk.png   # gambar produk (PNG latar telus paling cantik)
├── templates/           # komposisi Remotion (kod)
│   ├── ProductShowcase.tsx
│   ├── ProblemSolution.tsx
│   ├── ClipOverlay.tsx
│   └── shared/          # komponen dikongsi: harga, CTA, bintang, font, kawasan selamat
├── clips/               # klip video AI yang anda jana (MP4)
├── audio/               # voiceover & muzik (MP3/WAV)
├── sfx/                 # kesan bunyi: whoosh, pop, ka-ching, ding, rise (dijana sendiri, bebas guna)
├── output/              # MP4 siap
└── scripts/             # skrip sync & render
```

> `clips/`, `audio/` dan `output/` tidak dimasukkan ke git (fail besar). Folder `public/` dijana automatik
> dari `products/`, `clips/` dan `audio/` setiap kali anda buka Studio atau render. Jangan edit `public/`.

## Mula guna (sekali sahaja)

Perlu [Node.js](https://nodejs.org) 18 atau lebih baru.

```bash
cd tiktok-affiliate
npm install
```

## Jana voiceover (suara Bahasa Melayu)

```bash
npm run voice -- contoh-botol-air                  # ketiga-tiga template
npm run voice -- contoh-botol-air ProductShowcase  # satu template
```

Enjin suara:

- **ElevenLabs** (lebih natural): salin `.env.example` jadi `.env` dan isi `ELEVENLABS_API_KEY=...`.
  Tukar suara dengan `"suaraElevenLabs": "<voice ID>"` dalam info.json. Fail `.env` tidak masuk git.
- **Microsoft Edge TTS** (percuma, tanpa kunci): digunakan bila tiada kunci ElevenLabs.

Skrip ini simpan:

- `audio/<produk>-<Template>.mp3`: voiceover
- `audio/<produk>-<Template>.timing.json`: masa setiap ayat & perkataan

Bila fail ni ada, template **ikut masa suara**: setiap babak (hook, kelebihan, harga, CTA) muncul tepat
bila ayatnya disebut, panjang video ikut panjang suara, dan caption ClipOverlay highlight perkataan ikut sebutan.

Skrip suara dibina automatik dari `info.json` (lihat `scripts/voice-script.mjs`). Untuk tukar ayat:

```json
"suara": "ms-MY-OsmanNeural",
"skrip": {
  "ProductShowcase": { "hook": "Gatal waktu malam? Ni rahsia saya!", "cta": "Tekan beg kuning cepat!" }
}
```

Suara: `ms-MY-YasminNeural` (perempuan, lalai) atau `ms-MY-OsmanNeural` (lelaki).
ID babak: ProductShowcase `hook, product, benefit1, benefit2, benefit3, price, cta`;
ProblemSolution `problem1, problem2, problem3, solution, proof, cta`; ClipOverlay `caption, cta`.

Nak guna suara sendiri? Letak MP3 sebagai `audio/<produk>-<Template>.mp3` (tanpa timing, template guna masa lalai).

## Kesan bunyi (SFX)

Semua template ada SFX automatik: pop bila teks/kelebihan muncul, whoosh bila tukar babak,
ka-ching bila harga baru keluar, rise + ding pada CTA. Matikan dengan `"sfx": false` dalam info.json.

## Render video

```bash
# Satu template
npm run render -- ProductShowcase contoh-botol-air
npm run render -- ProblemSolution contoh-botol-air
npm run render -- ClipOverlay contoh-botol-air

# Ketiga-tiga template sekali gus
npm run render -- all contoh-botol-air
```

Hasil: `output/<produk>-<Template>.mp4`, cth `output/contoh-botol-air-ProductShowcase.mp4`.

Pilihan tambahan Remotion boleh ditambah di hujung, contohnya `--crf=18` (kualiti lebih tinggi) atau
`--concurrency=4` (lebih laju di komputer kuat).

Kali pertama render, Remotion akan muat turun Chrome Headless Shell (~100MB) secara automatik.
Font (Montserrat ExtraBold/Black + Noto Color Emoji) dimuat dari Google Fonts, jadi perlukan internet.

## Pratonton & edit dalam Studio

```bash
npm run studio
```

Buka pautan yang dipaparkan (biasanya http://localhost:3000). Pilih template di kiri. Di panel **Props**
kanan, tukar `"product"` kepada nama folder produk lain, dan tandakan `"showSafeZone": true` untuk nampak
kawasan merah yang dilindungi UI TikTok.

## Tambah produk baru

1. Salin folder `products/contoh-botol-air` dan namakan semula, cth `products/kipas-mini`.
2. Ganti `produk.png` dengan gambar produk anda (atau tukar `"gambar"` dalam info.json).
3. Edit `info.json`.
4. `npm run render -- all kipas-mini`

### Medan `info.json`

**Wajib**

| Medan | Contoh | Keterangan |
|---|---|---|
| `nama` | `"Botol Air Pintar 1L"` | Nama produk |
| `harga` | `29.90` | Harga sekarang (nombor, tanpa "RM") |
| `hargaAsal` | `59.90` | Harga asal — dipapar dicoret, diskaun % dikira automatik |
| `kelebihan` | `["…", "…", "…"]` | 3 kelebihan utama (pendek: ~30 aksara setiap satu) |
| `rating` | `4.8` | Rating 0–5 |
| `gambar` | `"produk.png"` | Nama fail gambar dalam folder produk |

**Pilihan** (ada nilai lalai jika dibuang)

| Medan | Digunakan oleh | Keterangan |
|---|---|---|
| `mataWang` | semua | Lalai `"RM"` |
| `warna` | semua | Warna utama latar, cth `"#00B8D9"` |
| `cta` | semua | Lalai `"Tekan beg kuning 🛒"` |
| `hook` | ProductShowcase | Teks besar 0–2s |
| `masalah` | ProblemSolution | Senarai `{ "teks": "...", "emoji": "😩" }` (maks 3) |
| `penyelesaian` | ProblemSolution | Ayat penyelesaian (lalai: kelebihan pertama) |
| `jumlahUlasan`, `terjual`, `testimoni` | ProblemSolution | Bukti sosial |
| `klip` | ClipOverlay | cth `"clips/kipas-mini.mp4"` |
| `caption` | ClipOverlay | Teks caption; perkataan di-highlight satu-satu |
| `captionMasa` | ClipOverlay | Masa tepat setiap perkataan (lihat bawah) |
| `klipBunyi` | ClipOverlay | Kelantangan bunyi asal klip 0–1 (lalai 0 jika ada voiceover, 1 jika tiada) |
| `suara`, `skrip` | semua | Suara & ayat untuk `npm run voice` (lihat atas) |
| `sfx` | semua | `false` untuk matikan kesan bunyi |
| `voiceover` | semua | (Pilihan) laluan voiceover lain, cth `"audio/vo.mp3"` atau `{ "ProductShowcase": "audio/a.mp3" }`. Lalai: `audio/<produk>-<Template>.mp3` |
| `muzik` | semua | cth `"audio/muzik.mp3"` — diperlahankan automatik bila ada voiceover |

## Panjang video

| Template | Panjang |
|---|---|
| ProductShowcase | 18s; jika ada voiceover, ikut panjang voiceover (15–20s) |
| ProblemSolution | 18s; jika ada voiceover, ikut panjang voiceover (15–25s) |
| ClipOverlay | Panjang klip (atau voiceover jika lebih panjang, klip akan berulang); 15s jika tiada kedua-duanya. 3.5s terakhir ialah CTA |

Semua babak dalam template diskala mengikut panjang video.

## Placeholder (media belum ada)

Projek ini **tidak** menyertakan klip video, voiceover atau muzik. `info.json` contoh merujuk
`clips/contoh-botol-air.mp4` dan `audio/muzik-latar.mp3` yang belum wujud, jadi:

- **Audio**: tanpa voiceover/muzik, video hanya ada SFX. Jalankan `npm run voice` untuk suara.
- **ClipOverlay**: jika klip tiada, latar diganti dengan **gambar produk zoom perlahan atas latar kabur**.
- Gambar `produk.png` ialah ilustrasi botol contoh. Ganti dengan gambar produk sebenar.

Letak fail anda dengan nama yang sama (atau tukar laluan dalam `info.json`) dan render semula.

## Caption ikut voiceover (ClipOverlay)

Cara paling mudah: `npm run voice` (masa perkataan dijana automatik). Tanpa suara & tanpa `captionMasa`, perkataan dalam `caption` dibahagi sama rata sepanjang video (sebelum CTA). Untuk
caption yang betul-betul ikut sebutan voiceover, beri masa (saat) setiap perkataan:

```json
"captionMasa": [
  {"perkataan": "Ni", "mula": 0.2, "tamat": 0.4},
  {"perkataan": "botol", "mula": 0.4, "tamat": 0.8}
]
```

Tip: klip 8s dengan caption panjang akan bergerak laju. Guna klip ≥12s atau caption lebih pendek.

## Kawasan selamat TikTok

Semua teks diletak dalam kotak selamat: **250px dari bawah**, **150px dari kanan**, 160px dari atas
(tab "Following/For You") dan 60px dari kiri. Tetapan ada dalam `templates/shared/theme.ts` (`SAFE`).
Semak dengan `"showSafeZone": true` dalam Studio.

## Lesen Remotion

Remotion percuma untuk individu dan syarikat kecil (≤3 orang). Syarikat lebih besar perlu lesen syarikat —
lihat https://remotion.dev/license.
