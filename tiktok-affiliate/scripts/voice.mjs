// Jana voiceover Bahasa Melayu (Microsoft Edge neural TTS, percuma) + masa setiap perkataan.
// Guna:
//   npm run voice -- <folder-produk>              (ketiga-tiga template)
//   npm run voice -- <folder-produk> ProductShowcase
// Hasil (dalam /audio):
//   <produk>-<Template>.mp3          voiceover
//   <produk>-<Template>.timing.json  masa setiap babak & perkataan (template ikut masa ni)
// Perlu sambungan internet. Suara: info.json "suara" (lalai ms-MY-YasminNeural, atau ms-MY-OsmanNeural).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {MsEdgeTTS, OUTPUT_FORMAT} from 'msedge-tts';
import {buildScript, TEMPLATES} from './voice-script.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [product, only] = process.argv.slice(2);
if (!product) {
  console.log('Guna: npm run voice -- <folder-produk> [ProductShowcase|ProblemSolution|ClipOverlay]');
  process.exit(1);
}
const infoPath = path.join(root, 'products', product, 'info.json');
if (!fs.existsSync(infoPath)) {
  console.error(`Tiada ${path.relative(root, infoPath)}`);
  process.exit(1);
}
const info = JSON.parse(fs.readFileSync(infoPath, 'utf8'));
const voice = info.suara ?? 'ms-MY-YasminNeural';
const rate = info.kelajuanSuara ?? '+8%';
const list = only ? [only] : TEMPLATES;

// 48kbps CBR MP3: tempoh = bait * 8 / 48000
const BITRATE = 48000;

const tts = new MsEdgeTTS();
await tts.setMetadata(voice, OUTPUT_FORMAT.AUDIO_24KHZ_48KBITRATE_MONO_MP3, {wordBoundaryEnabled: true});

const parseWords = (file) => {
  if (!file || !fs.existsSync(file)) return [];
  const raw = JSON.parse(fs.readFileSync(file, 'utf8'));
  const items = (Array.isArray(raw) ? raw : raw.Metadata ?? [raw]).flatMap((x) => x.Metadata ?? [x]);
  return items
    .filter((m) => m.Type === 'WordBoundary' && m.Data)
    .map((m) => ({
      perkataan: m.Data.text?.Text ?? m.Data.Text ?? '',
      mula: m.Data.Offset / 1e7,
      tamat: (m.Data.Offset + m.Data.Duration) / 1e7,
    }))
    .filter((w) => w.perkataan.trim());
};

for (const template of list) {
  if (!TEMPLATES.includes(template)) {
    console.error(`Template "${template}" tiada.`);
    process.exit(1);
  }
  const segments = buildScript(template, info);
  const chunks = [];
  const timing = {suara: voice, segments: [], words: []};
  let t = 0;
  console.log(`\n🎙  ${template} (${voice})`);
  for (const seg of segments) {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'tts-'));
    const {audioFilePath, metadataFilePath} = await tts.toFile(dir, seg.text, {rate});
    const buf = fs.readFileSync(audioFilePath);
    const dur = (buf.length * 8) / BITRATE;
    chunks.push(buf);
    timing.segments.push({id: seg.id, mula: +t.toFixed(3), tamat: +(t + dur).toFixed(3), teks: seg.text});
    for (const w of parseWords(metadataFilePath)) {
      timing.words.push({perkataan: w.perkataan, mula: +(t + w.mula).toFixed(3), tamat: +(t + w.tamat).toFixed(3)});
    }
    console.log(`  ${seg.id.padEnd(9)} ${t.toFixed(2)}s  "${seg.text}"`);
    t += dur;
    fs.rmSync(dir, {recursive: true, force: true});
  }
  timing.jumlah = +t.toFixed(3);
  const base = path.join(root, 'audio', `${product}-${template}`);
  fs.writeFileSync(`${base}.mp3`, Buffer.concat(chunks));
  fs.writeFileSync(`${base}.timing.json`, JSON.stringify(timing, null, 2));
  console.log(`  ✓ ${path.relative(root, base)}.mp3 (${t.toFixed(1)}s)`);
}
tts.close();
