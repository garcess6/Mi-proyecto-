const boy=(x,y,s,t,load)=>walker(x,y,s,t,'#2f6f9f','#2b2118',load).replace(/<path d="M-16 -134[^>]*>/,'');
window.SCHED=[
 ['hook',(t)=>village(P.day,t,{sun:[440,150,36]})+bike(300,880,1.3,t*.2,4),{zoom:[1.0,1.06]}],
 ['meet',(t)=>pathSceneBase(P.dawn,t)+boy(250,800,1.8,t,'head'),{zoom:[1.0,1.04]}],
 ['idea',(t)=>village(P.day,t,{sun:[440,150,36]})+boy(180,900,1.5,t*.2,'none')+bike(380,890,1.0,0,0)+bulb(190,560,1.3,t),{zoom:[1.0,1.06]}],
 ['build',(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+bike(270,700,2.2,0,Math.min(4,1+Math.floor(t/.6)))+counterBox(170,250,'LITRES',Math.min(80,20*(1+Math.floor(t/.6)))),{zoom:[1.0,1.05]}],
 ['hill',(t)=>hill(P.day,t)+`<g transform="translate(180,680) rotate(-28)">`+bike(0,0,1.0,t,4,1)+`</g>`+boy(110,760,1.3,t*.6,'none'),{zoom:[1.0,1.05]}],
 ['snap',(t)=>hill(P.day,t)+`<g transform="translate(250,600) rotate(-28)">`+bike(0,0,1.0,0,4,1)+`</g>`+boy(180,680,1.3,0,'none')+`<g transform="translate(330,520) scale(${back(clamp(t/.3))})"><path d="M0 -40 L12 -12 L40 -8 L18 10 L26 40 L0 22 L-26 40 L-18 10 L-40 -8 L-12 -12 Z" fill="#f6c344" stroke="${O}" stroke-width="3"/></g>`,{zoom:[1.04,1.1]}],
 ['help',(t)=>hill(P.day,t)+`<g transform="translate(${250+t*14},${600-t*8}) rotate(-28)">`+bike(0,0,1.0,t,4,1)+`</g>`+boy(180+t*14,680-t*8,1.3,t*.6,'none')+walker(110+t*14,740-t*8,1.2,t*.6+1,'#d6463a','#f2c230','none')+walker(50+t*14,800-t*8,1.2,t*.6+2,'#7a4aa0','#1f8a8a','none'),{zoom:[1.0,1.04]}],
 ['top',(t)=>village(P.day,t,{sun:[440,150,36]})+bike(300,880,1.3,0,4)+boy(150,900,1.5,t*.2,'none')+walker(80,920,1.2,t*.2+1,'#d6463a','#f2c230','none')+walker(460,920,1.2,t*.2+2,'#7a4aa0','#1f8a8a','none'),{zoom:[1.0,1.05]}],
 ['fact',(t)=>peopleGrid(t,[0,2,5,7,8,10,13,15,16,18]),{zoom:[1.0,1.03]}],
 ['still',(t)=>`<rect width="540" height="960" fill="#dfeef2"/>`+jerry(270,860,5,'#f2c230',.9)+magnifier(270,400,140,t,12),{zoom:[1.0,1.05]}],
 ['end',(t)=>village(P.sunset,t+5,{sun:[270,600,60]})+bike(300,880,1.3,0,4),{zoom:[1.05,1.12]}],
];