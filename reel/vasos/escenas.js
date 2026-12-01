const table3=()=>`<rect width="540" height="960" fill="#f4ead6"/><rect y="700" width="540" height="260" fill="#c9a06a" stroke="${O}" stroke-width="${SW}"/>`;
const gl=(t,g=0,big=0)=>glassABC(110,690,1.1,'A',0,t)+glassABC(270,690,big?1.3:1.1,'B',g,t)+glassABC(430,690,1.1,'C',0,t);
window.SCHED=[
 ['hook',(t)=>table3()+gl(t),{zoom:[1.0,1.05]}],
 ['q1',(t)=>table3()+gl(t),{zoom:[1.05,1.0]}],
 ['c1',(t)=>countdown(t,table3()+gl(t)),{zoom:[1.0,1.06]}],
 ['a1',(t)=>table3()+gl(t,Math.floor(clamp(t/1)*14),1)+(t>.6?`<text x="270" y="330" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#e5484d" stroke="${O}" stroke-width="2" paint-order="stroke">GLASS B</text>`:''),{zoom:[1.0,1.05]}],
 ['q2',(t)=>tfCards(t)+noseIcon(270,400,1.6),{zoom:[1.0,1.04]}],
 ['c2',(t)=>countdown(t,tfCards(t)),{zoom:[1.0,1.06]}],
 ['a2',(t)=>tfCards(t,'F')+magnifier(270,330,120,t,10),{zoom:[1.0,1.04]}],
 ['q3',(t)=>optCards(t,['10','1','0'])+testTube(270,470,1.0),{zoom:[1.0,1.04]}],
 ['c3',(t)=>countdown(t,optCards(t,['10','1','0'])),{zoom:[1.0,1.06]}],
 ['a3',(t)=>optCards(t,['10','1','0'],2)+`<g transform="translate(270,330) rotate(-4)"><rect x="-170" y="-60" width="340" height="120" rx="10" fill="#fff" stroke="${O}" stroke-width="4"/><text y="-8" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="52" fill="#1d1a16">0 E. coli</text><text y="38" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="26" fill="#6b5a45">in every 100 mL</text></g>`,{zoom:[1.0,1.05]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','3','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>table3()+gl(t),{zoom:[1.05,1.1]}],
];