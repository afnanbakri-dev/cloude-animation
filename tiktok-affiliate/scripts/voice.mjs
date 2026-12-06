// Jana voiceover Bahasa Melayu (Microsoft Edge neural TTS, percuma) + masa setiap perkataan.
// Guna:
//   npm run voice -- <folder-produk>              (ketiga-tiga template)
//   npm run voice -- <folder-produk> ProductShowcase
// Hasil (dalam /audio):
//   <produk>-<Template>.mp3          voiceover
//   <produk>-<Template>.timing.json  masa setiap babak & perkataan (template ikut masa ni)
// Perlu sambungan internet.
// Enjin:
//   - ElevenLabs (jika ELEVENLABS_API_KEY ada dalam .env atau env): suara lebih natural.
//     Suara: info.json "suaraElevenLabs" (voice ID), lalai TU0cgcQ7DzW4dNE2DO2C.
//   - Microsoft Edge TTS (percuma, tanpa kunci): info.json "suara" (lalai ms-MY-YasminNeural, atau ms-MY-OsmanNeural).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {MsEdgeTTS, OUTPUT_FORMAT} from 'msedge-tts';
import {buildScript, EXTRA_TEMPLATES, TEMPLATES} from './voice-script.mjs';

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
const list = only ? [only] : TEMPLATES;

// Baca .env (KEY=nilai) tanpa pakej tambahan
const envFile = path.join(root, '.env');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}
const ELEVEN_KEY = process.env.ELEVENLABS_API_KEY;

/** Kumpul masa aksara (ElevenLabs) jadi masa perkataan */
const charsToWords = (al) => {
  const words = [];
  let cur = null;
  al.characters.forEach((ch, i) => {
    if (/\s/.test(ch)) {
      if (cur) words.push(cur);
      cur = null;
      return;
    }
    if (!cur) cur = {perkataan: '', mula: al.character_start_times_seconds[i], tamat: 0};
    cur.perkataan += ch;
    cur.tamat = al.character_end_times_seconds[i];
  });
  if (cur) words.push(cur);
  return words.map((w) => ({...w, perkataan: w.perkataan.replace(/[.,!?;:"]+$/g, '')})).filter((w) => w.perkataan);
};

let engine;
if (ELEVEN_KEY) {
  const defaultVoice = info.suaraElevenLabs ?? 'TU0cgcQ7DzW4dNE2DO2C';
  // Suara ikut watak (cth StoryHorror): info.json "suaraWatak": {"Aina": "<voice id>", "Sofea": "<voice id>"}
  const voiceFor = (seg) => (seg?.watak && info.suaraWatak?.[seg.watak]) || defaultVoice;
  engine = {
    name: `ElevenLabs ${defaultVoice}${info.suaraWatak ? ' + ' + JSON.stringify(info.suaraWatak) : ''}`,
    async synth(rawText, seg = {}) {
      const voiceId = voiceFor(seg);
      const model = seg.model ?? info.modelSuara ?? 'eleven_multilingual_v2';
      const v3 = model === 'eleven_v3';
      // Tag emosi [..] hanya difahami v3; model lain akan menyebutnya, jadi buang.
      const text = v3 ? rawText : rawText.replace(/\[[^\]]*\]\s*/g, '');
      const settings = v3
        ? {stability: 0.5, similarity_boost: 0.8, ...(info.tetapanSuaraCerita ?? {})}
        : {stability: 0.5, similarity_boost: 0.8, style: 0.25, speed: 1.08, ...(info.tetapanSuara ?? {})};
      const res = await fetch(
        `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/with-timestamps?output_format=mp3_44100_128`,
        {
          method: 'POST',
          headers: {'xi-api-key': ELEVEN_KEY, 'Content-Type': 'application/json'},
          body: JSON.stringify({text, model_id: model, language_code: 'ms', voice_settings: settings}),
        },
      );
      if (!res.ok) throw new Error(`ElevenLabs ${res.status}: ${(await res.text()).slice(0, 300)}`);
      const d = await res.json();
      const audio = Buffer.from(d.audio_base64, 'base64');
      const al = d.alignment ?? d.normalized_alignment;
      // 128kbps CBR: tempoh = bait * 8 / 128000
      return {audio, duration: (audio.length * 8) / 128000, words: al ? charsToWords(al) : []};
    },
    close() {},
  };
} else {
  const voice = info.suara ?? 'ms-MY-YasminNeural';
  const rate = info.kelajuanSuara ?? '+8%';
  const tts = new MsEdgeTTS();
  await tts.setMetadata(voice, OUTPUT_FORMAT.AUDIO_24KHZ_48KBITRATE_MONO_MP3, {wordBoundaryEnabled: true});
  engine = {
    name: `Edge ${voice}`,
    async synth(rawText) {
      const text = rawText.replace(/\[[^\]]*\]\s*/g, '');
      const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'tts-'));
      const {audioFilePath, metadataFilePath} = await tts.toFile(dir, text, {rate});
      const audio = fs.readFileSync(audioFilePath);
      const words = parseWords(metadataFilePath);
      fs.rmSync(dir, {recursive: true, force: true});
      // 48kbps CBR MP3: tempoh = bait * 8 / 48000
      return {audio, duration: (audio.length * 8) / 48000, words};
    },
    close: () => tts.close(),
  };
}

function parseWords(file) {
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
}

for (const template of list) {
  if (!TEMPLATES.includes(template) && !EXTRA_TEMPLATES.includes(template)) {
    console.error(`Template "${template}" tiada.`);
    process.exit(1);
  }
  const segments = buildScript(template, info);
  const chunks = [];
  const timing = {suara: engine.name, segments: [], words: []};
  let t = 0;
  console.log(`\n🎙  ${template} (${engine.name})`);
  for (const seg of segments) {
    const {audio, duration, words} = await engine.synth(seg.text, seg);
    chunks.push(audio);
    timing.segments.push({id: seg.id, mula: +t.toFixed(3), tamat: +(t + duration).toFixed(3), teks: seg.text});
    for (const w of words) {
      timing.words.push({perkataan: w.perkataan, mula: +(t + w.mula).toFixed(3), tamat: +(t + w.tamat).toFixed(3)});
    }
    console.log(`  ${seg.id.padEnd(9)} ${t.toFixed(2)}s  "${seg.text}"`);
    t += duration;
  }
  timing.jumlah = +t.toFixed(3);
  const base = path.join(root, 'audio', `${product}-${template}`);
  fs.writeFileSync(`${base}.mp3`, Buffer.concat(chunks));
  fs.writeFileSync(`${base}.timing.json`, JSON.stringify(timing, null, 2));
  console.log(`  ✓ ${path.relative(root, base)}.mp3 (${t.toFixed(1)}s)`);
}
engine.close();
