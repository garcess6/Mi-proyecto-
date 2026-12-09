function gutTube(t){let s=`<path d="M-20 120 C80 60 140 200 230 140 S380 80 480 150" stroke="#e8908a" stroke-width="110" fill="none" stroke-linecap="round"/><path d="M-20 120 C80 60 140 200 230 140 S380 80 480 150" stroke="#f4b3a8" stroke-width="80" fill="none"/>`;return s}
function wallPts(i){const u=(i%12)/12,x=-10+u*480,y=120+Math.sin(u*6.3+1)*40;return [x,y]}
function pers(x,y,s,c){return `<g transform="translate(${x},${y}) scale(${s})"><circle cy="-30" r="11" fill="${c}"/><path d="M-15 8 Q-15 -16 0 -16 Q15 -16 15 8Z" fill="${c}"/></g>`}
window.SCHED=[
 ['hook',t=>{let s=`<g transform="translate(200,210)">`+glassB(0,0,1.6,'#9fd3e8',.8)+`</g>`;const mx=250+Math.sin(t*1.2)*30,my=190+Math.cos(t)*20;
  s+=`<defs><clipPath id="lens"><circle cx="${mx}" cy="${my}" r="62"/></clipPath></defs><g clip-path="url(#lens)"><circle cx="${mx}" cy="${my}" r="62" fill="#9fd3e8"/>`;for(let i=0;i<8;i++)s+=vibrio(mx-40+rnd(i)*80,my-40+rnd(i+3)*80,1,rnd(i+7)*360,t+i);
  return s+`</g><circle cx="${mx}" cy="${my}" r="62" fill="none" stroke="#fff" stroke-width="8"/><path d="M${mx+44} ${my+44} L${mx+80} ${my+80}" stroke="#fff" stroke-width="13" stroke-linecap="round"/>`},{}],
 ['sip',t=>{const lv=.8-clamp((t-.5)/1.5)*.15;let s=`<g transform="translate(230,210)">`+glassB(0,0,1.6,'#9fd3e8',lv)+`</g>`;
  if(t>4.2){const q=back(clamp((t-4.2)/.4));for(let i=0;i<9;i++)s+=`<g transform="translate(${170+rnd(i)*120},${180+rnd(i+3)*120}) scale(${q})">`+vibrio(0,0,1.2,rnd(i+5)*360,t+i)+`</g>`;s+=cross(370,90,q)}
  return s},{}],
 ['gut',t=>{let s=gutTube(t);const n=Math.min(24,2+Math.floor(t*4));for(let i=0;i<n;i++){const [x,y]=wallPts(i);const off=i<12?-30:30;s+=vibrio(x+(i>=12?20:0),y+off+Math.sin(t*3+i)*2,1.1,off<0?180:0,t+i)}
  if(t<1.5)s+=vibrio(-20+t*160,150,1.2,0,t);return `<g transform="translate(0,60)">${s}</g>`},{}],
 ['toxin',t=>{let s=gutTube(t);for(let i=0;i<12;i++){const [x,y]=wallPts(i);s+=vibrio(x,y-30,1,180,t+i);
   if(t>1){const k=((t-1)*.8+rnd(i))%1;s+=`<circle cx="${x+10}" cy="${y-90+k*60}" r="${4}" fill="#b56cf0" opacity="${1-k}"/>`}}
  if(t>2.5)for(let i=0;i<10;i++){const k=((t-2.5)*.9+rnd(i+20))%1;const x=30+i*44;s+=drop(x,40+k*180,.45,'#5bc0eb')}
  return `<g transform="translate(0,60)">${s}</g>`+(t>2.5?`<path d="M400 40 v70 m-14 -14 l14 14 l14 -14" stroke="#5bc0eb" stroke-width="6" fill="none" stroke-linecap="round"/>`:'')},{}],
 ['wait',t=>{const k=ease(clamp(t/3));let s=`<rect x="40" y="70" width="380" height="14" rx="7" fill="#2a2b52"/><rect x="40" y="70" width="${380*k}" height="14" rx="7" fill="#f2c14e"/>`+txt(40,120,'12 h',20,'#fff',900,'start')+txt(420,120,'5 days',20,'#fff',900,'end');
  if(t>4){for(let i=0;i<20;i++){const on=t>4+i*.08;const sev=[3,11,16].includes(i);const x=60+(i%10)*38,y=210+Math.floor(i/10)*80;s+=`<g opacity="${on?1:.15}">`+pers(x,y,1.3,sev?'#e0483e':'#7bd389')+`</g>`}}
  if(t>8){for(let i=0;i<5;i++){const k2=((t-8)*.6+i*.2)%1;s+=vibrio(80+i*80,340-k2*30,.8,0,t+i)}}return s},{}],
 ['severe',t=>{const lv=1-ease(clamp((t-1)/6))*.45;let s=`<g transform="translate(150,200)"><circle cy="-120" r="34" fill="#c9cbe8"/><path d="M-60 140 V-40 Q-60 -80 0 -80 Q60 -80 60 -40 V140 Z" fill="#c9cbe8"/>
  <clipPath id="bd"><path d="M-60 140 V-40 Q-60 -80 0 -80 Q60 -80 60 -40 V140 Z"/></clipPath><rect clip-path="url(#bd)" x="-60" y="${140-220*lv}" width="120" height="220" fill="#5bc0eb"/></g>`;
  s+=`<rect x="300" y="60" width="40" height="260" rx="20" fill="#2a2b52" stroke="#fff" stroke-width="2"/><rect x="306" y="${66+248*(1-lv)}" width="28" height="${248*lv}" rx="14" fill="${lv<.7?'#e0483e':'#5bc0eb'}"/>`+txt(320,350,'WATER',16,'#fff',900);
  if(t>6)s+=clockF(400,110,36,(t-6)*120,'');return s},{}],
 ['ors',t=>{let s=`<g transform="translate(110,220)">`+glassB(0,0,1.1,'#9fd3e8',.75)+`</g>`;const q1=back(clamp((t-2.2)/.4)),q2=back(clamp((t-3)/.4));
  s+=`<g transform="translate(230,230) scale(${q1})"><rect x="-26" y="-50" width="52" height="90" rx="14" fill="#fff" stroke="${K}" stroke-width="2.5"/><rect x="-26" y="-60" width="52" height="22" rx="8" fill="#9aa3c7"/>`+txt(0,10,'SALT',13,'#151628',900)+`</g>`;
  s+=`<g transform="translate(340,240) scale(${q2})"><rect x="-30" y="-30" width="40" height="40" fill="#fff" stroke="${K}" stroke-width="2"/><rect x="0" y="-10" width="40" height="40" fill="#fff" stroke="${K}" stroke-width="2"/></g>`+txt(170,230,q1>0?'+':'',40,'#f2c14e',900)+txt(285,230,q2>0?'+':'',40,'#f2c14e',900);
  if(t>5.5){const q=back(clamp((t-5.5)/.5));s=`<g opacity="${1-clamp((t-5.5)/.3)}">${s}</g><g transform="translate(230,200) scale(${q})"><rect x="-90" y="-110" width="180" height="220" rx="16" fill="#f2c14e" stroke="${K}" stroke-width="3"/>`+txt(0,-10,'ORS',64,'#151628',900)+txt(0,40,'Oral rehydration',16,'#151628',800)+txt(0,62,'solution',16,'#151628',800)+`</g>`+check(360,80,q)}
  return s},{}],
 ['cure',t=>{const q=back(clamp((t-.3)/.4)),q2=back(clamp((t-1)/.4));return `<g transform="translate(130,200) scale(${q})"><path d="M-60 -40 H10 Q30 -40 30 -20 V-4" stroke="#c9cbe8" stroke-width="16" fill="none" stroke-linecap="round"/><rect x="-24" y="-64" width="16" height="22" rx="4" fill="#c9cbe8"/><path d="M30 ${10+((t*150)%40)} v10" stroke="#5bc0eb" stroke-width="7" stroke-linecap="round"/>`+txt(0,110,'SAFE WATER',20,'#fff',900)+check(60,-80,1)+`</g>`+
  `<g transform="translate(330,200) scale(${q2})"><rect x="-40" y="-80" width="60" height="70" rx="8" fill="#e9eef7" stroke="${K}" stroke-width="2.5"/><path d="M-50 -10 H50 Q50 40 0 50 Q-50 40 -50 -10Z" fill="#e9eef7" stroke="${K}" stroke-width="2.5"/><rect x="-20" y="50" width="40" height="20" fill="#e9eef7" stroke="${K}" stroke-width="2.5"/>`+txt(0,110,'SANITATION',20,'#fff',900)+check(60,-80,1)+`</g>`},{}],
 ['cta',t=>{const q=back(clamp((t-.4)/.4));return phoneCard(t,`<g transform="translate(150,90) scale(${q})"><rect x="0" y="0" width="160" height="46" rx="14" fill="#3a3c6e"/>`+txt(80,29,'"One sip won\'t hurt"',13,'#fff',700)+`</g>`+(t>2?`<g transform="translate(170,160) scale(${back(clamp((t-2)/.4))})"><rect x="0" y="0" width="150" height="120" rx="14" fill="#f2c14e"/><g transform="translate(75,55)">`+vibrio(0,0,2.2,0,t)+`</g>`+txt(75,108,'Watch this',14,'#151628',900)+`</g>`:''))},{}],
];
