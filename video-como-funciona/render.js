// Usage: node render.js [fps] [--stills t1,t2,...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
(async () => {
  const fps = parseInt(process.argv[2] || '30');
  const stillsArg = process.argv.indexOf('--stills');
  const timing = fs.readFileSync(path.join(__dirname, 'timing.json'), 'utf8');
  const html = fs.readFileSync(path.join(__dirname, 'animation.html'), 'utf8')
    .replace('/*TIMING*/null', timing).replace('<body>', '<body class="render">');
  const tmp = path.join(__dirname, '.render.html'); fs.writeFileSync(tmp, html);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto('file://' + tmp); await page.waitForFunction(() => window.READY);
  const grab = async t => Buffer.from((await page.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }, t)).split(',')[1], 'base64');
  if (stillsArg > 0) {
    fs.mkdirSync(path.join(__dirname, 'stills'), { recursive: true });
    for (const t of process.argv[stillsArg + 1].split(',').map(Number))
      fs.writeFileSync(path.join(__dirname, 'stills', `t${String(t).padStart(5, '0')}.jpg`), await grab(t));
  } else {
    const total = await page.evaluate(() => window.TOTAL); const n = Math.ceil(total * fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-i', fs.existsSync(path.join(__dirname,'mix.wav')) ? 'mix.wav' : 'voice.wav', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
      '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'aquacore-how-it-works.mp4'], { cwd: __dirname, stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) { const b = await grab(i / fps); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 300 === 0) console.log(`frame ${i}/${n}`); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await browser.close(); fs.unlinkSync(tmp);
})();
