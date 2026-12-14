// IG v3 · "Would you drink this?" — Neema
const BR={...P.day,water:'#7a5232'};           // brown river palette
const MUD='#a8774a',MUD2='#8a5e38';
// close-up: bowl scooping brown water
function bowlClose(t){const dip=Math.sin(t*2.2)*10;let s=`<rect width="540" height="960" fill="${MUD}"/>`;
 for(let i=0;i<9;i++){const x=(i*97+t*20)%600-30;s+=`<path d="M${x} ${380+i*60} q20 -8 40 0" stroke="#c99a68" stroke-width="4" fill="none" opacity=".7"/>`}
 s+=`<g transform="translate(270,${560+dip}) rotate(${-12+Math.sin(t*2.2)*6})"><path d="M-150 -20 Q-150 120 0 124 Q150 120 150 -20 Z" fill="#b9bec4" stroke="${O}" stroke-width="5"/>
  <ellipse cx="0" cy="-20" rx="150" ry="34" fill="${MUD2}" stroke="${O}" stroke-width="5"/><ellipse cx="-40" cy="-28" rx="40" ry="8" fill="#c99a68" opacity=".7"/></g>`;
 s+=`<path d="M440 ${460+dip} Q500 520 540 600 L540 760 Q480 700 420 ${640+dip} Z" fill="#6b3e26" stroke="${O}" stroke-width="5"/>`;
 return s}
// glass of brown (or clear) water, big
function bigGlass(x,y,s,fill,t,label){let o=`<g transform="translate(${x},${y}) scale(${s})"><path d="M-70 -230 L-55 0 H55 L70 -230 Z" fill="#eef8fc" stroke="${O}" stroke-width="5"/>
 <path d="M-66 -180 L-56 -6 H56 L66 -180 Z" fill="${fill}" opacity=".92"/><ellipse cx="0" cy="-180" rx="66" ry="10" fill="${fill}" stroke="${O}" stroke-width="2"/>`;
 if(fill===MUD)for(let i=0;i<10;i++){const a=i*1.7+t;o+=`<circle cx="${Math.sin(a)*38}" cy="${-90+Math.cos(a*1.2)*60}" r="${2+i%3}" fill="#6b4a2c" opacity=".6"/>`}
 o+=`<path d="M-50 -210 L-40 -30" stroke="#fff" stroke-width="7" opacity=".6"/></g>`;
 if(label)o+=`<text x="${x}" y="${y+60}" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="26" fill="#f4ead6" stroke="#2b2118" stroke-width="4" paint-order="stroke">${label}</text>`;
 return o}
function teaCups(t){let s=`<rect width="540" height="960" fill="#e9d3b0"/><rect y="600" width="540" height="360" fill="#b5784a" stroke="${O}" stroke-width="${SW}"/>`;
 s+=headBody(270,600,2.6,'#5a3420','#2f6f9f','#2b2118',{t});
 s+=`<g transform="translate(270,760)"><path d="M-80 -70 Q-80 30 0 34 Q80 30 80 -70 Z" fill="#f4ead6" stroke="${O}" stroke-width="5"/><path d="M80 -50 q40 0 40 30 q0 30 -40 30" fill="none" stroke="${O}" stroke-width="10"/>
  <ellipse cx="0" cy="-70" rx="80" ry="16" fill="#c9a27a" stroke="${O}" stroke-width="4"/></g>`;
 for(let i=0;i<3;i++){const k=(t*.6+i/3)%1;s+=`<path d="M${240+i*30} ${670-k*80} q10 -12 0 -24 q-10 -12 0 -24" stroke="#fff" stroke-width="5" fill="none" opacity="${.7*(1-k)}"/>`}
 return s}
function noTap(t){let s=village(P.sunset,t,{sun:[440,200,40]});s+=dryTap(300,560,2.2,t);
 s+=`<g transform="translate(150,860)"><circle r="70" fill="#e5484d" stroke="${O}" stroke-width="5" opacity=".95"/><path d="M-44 -44 L44 44" stroke="#fff" stroke-width="14"/><text y="8" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="22" fill="#fff" dy="-2"></text></g>`;
 return s}
function splitGlass(t){const k=ease(clamp(t/1.2));let s=`<rect width="540" height="480" fill="#cfe2ea"/><rect y="480" width="540" height="480" fill="#c9814f"/>`;
 s+=`<path d="M0 480 H540" stroke="${O}" stroke-width="6"/>`;
 s+=`<text x="270" y="70" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="30" fill="#14213d">YOUR GLASS</text>`;
 s+=`<text x="270" y="930" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="30" fill="#f4ead6">NEEMA'S GLASS</text>`;
 s+=`<g transform="translate(${-200+200*k},0)">${bigGlass(270,440,1.3,'#9fd8ef',t)}</g>`;
 s+=`<g transform="translate(${200-200*k},0)">${bigGlass(270,890,1.3,MUD,t)}</g>`;
 return s}
function walkEmpty(p,t){return pathScene(p,t).replace(aminaSide(250,790,1.9,t,'head'),aminaSide(250,790,1.9,t,'empty'))}
window.SCHED=[
 ['hook',(t)=>bowlClose(t),{zoom:[1.08,1.0]}],
 ['walk',(t)=>t<2.0?walkEmpty(P.dawn,t):walkEmpty({...P.day,sky1:'#f3b07a',sky2:'#f7d9a8'},t)+jerry(250,640,0,'#f2c230'),{zoom:[1.0,1.05]}],
 ['scoop',(t)=>t<1.6?riverScene(BR,t+2):bowlClose(t),{zoom:[1.0,1.06]}],
 ['ask',(t)=>`<rect width="540" height="960" fill="#14213d"/>`+bigGlass(270,800,1.7,MUD,t),{zoom:[1.04,1.1]}],
 ['tea',(t)=>teaCups(t),{zoom:[1.0,1.05]}],
 ['nochoice',(t)=>t<2.4?noTap(t):riverScene(BR,t),{zoom:[1.0,1.05]}],
 ['carry',(t)=>t<2.8?pathScene(P.day,t)+counterBox(320,250,'WATER','20 L'):pathScene(P.sunset,t)+counterBox(320,250,'ON HER HEAD','≈ 20 kg'),{zoom:[1.0,1.05]}],
 ['fact',(t)=>bigNumber(t,106,'DRINK FROM RIVERS, LAKES & PONDS','#f6c344','MILLION'),{zoom:[1.0,1.04]}],
 ['glass',(t)=>splitGlass(t),{zoom:[1.0,1.04]}],
 ['end',(t)=>`<rect width="540" height="960" fill="#14213d"/>`+bigGlass(270,900,1.2,MUD,t),{zoom:[1.0,1.06]}],
];
