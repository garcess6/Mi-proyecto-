// IG v3 · "The bottle house" — SODIS
const CLR='#d6f1fa';
function tinHouse(p,t,n=6,glow=0,sun=[440,150,40]){let s=sky(p,sun)+cloud(60+t*5,130,.8)+cloud(330+t*3,220,.6);
 s+=`<path d="M0 700 L540 700 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<rect x="90" y="470" width="360" height="240" fill="#e7c9a0" stroke="${O}" stroke-width="${SW}"/><rect x="230" y="580" width="80" height="130" fill="#7a4a2c" stroke="${O}" stroke-width="${SW}"/>
 <rect x="130" y="540" width="60" height="50" fill="#7cc7ee" stroke="${O}" stroke-width="${SW}"/><rect x="350" y="540" width="60" height="50" fill="#7cc7ee" stroke="${O}" stroke-width="${SW}"/>
 <path d="M60 480 L120 400 L420 400 L480 480 Z" fill="#b9c3c9" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<14;i++)s+=`<path d="M${80+i*28} 470 L${126+i*22} 404" stroke="#8b979e" stroke-width="2"/>`;
 for(let i=0;i<n;i++){const x=150+i*48;s+=`<g transform="translate(${x},402) rotate(-90)">${bottle(0,0,1.25,CLR)}</g>`;
  if(glow)s+=`<circle cx="${x+30}" cy="395" r="${16+4*Math.sin(t*4+i)}" fill="#fff6b0" opacity=".45"/>`}
 return s}
function kidsLaugh(t){let s='';for(let i=0;i<3;i++){const x=110+i*150,b=Math.abs(Math.sin(t*8+i))*10;
 s+=`<g transform="translate(${x},${930-b})">${headBody(0,0,1.0,skins[i],['#d6463a','#2f6f9f','#f2c230'][i],'#2b2118',{t})}</g>`;
 s+=`<text x="${x}" y="${780-b}" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="30" fill="#e5484d" stroke="#fff" stroke-width="5" paint-order="stroke">HA!</text>`}return s}
const joseph=(x,y,s,t)=>headBody(x,y,s,'#5a3420','#3f8a4a','#2b2118',{t});
function sunDarts(t,germs=0){let s=`<rect width="540" height="960" fill="#2b4a7a"/>`;
 s+=`<circle cx="110" cy="160" r="${70+4*Math.sin(t*3)}" fill="#ffd76a" stroke="${O}" stroke-width="5"/>`;
 for(let i=0;i<10;i++){const a=i/10*6.28+t*.4;s+=`<path d="M${110+Math.cos(a)*85} ${160+Math.sin(a)*85} L${110+Math.cos(a)*110} ${160+Math.sin(a)*110}" stroke="#ffd76a" stroke-width="7" stroke-linecap="round"/>`}
 s+=`<g transform="translate(330,880) scale(5)">${bottle(0,0,1,CLR)}</g>`;
 for(let i=0;i<6;i++){const k=((t*.9+i/6)%1);const x=150+k*(230+i*6),y=230+k*(420+i*20);s+=`<path d="M${x} ${y} l26 30" stroke="#b27cff" stroke-width="6" stroke-linecap="round" opacity="${1-k*.3}"/><circle cx="${x+26}" cy="${y+30}" r="4" fill="#b27cff"/>`}
 if(germs){const dead=clamp((t-1.5)/3);for(let i=0;i<9;i++){const x=290+(i%3)*40,y=620+Math.floor(i/3)*60+Math.sin(t*3+i)*5;const d=i/9<dead;
  s+=`<g transform="translate(${x},${y}) rotate(${d?90:(t*50+i*40)%360})" opacity="${d?.45:1}"><ellipse rx="13" ry="8" fill="${d?'#9a9a9a':'#7bbf5a'}" stroke="${O}" stroke-width="2"/>${d?`<path d="M-5 -3 l4 4 m0 -4 l-4 4 M3 -3 l4 4 m0 -4 l-4 4" stroke="${O}" stroke-width="1.6"/>`:''}</g>`}}
 return s}
function rainScene(t){let s=`<rect width="540" height="960" fill="#55627a"/>`+tinHouse({...P.dawn,sky1:'#3b4660',sky2:'#6a7690',star:0},t,0,0,null).replace(/<defs>[^]*?<\/defs>/,'$&');
 for(let i=0;i<60;i++){const x=(i*37)%560,y=((i*71)+t*900)%1000-40;s+=`<path d="M${x} ${y} l-8 26" stroke="#cfe2ea" stroke-width="2.5" opacity=".8"/>`}return s}
function ruleCards(t){let s=`<rect width="540" height="960" fill="#f4ead6"/>`;
 const R=[['CLEAR BOTTLE','#2f6f9f',0],['CLEAR WATER','#2f6f9f',1.4],['6 HOURS · FULL SUN','#e86a33',2.6],['2 DAYS · IF CLOUDY','#55627a',4.6]];
 R.forEach(([l,c,t0],i)=>{const p=back(clamp((t-t0)/.35));if(t<t0)return;s+=`<g transform="translate(270,${340+i*130}) scale(${p})"><rect x="-210" y="-48" width="420" height="96" rx="14" fill="${c}" stroke="${O}" stroke-width="5"/><circle cx="-160" cy="0" r="26" fill="#fff" stroke="${O}" stroke-width="3"/><path d="M-172 0 l9 10 l18 -20" stroke="#3f8a4a" stroke-width="6" fill="none" stroke-linecap="round"/><text x="30" y="12" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="30" fill="#fff">${l}</text></g>`});return s}
function limitScene(t){let s=`<rect width="540" height="960" fill="#f4ead6"/>`;
 const row=(y,l,ok,t0)=>{if(t<t0)return '';const p=back(clamp((t-t0)/.35));return `<g transform="translate(270,${y}) scale(${p})"><rect x="-220" y="-50" width="440" height="100" rx="14" fill="#fff" stroke="${O}" stroke-width="5"/><text x="-40" y="12" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="34" fill="#14213d">${l}</text><circle cx="150" cy="0" r="34" fill="${ok?'#3f8a4a':'#e5484d'}" stroke="${O}" stroke-width="4"/><path d="${ok?'M134 0 l10 12 l22 -24':'M136 -14 l28 28 m0 -28 l-28 28'}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>`};
 return s+row(380,'MUD',0,.2)+row(520,'CHEMICALS',0,.9)+row(700,'GERMS',1,2.1)}
function doorKnock(t){let s=`<rect width="540" height="960" fill="#e7c9a0"/><rect x="140" y="260" width="260" height="560" fill="#7a4a2c" stroke="${O}" stroke-width="6"/><circle cx="370" cy="560" r="10" fill="#f2c230" stroke="${O}" stroke-width="3"/><rect y="820" width="540" height="140" fill="#c9874f" stroke="${O}" stroke-width="${SW}"/>`;
 if(t<1.8){const k=(t*3)%1;s+=`<text x="420" y="${420-k*20}" font-family="Helvetica" font-weight="900" font-size="44" fill="#e5484d" stroke="#fff" stroke-width="5" paint-order="stroke" opacity="${1-k*.4}">KNOCK</text>`}
 else s+=`<rect x="140" y="260" width="260" height="560" fill="#2b2118"/>`+joseph(270,900,2.4,t);
 return s}
window.SCHED=[
 ['hook',(t)=>t<2.4?tinHouse(P.day,t,6,0,[460,330,34])+counterBox(320,250,'IN THE SUN',Math.min(6,Math.floor(t*3))+' h'):tinHouse(P.day,t,6,0,[460,330,34])+kidsLaugh(t),{zoom:[1.08,1.0]}],
 ['roof',(t)=>tinHouse(P.day,t,Math.min(6,1+Math.floor(t*2))),{zoom:[1.0,1.08]}],
 ['joseph',(t)=>tinHouse(P.day,t)+joseph(400,940,1.8,t),{zoom:[1.02,1.08]}],
 ['kids',(t)=>tinHouse(P.sunset,t)+kidsLaugh(t),{zoom:[1.0,1.05]}],
 ['rain',(t)=>t<2.3?rainScene(t):sickKids(t),{zoom:[1.0,1.05]}],
 ['trick',(t)=>sunDarts(t,0),{zoom:[1.0,1.05]}],
 ['germs',(t)=>sunDarts(t,1),{zoom:[1.0,1.06]}],
 ['rules',(t)=>ruleCards(t),{zoom:[1.0,1.03]}],
 ['limit',(t)=>limitScene(t),{zoom:[1.0,1.03]}],
 ['knock',(t)=>doorKnock(t),{zoom:[1.0,1.06]}],
 ['end',(t)=>`<rect width="540" height="960" fill="#2b4a7a"/><circle cx="270" cy="170" r="${60+4*Math.sin(t*3)}" fill="#ffd76a" stroke="${O}" stroke-width="5"/>`,{zoom:[1.0,1.06]}],
];
