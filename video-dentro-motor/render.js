// (desde la carpeta del reel) node ../video-dentro-motor/render.js [--stills 1,5,9]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const T=fs.readFileSync('timing.json','utf8'),N=2;
 const html=fs.readFileSync(path.join(__dirname,'base.html'),'utf8').replace('/*TIMING*/null',()=>T).replace('/*WORDS*/null',()=>fs.readFileSync('words.json','utf8')).replace('/*ESCENAS*/',()=>fs.readFileSync('escenas.js','utf8'));
 fs.writeFileSync('.r.html',html);
 const br=await chromium.launch(),P=[];let err=0;
 for(let i=0;i<N;i++){const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{err=1;console.error('PAGE ERROR',e.message)});await p.goto('file://'+process.cwd()+'/.r.html');await p.waitForFunction(()=>window.READY,{timeout:15000});P.push(p)}
 const shot=async(p,t)=>{await p.evaluate(t=>render(t),t);return p.screenshot({type:'jpeg',quality:92})};
 const si=process.argv.indexOf('--stills');
 if(si>0){for(const t of process.argv[si+1].split(',').map(Number))fs.writeFileSync(`still-${String(t.toFixed(1)).padStart(5,'0')}.jpg`,await shot(P[0],t));}
 else{const fps=30,n=Math.ceil(JSON.parse(T).total*fps);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i','mix.wav','-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','reel.mp4'],{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<n;i+=N)for(const b of await Promise.all(P.map((p,k)=>i+k<n?shot(p,(i+k)/fps):null)))if(b&&!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',path.basename(process.cwd()));}
 await br.close();fs.unlinkSync('.r.html');process.exit(err)})();
