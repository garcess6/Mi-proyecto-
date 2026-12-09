const BL=[3,11,17,24];
window.SCHED=[
 ['hook',t=>dish(230,190,140,Math.min(34,Math.floor(t*5)),BL,1)+`<g transform="translate(${330+Math.sin(t)*20},${120+Math.cos(t*.8)*15})"><circle r="46" fill="none" stroke="#fff" stroke-width="7"/><circle r="46" fill="#fff" opacity=".12"/><path d="M33 33 L62 62" stroke="#fff" stroke-width="11" stroke-linecap="round"/></g>`,{}],
 ['four',t=>{const L=['SAMPLE','FILTER','INCUBATE','READ'];let s='';L.forEach((l,j)=>{const x=30+(j%2)*210,y=30+Math.floor(j/2)*175,on=t>.2+j*.35;const q=back(clamp((t-.2-j*.35)/.3));
  s+=`<g transform="translate(${x+100},${y+80}) scale(${on?0.85+0.15*q:0.85})"><rect x="-95" y="-75" width="190" height="150" rx="16" fill="${on?'#f2c14e':'#23244a'}" stroke="${on?'#fff':'#3a3c6e'}" stroke-width="2.5"/>`+txt(0,8,j+1,64,on?'#151628':'#3a3c6e',900)+txt(0,52,l,18,on?'#151628':'#3a3c6e',900)+`</g>`});return s},{}],
 ['s1',t=>{const lv=clamp((t-.8)/2.2),capOn=t>3.4;let s=`<g transform="translate(150,330)"><rect x="-52" y="-200" width="104" height="200" rx="18" fill="#e8f1f8" opacity=".25" stroke="#fff" stroke-width="3"/>
  <rect x="-48" y="${-196+196*(1-lv)}" width="96" height="${196*lv}" rx="14" fill="#5bc0eb" opacity=".85"/>
  <rect x="-30" y="${capOn?-232:-262}" width="60" height="34" rx="6" fill="#2f6bff" stroke="${K}" stroke-width="2"/>`+txt(0,-90,'STERILE',15,'#151628',900)+`</g>`;
  if(t<3)s+=`<path d="M150 ${20+((t*400)%110)} v20" stroke="#5bc0eb" stroke-width="10" stroke-linecap="round"/>`;
  if(t>4.4){const q=back(clamp((t-4.4)/.4));s+=`<g transform="translate(330,250) scale(${q})"><rect x="-80" y="-60" width="160" height="120" rx="12" fill="#e9eef7" stroke="${K}" stroke-width="2.5"/><rect x="-80" y="-60" width="160" height="34" rx="12" fill="#2f9fd6"/>
   <path d="M0 -10 v50 M-22 2 L22 28 M22 2 L-22 28" stroke="#2f9fd6" stroke-width="5" stroke-linecap="round"/></g>`}
  if(t>6.2)s+=`<g transform="translate(${330+(t-6.2)*60},110)"><path d="M-40 0 h50 M-30 14 h40 M-20 28 h30" stroke="#f2c14e" stroke-width="4" stroke-linecap="round"/></g>`;return s},{}],
 ['s2',t=>{const lv=1-clamp((t-1)/6);let s=`<g transform="translate(230,0)">
  <rect x="-70" y="30" width="140" height="130" rx="8" fill="#fff" opacity=".12" stroke="#fff" stroke-width="3"/>
  <rect x="-66" y="${34+122*(1-lv)}" width="132" height="${122*lv}" fill="#8a7a52" opacity=".85"/>`;
  for(let i=0;i<14;i++)if(rnd(i+3)<lv)s+=bacterium(-50+rnd(i)*100,60+rnd(i+7)*90*lv+122*(1-lv)*.9,.9);
  s+=`<rect x="-78" y="160" width="156" height="12" rx="3" fill="#f2c14e" stroke="${K}" stroke-width="2"/>`;
  const stuck=Math.floor(clamp((t-1)/6)*14);for(let i=0;i<stuck;i++)s+=bacterium(-66+i*10,156,.6);
  s+=`<path d="M-60 172 L-14 230 V260 H14 V230 L60 172 Z" fill="#fff" opacity=".12" stroke="#fff" stroke-width="3"/>
  <path d="M-46 270 L-80 370 H80 L46 270 Z" fill="#fff" opacity=".1" stroke="#fff" stroke-width="3"/>
  <rect x="-76" y="${370-80*(1-lv)}" width="152" height="${80*(1-lv)}" fill="#5bc0eb" opacity=".85"/>`;
  if(lv>0&&t>1)s+=`<path d="M0 ${262+((t*300)%60)} v12" stroke="#5bc0eb" stroke-width="7" stroke-linecap="round"/>`;
  return s+`</g>`},{}],
 ['s3',t=>{let s=`<rect x="60" y="40" width="240" height="300" rx="16" fill="#d9dde8" stroke="${K}" stroke-width="3"/><rect x="82" y="64" width="196" height="200" rx="10" fill="#2a2440" stroke="${K}" stroke-width="2"/>
  <rect x="82" y="64" width="196" height="200" rx="10" fill="#ff9d3a" opacity="${.18+.08*Math.sin(t*3)}"/>
  <path d="M92 180 h176" stroke="#9aa3c7" stroke-width="4"/>`;
  const dx=t<1.5?-140+ease(t/1.5)*320:180;s+=`<g transform="translate(${dx},150)">`+`<ellipse cx="0" cy="0" rx="58" ry="20" fill="#f1d3a6" stroke="${K}" stroke-width="2"/><ellipse cx="0" cy="-6" rx="58" ry="20" fill="#cfe3ee" opacity=".5" stroke="#fff" stroke-width="2"/></g>`;
  s+=`<circle cx="270" cy="300" r="12" fill="#3fbf6f"/><rect x="110" y="286" width="110" height="28" rx="6" fill="#151628"/>`+txt(165,307,'35.0°C',20,'#ff9d3a',900);
  const a=t*90;s+=`<g transform="translate(380,250)"><circle r="56" fill="#fff" stroke="${K}" stroke-width="3"/><path d="M0 0 L0 -40" stroke="#151628" stroke-width="5" stroke-linecap="round" transform="rotate(${a})"/><path d="M0 0 L0 -26" stroke="#e0483e" stroke-width="6" stroke-linecap="round" transform="rotate(${a/12})"/><circle r="5" fill="#151628"/></g>`;
  s+=`<g transform="translate(380,90)"><rect x="-14" y="-50" width="28" height="100" rx="14" fill="#fff" stroke="${K}" stroke-width="2.5"/><rect x="-6" y="${-40+60*(1-clamp(t/2))}" width="12" height="${60*clamp(t/2)+20}" rx="6" fill="#e0483e"/><circle cy="52" r="18" fill="#e0483e" stroke="${K}" stroke-width="2.5"/></g>`;
  return s},{}],
 ['s4',t=>{const g=clamp(t/3);let s=dish(230,195,150,30,t>5?BL:[],0.4+0.9*g);
  if(t>5){BL.forEach((i,j)=>{const a=rnd(i+1)*6.283,d=Math.sqrt(rnd(i+50))*138;const x=230+Math.cos(a)*d,y=195+Math.sin(a)*d;const q=Math.abs(Math.sin((t-5)*4+j));s+=`<circle cx="${x}" cy="${y}" r="${14+q*4}" fill="none" stroke="#5bc0eb" stroke-width="3" opacity="${.5+.5*q}"/>`})}
  return s},{}],
 ['rule',t=>{let s=txt(230,215,'0',220,'#f2c14e',900)+txt(230,262,'E. coli',30,'#fff',800)+txt(230,296,'per 100 mL',22,'#c9cbe8',700);
  if(t>5.8){const q=back(clamp((t-5.8)/.4));s=`<g opacity="${1-q*.85}">${s}</g><g transform="translate(230,195) scale(${q})">`+dish(0,0,120,0)+`<circle cx="30" cy="-20" r="9" fill="#2f6bff" stroke="#173a9c" stroke-width="1.5"/><circle cx="30" cy="-20" r="${20+Math.sin(t*6)*4}" fill="none" stroke="#e0483e" stroke-width="4"/>`+cross(90,-90,1.2)+`</g>`}
  return s},{}],
 ['payoff',t=>{const q=back(clamp((t-.3)/.4)),q2=back(clamp((t-1)/.4));return `<g transform="translate(120,180) scale(${q})">`+dish(0,0,92,0)+check(0,140,1.1)+txt(0,-108,'SAFE',22,'#3fbf6f',900)+`</g>`+
  `<g transform="translate(340,180) scale(${q2})">`+dish(0,0,92,22,[2,5,9,14,18],.9)+cross(0,140,1.1)+txt(0,-108,'UNSAFE',22,'#e0483e',900)+`</g>`},{}],
 ['cta',t=>{let s=`<rect x="120" y="20" width="220" height="350" rx="30" fill="#0f1020" stroke="#9aa3c7" stroke-width="4"/>`;
  const q=back(clamp((t-.4)/.4));s+=`<g transform="translate(150,90) scale(${q})" style="transform-origin:0 0"><rect x="0" y="0" width="150" height="46" rx="14" fill="#3a3c6e"/>`+txt(75,30,'"It looks clean."',15,'#fff',700)+`</g>`;
  const q2=back(clamp((t-2)/.4));s+=`<g transform="translate(170,160) scale(${q2})"><rect x="0" y="0" width="150" height="120" rx="14" fill="#f2c14e"/>`+`<g transform="translate(75,52) scale(.32)">`+dish(0,0,110,10,[2,6])+`</g>`+txt(75,110,'Watch this',14,'#151628',900)+`</g>`;
  if(t>3.5)s+=`<g transform="translate(${390+Math.sin(t*2)*6},${300-((t-3.5)*30)%60})">`+drop(0,0,1.2,'#f2c14e')+`</g>`;return s},{}],
];
