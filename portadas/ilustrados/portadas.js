// node portadas/ilustrados/portadas.js -> una portada 1080x1920 por reel ilustrado + hoja con todas
// Imagen: un fotograma del propio reel (frase i, fracción f) + título corto. Lo importante cae en el recorte 3:4 de la cuadrícula de Instagram.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..');
const P=[ // carpeta, frase, fracción, línea 1, línea 2 (*cian*)
['sol',2,.92,'A *sunburn*','for bacteria'],['suero',4,.55,'*Sugar*','opens the door'],['gusano',2,.97,'A worm.','In a *leg*.'],['hervir',0,.6,"It's not",'the *bubbles*'],['snow',2,.97,'500 deaths.','One *pump*.'],
['pozo',1,.95,'Look *under*','the well'],['colera',2,.95,'It can kill','in *hours*'],['lluvia',1,.75,'Would you','*drink* this?'],['plomo',3,.97,'It stays in','your *bones*'],['hielo',1,.8,"Don't trust",'the *ice*']];
(async()=>{const b=await chromium.launch();
 await Promise.all(P.map(async([n,i,f,a,c])=>{const d=path.join(R,'video-dentro-'+n)+'/',rd=x=>fs.readFileSync(d+x,'utf8'),T=rd('timing.json'),B=JSON.parse(T).beats[i];
  const own=fs.existsSync(d+'reel.html');let h=own?rd('reel.html'):fs.readFileSync(R+'/video-dentro-motor/base.html','utf8').replace('/*ESCENAS*/',()=>rd('escenas.js'));
  h=h.replace('/*TIMING*/null',()=>T).replace('/*WORDS*/null',()=>rd('words.json'));
  const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(h);await p.waitForFunction(()=>window.READY);
  await p.evaluate(([t,a,c])=>{render(t);for(const x of['cap','tag','handle'])document.getElementById(x).style.display='none';
   const m=x=>x.replace(/\*(.+?)\*/g,'<span style="color:#1fd3ff">$1</span>');
   document.body.insertAdjacentHTML('beforeend',`<div style="position:absolute;inset:1130px 0 0;background:linear-gradient(#04121800,#041218 32%)"></div>
   <div style="position:absolute;left:0;right:0;top:1282px;text-align:center;color:#fff;font:900 142px/1.04 Inter,sans-serif;letter-spacing:-5px;text-shadow:0 6px 30px #000">${m(a)}<br>${m(c)}</div>
   <div style="position:absolute;left:0;right:0;top:1606px;text-align:center;color:#9fdcec;font:800 40px Inter,sans-serif;letter-spacing:1px;text-shadow:0 2px 12px #000">What's inside your water?</div>`)},[B.s+(B.e-B.s)*f,a,c]);
  await p.screenshot({path:`${__dirname}/portada-${n}.jpg`,type:'jpeg',quality:93});await p.close()}));
 await b.close()})();
