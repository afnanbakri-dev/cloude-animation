// Jana sampel suara pendek untuk pilih suara watak.
// Guna: node scripts/voice-samples.mjs   (perlu ELEVENLABS_API_KEY dalam .env)
// Hasil: audio/sampel-suara/<nama>-<id>.mp3
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const envFile = path.join(root, '.env');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^['"]|['"]$/g, '');
  }
}
const KEY = process.env.ELEVENLABS_API_KEY;
if (!KEY) throw new Error('Tiada ELEVENLABS_API_KEY');

// Suara perempuan loghat Malaysia dari Voice Library ElevenLabs
const VOICES = {
  'Aina-lembut': 'vzENlyfJ5X29uOlVQMWY',
  'Aisyah-ekspresif': 'qKNMkrcmsdf29T6K7Dbu',
  'Athira-mesra': 'BeIxObt4dYBRJLYoe1hU',
  'Nurin-ceria': 'INmScOFtmeMGA4p0XRr1',
  'Aisyah-animated': 'GRrjXNxBiQvkZ37pgMw0',
  'Aisyah-genz': 'OKXs3meiBjKES3o87ubz',
  'Kasih-mesra': 'GlqBE2PF88HyOJJBxQ9T',
  'Shazrina-tenang': '15Y62ZlO8it2f5wduybx',
};
const TEXT = '[nervously] Weh, jam dua empat puluh tujuh pagi... selimut aku bergerak sendiri. [laughs] Tu bukan hantu la, tu kulit kering kau!';
const out = path.join(root, 'audio', 'sampel-suara');
fs.mkdirSync(out, {recursive: true});
for (const [name, id] of Object.entries(VOICES)) {
  const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${id}?output_format=mp3_44100_128`, {
    method: 'POST',
    headers: {'xi-api-key': KEY, 'Content-Type': 'application/json'},
    body: JSON.stringify({text: TEXT, model_id: 'eleven_v3', language_code: 'ms'}),
  });
  if (!res.ok) {
    console.log(`✗ ${name} (${id}): ${res.status} ${(await res.text()).slice(0, 200)}`);
    continue;
  }
  fs.writeFileSync(path.join(out, `${name}-${id}.mp3`), Buffer.from(await res.arrayBuffer()));
  console.log(`✓ ${name}`);
}
