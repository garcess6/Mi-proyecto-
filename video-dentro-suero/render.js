// node render.js [--stills 1,5,9] -> reel.mp4 (reel.html + timing.json + words.json + mix.wav)
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const T=fs.readFileSync('timing.json','utf8');
 fs.writeFileSync('.r.html',fs.readFileSync('reel.html','utf8').replace('/*TIMING*/null',T).replace('/*WORDS*/null',fs.readFileSync('words.json','utf8')));
 const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('PAGE ERROR',e.message));
 await p.goto('file://'+process.cwd()+'/.r.html');await p.waitForFunction(()=>window.READY);
 const grab=async t=>{await p.evaluate(t=>render(t),t);return p.screenshot({type:'jpeg',quality:92})};
 const si=process.argv.indexOf('--stills');
 if(si>0){for(const t of process.argv[si+1].split(',').map(Number))fs.writeFileSync(`still-${t}.jpg`,await grab(t));}
 else{const fps=30,n=Math.ceil(JSON.parse(T).total*fps);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i','mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','reel.mp4'],{stdio:['pipe','inherit','inherit']});
  const P=[p];for(let k=1;k<2;k++){const q=await br.newPage({viewport:{width:1080,height:1920}});await q.goto('file://'+process.cwd()+'/.r.html');await q.waitForFunction(()=>window.READY);P.push(q)}
  const shot=async(q,t)=>{await q.evaluate(t=>render(t),t);return q.screenshot({type:'jpeg',quality:92})};
  for(let i=0;i<n;i+=P.length)for(const b of await Promise.all(P.map((q,k)=>i+k<n?shot(q,(i+k)/fps):null))){if(b&&!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done reel.mp4');}
 await br.close();fs.unlinkSync('.r.html');})();
