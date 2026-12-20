const zaw=(x,y,s,t,load)=>walker(x,y,s,t,'#2f6f9f','#f2c230',load);
const book=(x,y,s,t)=>`<g transform="translate(${x},${y}) scale(${s}) rotate(-8)"><rect x="-50" y="-36" width="100" height="72" rx="4" fill="#fff" stroke="${O}" stroke-width="3"/><path d="M0 -36 V36" stroke="${O}" stroke-width="2"/>${[0,1,2].map(i=>`<path d="M-40 ${-18+i*16} H-8 M8 ${-18+i*16} H${8+Math.min(32,(t*30+i*10)%40)}" stroke="#2f6f9f" stroke-width="3"/>`).join('')}<text x="-24" y="26" font-family="Helvetica" font-weight="800" font-size="14" fill="#e5484d">÷</text></g>`;
const queue=(t,n,off=0)=>{let s='';for(let i=0;i<n;i++){const x=470-i*62+off,y=820-i*14;if(x<-60)continue;s+=walker(x,y,1.25-i*.04,0,['#d6463a','#7a4aa0','#1f8a8a','#e86a33'][i%4],['#f2c230','#1f8a8a','#d6463a','#7a4aa0'][i%4],'none')}return s};
const bell=(t)=>`<g transform="translate(400,330) rotate(${Math.sin(t*30)*14})"><path d="M-40 30 Q-40 -40 0 -44 Q40 -40 40 30 Z" fill="#f6c344" stroke="${O}" stroke-width="4"/><circle cy="38" r="10" fill="${O}"/></g>`;
window.SCHED=[
 ['hook',(t)=>village(P.dawn,t,{sun:[440,520,40]})+waterPoint(430,780,1.1,t)+queue(t,4)+zaw(170,900,1.7,0,'none')+book(250,760,1.1,t),{zoom:[1.0,1.06]}],
 ['queue',(t)=>village(P.dawn,t,{sun:[440,500,44]})+waterPoint(420,780,1.1,t)+zaw(170,900,1.7,0,'none')+jerry(260,900,1.6,'#f2c230')+jerry(310,905,1.6,'#f2c230'),{zoom:[1.0,1.05]}],
 ['line',(t)=>village(P.dawn,t,{sun:[440,480,44]})+queue(t,9,t*12)+counterBox(150,230,'AHEAD OF HER',Math.max(36,40-Math.floor(t))),{zoom:[1.0,1.04]}],
 ['carry',(t)=>pathSceneBase(P.day,t)+zaw(170+t*16,820,1.9,t,'head')+counterBox(380,230,'LITRES',20),{zoom:[1.0,1.05]}],
 ['late',(t)=>schoolScene(P.day,t)+bell(t)+zaw(120+t*20,880,1.5,t,'none'),{zoom:[1.0,1.06]}],
 ['fact',(t)=>`<rect width="540" height="960" fill="#2a2440"/><g opacity="${ease(clamp(t/.6))}"><text x="270" y="560" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="170" fill="#7fd3ff" stroke="#3b2a1a" stroke-width="5" paint-order="stroke">1.8</text><text x="270" y="630" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="48" fill="#7fd3ff" letter-spacing="6">BILLION</text><text x="270" y="690" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="23" fill="#f4ead6">people collect water from outside home</text></g>`,{zoom:[1.0,1.03]}],
 ['who',(t)=>peopleGrid(t,[0,1,2,4,5,6,8,9,10,12,13,14,16,17],'#e86a33'),{zoom:[1.0,1.03]}],
 ['dream',(t)=>classroomFull(t)+bulb(440,250,1.4,t),{zoom:[1.0,1.05]}],
 ['end',(t)=>village(P.sunset,t+5,{sun:[270,600,60]})+zaw(270,900,1.8,0,'none'),{zoom:[1.05,1.12]}],
];
