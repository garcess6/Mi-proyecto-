const soap=(t)=>`<g transform="translate(270,560) rotate(${Math.sin(t*2)*4})"><rect x="-120" y="-60" width="240" height="120" rx="40" fill="#f7b6c8" stroke="${O}" stroke-width="5"/><text y="14" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="40" fill="#fff">SOAP</text></g>`+[0,1,2,3,4].map(i=>{const k=(t*.5+i*.2)%1;return `<circle cx="${180+i*45}" cy="${460-k*160}" r="${10+i%3*6}" fill="#fff" opacity="${.8-k*.7}" stroke="#9fd8ef" stroke-width="2"/>`}).join('');
const clearG=(t)=>`<g transform="translate(270,560)"><path d="M-90 -150 L-72 130 H72 L90 -150 Z" fill="#e9f6ff" stroke="${O}" stroke-width="5"/><path d="M-84 -80 L-72 130 H72 L84 -80 Z" fill="#d7f0ff"/></g>`+(t>.6?magnifier(330,560,90,t,8):'');
const ice=(t)=>`<g transform="translate(270,560)">${[0,1,2].map(i=>`<g transform="translate(${-110+i*110},${Math.sin(t*2+i)*6}) rotate(${i*10-10})"><rect x="-45" y="-45" width="90" height="90" rx="14" fill="#dff3fb" stroke="${O}" stroke-width="4"/><path d="M-25 -25 L-5 -30" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>`).join('')}</g>`;
const germ=(t)=>`<g transform="translate(270,540) rotate(${t*20})"><ellipse rx="110" ry="56" fill="#7cc36a" stroke="${O}" stroke-width="5"/>${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${Math.cos(i*.785)*110*.9} ${Math.sin(i*.785)*56*.9} l${Math.cos(i*.785)*30} ${Math.sin(i*.785)*30}" stroke="${O}" stroke-width="4"/>`).join('')}<path d="M110 0 q40 ${Math.sin(t*8)*20} 80 0" stroke="${O}" stroke-width="5" fill="none"/><circle cx="-30" cy="-6" r="10" fill="${O}"/><circle cx="20" cy="-6" r="10" fill="${O}"/></g>`;
const icons=[clearG,ice,germ,soap];const verdict=[0,0,1,1];
const bg=`<rect width="540" height="960" fill="#f4ead6"/>`;
function stampV(t,v){const p=back(clamp(t/.35));const c=v?'#3f8a4a':'#e5484d';return `<g transform="translate(270,820) rotate(-6) scale(${.6+.4*p})"><rect x="-130" y="-48" width="260" height="96" rx="12" fill="#fff" stroke="${c}" stroke-width="8"/><text y="22" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="58" fill="${c}">${v?'FACT':'MYTH'}</text></g>`}
const sc=(n)=>{let m=0,f=0;for(let i=0;i<n;i++)verdict[i]?f++:m++;return [m,f]};
const S=[['hook',(t)=>bg+scoreboard(t,0,0,'MYTHS','FACTS'),{zoom:[1.0,1.04]}]];
for(let i=0;i<4;i++){S.push([`c${i+1}`,(t)=>{const [m,f]=sc(i);return bg+scoreboard(t+1,m,f,'MYTHS','FACTS')+icons[i](t)},{zoom:[1.0,1.04]}]);
 S.push([`v${i+1}`,(t)=>{const [m,f]=sc(i+1);return bg+scoreboard(t,m,f,'MYTHS','FACTS')+icons[i](t)+stampV(t,verdict[i])},{zoom:[1.03,1.0]}])}
S.push(['score',(t)=>bg+scoreboard(t,2,2,'MYTHS','FACTS').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}]);
S.push(['end',(t)=>bg+scoreboard(t+1,2,2,'MYTHS','FACTS'),{zoom:[1.05,1.1]}]);
window.SCHED=S;
