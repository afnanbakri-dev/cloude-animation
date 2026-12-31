// node gambar.js <folder> [lebar] [tinggi] [babak,babak] : simpan satu JPEG bagi setiap babak
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), serve = require('../../ep7-tempayan-emas/anim/serve.js');
const [, , out, w = 720, h = 1280, only = ''] = process.argv;
(async () => {
  fs.mkdirSync(out, { recursive: true }); const s = await serve(path.join(__dirname, '../..')); let list = only ? only.split(',') : null;
  await Promise.all([0, 1, 2].map(async k => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => { console.log('RALAT', e.stack); process.exit(1); }); p.on('console', m => /error/i.test(m.type()) && console.log(m.text().slice(0, 400)));
    await p.goto(`http://127.0.0.1:${s.address().port}/ep9-kayu-hutang/papan/index.html?w=${w}&h=${h}`); await p.waitForFunction('window.ready', null, { timeout: 60000 }); if (!list) list = await p.evaluate('ids');
    while (list.length) { const id = list.shift(), d = await p.evaluate(`(draw('${id}'), document.getElementById('c').toDataURL('image/jpeg', .9))`); fs.writeFileSync(path.join(out, id + '.jpg'), Buffer.from(d.split(',')[1], 'base64')); } await b.close(); })); s.close();
})();
