const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<6;i++){await p.goto('file://'+__dirname+'/hooks.html?h='+i);await p.evaluate(()=>window.READY);await p.waitForTimeout(200);await p.screenshot({path:__dirname+'/hooks/h'+i+'.png',omitBackground:true});}await b.close();})();
