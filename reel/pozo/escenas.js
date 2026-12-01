// Escenas de 'El pozo perfecto'
function sparkle(x,y,t,ph){const k=.5+.5*Math.sin(t*5+ph);return `<path d="M${x} ${y-12*k} L${x+3} ${y-3} L${x+12*k} ${y} L${x+3} ${y+3} L${x} ${y+12*k} L${x-3} ${y+3} L${x-12*k} ${y} L${x-3} ${y-3} Z" fill="#fff" stroke="${O}" stroke-width="1.2"/>`}
function hookWell(t){let s=sky(P.day,[440,150,38])+cloud(40+t*5,120,.9)+cloud(300+t*3,210,.6);
 s+=`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="${P.day.ground}" stroke="${O}" stroke-width="${SW}"/>`+acacia(70,640,1.1,P.day)+acacia(480,630,.9,P.day);
 s+=well(270,800,2.1,P.day);[[200,770],[330,775],[260,760]].forEach(([x,y],i)=>s+=sparkle(x,y,t,i*2));return s}
function day1(t){let s=village(P.day,t,{sun:[440,150,36]});
 s+=well(270,780,1.5,P.day);
 s+=walker(120+t*10,900,1.2,t,'#d6463a','#f2c230','empty')+walker(420-t*8,920,1.25,t*1.1,'#7a4aa0','#1f8a8a','head');
 s+=headBody(190,880,.75,'#6b3e26','#f2c230',null,{t})+headBody(350,885,.75,'#5a3420','#1f8a8a','#2b2118',{t});return s}
function day3(t){let s=`<rect width="540" height="960" fill="#b5784a"/><rect y="0" width="540" height="140" fill="#8f5a33"/><path d="M0 140 H540" stroke="${O}" stroke-width="${SW}"/>
 <rect y="720" width="540" height="240" fill="#7a4e30" stroke="${O}" stroke-width="${SW}"/><rect x="360" y="230" width="110" height="110" fill="#7cc7ee" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<rect x="60" y="690" width="330" height="60" rx="10" fill="#e9d3b0" stroke="${O}" stroke-width="${SW}"/>
 <circle cx="105" cy="680" r="26" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/><path d="M90 672 q6 -3 10 0 M110 672 q6 -3 10 0" stroke="${O}" stroke-width="2" fill="none"/>
 <path d="M130 660 Q260 630 390 690 L390 720 L130 720 Z" fill="#d6463a" stroke="${O}" stroke-width="${SW}"/>
 <path d="M80 640 q4 -${8+3*Math.sin(t*4)} 8 0 M95 630 q4 -${8+3*Math.cos(t*4)} 8 0" stroke="#e5484d" stroke-width="2" fill="none"/>`;
 s+=headBody(420,700,1.3,'#5a3420','#1f8a8a','#e86a33',{t,sad:1})+clayJar(480,920,1.2);return s}
function micro(t){let s=`<rect width="540" height="960" fill="#dfeef2"/>`;
 s+=`<path d="M270 640 Q170 760 190 830 Q215 900 270 900 Q325 900 350 830 Q370 760 270 640 Z" fill="#9fd8ef" stroke="${O}" stroke-width="5"/>`;
 return s+magnifier(270,420,170,t,18)}
function latrine(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-30" y="-80" width="60" height="80" fill="#a8783c" stroke="${O}" stroke-width="${SW}"/><path d="M-36 -80 L0 -100 L36 -80 Z" fill="#7a4a2c" stroke="${O}" stroke-width="${SW}"/><rect x="-16" y="-62" width="32" height="62" fill="#7a4a2c" stroke="${O}" stroke-width="2"/><path d="M-4 -52 a6 6 0 1 0 8 0 a4 4 0 1 1 -8 0" fill="#f6c344"/></g>`}
function seep(t){let s=sky(P.day,[460,90,30]);
 s+=`<rect y="380" width="540" height="580" fill="#a8703f" stroke="${O}" stroke-width="${SW}"/><rect y="380" width="540" height="40" fill="${P.day.ground}" stroke="${O}" stroke-width="${SW}"/>
 <path d="M0 560 Q270 540 540 570" stroke="#8f5a33" stroke-width="3" fill="none"/><rect y="760" width="540" height="200" fill="#4f9fc2" stroke="${O}" stroke-width="${SW}"/>
 ${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${i*70} ${800+(i%2)*40} q14 -6 28 0" stroke="#d6eef7" stroke-width="3" fill="none"/>`).join('')}`;
 s+=latrine(120,400,1.3)+`<path d="M95 420 h50 v120 q-25 18 -50 0 Z" fill="#5a3a22" stroke="${O}" stroke-width="2"/>`;
 s+=`<rect x="365" y="380" width="50" height="400" fill="#cdbb9c" stroke="${O}" stroke-width="${SW}"/><rect x="378" y="380" width="24" height="400" fill="#6a8fa0"/>`+well(390,400,.8,P.day);
 const prog=clamp(t/2.2);
 s+=`<path d="M120 540 Q200 640 300 700 Q360 740 390 770" stroke="#6b8a2a" stroke-width="10" fill="none" stroke-dasharray="14 12" stroke-dashoffset="${-t*40}" pathLength="100" opacity=".85" style="clip-path:inset(0 ${100-prog*100}% 0 0)"/>`;
 for(let i=0;i<6;i++){const u=clamp(prog*1.1-i*.12);if(u<=0)continue;const x=120+270*u,y=540+230*Math.pow(u,1.2);
  s+=`<g transform="translate(${x},${y}) rotate(${i*50+t*80})"><ellipse rx="9" ry="5" fill="#7bbf5a" stroke="${O}" stroke-width="1.8"/></g>`}
 return s}
window.SCHED=[
 ['hook',(t)=>hookWell(t),{zoom:[1.0,1.06]}],
 ['day0',(t)=>celebrate(t),{zoom:[1.0,1.04]}],
 ['day1',(t)=>day1(t),{zoom:[1.0,1.05]}],
 ['spot',(t)=>village(P.day,t,{sun:[440,150,36]})+well(330,780,1.5,P.day)+latrine(110,760,1.1)+`<text x="270" y="460" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="${90+6*Math.sin(t*4)}" fill="#e5484d" stroke="${O}" stroke-width="3">?</text>`,{zoom:[1.0,1.08]}],
 ['day2',(t)=>sickKids(t),{zoom:[1.0,1.05]}],
 ['day3',(t)=>day3(t),{zoom:[1.0,1.07]}],
 ['micro',(t)=>micro(t),{zoom:[1.0,1.05]}],
 ['seep',(t)=>seep(t),{zoom:[1.0,1.04]}],
 ['fix',(t)=>wellFixed(t),{zoom:[1.0,1.05]}],
 ['stat',(t)=>peopleGrid(t,[2,7,13,16],'#7bbf5a'),{zoom:[1.0,1.03]}],
 ['end',(t)=>village(P.sunset,t+5,{sun:[270,600,60]})+well(270,820,1.4,P.sunset),{zoom:[1.05,1.12]}],
];