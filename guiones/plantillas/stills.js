const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const G=(em,v)=>({em,v,good:true}), B=(em,v)=>({em,v,good:false});
const ES=G('🇪🇸','99.5%'),US=G('🇺🇸','97.6%'),CH=G('🇨🇭','96.7%'),BR=G('🇧🇷','88.6%'),MA=G('🇲🇦','80%'),IN=B('🇮🇳','76.4%'),MX=B('🇲🇽','43%'),ID=B('🇮🇩','30.5%'),NG=B('🇳🇬','29.9%'),IS=G('🇮🇸','100%');
const W=(s,hl=[])=>s.split(' ').map((t,i)=>({t,c:hl.includes(i)?'#ffc83d':undefined}));
const frames={
 'v1-a-gancho':{tpl:'ranking',slots:[],caption:{w:W('Fewer than HALF have safe water',[2]),a:-1}},
 'v1-b-mexico':{tpl:'ranking',slots:[null,ES,US,null,null,null,null,null,null,null],feature:{...MX,note:'access ≠ safe'},caption:{w:W('only 43 percent are SAFE',[4]),a:-1}},
 'v1-c-final':{tpl:'ranking',slots:[IS,ES,US,CH,BR,MA,IN,MX,ID,NG],feature:IS,caption:{w:W('Iceland. Every single person.',[0]),a:-1}},
 'v2-a-mito':{tpl:'myths',track:[{t:'FALSE',c:'#ff5a4e'},{t:'TRUE',c:'#2ee59d'},null,null,null,null],card:{n:3,lines:['"Chlorine kills','every germ."']},caption:{w:W('Let me tell you about CRYPTO',[5]),a:-1}},
 'v2-b-veredicto':{tpl:'myths',track:[{t:'FALSE',c:'#ff5a4e'},{t:'TRUE',c:'#2ee59d'},{t:'FALSE',c:'#ff5a4e'},null,null,null],card:{n:3,lines:['"Chlorine kills','every germ."'],stamp:{t:'FALSE',c:'#ff5a4e'}},caption:{w:W('It survives for DAYS',[3]),a:-1}},
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+path.join(__dirname,'overlay.html'));await p.evaluate(()=>window.READY);
 fs.mkdirSync(path.join(__dirname,'preview'),{recursive:true});
 for(const [n,st] of Object.entries(frames)){await p.evaluate(s=>renderFrame(s),st);await p.waitForTimeout(150);await p.locator('canvas').screenshot({path:path.join(__dirname,'preview',n+'.png')});}
 await b.close();})();
