const MUD='#8a6a3e',CLR='#5bc0eb';
const mix=(a,b,k)=>{const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16));const A=h(a),B=h(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
function glass(x,y,s,col,lv=.8){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-40 -60 L-32 60 H32 L40 -60 Z" fill="#fff" opacity=".15" stroke="#fff" stroke-width="3"/><path d="M${-40+8*(1-lv)} ${60-120*lv} L-32 60 H32 L${40-8*(1-lv)} ${60-120*lv} Z" fill="${col}" opacity=".9"/></g>`}
function river(t,col){return `<rect x="0" y="230" width="460" height="160" fill="${col}"/><path d="${waves(0,230,460,t,col,10)} L460 390 L0 390Z" fill="${col}"/>`+[0,1,2].map(i=>`<path d="M${(i*170+t*40)%520-60} ${280+i*30} h40" stroke="#fff" stroke-width="3" opacity=".35" stroke-linecap="round"/>`).join('')+`<rect x="0" y="200" width="460" height="34" fill="#4a7a3a"/>`}
function fish(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><ellipse rx="18" ry="9" fill="#f2c14e" stroke="${K}" stroke-width="2"/><path d="M16 0 L30 -10 V10Z" fill="#f2c14e" stroke="${K}" stroke-width="2"/><circle cx="-9" cy="-2" r="2" fill="${K}"/></g>`}
function particles(cx,cy,w,h,n,t,r=4,col='#5a4020',seed=0){let s='';for(let i=0;i<n;i++){const x=cx+(rnd(i+seed)-.5)*w+Math.sin(t*2+i)*4,y=cy+(rnd(i+seed+99)-.5)*h+Math.cos(t*1.7+i)*4;s+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${col}"/>`}return s}
function germ(x,y,s=1,pop=0){if(pop>=1)return '';return `<g transform="translate(${x},${y}) scale(${s*(1+pop*.6)})" opacity="${1-pop}"><circle r="10" fill="#7bd389" stroke="${K}" stroke-width="1.8"/>${[0,60,120,180,240,300].map(a=>`<path d="M0 -10 V-15" stroke="${K}" stroke-width="1.8" transform="rotate(${a})"/>`).join('')}<circle cx="-3" cy="-2" r="1.6" fill="${K}"/><circle cx="3" cy="-2" r="1.6" fill="${K}"/></g>`}
function tap(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60 -20 H10 Q30 -20 30 0 V16" stroke="#c9cbe8" stroke-width="16" fill="none" stroke-linecap="round"/><rect x="-24" y="-44" width="16" height="22" rx="4" fill="#c9cbe8"/><rect x="-36" y="-50" width="40" height="8" rx="4" fill="#9aa3c7"/></g>`}
window.SCHED=[
 ['hook',t=>{const k=ease(clamp((t-2.5)/3));return river(t,mix(MUD,CLR,0))+`<rect x="0" y="0" width="460" height="200" fill="#1b1c36" opacity="${.0}"/>`+`<g transform="translate(${100+k*230},${120-k*10})">`+glass(0,0,1.1,mix(MUD,CLR,k),.8)+`</g>`+(t>2.5?`<path d="M150 90 Q230 30 300 80" stroke="#f2c14e" stroke-width="5" fill="none" stroke-dasharray="10 8" opacity="${clamp(t-2.5)}"/>`:'')},{}],
 ['st1',t=>{let s=river(t,MUD)+`<rect x="300" y="120" width="160" height="40" fill="#9aa3c7" stroke="${K}" stroke-width="2"/><rect x="290" y="150" width="22" height="190" fill="#c9cbe8" stroke="${K}" stroke-width="2"/>`;
  for(let i=0;i<9;i++)s+=`<path d="M${292+0} ${170+i*18} h18" stroke="${K}" stroke-width="2"/>`;
  const items=[['b',0],['p',1.2],['f',2.6]];items.forEach(([k,d],j)=>{const x=Math.min(250,-60+(t-d)*120),y=290+j*25;if(t<d)return;
   s+=k==='f'?fish(x,y,1.2):k==='b'?`<g transform="translate(${x},${y}) rotate(-10)"><path d="M-40 0 H30 M0 0 L15 -14 M-15 0 L-28 -12" stroke="#6b4a2f" stroke-width="7" stroke-linecap="round"/></g>`:`<g transform="translate(${x},${y}) rotate(80)"><rect x="-10" y="-24" width="20" height="44" rx="6" fill="#e9f3fb" opacity=".8" stroke="${K}" stroke-width="2"/><rect x="-5" y="-30" width="10" height="7" fill="#e0483e"/></g>`});
  if(t>6)s+=cross(250,200,1);return s},{}],
 ['st2',t=>{let s=tank(80,90,300,270,.85,MUD,t);const n=26;
  for(let i=0;i<n;i++){const px=230+(rnd(i)-.5)*260,py=230+(rnd(i+40)-.5)*180;const pair=t>3?ease(clamp((t-3)/3)):0;const tx=230+(rnd(Math.floor(i/2))-.5)*260,ty=230+(rnd(Math.floor(i/2)+40)-.5)*180;
   s+=`<circle cx="${(px+(tx-px)*pair*.9).toFixed(1)}" cy="${(py+(ty-py)*pair*.9).toFixed(1)}" r="4.5" fill="#4a3418"/>`}
  s+=`<rect x="200" y="20" width="60" height="40" rx="8" fill="#c9cbe8" stroke="${K}" stroke-width="2"/>`+txt(230,47,'+',26,'#151628',900);
  if(t>.8)for(let j=0;j<3;j++){const y=70+((t*180+j*60)%120);s+=`<circle cx="230" cy="${y}" r="5" fill="#f2c14e"/>`}return s},{}],
 ['st3',t=>{let s=tank(80,90,300,270,.85,MUD,t);const g=ease(clamp(t/5));
  for(let i=0;i<9;i++){const a=t*.5+i*.7,x=230+Math.cos(a+i)*(60+rnd(i)*50),y=240+Math.sin(a*1.3+i)*(40+rnd(i+3)*30);s+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(5+g*13*(0.6+rnd(i+5)*.6)).toFixed(1)}" fill="#4a3418" stroke="#2e1f0c" stroke-width="2"/>`}
  s+=`<path d="M230 40 V240" stroke="#c9cbe8" stroke-width="8"/><g transform="translate(230,240) rotate(${t*40})"><rect x="-70" y="-6" width="140" height="12" rx="6" fill="#c9cbe8" stroke="${K}" stroke-width="2"/></g><rect x="200" y="20" width="60" height="30" rx="6" fill="#9aa3c7"/>`;return s},{}],
 ['st4',t=>{const k=ease(clamp(t/6));let s=tank(40,80,380,290,.9,mix(MUD,'#7fb8c9',k),t);
  for(let i=0;i<12;i++){const x=60+rnd(i)*340,y0=130+rnd(i+20)*120,y=y0+(350-y0)*ease(clamp((t-rnd(i+30)*2)/4));s+=`<circle cx="${x.toFixed(1)}" cy="${Math.min(352,y).toFixed(1)}" r="${12+rnd(i+5)*6}" fill="#4a3418" stroke="#2e1f0c" stroke-width="2"/>`}
  return s+`<rect x="44" y="${352+14*(1-k)}" width="372" height="${14*k}" fill="#4a3418"/>`},{}],
 ['st5',t=>{let s=`<rect x="130" y="40" width="200" height="320" rx="10" fill="#1b1c36" stroke="#9aa3c7" stroke-width="3"/>
  <rect x="134" y="44" width="192" height="80" fill="#7fb8c9"/>`+(t>4.5?`<rect x="134" y="124" width="192" height="40" fill="#2a2a2a"/>`+txt(230,150,'CHARCOAL',14,'#c9cbe8',800):`<rect x="134" y="124" width="192" height="40" fill="#e8c98e"/>`)+
  `<rect x="134" y="164" width="192" height="90" fill="#e8c98e"/>`+txt(230,214,'SAND',18,'#7a5a2a',900)+`<rect x="134" y="254" width="192" height="102" fill="#8f939e"/>`;
  for(let i=0;i<16;i++)s+=`<circle cx="${145+(i%8)*24}" cy="${275+Math.floor(i/8)*40}" r="10" fill="#6c707b" stroke="${K}" stroke-width="1.5"/>`;s+=txt(230,320,'GRAVEL',18,'#fff',900);
  for(let i=0;i<7;i++){const y=60+((t*60+i*40)%60);s+=`<circle cx="${150+i*25}" cy="${Math.min(118,y)}" r="3.5" fill="#4a3418"/>`}
  for(let j=0;j<3;j++)s+=`<path d="M${200+j*30} ${360+((t*120+j*30)%30)} v10" stroke="${CLR}" stroke-width="6" stroke-linecap="round"/>`;
  return s},{}],
 ['st6',t=>{let s=tank(80,110,300,250,.85,'#6fc6ea',t);
  for(let i=0;i<10;i++){const pop=clamp((t-2-i*.25)/.35);s+=germ(110+rnd(i)*240,190+rnd(i+11)*140,1.1,pop)}
  if(t>1)for(let j=0;j<4;j++){const y=40+((t*160+j*40)%140);s+=`<g transform="translate(${150+j*55},${y})"><circle r="11" fill="#f2c14e"/>`+txt(0,5,'Cl',12,'#151628',900)+`</g>`}
  if(t>7){const q=clamp((t-7)/.5);s=`<g opacity="${1-q}">${s}</g><g opacity="${q}"><rect x="0" y="170" width="460" height="60" fill="#c9cbe8"/><rect x="0" y="180" width="460" height="40" fill="#6fc6ea"/>`;
   for(let i=0;i<8;i++)s+=`<g transform="translate(${(i*70+t*80)%520-30},200)"><circle r="8" fill="#f2c14e"/>`+txt(0,4,'Cl',9,'#151628',900)+`</g>`;s+=`</g>`}
  return s},{}],
 ['st7',t=>{let s=`<path d="M60 300 H400 V250" stroke="#c9cbe8" stroke-width="16" fill="none"/><path d="M60 300 H400 V250" stroke="#6fc6ea" stroke-width="8" fill="none" stroke-dasharray="14 10" stroke-dashoffset="${-t*60}"/>
  <rect x="30" y="110" width="80" height="70" rx="10" fill="#c9cbe8" stroke="${K}" stroke-width="2"/><path d="M50 180 L40 300 M90 180 L100 300" stroke="#9aa3c7" stroke-width="6"/>`+check(70,90,.9)+tap(405,230,1)+glass(435,330,.45,'#6fc6ea',clamp((t-3)/2.5)*.8);
  if(t>2.5)s+=`<path d="M435 ${250+((t*200)%40)} v12" stroke="#6fc6ea" stroke-width="6" stroke-linecap="round"/>`;return s},{}],
 ['fact',t=>{let s='';if(t<4.5){const q=clamp(t/4.5);s+=river(t,MUD)+`<g transform="translate(230,120)">`+tap(0,0,1.4)+`</g>`+cross(330,60,1)}
  else{const q=back(clamp((t-4.5)/.5));s+=`<g transform="translate(230,150) scale(${q})">`+txt(0,0,'2.1',120,'#f2c14e',900)+txt(0,52,'BILLION PEOPLE',30,'#fff',900)+`</g>`;
   if(t>8.5){const q2=clamp((t-8.5)/.6);s=`<g opacity="${1-q2*.7}">${s}</g><g opacity="${q2}">`+`<g transform="translate(0,80)">`+river(t,MUD)+`</g>`+`<g transform="translate(140,330)">`+jerry(0,0,1.2,'#f2c230',.6)+`</g></g>`}
   else{for(let i=0;i<20;i++){const x=40+(i%10)*42,y=270+Math.floor(i/10)*55,on=t>5+i*.08;s+=`<g transform="translate(${x},${y})" opacity="${on?1:.2}"><circle cy="-22" r="8" fill="#f2c14e"/><path d="M-11 6 Q-11 -12 0 -12 Q11 -12 11 6Z" fill="#f2c14e"/></g>`}}}
  return s},{}],
 ['cta',t=>{let s=`<rect x="120" y="20" width="220" height="350" rx="30" fill="#0f1020" stroke="#9aa3c7" stroke-width="4"/>`;
  const q=back(clamp((t-.4)/.4));s+=`<g transform="translate(150,90) scale(${q})"><rect x="0" y="0" width="160" height="120" rx="14" fill="#f2c14e"/><g transform="translate(80,62) scale(.5)">`+glass(0,0,1,'#6fc6ea',.8)+`</g></g>`;
  const q2=back(clamp((t-2)/.4));s+=`<g transform="translate(150,230) scale(${q2})"><rect x="0" y="0" width="160" height="46" rx="14" fill="#3a3c6e"/>`+txt(80,29,'River → tap?!',15,'#fff',700)+`</g>`;return s},{}],
];
