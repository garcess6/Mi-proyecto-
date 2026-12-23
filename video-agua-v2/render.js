// node render.js <base.mov> <out.mp4> [audio.wav]   — composites overlay.html over the base video
// node render.js --stills t1,t2 <base.mov>          — writes stills/<t>.jpg for checking
const {chromium}=require('playwright');const fs=require('fs');const {spawn,execFileSync}=require('child_process');
(async()=>{
  const a=process.argv.slice(2);const stills=a[0]==='--stills'?a[1].split(',').map(Number):null;
  const base=stills?a[2]:a[0],out=a[1],audio=a[2];
  const edit=fs.readFileSync(__dirname+'/edit.json','utf8');
  const html=fs.readFileSync(__dirname+'/overlay.html','utf8').replace('/*EDIT*/null',edit).replace('/*IMGS*/{}',JSON.stringify(Object.fromEntries(
    fs.readdirSync(__dirname+'/../video-agua-embotellada/botellas').filter(f=>f.endsWith('.png')).map(f=>[f.replace('.png',''),'data:image/png;base64,'+fs.readFileSync(__dirname+'/../video-agua-embotellada/botellas/'+f).toString('base64')]))));
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.setContent(html);await p.evaluate(()=>window.READY);
  const grab=async t=>Buffer.from((await p.evaluate(t=>{renderAt(t);return document.getElementById('c').toDataURL('image/png');},t)).split(',')[1],'base64');
  if(stills){fs.mkdirSync(__dirname+'/stills',{recursive:true});
    for(const t of stills){fs.writeFileSync('/tmp/ov.png',await grab(t));
      execFileSync('ffmpeg',['-loglevel','error','-y','-ss',String(t),'-i',base,'-i','/tmp/ov.png','-filter_complex','[0:v][1:v]overlay,scale=540:-1','-frames:v','1',`${__dirname}/stills/${t}.jpg`]);}
    await b.close();return;}
  const dur=parseFloat(execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',base]).toString());
  const n=Math.round(dur*30);
  const args=['-loglevel','error','-y','-i',base,'-f','image2pipe','-framerate','30','-i','-'];
  if(audio)args.push('-i',audio);
  args.push('-filter_complex',"[0:v]boxblur=luma_radius=30:luma_power=2:enable='lt(t,0.18)',boxblur=luma_radius=12:enable='between(t,0.18,0.36)'[b];[b][1:v]overlay=0:0:shortest=1[v]",'-map','[v]','-map',audio?'2:a':'0:a',
    '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out);
  const ff=spawn('ffmpeg',args,{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<n;i++){const buf=await grab(i/30);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300===0)console.log('frame',i,'/',n);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);
})();
