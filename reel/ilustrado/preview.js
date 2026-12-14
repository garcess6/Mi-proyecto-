// node reel/ilustrado/preview.js <carpeta> <lang> <out.png> : un fotograma por escena, en mosaico
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const [dir,lang,out,vdir]=process.argv.slice(2);const VD=vdir||lang;const FR=parseFloat(process.env.FRAC||'1');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>{console.log('ERR',e.message)});
const tm=JSON.parse(fs.readFileSync(`${dir}/${VD}/tiempos.json`));const tx=JSON.parse(fs.readFileSync(`${dir}/textos.json`))[lang];
await p.addInitScript(c=>{window.CFG=c},{timing:tm,v2:true,ig:process.env.IG==='1',scenes:require('path').relative('reel/ilustrado',`${dir}/escenas.js`),...tx});
await p.goto('file://'+process.cwd()+'/reel/ilustrado/'+(process.env.BASE||'base.html'));const files=[];
for(const [i,s] of tm.segments.entries()){await p.evaluate(t=>render(t),s.start-0.25+(s.end+0.1-s.start)*FR);const f=`/tmp/pv_${i}.png`;await p.screenshot({path:f});files.push(f)}
await b.close();
execFileSync('ffmpeg',['-v','error','-y',...files.flatMap(f=>['-i',f]),'-filter_complex',files.map((_,i)=>`[${i}]scale=270:-1[s${i}]`).join(';')+';'+files.map((_,i)=>`[s${i}]`).join('')+`hstack=inputs=${files.length}`,out]);
console.log('ok')})();
