// node render.js dia-01/1-cuando            -> dia-01/1-cuando.mp4 (uses .timing.json + .mix.wav)
// node render.js dia-01/1-cuando --stills 1,5,9   -> stills next to it
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path'), {spawn}=require('child_process');
(async()=>{const base=path.resolve(process.argv[2]); const spec=fs.readFileSync(base+'.timing.json','utf8');
 const html=fs.readFileSync(path.join(__dirname,'story.html'),'utf8').replace('/*SPEC*/null',spec);
 const tmp=path.join(__dirname,'.render.html'); fs.writeFileSync(tmp,html);
 const br=await chromium.launch(); const p=await br.newPage({viewport:{width:1080,height:1920}}); p.on('pageerror',e=>console.error('PAGE ERROR',e.message));
 await p.goto('file://'+tmp); await p.waitForFunction(()=>window.READY);
 const grab=async t=>Buffer.from((await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',0.92);},t)).split(',')[1],'base64');
 const si=process.argv.indexOf('--stills');
 if(si>0){for(const t of process.argv[si+1].split(',').map(Number))fs.writeFileSync(`${base}.still-${t}.jpg`,await grab(t));}
 else{const fps=30,n=Math.ceil(JSON.parse(spec).total*fps);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-i',base+'.mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',base+'.mp4'],{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<n;i++){const b=await grab(i/fps);if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',base+'.mp4');}
 await br.close();fs.unlinkSync(tmp);})();
