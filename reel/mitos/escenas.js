const icons=[(t)=>glassABC(270,600,1.6,'?',0,t),(t)=>globe(270,560,130,t),(t)=>potFire(270,640,1.6,t),(t)=>walker(270,720,1.9,t,'#7a4aa0','#f2c230','head'),(t)=>magnifier(270,540,130,t,12)];
const verdict=[0,1,0,1,1];
const bg=`<rect width="540" height="960" fill="#f4ead6"/>`;
function stampV(t,v){const p=back(clamp(t/.35));const c=v?'#3f8a4a':'#e5484d';return `<g transform="translate(270,860) rotate(-6) scale(${.6+.4*p})"><rect x="-130" y="-48" width="260" height="96" rx="12" fill="#fff" stroke="${c}" stroke-width="8"/><text y="22" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="58" fill="${c}">${v?'FACT':'MYTH'}</text></g>`}
const sc=(n)=>{let m=0,f=0;for(let i=0;i<n;i++)verdict[i]?f++:m++;return [m,f]};
const S=[['hook',(t)=>bg+scoreboard(t,0,0,'MYTHS','FACTS')+icons[0](t),{zoom:[1.0,1.04]}]];
for(let i=0;i<5;i++){S.push([`m${i+1}`,(t)=>{const [m,f]=sc(i);return bg+scoreboard(t+1,m,f,'MYTHS','FACTS')+icons[i](t)},{zoom:[1.0,1.04]}]);
 S.push([`r${i+1}`,(t)=>{const [m,f]=sc(i+1);return bg+scoreboard(t,m,f,'MYTHS','FACTS')+icons[i](t)+stampV(t,verdict[i])},{zoom:[1.03,1.0]}])}
S.push(['final',(t)=>bg+scoreboard(t,2,3,'MYTHS','FACTS').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}]);
S.push(['end',(t)=>bg+scoreboard(t+1,2,3,'MYTHS','FACTS'),{zoom:[1.05,1.1]}]);
window.SCHED=S;