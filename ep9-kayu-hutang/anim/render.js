// node render.js <folder> w h @1.2,3.4 : beberapa masa sahaja (saat)
// node render.js <folder> [lebar] [tinggi] [mula] [akhir] [langkah] [proses] : simpan frame JPEG; frame sedia ada dilangkau
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), serve = require('../../ep7-tempayan-emas/anim/serve.js');
const [, , out, w = 1080, h = 1920, from = 0, to = 1e9, step = 1, np = 3] = process.argv;
(async () => {
  fs.mkdirSync(out, { recursive: true }); const s = await serve(path.join(__dirname, '../..')), t0 = Date.now(); let n = 0;
  const file = i => path.join(out, String(i).padStart(5, '0') + '.jpg'); let list = null;
  await Promise.all(Array.from({ length: +np }, async (_, k) => {
    await new Promise(r => setTimeout(r, k * 1500)); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
    p.on('pageerror', e => { console.log('RALAT', e.stack); process.exit(1); }); await p.goto(`http://127.0.0.1:${s.address().port}/ep9-kayu-hutang/anim/index.html?w=${w}&h=${h}`); await p.waitForFunction('window.ready', null, { timeout: 240000 });
    if (!list && String(from)[0] === '@') list = from.slice(1).split(',').map(x => Math.round(x * 30)); if (!list) { const N = Math.min(+to, Math.round(await p.evaluate('TOTAL') * 30)); list = []; for (let i = +from; i < N; i += +step) if (!fs.existsSync(file(i))) list.push(i); console.log(list.length, 'frame'); }
    while (list.length) { const c = list.splice(0, 12); for (const i of c) { const d = await p.evaluate(`(seek(${i}/30), document.getElementById('c').toDataURL('image/jpeg', .95))`); fs.writeFileSync(file(i) + '.t', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(file(i) + '.t', file(i)); if (++n % 100 === 0) console.log(n, ((Date.now() - t0) / 1000 | 0) + 's'); } }
    await b.close();
  })); s.close(); console.log('siap', n, ((Date.now() - t0) / 1000 | 0) + 's');
})();
