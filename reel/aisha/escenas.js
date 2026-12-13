const queue=(p,t,n=8,start=60)=>{let s='';for(let i=0;i<n;i++)s+=jerry(start+i*44,880,1.1,['#f2c230','#2f9fd6','#e5484d','#3f8a4a'][i%4]);return s};
function shopping(t){let s=`<rect width="540" height="960" fill="#2f3a63"/>`;for(let i=0;i<30;i++)s+=`<circle cx="${(i*83)%540}" cy="${(i*47)%380}" r="3" fill="${['#f6c344','#e5484d','#7fd3ff'][i%3]}" opacity="${.5+.5*Math.sin(t*3+i)}"/>`;
 s+=`<rect x="40" y="420" width="460" height="300" fill="#e5484d" stroke="${O}" stroke-width="${SW}"/><text x="270" y="500" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="54" fill="#fff">SALE</text>`;
 for(let i=0;i<6;i++)s+=walker(60+i*80,900,1.0,t*.2+i,['#d6463a','#7a4aa0','#1f8a8a','#2f6f9f','#e86a33','#3f8a4a'][i],'#2b2118','none');return s}
window.SCHED=[
 ['hook',(t)=>t<3.2?shopping(t):village(P.dawn,t)+waterPoint(420,820,1.0,0)+queue(P.dawn,t,7,40)+walker(120,900,1.4,0,'#1f8a8a','#e86a33','none'),{zoom:[1.0,1.05]}],
 ['dawn',(t)=>village(P.dawn,t)+waterPoint(430,820,1.0,0)+queue(P.dawn,t,8,20)+counterBox(170,250,'IN LINE','40 cans'),{zoom:[1.0,1.04]}],
 ['wait',(t)=>village(P.dawn,t)+queue(P.dawn,t,8,20)+aminaSide(120,800,1.5,0,'none',0)+timerBox(170,250,Math.min(7200,t*1300)),{zoom:[1.0,1.05]}],
 ['talk',(t)=>room().slice(0,0)+`<rect width="540" height="960" fill="#d9a56a"/>`+headBody(140,760,1.3,'#5a3420','#7a4aa0','#2b2118',{t})+headBody(400,760,1.3,'#6b3e26','#1f8a8a','#2b2118',{t:t+1})+headBody(270,820,1.4,'#8a5636','#d6463a','#2b2118',{t:t+2}),{zoom:[1.0,1.05]}],
 ['turn',(t)=>village(P.day,t,{sun:[440,200,36]})+waterPoint(270,820,1.6,t)+counterBox(170,250,'LITRES','20'),{zoom:[1.02,1.07]}],
 ['home',(t)=>pathScene(P.sunset,t)+aminaSide(180+t*20,800,1.7,t,'head')+walker(420,820,1.2,t,'#2f6f9f','#2b2118','none')+walker(480,830,1.1,t+1,'#3f8a4a','#2b2118','none'),{zoom:[1.0,1.04]}],
 ['fact',(t)=>bigNumber(t,1.8*10,'COLLECT WATER OUTSIDE HOME','#f6c344','BILLION').replace(/>18</,'>1.8<').replace(/>(\d+)</,(m,v)=>'>'+(v/10).toFixed(1)+'<'),{zoom:[1.0,1.04]}],
 ['end',(t)=>village(P.sunset,t+5,{sun:[270,600,60]})+aminaSide(270,880,1.6,0,'head',0),{zoom:[1.05,1.12]}],
];
