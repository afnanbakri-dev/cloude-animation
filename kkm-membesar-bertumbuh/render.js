// Usage: node render.js stills <out_dir> t1 t2 ...   |   node render.js video <out.mp4> [workers]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
const url = 'file://' + path.resolve(__dirname, 'index.html');

async function page(browser) {
  const p = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto(url); await p.evaluate(() => window.ready);
  if (process.env.TIMING) await p.evaluate(o => window.setTiming(o), JSON.parse(fs.readFileSync(process.env.TIMING, 'utf8')));
  return p;
}
async function grab(p, f) { await p.evaluate(f => window.renderFrame(f), f); return p.screenshot({ type: 'png', clip: { x: 0, y: 0, width: 1080, height: 1920 } }); }

(async () => {
  const [mode, out, ...rest] = process.argv.slice(2);
  const browser = await chromium.launch();
  if (mode === 'stills') {
    fs.mkdirSync(out, { recursive: true }); const p = await page(browser);
    for (const t of rest) fs.writeFileSync(path.join(out, `t${String(t).padStart(5, '0')}.png`), await grab(p, Math.round(parseFloat(t) * 30)));
  } else {
    const N = await (await page(browser)).evaluate(() => window.TOTAL);
    const K = parseInt(rest[0] || '4'); const per = Math.ceil(N / K); const tmp = out + '.parts'; fs.mkdirSync(tmp, { recursive: true });
    await Promise.all([...Array(K).keys()].map(async k => {
      const p = await page(browser); const a = k * per, b = Math.min(N, a + per);
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', `${tmp}/p${k}.mp4`]);
      for (let f = a; f < b; f++) { const buf = await grab(p, f); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if ((f - a) % 150 === 0) console.log(`w${k} ${f - a}/${b - a}`); }
      ff.stdin.end(); await new Promise(r => ff.on('close', r));
    }));
    fs.writeFileSync(`${tmp}/list.txt`, [...Array(K).keys()].map(k => `file 'p${k}.mp4'`).join('\n'));
    await new Promise(r => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', `${tmp}/list.txt`, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], { stdio: 'inherit' }).on('close', r));
  }
  await browser.close();
})();
