const musa=(x,y,s,t,load='none',walk=1)=>walker(x,y,s,t*walk,'#2f6f9f','#2b2118',load).replace(/<path d="M-16 -134[^>]*>/,'');
function moto(x,y,s,t,rider=1){const wr=t*6;const wh=(cx)=>`<g transform="translate(${cx},0) rotate(${wr*57})"><circle r="28" fill="#2b2118"/><circle r="14" fill="#9aa3b5" stroke="${O}" stroke-width="3"/><path d="M-14 0 H14 M0 -14 V14" stroke="${O}" stroke-width="2"/></g>`;
 return `<g transform="translate(${x},${y}) scale(${s})">${wh(-70)}${wh(70)}<path d="M-70 0 L-20 -40 H40 L70 0" stroke="${O}" stroke-width="8" fill="none"/><rect x="-40" y="-62" width="80" height="26" rx="10" fill="#d6463a" stroke="${O}" stroke-width="3"/><path d="M40 -40 L60 -80 H80" stroke="${O}" stroke-width="6" fill="none"/>
 ${rider?`<g transform="translate(-6,-56)"><circle cx="0" cy="-74" r="16" fill="#5a3420" stroke="${O}" stroke-width="3"/><path d="M-12 -58 Q0 -66 14 -58 L18 -10 H-18 Z" fill="#2f6f9f" stroke="${O}" stroke-width="3"/><path d="M14 -46 L66 -26" stroke="${O}" stroke-width="7"/><path d="M-10 -10 L20 30" stroke="#2b2118" stroke-width="10"/></g>`:''}
 <rect x="-110" y="-36" width="30" height="22" rx="4" fill="#8f939e" stroke="${O}" stroke-width="2"/></g>`}
function pumpBroken(x,y,s,t){return waterPoint(x,y,s,0).replace(/<rect x="45" y="-104"[^>]*>/,'')+`<g transform="translate(${x+90*s},${y-200*s}) scale(${s*1.1})"><circle r="26" fill="#e5484d" stroke="${O}" stroke-width="3"/><path d="M-10 -10 L10 10 M10 -10 L-10 10" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>`}
function wrench(x,y,s,a){return `<g transform="translate(${x},${y}) rotate(${a}) scale(${s})"><rect x="-8" y="0" width="16" height="90" rx="6" fill="#9aa3b5" stroke="${O}" stroke-width="3"/><path d="M-22 -10 a22 22 0 1 1 44 0 l-10 0 l0 -14 l-24 0 l0 14 Z" fill="#9aa3b5" stroke="${O}" stroke-width="3"/></g>`}
window.SCHED=[
 ['hook',(t)=>bedroom(t),{zoom:[1.0,1.06]}],
 ['meet',(t)=>pathSceneBase(P.day,t)+waterPoint(110,760,.9,t)+moto(150+t*40,830,1.2,t),{zoom:[1.0,1.04]}],
 ['call',(t)=>village(P.day,t,{sun:[440,150,36]})+pumpBroken(270,820,1.3,t)+[0,1,2].map(i=>walker(70+i*60,900,1.1,0,['#d6463a','#7a4aa0','#1f8a8a'][i],'#f2c230','none')).join(''),{zoom:[1.0,1.05]}],
 ['broke',(t)=>riverScene(P.day,t),{zoom:[1.0,1.05]}],
 ['part',(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+`<g transform="translate(270,560) rotate(${t>1.5?-25:0})"><rect x="-14" y="-200" width="28" height="200" fill="#9aa3b5" stroke="${O}" stroke-width="4"/></g>`+(t>1.5?`<g transform="translate(300,640) rotate(30)"><rect x="-14" y="-60" width="28" height="140" fill="#9aa3b5" stroke="${O}" stroke-width="4"/></g><path d="M250 520 l30 30 l-20 10 l30 30" stroke="#e5484d" stroke-width="6" fill="none"/>`:'')+(t>3.5?counterBox(170,240,'TO TOWN','2 hours'):''),{zoom:[1.0,1.06]}],
 ['ride',(t)=>pathSceneBase(t<3.5?P.day:P.sunset,t)+moto(t<3.5?-60+t*120:600-(t-3.5)*120,840,1.2,t),{zoom:[1.0,1.04]}],
 ['fixed',(t)=>sky(P.day,[440,150,36])+`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="${P.day.ground}" stroke="${O}" stroke-width="${SW}"/>`+(t<2.2?pumpBroken(270,820,1.4,t)+wrench(380,640,1.2,-30+Math.sin(t*6)*30)+musa(440,900,1.5,0):waterPoint(270,820,1.4,t-2.2)+musa(440,900,1.5,0)+celebrate(t).slice(0,0)),{zoom:[1.02,1.08]}],
 ['fact',(t)=>{let s=`<rect width="540" height="960" fill="#2a2440"/>`;for(let i=0;i<4;i++){const x=90+(i%2)*260+70,y=430+Math.floor(i/2)*300;const bad=i===3;s+=(bad?pumpBroken(x-40,y,.8,t):waterPoint(x-40,y,.8,t))}
   return s+`<text x="270" y="180" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="96" fill="#f6c344" stroke="#3b2a1a" stroke-width="4" paint-order="stroke">1 in 4</text>`},{zoom:[1.0,1.03]}],
 ['lesson',(t)=>village(P.sunset,t,{sun:[440,520,50]})+waterPoint(270,820,1.3,t)+musa(420,900,1.5,t*.2),{zoom:[1.0,1.05]}],
 ['end',(t)=>village(P.sunset,t+5,{sun:[270,600,60]})+moto(270,880,1.0,0,1),{zoom:[1.05,1.12]}],
];
