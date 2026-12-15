// node reel/portadas/hacer_portadas.js -> videos/portadas/<id>.jpg (1080x1920)
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const P=JSON.parse(fs.readFileSync('reel/portadas/portadas.json'));fs.mkdirSync('videos/portadas',{recursive:true});
(async()=>{const b=await chromium.launch();
for(const [id,c] of Object.entries(P)){const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 const img='data:image/jpeg;base64,'+fs.readFileSync(`reel/portadas/frame-${id}.jpg`).toString('base64');
 await p.addInitScript(x=>{window.CFG=x},{...c,img});await p.goto('file://'+process.cwd()+'/reel/portadas/portada.html');await p.waitForTimeout(300);
 await p.screenshot({path:`/tmp/p_${id}.png`});execFileSync('ffmpeg',['-v','error','-y','-i',`/tmp/p_${id}.png`,'-q:v','2',`videos/portadas/2026-12-ig-${id}.jpg`]);await p.close()}
await b.close();console.log('ok')})();
