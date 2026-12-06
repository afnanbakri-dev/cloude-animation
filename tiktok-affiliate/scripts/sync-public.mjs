// Salin /products, /clips dan /audio ke /public supaya Remotion boleh baca
// (Remotion hanya hidangkan fail dari satu folder "public").
// Hanya fail yang berubah disalin, jadi larian kedua sangat pantas.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const pub = path.join(root, 'public');
const FOLDERS = ['products', 'clips', 'audio', 'sfx'];

const walk = (dir) => {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, {withFileTypes: true}).flatMap((e) => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? walk(p) : [p];
  });
};

let copied = 0;
let removed = 0;
for (const folder of FOLDERS) {
  const src = path.join(root, folder);
  const dst = path.join(pub, folder);
  fs.mkdirSync(dst, {recursive: true});
  const srcFiles = new Set();
  for (const file of walk(src)) {
    const rel = path.relative(src, file);
    if (path.basename(rel) === '.gitkeep') continue;
    srcFiles.add(rel);
    const out = path.join(dst, rel);
    const s = fs.statSync(file);
    const d = fs.existsSync(out) ? fs.statSync(out) : null;
    if (!d || d.size !== s.size || d.mtimeMs < s.mtimeMs) {
      fs.mkdirSync(path.dirname(out), {recursive: true});
      fs.copyFileSync(file, out);
      copied++;
    }
  }
  for (const file of walk(dst)) {
    const rel = path.relative(dst, file);
    if (folder === 'products' && rel === 'index.json') continue;
    if (!srcFiles.has(rel)) {
      fs.rmSync(file);
      removed++;
    }
  }
}

// Senarai produk (folder yang ada info.json) untuk pilihan dalam Studio
const products = fs
  .readdirSync(path.join(root, 'products'), {withFileTypes: true})
  .filter((e) => e.isDirectory() && fs.existsSync(path.join(root, 'products', e.name, 'info.json')))
  .map((e) => e.name)
  .sort();
fs.writeFileSync(path.join(pub, 'products', 'index.json'), JSON.stringify(products, null, 2));

// Senarai fail media supaya template tahu fail mana yang wujud
const listFiles = (folder) =>
  walk(path.join(root, folder))
    .map((f) => path.relative(root, f).split(path.sep).join('/'))
    .filter((f) => !f.endsWith('.gitkeep'));
fs.writeFileSync(
  path.join(pub, 'media.json'),
  JSON.stringify({clips: listFiles('clips'), audio: listFiles('audio')}, null, 2),
);

console.log(`[sync] ${products.length} produk, ${copied} fail disalin, ${removed} fail lama dibuang -> public/`);
