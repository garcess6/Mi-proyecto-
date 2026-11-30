// Renderiza una plantilla HTML animada a MP4 vertical 1080x1920 (9:16).
// Uso: node reel/render.js <plantilla.html> <salida.mp4> [lang]
//   ej: node reel/render.js reel/contraste-navidad.html out/navidad-en.mp4 en
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const FPS = 30;
const tpl = path.resolve(process.argv[2] || path.join(__dirname, 'reel.html'));
const out = path.resolve(process.argv[3] || path.join(__dirname, 'out.mp4'));
const lang = process.argv[4] || 'en';
const framesDir = fs.mkdtempSync(path.join(require('os').tmpdir(), 'reel-'));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await page.goto(`file://${tpl}?render&lang=${lang}`);
  const dur = await page.evaluate(() => window.DURATION);
  const n = Math.round(dur * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.render(t), i / FPS);
    await page.screenshot({ path: path.join(framesDir, `f${String(i).padStart(4, '0')}.png`) });
  }
  await browser.close();
  fs.mkdirSync(path.dirname(out), { recursive: true });
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', String(FPS), '-i', path.join(framesDir, 'f%04d.png'),
    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-movflags', '+faststart', out]);
  fs.rmSync(framesDir, { recursive: true, force: true });
  console.log('OK ->', out, `(${n} frames)`);
})();
