function pot(x,y,t,boil,mud=1){let s=flame(x-40,y+70,.7,t)+flame(x,y+74,.9,t+1)+flame(x+40,y+70,.7,t+2)+`<rect x="${x-90}" y="${y-70}" width="180" height="120" rx="10" fill="#9aa3c7" stroke="${K}" stroke-width="3"/><rect x="${x-104}" y="${y-80}" width="208" height="16" rx="6" fill="#c9cbe8" stroke="${K}" stroke-width="2.5"/>
 <rect x="${x-84}" y="${y-60}" width="168" height="104" rx="6" fill="${mud?'#8f8058':'#6fc6ea'}"/>`;
 for(let i=0;i<Math.floor(boil*14);i++){const bx=x-70+rnd(i)*140,by=y+30-((t*80+rnd(i+5)*100)%90);s+=`<circle cx="${bx}" cy="${by}" r="${3+rnd(i+2)*4}" fill="none" stroke="#fff" stroke-width="2" opacity=".8"/>`}
 if(boil>.5)for(let j=0;j<3;j++){const sy=y-90-((t*40+j*30)%80);s+=`<path d="M${x-40+j*40} ${sy} q10 -12 0 -24" stroke="#fff" stroke-width="4" fill="none" opacity="${.5-((t*40+j*30)%80)/200}" stroke-linecap="round"/>`}
 return s}
window.SCHED=[
 ['hook',t=>{const ic=[(x)=>flame(x,40,.8,t),(x)=>`<rect x="${x-22}" y="-14" width="44" height="28" rx="14" fill="#fff" stroke="${K}" stroke-width="2"/>`,(x)=>`<rect x="${x-18}" y="-34" width="36" height="68" rx="16" fill="#e8d6b8" stroke="${K}" stroke-width="2"/>`,(x)=>sunI(x,0,.55,t)];
  let s='';ic.forEach((f,j)=>{const q=back(clamp((t-.3-j*.5)/.35));s+=`<g transform="translate(${70+j*107},195) scale(${q})"><circle r="48" fill="${j==3?'#f2c14e':'#2a2b52'}" opacity="${j==3?.25+.15*Math.sin(t*4):1}" stroke="#3a3c6e" stroke-width="2"/>${f(0)}</g>`+(q>0?txt(70+j*107,280,j+1,34,'#f2c14e',900):'')});return s},{}],
 ['boil',t=>{const b=clamp(t/2.5);let s=pot(200,200,t,b,1);for(let i=0;i<6;i++)s+=germ2(150+rnd(i)*100,170+rnd(i+9)*50,.8,clamp((t-5-i*.3)/.4));
  s+=clockF(390,110,40,Math.min(360,t*60),'1 MIN');if(t>4.5){const q=back(clamp((t-4.5)/.4));s+=`<g transform="translate(390,290) scale(${q})"><path d="M-50 30 L-10 -30 L10 0 L24 -18 L56 30 Z" fill="#9aa3c7" stroke="${K}" stroke-width="2"/><path d="M-10 -30 L-20 -15 L0 -15Z" fill="#fff"/></g>`}
  return s},{}],
 ['chlor',t=>{let s=`<path d="M110 120 L130 340 H290 L310 120 Z" fill="#c9cbe8" opacity=".25" stroke="#fff" stroke-width="3"/><path d="M118 160 L132 336 H288 L302 160 Z" fill="#7fb8c9" opacity=".85"/>`;
  const ty=t<1.2?40+ease(t/1.2)*150:190;s+=`<rect x="196" y="${ty}" width="28" height="14" rx="7" fill="#fff" stroke="${K}" stroke-width="2"/>`;
  if(t>1.2)for(let i=0;i<10;i++){const by=190-((t*60+i*17)%40);s+=`<circle cx="${190+rnd(i)*40}" cy="${by}" r="3" fill="#fff" opacity=".7"/>`}
  for(let i=0;i<7;i++)s+=germ2(150+rnd(i+3)*120,220+rnd(i+13)*90,.85,clamp((t-3-i*.35)/.4));
  s+=clockF(390,200,48,Math.min(180,Math.max(0,t-3.5)*60),'30 MIN');return s},{}],
 ['filt',t=>{let s=`<rect x="140" y="30" width="180" height="140" rx="10" fill="#c9cbe8" opacity=".2" stroke="#fff" stroke-width="3"/><rect x="144" y="${60+t*6}" width="172" height="${106-t*6}" fill="#8f8058" opacity=".85"/>`;
  for(let i=0;i<8;i++){const x=160+rnd(i)*140,y=90+rnd(i+4)*60;s+=germ2(x,Math.max(y,70+t*6),.7)}
  s+=`<rect x="210" y="110" width="40" height="80" rx="18" fill="#e8d6b8" stroke="${K}" stroke-width="2.5"/><rect x="140" y="185" width="180" height="170" rx="10" fill="#c9cbe8" opacity=".2" stroke="#fff" stroke-width="3"/><rect x="144" y="${351-Math.min(150,t*20)}" width="172" height="${Math.min(150,t*20)}" fill="#6fc6ea" opacity=".9"/>`;
  s+=`<path d="M230 ${195+((t*150)%40)} v10" stroke="#6fc6ea" stroke-width="6" stroke-linecap="round"/>`;if(t>5)s+=`<g transform="translate(380,110) rotate(${Math.sin(t*8)*20})"><rect x="-6" y="-40" width="12" height="50" rx="4" fill="#c98b55"/><rect x="-20" y="8" width="40" height="22" rx="5" fill="#f2c14e" stroke="${K}" stroke-width="2"/></g>`;return s},{}],
 ['sun',t=>{const cloudy=t>6.5;let s=`<rect x="0" y="300" width="460" height="90" fill="#8f939e"/>`;for(let i=0;i<12;i++)s+=`<path d="M${i*40} 300 q20 -16 40 0" stroke="#6c707b" stroke-width="4" fill="none"/>`;
  s+=sunI(cloudy?110:120,90,cloudy?.8:1,t);if(cloudy){const q=ease(clamp((t-6.5)/.6));s+=`<g transform="translate(${-80+q*230},80) scale(1.4)" opacity="${q}"><path d="M0 30 Q0 10 20 12 Q28 -6 50 4 Q66 -4 76 14 Q96 14 94 32 Z" fill="#c9cbe8" stroke="${K}" stroke-width="2"/></g>`}
  for(let i=0;i<4;i++){const k=(t*.8+i*.25)%1;s+=`<path d="M${150+i*30} ${140+k*100} l20 30" stroke="#ffd34d" stroke-width="3" opacity="${1-k}"/>`}
  s+=`<g transform="translate(260,280) rotate(-8)"><rect x="-90" y="-26" width="180" height="52" rx="22" fill="#e9f6ff" opacity=".35" stroke="#fff" stroke-width="3"/><rect x="-86" y="-10" width="172" height="34" rx="16" fill="#9fd3e8" opacity=".7"/><rect x="88" y="-12" width="20" height="24" rx="4" fill="#2f6bff"/></g>`;
  for(let i=0;i<5;i++)s+=germ2(200+i*28,285+(i%2)*8,.55,clamp((t-2.5-i*.4)/.5));
  s+=clockF(390,110,40,Math.min(360,t*55),cloudy?'2 DAYS':'6 H');return s},{}],
 ['rule',t=>{const k=ease(clamp(t/3));let s=`<g transform="translate(140,210)">`+glassB(0,0,1.3,'#9a8a62',.85)+`</g>`;for(let i=0;i<14;i++){const y0=150+rnd(i)*90,y=y0+(270-y0)*k;s+=`<circle cx="${100+rnd(i+3)*80}" cy="${y}" r="3.5" fill="#4a3418"/>`}
  if(t>3.5){const q=ease(clamp((t-3.5)/.6));s+=`<g opacity="${q}"><path d="M260 150 Q330 190 400 150 L380 230 H280 Z" fill="#f4ead6" stroke="${K}" stroke-width="2"/><path d="M330 ${80+((t*120)%60)} v14" stroke="#9fd3e8" stroke-width="6" stroke-linecap="round"/><g transform="translate(330,300)">`+glassB(0,0,.8,'#9fd3e8',Math.min(.8,(t-3.5)*.25))+`</g></g>`}return s},{}],
 ['store',t=>{const lid=clamp((t-.8)/.6);let s=`<rect x="150" y="110" width="160" height="220" rx="16" fill="#2f9fd6" stroke="${K}" stroke-width="3"/><rect x="160" y="150" width="140" height="170" rx="10" fill="#6fc6ea" opacity=".6"/>
  <rect x="140" y="${40+60*lid}" width="180" height="24" rx="8" fill="#1f6fa0" stroke="${K}" stroke-width="3"/><path d="M310 290 h24 v14" stroke="#c9cbe8" stroke-width="8" fill="none"/>`;if(t>2)s+=check(370,140,1.3);return s},{}],
 ['cta',t=>{const q=back(clamp((t-.3)/.4));return phoneCard(t,`<g transform="translate(230,180) scale(${q})"><path d="M-50 -80 H50 V90 L0 55 L-50 90 Z" fill="#f2c14e" stroke="${K}" stroke-width="3"/>`+txt(0,-10,'SAVE',30,'#151628',900)+`</g>`)},{}],
];
