// Guna:
//   npm run render -- <Template> <folder-produk>
//   npm run render -- all <folder-produk>     (render ketiga-tiga template)
// Contoh:
//   npm run render -- ProductShowcase contoh-botol-air
// Hasil: output/<folder-produk>-<Template>.mp4
import {spawnSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TEMPLATES = ['ProductShowcase', 'ProblemSolution', 'ClipOverlay'];
const EXTRA = ['StoryHorror', 'Story2D']; // tidak termasuk dalam "all"
const [template, product, ...extra] = process.argv.slice(2);

if (!template || !product) {
  console.log('Guna: npm run render -- <ProductShowcase|ProblemSolution|ClipOverlay|all> <folder-produk>');
  console.log('Produk yang ada:', fs.readdirSync(path.join(root, 'products')).join(', '));
  process.exit(1);
}
if (!fs.existsSync(path.join(root, 'products', product, 'info.json'))) {
  console.error(`Tiada products/${product}/info.json`);
  process.exit(1);
}
const list = template === 'all' ? TEMPLATES : [template];
for (const t of list) {
  if (!TEMPLATES.includes(t) && !EXTRA.includes(t)) {
    console.error(`Template "${t}" tiada. Pilih: ${TEMPLATES.join(', ')} atau all`);
    process.exit(1);
  }
}

const sync = spawnSync(process.execPath, [path.join(root, 'scripts', 'sync-public.mjs')], {stdio: 'inherit'});
if (sync.status !== 0) process.exit(sync.status ?? 1);

const cli = path.join(root, 'node_modules', '@remotion', 'cli', 'remotion-cli.js');
for (const t of list) {
  const out = path.join('output', `${product}-${t}.mp4`);
  console.log(`\n▶ Render ${t} untuk ${product} -> ${out}`);
  const r = spawnSync(
    process.execPath,
    [cli, 'render', t, out, `--props=${JSON.stringify({product})}`, ...extra],
    {stdio: 'inherit', cwd: root},
  );
  if (r.status !== 0) process.exit(r.status ?? 1);
}
