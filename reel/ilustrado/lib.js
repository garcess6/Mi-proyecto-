// Librería de ilustración plana — estilo 'Días Pasados'
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pr=(t,a,b)=>clamp((t-a)/(b-a)),ease=x=>1-Math.pow(1-clamp(x),3);
const back=x=>{x=clamp(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
var O='#2b2118',SW=2.6; // outline
var P={ // palettes
 day:{sky1:'#7cc7ee',sky2:'#bfe6f7',ground:'#e3a86b',ground2:'#d18f52',hill:'#c98b55',tree:'#5f9a3c',tree2:'#4a8030',hut:'#c9874f',roof:'#a8783c',path:'#efc38e',water:'#5bb6d8',star:0},
 dawn:{sky1:'#1d2d55',sky2:'#5a5f8f',ground:'#7a5b4a',ground2:'#6a4c3e',hill:'#5d4a4f',tree:'#2f4b3c',tree2:'#263f32',hut:'#6e5048',roof:'#5b4238',path:'#8f6f5c',water:'#3f6f8f',star:1},
 sunset:{sky1:'#f08a4b',sky2:'#f7c873',ground:'#c9814f',ground2:'#b46e40',hill:'#a4643f',tree:'#4a6b33',tree2:'#3d5a2a',hut:'#a96c42',roof:'#8f5a33',path:'#e0a873',water:'#6aa7c0',star:0}};


// ---------- drawing helpers ----------
const g=(c,a='')=>`<g ${a}>${c}</g>`;
function sky(p,sun){let s=`<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${p.sky1}"/><stop offset="1" stop-color="${p.sky2}"/></linearGradient></defs>
 <rect width="540" height="960" fill="url(#sk)"/>`;
 if(p.star){for(let i=0;i<40;i++){const x=(i*137)%540,y=(i*71)%420;s+=`<circle cx="${x}" cy="${y}" r="${i%5?1.2:2}" fill="#fff" opacity=".85"/>`}
   s+=`<circle cx="430" cy="140" r="34" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><circle cx="444" cy="130" r="30" fill="${p.sky1}"/>`}
 if(sun) s+=`<circle cx="${sun[0]}" cy="${sun[1]}" r="${sun[2]}" fill="#ffd76a" stroke="${O}" stroke-width="${SW}"/>`;
 return s}
const cloud=(x,y,s=1)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M0 30 Q0 10 20 12 Q28 -6 50 4 Q66 -4 76 14 Q96 14 94 32 Z" fill="#fff" stroke="${O}" stroke-width="${SW}"/></g>`;
const acacia=(x,y,s,p)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-3 0 L-2 -40 L-14 -62 M-2 -40 L10 -64" stroke="${O}" stroke-width="5" fill="none"/>
 <path d="M-4 0 L-3 -40 L-15 -62 M-3 -40 L9 -64" stroke="#6b4a2f" stroke-width="3" fill="none"/>
 <ellipse cx="-2" cy="-70" rx="44" ry="13" fill="${p.tree}" stroke="${O}" stroke-width="${SW}"/><ellipse cx="-8" cy="-78" rx="26" ry="8" fill="${p.tree2}" opacity=".6"/></g>`;
const bush=(x,y,s,p)=>`<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="0" rx="16" ry="10" fill="${p.tree}" stroke="${O}" stroke-width="${SW}"/></g>`;
const hut=(x,y,s,p)=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-34" y="-46" width="68" height="46" fill="${p.hut}" stroke="${O}" stroke-width="${SW}"/>
 <rect x="-10" y="-30" width="20" height="30" fill="#3a2a1e" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-44 -42 L0 -92 L44 -42 Z" fill="${p.roof}" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>
 <path d="M-30 -52 L0 -86 M-14 -46 L0 -88 M14 -46 L0 -88 M30 -52 L0 -86" stroke="${O}" stroke-width="1.2" opacity=".45"/></g>`;
const jerry=(x,y,s,fill='#f2c230',water=0)=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-16" y="-36" width="32" height="36" rx="5" fill="${fill}" stroke="${O}" stroke-width="${SW}"/>
 <rect x="-4" y="-44" width="9" height="9" rx="2" fill="#d6463a" stroke="${O}" stroke-width="2"/><path d="M-10 -30 h14" stroke="${O}" stroke-width="2"/>
 ${water?`<rect x="-14" y="${-34+34*(1-water)}" width="28" height="${34*water}" rx="3" fill="#9fd3e8" opacity=".55"/>`:''}</g>`;
// Amina, side view walking (facing right). t drives legs. load: 'empty' (hand) | 'head' | 'none'
function aminaSide(x,y,s,t,load='empty',walk=1){const a=Math.sin(t*7)*22*walk,b=-a;
 const leg=(ang,c)=>`<g transform="rotate(${ang} 0 -60)"><path d="M0 -60 L0 -6" stroke="${O}" stroke-width="11" stroke-linecap="round"/><path d="M0 -60 L0 -6" stroke="${c}" stroke-width="7" stroke-linecap="round"/><path d="M-2 -4 h12" stroke="${O}" stroke-width="5" stroke-linecap="round"/></g>`;
 const armA=load==='head'?-150:Math.sin(t*7+Math.PI)*20*walk;
 return `<g transform="translate(${x},${y}) scale(${s})">
 ${leg(b,'#5a3420')}
 <path d="M-20 -58 Q-18 -108 0 -112 Q18 -108 20 -58 Z" fill="#1f8a8a" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>
 <path d="M-14 -96 h28" stroke="#f2c230" stroke-width="4" opacity=".9"/>
 ${leg(a,'#6b3e26')}
 <g transform="rotate(${armA} 2 -104)"><path d="M2 -104 L4 -70" stroke="${O}" stroke-width="10" stroke-linecap="round"/><path d="M2 -104 L4 -70" stroke="#6b3e26" stroke-width="6" stroke-linecap="round"/>
   ${load==='empty'?`<g transform="translate(4,-52) rotate(${-armA})">${jerry(0,16,.55)}</g>`:''}</g>
 <circle cx="2" cy="-128" r="17" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-16 -134 Q-14 -156 4 -154 Q20 -152 18 -136 Q4 -146 -16 -134 Z" fill="#e86a33" stroke="${O}" stroke-width="${SW}"/>
 <circle cx="11" cy="-128" r="2" fill="${O}"/><path d="M12 -119 q4 2 6 -1" stroke="${O}" stroke-width="1.8" fill="none"/>
 ${load==='head'?jerry(2,-150,.85,'#f2c230',1):''}
 </g>`}
// Amina front view (portrait)
function aminaFront(x,y,s,t){const blink=(t%3.2)<.12?.15:1;return `<g transform="translate(${x},${y}) scale(${s})">
 <path d="M-14 0 L-12 -60 M14 0 L12 -60" stroke="${O}" stroke-width="12" stroke-linecap="round"/><path d="M-14 0 L-12 -60 M14 0 L12 -60" stroke="#6b3e26" stroke-width="8" stroke-linecap="round"/>
 <path d="M-30 -58 Q-28 -120 0 -124 Q28 -120 30 -58 Z" fill="#1f8a8a" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-22 -100 h44" stroke="#f2c230" stroke-width="5"/>
 <path d="M-26 -112 L-38 -64 M26 -112 L38 -64" stroke="${O}" stroke-width="11" stroke-linecap="round"/><path d="M-26 -112 L-38 -64 M26 -112 L38 -64" stroke="#6b3e26" stroke-width="7" stroke-linecap="round"/>
 <circle cx="0" cy="-146" r="24" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-24 -152 Q-22 -184 0 -182 Q24 -184 24 -152 Q0 -166 -24 -152 Z" fill="#e86a33" stroke="${O}" stroke-width="${SW}"/>
 <ellipse cx="-8" cy="-146" rx="2.6" ry="${3*blink}" fill="${O}"/><ellipse cx="8" cy="-146" rx="2.6" ry="${3*blink}" fill="${O}"/>
 <path d="M-6 -134 q6 4 12 0" stroke="${O}" stroke-width="2" fill="none"/></g>`}
function aminaKneel(x,y,s,t){const dip=Math.sin(t*2)*3;return `<g transform="translate(${x},${y}) scale(${s})">
 <path d="M-30 -4 L0 -4 L4 -30" stroke="${O}" stroke-width="11" stroke-linecap="round" fill="none"/><path d="M-30 -4 L0 -4 L4 -30" stroke="#6b3e26" stroke-width="7" stroke-linecap="round" fill="none"/>
 <path d="M-24 -26 Q-20 -84 2 -90 Q22 -80 22 -26 Z" fill="#1f8a8a" stroke="${O}" stroke-width="${SW}" transform="rotate(18 0 -26)"/>
 <path d="M16 -70 L46 ${-30+dip}" stroke="${O}" stroke-width="10" stroke-linecap="round"/><path d="M16 -70 L46 ${-30+dip}" stroke="#6b3e26" stroke-width="6" stroke-linecap="round"/>
 <circle cx="26" cy="-104" r="17" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/>
 <path d="M10 -110 Q12 -132 30 -130 Q46 -128 44 -112 Q30 -122 10 -110 Z" fill="#e86a33" stroke="${O}" stroke-width="${SW}"/>
 <circle cx="35" cy="-102" r="2" fill="${O}"/></g>`}
const person=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-6 0 Q-6 -24 0 -26 Q6 -24 6 0 Z" fill="${c}" stroke="${O}" stroke-width="1.6"/><circle cx="0" cy="-31" r="5" fill="#5a3420" stroke="${O}" stroke-width="1.6"/>${jerry(0,-36,.3)}</g>`;


// ---------- elementos añadidos (Navidad, pozo) ----------
const skins=['#6b3e26','#8a5636','#5a3420','#f0c8a0','#e2b38c','#c98f65'];
function headBody(x,y,s,skin,shirt,hair,opts={}){ // persona de busto (detrás de una mesa)
 const blink=opts.t!==undefined&&((opts.t+x/100)%3.4)<.12?.2:1;
 return `<g transform="translate(${x},${y}) scale(${s})">
 <path d="M-30 0 Q-30 -46 0 -50 Q30 -46 30 0 Z" fill="${shirt}" stroke="${O}" stroke-width="${SW}"/>
 <circle cx="0" cy="-72" r="20" fill="${skin}" stroke="${O}" stroke-width="${SW}"/>
 ${hair?`<path d="M-20 -76 Q-20 -98 0 -96 Q20 -98 20 -76 Q8 -88 -20 -76 Z" fill="${hair}" stroke="${O}" stroke-width="${SW}"/>`:''}
 <ellipse cx="-7" cy="-72" rx="2.2" ry="${2.6*blink}" fill="${O}"/><ellipse cx="7" cy="-72" rx="2.2" ry="${2.6*blink}" fill="${O}"/>
 <path d="M-5 -62 q5 ${opts.sad?-3:3} 10 0" stroke="${O}" stroke-width="1.8" fill="none"/></g>`}
function room(){return `<rect width="540" height="960" fill="#e9d3b0"/><rect y="0" width="540" height="300" fill="#d9bd92"/>
 <path d="M0 300 H540" stroke="${O}" stroke-width="${SW}"/><rect y="760" width="540" height="200" fill="#9b6a43" stroke="${O}" stroke-width="${SW}"/>
 ${[0,1,2,3,4,5].map(i=>`<path d="M${i*100} 760 V960" stroke="${O}" stroke-width="1.2" opacity=".35"/>`).join('')}`}
function winSnow(x,y,w,h,t){let s=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#25365f" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<18;i++){const fx=x+8+((i*53)%(w-16)),fy=y+((i*37+t*40)%h);s+=`<circle cx="${fx}" cy="${fy}" r="2.2" fill="#fff"/>`}
 return s+`<path d="M${x+w/2} ${y} V${y+h} M${x} ${y+h/2} H${x+w}" stroke="${O}" stroke-width="5"/><path d="M${x+w/2} ${y} V${y+h} M${x} ${y+h/2} H${x+w}" stroke="#f4ead6" stroke-width="2.5"/>`}
function xmasTree(x,y,s,t){let o=`<g transform="translate(${x},${y}) scale(${s})"><rect x="-8" y="-20" width="16" height="22" fill="#7a4a2c" stroke="${O}" stroke-width="${SW}"/>`;
 [[0,-20,70],[0,-70,56],[0,-115,42]].forEach(([cx,cy,w])=>o+=`<path d="M${cx-w} ${cy} L${cx} ${cy-70} L${cx+w} ${cy} Z" fill="#3f8a4a" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>`);
 const cols=['#f6c344','#e5484d','#7fd3ff','#fff'];for(let i=0;i<14;i++){const a=(i*0.9),xx=Math.sin(a*3)*(18+i*3),yy=-30-i*11;
  o+=`<circle cx="${xx}" cy="${yy}" r="4" fill="${cols[i%4]}" stroke="${O}" stroke-width="1.4" opacity="${.6+.4*Math.abs(Math.sin(t*3+i))}"/>`}
 return o+`<path d="M0 -205 l6 14 l15 1 l-12 9 l5 15 l-14 -9 l-14 9 l5 -15 l-12 -9 l15 -1 Z" fill="#f6c344" stroke="${O}" stroke-width="2"/></g>`}
const bottle=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-9 0 V-44 Q-9 -54 -4 -58 V-74 H4 V-58 Q9 -54 9 -44 V0 Z" fill="${c}" stroke="${O}" stroke-width="${SW}"/><rect x="-8" y="-38" width="16" height="16" fill="#f4ead6" stroke="${O}" stroke-width="1.5"/></g>`;
const wineGlass=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-10 -40 Q-10 -18 0 -16 Q10 -18 10 -40 Z" fill="${c||'#e9f6fb'}" stroke="${O}" stroke-width="2"/><path d="M0 -16 V0 M-8 0 H8" stroke="${O}" stroke-width="2.2"/></g>`;
function dinnerTable(t){let s=`<rect x="20" y="640" width="500" height="34" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/>
 <path d="M20 674 L40 760 M520 674 L500 760" stroke="${O}" stroke-width="8"/>
 <rect x="20" y="640" width="500" height="10" fill="#c4363a"/>`;
 s+=`<ellipse cx="270" cy="634" rx="70" ry="18" fill="#fff" stroke="${O}" stroke-width="2"/><ellipse cx="270" cy="622" rx="42" ry="22" fill="#c9874f" stroke="${O}" stroke-width="2"/>`;
 s+=bottle(150,640,1,'#7a1f2b')+bottle(390,640,1,'#d8e6a0')+wineGlass(110,640,1,'#b0303e')+wineGlass(430,640,1,'#f1e9b0')+wineGlass(200,640,1)+wineGlass(340,640,1);
 // candles
 [[230,610],[310,610]].forEach(([x,y],i)=>s+=`<rect x="${x-4}" y="${y}" width="8" height="26" fill="#fff" stroke="${O}" stroke-width="1.5"/><ellipse cx="${x}" cy="${y-6+Math.sin(t*9+i)*1.2}" rx="4" ry="8" fill="#ffb03a" stroke="${O}" stroke-width="1.2"/>`);
 return s}
function tapScene(t){let s=`<rect width="540" height="960" fill="#cfe2ea"/><rect y="0" width="540" height="420" fill="#e3eef2"/>
 ${[0,1,2,3,4,5,6].map(i=>`<path d="M0 ${60*i} H540" stroke="#b9cfd8" stroke-width="2"/>`).join('')}
 <rect x="0" y="560" width="540" height="40" fill="#b0b7bd" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M170 230 H300 Q330 230 330 260 V300" fill="none" stroke="${O}" stroke-width="30" stroke-linecap="round"/><path d="M170 230 H300 Q330 230 330 260 V300" fill="none" stroke="#c9d3da" stroke-width="22" stroke-linecap="round"/>
 <rect x="150" y="200" width="40" height="60" rx="8" fill="#c9d3da" stroke="${O}" stroke-width="${SW}"/><rect x="140" y="180" width="60" height="16" rx="6" fill="#e5484d" stroke="${O}" stroke-width="${SW}"/>`;
 const lvl=clamp(t/2.6);
 s+=`<rect x="324" y="306" width="12" height="${230}" fill="#9fd8ef" opacity=".9"/>`;
 s+=`<path d="M270 400 L290 560 H370 L390 400 Z" fill="#eef8fc" stroke="${O}" stroke-width="${SW}" opacity=".9"/>
 <clipPath id="gl"><path d="M270 400 L290 560 H370 L390 400 Z"/></clipPath><rect clip-path="url(#gl)" x="260" y="${560-160*lvl}" width="140" height="${160*lvl}" fill="#7fd3ff" opacity=".6"/>`;
 return s}
const fire=(x,y,s,t)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-30 6 L30 -6 M-30 -6 L30 6" stroke="${O}" stroke-width="9"/><path d="M-30 6 L30 -6 M-30 -6 L30 6" stroke="#7a4a2c" stroke-width="5"/>
 <path d="M-22 0 Q-24 ${-40-6*Math.sin(t*8)} 0 ${-70-8*Math.sin(t*6)} Q24 ${-40-6*Math.cos(t*7)} 22 0 Z" fill="#f08a3b" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-10 0 Q-10 -24 0 ${-40-5*Math.sin(t*9)} Q10 -24 10 0 Z" fill="#ffd76a"/></g>`;
const clayJar=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-14 -60 H14 L12 -50 Q34 -40 32 -16 Q30 0 0 0 Q-30 0 -32 -16 Q-34 -40 -12 -50 Z" fill="#b5653a" stroke="${O}" stroke-width="${SW}"/><path d="M-26 -28 H26" stroke="${O}" stroke-width="1.5" opacity=".5"/></g>`;
function cupMurky(t){let s=`<rect width="540" height="960" fill="#2a2440"/>`+fire(90,900,1.2,t);
 s+=`<path d="M170 560 L195 800 H345 L370 560 Z" fill="#c9874f" stroke="${O}" stroke-width="4"/><ellipse cx="270" cy="560" rx="100" ry="22" fill="#8a6a3a" stroke="${O}" stroke-width="4"/>`;
 return s+magnifier(270,400,140,t)}
function magnifier(cx,cy,r,t,n=14){let s=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#e7f0d8" stroke="${O}" stroke-width="6"/><path d="M${cx+r*.68} ${cy+r*.72} L${cx+r*1.25} ${cy+r*1.4}" stroke="${O}" stroke-width="22" stroke-linecap="round"/><path d="M${cx+r*.68} ${cy+r*.72} L${cx+r*1.25} ${cy+r*1.4}" stroke="#8a5a34" stroke-width="14" stroke-linecap="round"/>`;
 const k=Math.floor(clamp(t/1.2)*n);
 for(let i=0;i<k;i++){const a=i*2.4+t*.6,rr=20+((i*37)%(r-40)),x=cx+Math.cos(a)*rr,y=cy+Math.sin(a)*rr*.9;
  s+=`<g transform="translate(${x},${y}) rotate(${(i*40+t*60)%360})"><ellipse rx="11" ry="6" fill="#7bbf5a" stroke="${O}" stroke-width="2"/><path d="M11 0 q8 -4 12 2" stroke="${O}" stroke-width="1.8" fill="none"/></g>`}
 return s}
function peopleGrid(t,hl,col='#e5484d'){let s=`<rect width="540" height="960" fill="#f4ead6"/>`;
 for(let r=0;r<5;r++)for(let c=0;c<4;c++){const i=r*4+c,x=105+c*110,y=575+r*80;const on=hl.includes(i)&&t>0.6;
  const a=clamp((t-.05*i)/.3);
  s+=`<g transform="translate(${x},${y}) scale(${(on?1.08:1)*a})" opacity="${a}"><circle cx="0" cy="-30" r="13" fill="${on?col:'#d9c7a5'}" stroke="${O}" stroke-width="2.4"/><path d="M-22 14 Q-22 -12 0 -14 Q22 -12 22 14 Z" fill="${on?col:'#d9c7a5'}" stroke="${O}" stroke-width="2.4"/></g>`}
 return s}
function well(x,y,s,p,water='#7fd3ff'){return `<g transform="translate(${x},${y}) scale(${s})">
 <path d="M-60 -10 V-70 M60 -10 V-70" stroke="${O}" stroke-width="10"/><path d="M-60 -10 V-70 M60 -10 V-70" stroke="#8a5a34" stroke-width="6"/>
 <path d="M-78 -66 L0 -112 L78 -66 Z" fill="#c4563a" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>
 <path d="M-56 -60 H56" stroke="${O}" stroke-width="6"/><path d="M0 -60 V-34" stroke="${O}" stroke-width="2"/>
 <path d="M-12 -34 H12 L9 -16 H-9 Z" fill="#a8783c" stroke="${O}" stroke-width="2"/>
 <ellipse cx="0" cy="-6" rx="70" ry="16" fill="${water}" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-70 -6 V40 Q0 58 70 40 V-6" fill="#b9a68a" stroke="${O}" stroke-width="${SW}"/>
 ${[[-50,10],[-15,18],[20,18],[52,10],[-35,34],[0,40],[36,34]].map(([a,b])=>`<rect x="${a-14}" y="${b-8}" width="28" height="14" rx="3" fill="#cdbb9c" stroke="${O}" stroke-width="1.6"/>`).join('')}</g>`}
function walker(x,y,s,t,dress,headwrap,load){ // otra persona caminando (reusa a la niña)
 return aminaSide(x,y,s,t,load).replace(/#1f8a8a/g,dress).replace(/#e86a33/g,headwrap)}

function village(p,t,opts={}){let s=sky(p,opts.sun);s+=cloud(40+t*4,120,.9)+cloud(330+t*3,70,.7);
 s+=`<path d="M0 520 Q140 470 270 500 Q400 530 540 480 L540 960 L0 960 Z" fill="${p.hill}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M0 560 Q270 540 540 560 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M250 960 Q300 760 330 640 Q350 580 420 560" stroke="${p.path}" stroke-width="44" fill="none" stroke-linecap="round"/>`;
 [[70,640,1.1],[180,610,.9],[440,620,1],[120,760,1.4],[480,780,1.3]].forEach(([x,y,k])=>s+=hut(x,y,k,p));
 [[20,600,1],[300,585,.8],[520,600,.9],[60,900,1.6]].forEach(([x,y,k])=>s+=acacia(x,y,k,p));
 [[230,700,1],[400,880,1.3],[10,700,1]].forEach(([x,y,k])=>s+=bush(x,y,k,p));
 if(opts.walkers){for(let i=0;i<9;i++){const u=((t*.06+i/9)%1);const x=330+90*u-((i%3)*40)+u*(-80);const y=640+300*(1-u);
   s+=person(260+ (i*37)%160 - u*60, 600+u*330, .7+u*.9, ['#1f8a8a','#d6463a','#e86a33','#7a4aa0'][i%4])}}
 return s}

// ---------- elementos para Amina extendido ----------
function bedroom(t){const ring=Math.sin(t*40)*3;let s=`<rect width="540" height="960" fill="#2f3a63"/><rect x="330" y="120" width="160" height="200" fill="#1d2848" stroke="${O}" stroke-width="${SW}"/>
 <circle cx="420" cy="180" r="22" fill="#f4ead6" stroke="${O}" stroke-width="2"/><circle cx="430" cy="174" r="20" fill="#1d2848"/>
 <rect y="760" width="540" height="200" fill="#4a3f6b" stroke="${O}" stroke-width="${SW}"/>
 <rect x="40" y="560" width="400" height="150" rx="14" fill="#e9e3f5" stroke="${O}" stroke-width="${SW}"/><rect x="40" y="700" width="400" height="40" fill="#8a7ab8" stroke="${O}" stroke-width="${SW}"/>
 <path d="M60 600 Q220 540 430 620 L430 700 L60 700 Z" fill="#7aa6d8" stroke="${O}" stroke-width="${SW}"/>
 <ellipse cx="110" cy="575" rx="48" ry="24" fill="#fff" stroke="${O}" stroke-width="${SW}"/><circle cx="130" cy="580" r="24" fill="#f0c8a0" stroke="${O}" stroke-width="${SW}"/><path d="M112 572 q6 4 12 0 M132 572 q6 4 12 0" stroke="${O}" stroke-width="2" fill="none"/>
 <rect x="460" y="620" width="60" height="140" fill="#a8783c" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<g transform="translate(${490+ring},590) rotate(${ring*2})"><rect x="-20" y="-36" width="40" height="72" rx="8" fill="#222" stroke="${O}" stroke-width="2.5"/><rect x="-16" y="-30" width="32" height="58" rx="4" fill="#9fd8ef"/><text x="0" y="2" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="11" fill="#1d1a16">05:00</text></g>`;
 [0,1,2].forEach(i=>{const k=(t*.8+i*.33)%1;s+=`<text x="${170+k*60}" y="${540-k*120}" font-family="Georgia" font-weight="900" font-size="${22+k*16}" fill="#f4ead6" opacity="${1-k}" stroke="${O}" stroke-width="1">z</text>`});
 return s}
function goat(x,y,s,t){const b=Math.sin(t*10)*3;return `<g transform="translate(${x},${y}) scale(${s})">
 <path d="M-28 0 L-28 -24 M-14 0 L-14 -24 M14 0 L14 -24 M26 0 L26 -24" stroke="${O}" stroke-width="5"/>
 <ellipse cx="0" cy="-36" rx="34" ry="18" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><ellipse cx="-8" cy="-40" rx="10" ry="7" fill="#8a5a34" opacity=".7"/>
 <g transform="translate(34,${-52+b})"><ellipse rx="13" ry="10" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><path d="M-4 -8 q-6 -14 -14 -12 M4 -8 q2 -14 -4 -16" stroke="${O}" stroke-width="3" fill="none"/><circle cx="5" cy="-2" r="1.8" fill="${O}"/><path d="M8 8 q-2 8 -6 10" stroke="${O}" stroke-width="2" fill="none"/></g>
 <path d="M-34 -40 q-10 -4 -12 4" stroke="${O}" stroke-width="3" fill="none"/></g>`}
function baobab(x,y,s,p){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-26 0 Q-30 -80 -18 -120 L18 -120 Q30 -80 26 0 Z" fill="#a07a5a" stroke="${O}" stroke-width="${SW}"/>
 <path d="M-14 -118 L-40 -150 M0 -120 L-4 -160 M14 -118 L38 -148" stroke="${O}" stroke-width="7" stroke-linecap="round"/><path d="M-14 -118 L-40 -150 M0 -120 L-4 -160 M14 -118 L38 -148" stroke="#a07a5a" stroke-width="4" stroke-linecap="round"/>
 <ellipse cx="-42" cy="-156" rx="20" ry="9" fill="${p.tree}" stroke="${O}" stroke-width="2"/><ellipse cx="-4" cy="-166" rx="24" ry="10" fill="${p.tree}" stroke="${O}" stroke-width="2"/><ellipse cx="40" cy="-154" rx="20" ry="9" fill="${p.tree}" stroke="${O}" stroke-width="2"/></g>`}
function counterBox(x,y,label,val){return `<g transform="translate(${x},${y})"><rect x="0" y="0" width="190" height="66" rx="8" fill="#f4ead6" stroke="${O}" stroke-width="3"/>
 <text x="14" y="22" font-family="Helvetica" font-weight="800" font-size="13" fill="#6b5a45" letter-spacing="1">${label}</text>
 <text x="14" y="54" font-family="Georgia" font-weight="900" font-size="30" fill="#1d1a16">${val}</text></g>`}
function liftScene(t){let s=`<rect width="540" height="960" fill="#bfe6f7"/><path d="M0 700 L540 700 L540 960 L0 960 Z" fill="#e3a86b" stroke="${O}" stroke-width="${SW}"/>`;
 s+=jerry(170,860,4,'#f2c230',1);
 const kg=Math.round(20*ease(clamp(t/1.6)));
 s+=`<g transform="translate(400,560)"><circle r="90" fill="#f4ead6" stroke="${O}" stroke-width="5"/>
  ${[0,5,10,15,20,25].map(v=>{const a=(-210+v/25*240)*Math.PI/180;return `<path d="M${Math.cos(a)*70} ${Math.sin(a)*70} L${Math.cos(a)*82} ${Math.sin(a)*82}" stroke="${O}" stroke-width="3"/><text x="${Math.cos(a)*55}" y="${Math.sin(a)*55+5}" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="13" fill="#1d1a16">${v}</text>`}).join('')}
  <g transform="rotate(${-210+kg/25*240})"><path d="M0 0 L72 0" stroke="#e5484d" stroke-width="5" stroke-linecap="round"/></g><circle r="8" fill="${O}"/>
  <text y="56" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="28" fill="#1d1a16">${kg} kg</text></g>`;
 return s}
function suitcaseScene(t){const w=Math.sin(t*3)*4;let s=`<rect width="540" height="960" fill="#f4ead6"/><path d="M0 820 H540" stroke="${O}" stroke-width="${SW}"/>`;
 // person (generic adult) with suitcase on head, wobbling
 s+=`<g transform="translate(270,820) rotate(${w*.6})">
  <path d="M-16 0 L-12 -110 M16 0 L12 -110" stroke="${O}" stroke-width="16" stroke-linecap="round"/><path d="M-16 0 L-12 -110 M16 0 L12 -110" stroke="#2f6f9f" stroke-width="11" stroke-linecap="round"/>
  <path d="M-40 -100 Q-38 -210 0 -216 Q38 -210 40 -100 Z" fill="#f2c230" stroke="${O}" stroke-width="${SW}"/>
  <path d="M-34 -200 L-50 -270 M34 -200 L50 -270" stroke="${O}" stroke-width="13" stroke-linecap="round"/><path d="M-34 -200 L-50 -270 M34 -200 L50 -270" stroke="#f0c8a0" stroke-width="8" stroke-linecap="round"/>
  <circle cx="0" cy="-242" r="28" fill="#f0c8a0" stroke="${O}" stroke-width="${SW}"/><path d="M-10 -246 l6 4 M10 -246 l-6 4" stroke="${O}" stroke-width="2.4"/><ellipse cx="0" cy="-228" rx="7" ry="5" fill="${O}"/>
  <path d="M-30 -254 q-8 -6 -6 -14" stroke="#7fd3ff" stroke-width="3" fill="none"/>
  <g transform="translate(0,-292) rotate(${w})"><rect x="-80" y="-60" width="160" height="62" rx="10" fill="#c4363a" stroke="${O}" stroke-width="${SW}"/><path d="M-24 -60 v-14 h48 v14" fill="none" stroke="${O}" stroke-width="5"/>
   <path d="M-80 -30 H80" stroke="${O}" stroke-width="2" opacity=".5"/><rect x="40" y="-52" width="30" height="20" rx="3" fill="#f4ead6" stroke="${O}" stroke-width="2"/><text x="55" y="-37" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="10" fill="#1d1a16">20kg</text></g></g>`;
 return s}
function heatPath(p,t){let s=pathSceneBase(p,t);for(let i=0;i<5;i++){const x=60+i*100,y=480+((t*30+i*20)%60);s+=`<path d="M${x} ${y} q8 -10 0 -20 q-8 -10 0 -20" stroke="#fff" stroke-width="3" fill="none" opacity=".55"/>`}
 return s+aminaSide(250,790,1.9,t*.8,'head')+`<path d="M${255+4} ${790-1.9*128} q6 6 2 12" stroke="#7fd3ff" stroke-width="4" fill="none"/>`}
function pathSceneBase(p,t,sun=[440,160,46]){let s=sky(p,sun)+cloud(60+t*5,120,.8);
 s+=`<path d="M0 540 Q270 500 540 540 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/><path d="M0 760 Q270 730 540 770" stroke="${p.path}" stroke-width="70" fill="none"/>`;
 const off=(t*40)%300;for(let i=-1;i<3;i++){s+=acacia(600-((i*300+off)%900),560,.9,p)+bush(520-((i*300+off+150)%900),640,1.1,p)}return s}
function tallyScene(t){let s=`<rect width="540" height="960" fill="#2a2440"/>`;
 const cx=270,cy=560,r=170;s+=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#f4ead6" stroke="${O}" stroke-width="6"/>`;
 const hrs=4*ease(clamp(t/1.8)),a0=-90,a1=-90+hrs/12*360,la=(a1-a0)>180?1:0,rad=x=>x*Math.PI/180;
 s+=`<path d="M${cx} ${cy} L${cx+Math.cos(rad(a0))*r*.92} ${cy+Math.sin(rad(a0))*r*.92} A${r*.92} ${r*.92} 0 ${la} 1 ${cx+Math.cos(rad(a1))*r*.92} ${cy+Math.sin(rad(a1))*r*.92} Z" fill="#e5484d" opacity=".75"/>`;
 for(let i=0;i<12;i++){const a=rad(i*30-90);s+=`<path d="M${cx+Math.cos(a)*r*.82} ${cy+Math.sin(a)*r*.82} L${cx+Math.cos(a)*r*.95} ${cy+Math.sin(a)*r*.95}" stroke="${O}" stroke-width="5"/>`}
 s+=`<path d="M${cx} ${cy} L${cx+Math.cos(rad(a1))*r*.75} ${cy+Math.sin(rad(a1))*r*.75}" stroke="${O}" stroke-width="8" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="10" fill="${O}"/>`;
 s+=`<text x="${cx}" y="${cy+r+70}" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="46" fill="#f6c344" stroke="#3b2a1a" stroke-width="2" paint-order="stroke">${hrs.toFixed(1).replace('.0','')} h</text>`;
 return s}
function dreamScene(p,t){let s=village(P.sunset,t,{sun:[440,520,50]})+aminaFront(170,900,2.0,t);
 const a=ease(clamp(t/.8));
 s+=`<g opacity="${a}"><circle cx="230" cy="560" r="10" fill="#fff" stroke="${O}" stroke-width="2"/><circle cx="262" cy="520" r="16" fill="#fff" stroke="${O}" stroke-width="2"/>
  <ellipse cx="370" cy="400" rx="150" ry="120" fill="#fff" stroke="${O}" stroke-width="${SW}"/>
  <g transform="translate(370,500) scale(1.1)">
   <path d="M-34 -6 Q-32 -96 0 -100 Q32 -96 34 -6 Z" fill="#fff" stroke="${O}" stroke-width="${SW}"/><path d="M0 -96 V-10 M-8 -86 L0 -70 L8 -86" stroke="${O}" stroke-width="2" fill="none"/>
   <path d="M-14 -88 Q-22 -60 -6 -48 M14 -88 Q22 -60 6 -48" stroke="#2f6f9f" stroke-width="3.5" fill="none"/><circle cx="0" cy="-46" r="6" fill="#c9d3da" stroke="${O}" stroke-width="2"/>
   <circle cx="0" cy="-122" r="22" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/><path d="M-22 -128 Q-20 -156 0 -154 Q22 -156 22 -128 Q0 -140 -22 -128 Z" fill="#e86a33" stroke="${O}" stroke-width="${SW}"/>
   <circle cx="-7" cy="-122" r="2.4" fill="${O}"/><circle cx="7" cy="-122" r="2.4" fill="${O}"/><path d="M-6 -110 q6 5 12 0" stroke="${O}" stroke-width="2" fill="none"/></g></g>`;
 return s}

// ---------- elementos semana 2 ----------
function grandma(x,y,s,t){return headBody(x,y,s,'#5a3420','#7a4aa0','#c9c3b8',{t}).replace('</g>',`<path d="M-22 -86 Q0 -108 22 -86" stroke="#e86a33" stroke-width="7" fill="none" stroke-linecap="round"/></g>`)}
function potFire(x,y,s,t,water='#9fd8ef',steam=1){let o=fire(x,y+10,s*1.1,t)+`<g transform="translate(${x},${y-30}) scale(${s})"><path d="M-60 -10 Q-60 40 0 44 Q60 40 60 -10 Z" fill="#3a3a3a" stroke="${O}" stroke-width="${SW}"/><ellipse cx="0" cy="-10" rx="60" ry="14" fill="${water}" stroke="${O}" stroke-width="${SW}"/>`;
 if(steam)for(let i=0;i<3;i++){const k=(t*.7+i/3)%1;o+=`<path d="M${-24+i*24} ${-20-k*90} q10 -12 0 -24 q-10 -12 0 -24" stroke="#fff" stroke-width="4" fill="none" opacity="${.8*(1-k)}"/>`}
 for(let i=0;i<5;i++){const k=(t*1.5+i/5)%1;o+=`<circle cx="${-40+i*20}" cy="${-10-k*4}" r="${3+k*3}" fill="#fff" opacity="${1-k}"/>`}
 return o+'</g>'}
function glassABC(x,y,s,label,germs=0,t=0){let o=`<g transform="translate(${x},${y}) scale(${s})"><path d="M-46 -150 L-36 0 H36 L46 -150 Z" fill="#eef8fc" stroke="${O}" stroke-width="${SW}"/><path d="M-43 -110 L-37 -4 H37 L43 -110 Z" fill="#9fd8ef" opacity=".55"/>`;
 for(let i=0;i<germs;i++){const a=i*2.2+t,xx=Math.sin(a)*22,yy=-60+Math.cos(a*1.3)*35;o+=`<g transform="translate(${xx},${yy}) rotate(${i*50+t*90})"><ellipse rx="7" ry="4" fill="#7bbf5a" stroke="${O}" stroke-width="1.6"/></g>`}
 return o+`<rect x="-26" y="20" width="52" height="46" rx="6" fill="#f4ead6" stroke="${O}" stroke-width="2.5"/><text x="0" y="56" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="34" fill="#1d1a16">${label}</text></g>`}
function testTube(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-22 -200 V-20 Q-22 10 0 10 Q22 10 22 -20 V-200" fill="#eef8fc" stroke="${O}" stroke-width="${SW}"/><path d="M-20 -110 V-20 Q-20 8 0 8 Q20 8 20 -20 V-110 Z" fill="#9fd8ef"/>
 <rect x="-34" y="-212" width="68" height="16" rx="4" fill="#c9d3da" stroke="${O}" stroke-width="2"/></g>`}
function cow(x,y,s,t){const b=Math.sin(t*3)*2;return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-40 0 V-34 M-22 0 V-34 M22 0 V-34 M40 0 V-34" stroke="${O}" stroke-width="7"/>
 <ellipse cx="0" cy="-52" rx="52" ry="26" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><ellipse cx="-16" cy="-58" rx="14" ry="10" fill="#6b4a2f"/><ellipse cx="22" cy="-46" rx="10" ry="8" fill="#6b4a2f"/>
 <g transform="translate(-56,${-60+b})"><ellipse rx="18" ry="14" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><path d="M-10 -12 q-10 -12 -18 -8 M10 -12 q10 -12 18 -8" stroke="${O}" stroke-width="3" fill="none"/><ellipse cx="-8" cy="8" rx="9" ry="6" fill="#e8b0a0" stroke="${O}" stroke-width="1.6"/><circle cx="-4" cy="-3" r="2" fill="${O}"/></g></g>`}
function washer(x,y,s,t,dress){return `<g transform="translate(${x},${y}) scale(${s})">${headBody(0,0,1,'#5a3420',dress,'#e86a33',{t})}
 <rect x="${-30+Math.sin(t*4)*8}" y="-10" width="60" height="20" rx="4" fill="#e5484d" stroke="${O}" stroke-width="2"/></g>`}
function waterPoint(x,y,s,t){let o=`<g transform="translate(${x},${y}) scale(${s})"><rect x="-70" y="-10" width="140" height="20" fill="#b9a68a" stroke="${O}" stroke-width="${SW}"/>
 <rect x="-12" y="-150" width="24" height="140" fill="#2f6f9f" stroke="${O}" stroke-width="${SW}"/><path d="M12 -130 H50 V-110" stroke="${O}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M12 -130 H50 V-110" stroke="#c9d3da" stroke-width="10" fill="none" stroke-linecap="round"/>
 <rect x="45" y="-104" width="10" height="${90}" fill="#9fd8ef" opacity=".9"/>${jerry(50,0,.9,'#f2c230',clamp(t/3))}
 <rect x="-40" y="-190" width="80" height="34" rx="5" fill="#f4ead6" stroke="${O}" stroke-width="2"/><text x="0" y="-166" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="15" fill="#1d1a16">SAFE WATER</text></g>`;return o}
function classroomFull(t){let s=`<rect width="540" height="960" fill="#f1e2c4"/><rect x="80" y="300" width="380" height="210" fill="#2f5a3f" stroke="${O}" stroke-width="5"/>
 <text x="270" y="390" text-anchor="middle" font-family="Georgia" font-size="40" fill="#f4ead6">H₂O = water</text><text x="270" y="450" text-anchor="middle" font-family="Georgia" font-size="28" fill="#f4ead6">2 + 2 = 4</text>
 <rect y="760" width="540" height="200" fill="#c9a06a" stroke="${O}" stroke-width="${SW}"/>`;
 const seats=[[110,640],[270,640],[430,640],[110,820],[270,820],[430,820]];
 seats.forEach(([x,y],i)=>{s+=headBody(x,y,1.05,['#6b3e26','#5a3420','#7a4a2c'][i%3],i===4?'#1f8a8a':['#e9e3d2','#d6463a','#2f6f9f'][i%3],i===4?'#e86a33':null,{t})+`<rect x="${x-50}" y="${y}" width="100" height="16" fill="#a8783c" stroke="${O}" stroke-width="2"/>`});
 const up=Math.sin(t*3)*6;s+=`<path d="M300 ${760} L330 ${640+up}" stroke="${O}" stroke-width="11" stroke-linecap="round"/><path d="M300 760 L330 ${640+up}" stroke="#6b3e26" stroke-width="7" stroke-linecap="round"/>`;
 return s}
function bigNumber(t,val,label,col='#f6c344',unit='MILLION'){const v=Math.round(val*ease(clamp(t/1.6)));return `<rect width="540" height="960" fill="#2a2440"/>
 <text x="270" y="560" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="170" fill="${col}" stroke="#3b2a1a" stroke-width="5" paint-order="stroke">${v}</text>
 <text x="270" y="630" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="48" fill="${col}" letter-spacing="6">${unit}</text>
 <text x="270" y="690" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="24" fill="#f4ead6">${label}</text>`}

// ---------- elementos versión larga ----------
function scoreboard(t,a,b,la='GRANDMA',lb='THE WATER'){const pop=back(clamp(t/.4));return `<g transform="translate(270,300) scale(${.8+.2*pop})"><rect x="-200" y="-70" width="400" height="140" rx="12" fill="#2a2440" stroke="${O}" stroke-width="5"/>
 <text x="-100" y="-28" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="18" fill="#f4ead6" letter-spacing="1">${la}</text><text x="100" y="-28" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="18" fill="#f4ead6" letter-spacing="1">${lb}</text>
 <text x="-100" y="48" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#f6c344">${a}</text><text x="0" y="40" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="40" fill="#f4ead6">–</text><text x="100" y="48" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#7fd3ff">${b}</text></g>`}
function smoke(x,y,t,n=5){let s='';for(let i=0;i<n;i++){const k=(t*.35+i/n)%1;s+=`<circle cx="${x+Math.sin(k*6+i)*30}" cy="${y-k*380}" r="${18+k*40}" fill="#8a8a8a" opacity="${.45*(1-k)}"/>`}return s}
function timerBox(x,y,sec){const m=Math.floor(sec/60),s=Math.floor(sec%60);return counterBox(x,y,'WAITING',`${m}:${String(s).padStart(2,'0')}`)}
function tfCards(t,pick){const c=(x,l,col,on)=>`<g transform="translate(${x},620) scale(${on?1.12:1})"><rect x="-100" y="-60" width="200" height="120" rx="14" fill="${on?col:'#f4ead6'}" stroke="${O}" stroke-width="5"/><text y="16" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="44" fill="${on?'#fff':'#1d1a16'}">${l}</text></g>`;
 return `<rect width="540" height="960" fill="#f4ead6"/>`+c(150,'TRUE','#3f8a4a',pick==='T')+c(390,'FALSE','#e5484d',pick==='F')}
function optCards(t,opts,pick){return `<rect width="540" height="960" fill="#f4ead6"/>`+opts.map((o,i)=>{const x=100+i*170,on=pick===i;return `<g transform="translate(${x},620) scale(${on?1.15:1})"><circle r="70" fill="${on?'#3f8a4a':'#fff'}" stroke="${O}" stroke-width="5"/><text y="22" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="62" fill="${on?'#fff':'#1d1a16'}">${o}</text></g>`}).join('')}
function countdown(t,bg){const n=3-Math.min(2,Math.floor(t/.75));return (bg||'')+`<circle cx="270" cy="380" r="${90+10*((t/.75)%1)}" fill="#e5484d" stroke="${O}" stroke-width="5"/><text x="270" y="420" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="110" fill="#fff">${n}</text>`}
function noseIcon(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M0 -60 Q-10 0 -30 30 Q-10 44 10 36 Q24 40 30 28 Q14 -10 10 -60 Z" fill="#c98f65" stroke="${O}" stroke-width="${SW}"/>${[0,1,2].map(i=>`<path d="M${-60-i*16} ${-20+i*20} q-10 -10 0 -20" stroke="#7fd3ff" stroke-width="4" fill="none" opacity=".7"/>`).join('')}</g>`}
function leaf(x,y,s,t){return `<g transform="translate(${x},${y+Math.sin(t*3)*5}) rotate(${Math.sin(t*2)*15}) scale(${s})"><path d="M-26 0 Q0 -22 26 0 Q0 22 -26 0 Z" fill="#7bbf5a" stroke="${O}" stroke-width="2.5"/><path d="M-26 0 H22" stroke="${O}" stroke-width="1.6"/></g>`}
function swimmer(x,y,s,t,ph){return `<g transform="translate(${x},${y+Math.sin(t*4+ph)*4}) scale(${s})"><circle r="14" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/><circle cx="-4" cy="-2" r="1.8" fill="${O}"/><circle cx="5" cy="-2" r="1.8" fill="${O}"/><path d="M-5 5 q5 4 10 0" stroke="${O}" stroke-width="1.8" fill="none"/>
 <path d="M-26 14 q8 ${-10+Math.sin(t*6+ph)*6} 16 0 M10 14 q8 ${-10+Math.cos(t*6+ph)*6} 16 0" stroke="${O}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-30 18 q30 -8 60 0" stroke="#e6f6fb" stroke-width="4" fill="none"/></g>`}
function football(p,t){let s=sky(p,[440,150,36])+`<path d="M0 560 L540 560 L540 960 L0 960 Z" fill="#8fbf5a" stroke="${O}" stroke-width="${SW}"/><path d="M60 600 V900 H480 V600" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>`;
 s+=`<g transform="translate(470,640)"><path d="M-40 0 V-90 H40 V0" stroke="#fff" stroke-width="7" fill="none"/></g>`;
 const bx=150+260*((t*.4)%1),by=820-Math.abs(Math.sin(t*3))*150;
 s+=aminaSide(130+((t*.4)%1)*200,880,1.5,t*1.4,'none')+walker(330,900,1.4,t*1.3+1,'#d6463a','#f2c230','none')+walker(240,870,1.2,t*1.2+2,'#7a4aa0','#1f8a8a','none');
 s+=`<g transform="translate(${bx},${by}) rotate(${t*300})"><circle r="16" fill="#fff" stroke="${O}" stroke-width="${SW}"/><path d="M-6 -4 l6 -6 l6 4 l-2 8 h-8 Z" fill="${O}"/></g>`;
 return s}

function riverScene(p,t){let s=sky(p,[90,180,34])+cloud(320,110,.8);
 s+=`<path d="M0 470 L540 450 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M0 600 Q270 560 540 610 L540 820 Q270 780 0 830 Z" fill="${p.water}" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<7;i++){const x=(i*90+t*30)%600-30;s+=`<path d="M${x} ${650+i%3*50} q12 -6 24 0" stroke="#e6f6fb" stroke-width="3" fill="none" opacity=".8"/>`}
 s+=`<path d="M0 820 Q270 780 540 820 L540 960 L0 960 Z" fill="${p.ground2}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=acacia(60,480,1,p)+acacia(470,470,.8,p)+bush(300,470,1,p);
 s+=aminaKneel(250,830,1.6,t)+jerry(330,830+Math.sin(t*2)*4,1.3,'#f2c230',clamp(t/3)*.8);
 return s}
function closeWater(p,t){let s=`<rect width="540" height="960" fill="#cfe9f2"/>`;
 s+=jerry(270,820,6,'#f2c230',.85);
 const r=150;s+=`<circle cx="270" cy="470" r="${r}" fill="#dff3f8" stroke="${O}" stroke-width="6"/><path d="M370 580 L460 690" stroke="${O}" stroke-width="22" stroke-linecap="round"/><path d="M370 580 L460 690" stroke="#8a5a34" stroke-width="14" stroke-linecap="round"/>`;
 const n=Math.floor(clamp(t/1.2)*14);
 for(let i=0;i<n;i++){const a=i*2.4+t*.6,rr=30+((i*37)%100),x=270+Math.cos(a)*rr,y=470+Math.sin(a)*rr*.9;
   s+=`<g transform="translate(${x},${y}) rotate(${(i*40+t*60)%360})"><ellipse rx="11" ry="6" fill="#7bbf5a" stroke="${O}" stroke-width="2"/><path d="M11 0 q8 -4 12 2" stroke="${O}" stroke-width="1.8" fill="none"/></g>`}
 return s}
function pathScene(p,t){let s=sky(p,[440,160,40])+cloud(60+t*5,120,.8)+cloud(300+t*4,200,.6);
 s+=`<path d="M0 540 Q270 500 540 540 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M0 760 Q270 730 540 770" stroke="${p.path}" stroke-width="70" fill="none"/>`;
 const off=(t*40)%300;
 for(let i=-1;i<3;i++){s+=acacia(600-((i*300+off)%900),560,.9,p)+bush(520-((i*300+off+150)%900),640,1.1,p)}
 s+=aminaSide(250,790,1.9,t,'head');
 return s}
function schoolScene(p,t){let s=sky(p,[90,150,30])+cloud(330,110,.8);
 s+=`<path d="M0 640 L540 640 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<rect x="70" y="390" width="400" height="250" fill="#f1e2c4" stroke="${O}" stroke-width="${SW}"/><path d="M50 400 L270 310 L490 400 Z" fill="#c4563a" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>
 <rect x="215" y="350" width="110" height="34" fill="#f4ead6" stroke="${O}" stroke-width="2"/><text x="270" y="374" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="20" fill="#1d1a16">${C.school||"SCHOOL"}</text>
 <rect x="100" y="430" width="340" height="170" fill="#7cc7ee" stroke="${O}" stroke-width="${SW}"/><path d="M270 430 V600 M100 515 H440" stroke="${O}" stroke-width="${SW}"/>`;
 const seats=[[150,505],[215,505],[325,505],[390,505],[150,590],[215,590],[325,590],[390,590]];
 seats.forEach(([x,y],i)=>{s+=`<rect x="${x-22}" y="${y-10}" width="44" height="10" fill="#a8783c" stroke="${O}" stroke-width="1.8"/>`;
   if(i!==6){s+=`<circle cx="${x}" cy="${y-30}" r="10" fill="${['#6b3e26','#5a3420','#7a4a2c'][i%3]}" stroke="${O}" stroke-width="1.8"/><path d="M${x-12} ${y-10} Q${x} ${y-24} ${x+12} ${y-10}" fill="${['#e9e3d2','#1f8a8a','#d6463a'][i%3]}" stroke="${O}" stroke-width="1.8"/>`}});
 const pulse=.5+.5*Math.sin(t*6);s+=`<circle cx="325" cy="575" r="${30+pulse*4}" fill="none" stroke="#e5484d" stroke-width="5" stroke-dasharray="8 6"/>`;
 s+=bush(40,660,1.4,p)+bush(500,670,1.2,p);
 return s}
function sunsetScene(p,t){let s=sky(p,[270,560-t*14,70]);
 s+=`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M270 960 Q300 780 330 640" stroke="${p.path}" stroke-width="50" fill="none" stroke-linecap="round"/>`;
 s+=hut(80,700,1.2,p)+hut(460,720,1.3,p)+acacia(30,640,1,p)+acacia(500,630,.9,p);
 s+=aminaSide(300-t*6,860-t*14,1.6-t*.05,t,'empty');
 return s}


// scene schedule by segment id (from timing)

// ---------- extras dos mesas / pozo largos ----------
function dryHole(t){let s=sky(P.sunset,[420,560,50])+`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="#d9a066" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<8;i++)s+=`<path d="M${20+i*70} ${700+(i%3)*60} l20 10 l-6 14 l18 6" stroke="#a8703f" stroke-width="2" fill="none"/>`;
 s+=`<ellipse cx="300" cy="820" rx="120" ry="40" fill="#6a4c3e" stroke="${O}" stroke-width="${SW}"/><ellipse cx="300" cy="830" rx="80" ry="22" fill="#8a6a3a"/>`;
 return s+aminaKneel(170,830,1.4,t).replace(/#1f8a8a/g,'#7a4aa0')+jerry(450,840,1.2,'#f2c230',.5)+acacia(500,620,.9,P.sunset)}
function celebrate(t){let s=village(P.day,t,{sun:[440,150,36]})+well(270,760,1.4,P.day);
 [[100,'#d6463a'],[190,'#7a4aa0'],[350,'#1f8a8a'],[440,'#f2c230']].forEach(([x,c],i)=>{const j=Math.abs(Math.sin(t*6+i))*18;s+=`<g transform="translate(0,${-j})">${headBody(x,930,1,['#6b3e26','#5a3420','#7a4a2c','#6b3e26'][i],c,null,{t})}</g>`});
 for(let i=0;i<14;i++){const k=(t*.5+i/14)%1;s+=`<rect x="${(i*41)%540}" y="${k*700}" width="8" height="12" fill="${['#e5484d','#f6c344','#7fd3ff','#3f8a4a'][i%4]}" transform="rotate(${i*30+t*200} ${(i*41)%540} ${k*700})"/>`}
 return s}
function sickKids(t){let s=`<rect width="540" height="960" fill="#b5784a"/><rect y="720" width="540" height="240" fill="#7a4e30" stroke="${O}" stroke-width="${SW}"/>`;
 [[140,760],[290,770],[430,760]].forEach(([x,y],i)=>{s+=headBody(x,y,1.2,['#6b3e26','#5a3420','#7a4a2c'][i],['#f2c230','#d6463a','#1f8a8a'][i],null,{t,sad:1})+`<path d="M${x-20} ${y-30} q20 ${10+Math.sin(t*5+i)*4} 40 0" stroke="${O}" stroke-width="3" fill="none"/>`});
 return s}
function wellFixed(t){let s=sky(P.day,[440,150,36])+`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="${P.day.ground}" stroke="${O}" stroke-width="${SW}"/>`+well(330,820,1.5,P.day);
 s+=`<g transform="translate(70,640) scale(.7)"><rect x="-30" y="-80" width="60" height="80" fill="#a8783c" stroke="${O}" stroke-width="${SW}"/><path d="M-36 -80 L0 -100 L36 -80 Z" fill="#7a4a2c" stroke="${O}" stroke-width="${SW}"/></g>`;
 s+=`<path d="M110 600 H260" stroke="${O}" stroke-width="3" stroke-dasharray="10 8"/><text x="185" y="590" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="20" fill="#1d1a16">far away</text>`;
 const k=ease(clamp(t/1));s+=`<g transform="translate(450,460) scale(${k})"><circle r="46" fill="#3f8a4a" stroke="${O}" stroke-width="4"/><path d="M-20 0 l14 14 l26 -28" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/></g>`;
 return s}

// ---------- semana 3: quiz v2, bici, clínica, mercado ----------
function globe(x,y,r,t){return `<g transform="translate(${x},${y}) rotate(${t*8})"><circle r="${r}" fill="#5bb6d8" stroke="${O}" stroke-width="4"/>
 <path d="M${-r*.5} ${-r*.5} q${r*.3} ${-r*.2} ${r*.5} ${r*.1} q${r*.1} ${r*.4} ${-r*.2} ${r*.5} q${-r*.4} ${-r*.1} ${-r*.3} ${-r*.6} Z" fill="#7bbf5a" stroke="${O}" stroke-width="2.5"/>
 <path d="M${r*.1} ${-r*.1} q${r*.4} ${-r*.1} ${r*.5} ${r*.3} q${-r*.1} ${r*.5} ${-r*.4} ${r*.5} q${-r*.2} ${-r*.4} ${-r*.1} ${-r*.8} Z" fill="#7bbf5a" stroke="${O}" stroke-width="2.5"/></g>`}
function quizCards(opts,pick,reveal){return opts.map((o,i)=>{const y=590+i*118,on=reveal&&pick===i,off=reveal&&pick!==i;
 return `<g transform="translate(270,${y}) scale(${on?1.05:1})" opacity="${off?.45:1}"><rect x="-200" y="-46" width="400" height="92" rx="16" fill="${on?'#3f8a4a':'#fff'}" stroke="${O}" stroke-width="4"/>
 <circle cx="-158" cy="0" r="26" fill="${on?'#fff':'#f6c344'}" stroke="${O}" stroke-width="3"/><text x="-158" y="10" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="28" fill="#1d1a16">${'ABC'[i]}</text>
 <text x="20" y="13" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="36" fill="${on?'#fff':'#1d1a16'}">${o}</text></g>`}).join('')}
function quizScene(t,icon,opts,mode,pick){ // mode: q | c | a
 let s=`<rect width="540" height="960" fill="#f4ead6"/>${[0,1,2,3,4,5,6,7,8,9].map(i=>`<path d="M0 ${i*100} H540" stroke="#e6dac2" stroke-width="2"/>`).join('')}`;
 if(mode==='c'){const n=3-Math.min(2,Math.floor(t/.75));s+=`<circle cx="270" cy="390" r="${84+10*((t/.75)%1)}" fill="#e5484d" stroke="${O}" stroke-width="5"/><text x="270" y="428" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="104" fill="#fff">${n}</text>`}
 else s+=`<g transform="translate(0,${Math.sin(t*2)*4})">${icon(t)}</g>`;
 return s+quizCards(opts,pick,mode==='a')}
function bike(x,y,s,t,cans=4,push=0){const wr=t*(push?2:5);let o=`<g transform="translate(${x},${y}) scale(${s})">`;
 [[-70,0],[70,0]].forEach(([cx])=>{o+=`<g transform="translate(${cx},0) rotate(${wr*57})"><circle r="38" fill="none" stroke="${O}" stroke-width="6"/><path d="M-38 0 H38 M0 -38 V38" stroke="${O}" stroke-width="2"/></g>`});
 o+=`<path d="M-70 0 L-20 -50 L40 -50 L70 0 M-20 -50 L0 0 L40 -50 M40 -50 L36 -70 M-26 -62 h24" stroke="#c4363a" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
 const pos=[[-50,-60],[-14,-60],[22,-60],[58,-60]].slice(0,cans);pos.forEach(([px,py])=>o+=jerry(px,py-8,.75,'#f2c230',.9));
 return o+'</g>'}
function bulb(x,y,s,t){const g=.6+.4*Math.abs(Math.sin(t*5));return `<g transform="translate(${x},${y}) scale(${s})"><circle r="${44}" fill="#ffe27a" opacity="${g*.5}"/><path d="M-20 10 Q-34 -6 -28 -24 Q-18 -44 0 -44 Q18 -44 28 -24 Q34 -6 20 10 Z" fill="#ffd76a" stroke="${O}" stroke-width="3"/><rect x="-14" y="10" width="28" height="16" rx="3" fill="#c9d3da" stroke="${O}" stroke-width="2.5"/></g>`}
function hill(p,t){let s=sky(p,[440,150,36])+cloud(60+t*5,120,.8);s+=`<path d="M0 960 L0 780 Q270 420 540 380 L540 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`+acacia(470,400,.8,p)+bush(120,760,1.2,p);return s}
function clinic(t,night=1){let s=`<rect width="540" height="960" fill="${night?'#c9d6dd':'#e3eef2'}"/><rect y="760" width="540" height="200" fill="#a9b7bd" stroke="${O}" stroke-width="${SW}"/>
 <rect x="360" y="140" width="130" height="130" fill="${night?'#25365f':'#7cc7ee'}" stroke="${O}" stroke-width="${SW}"/>${night?`<circle cx="430" cy="190" r="16" fill="#f4ead6"/>`:''}
 <g transform="translate(110,200)"><rect x="-40" y="-40" width="80" height="80" rx="8" fill="#fff" stroke="${O}" stroke-width="3"/><path d="M-12 -28 h24 v16 h16 v24 h-16 v16 h-24 v-16 h-16 v-24 h16 Z" fill="#e5484d"/></g>
 <rect x="60" y="640" width="300" height="50" rx="8" fill="#fff" stroke="${O}" stroke-width="${SW}"/><path d="M60 690 V760 M360 690 V760" stroke="${O}" stroke-width="6"/>`;
 return s}
function dryTap(x,y,s,t){const d=(t*1.2)%1;return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-80 0 H20 Q50 0 50 30 V50" fill="none" stroke="${O}" stroke-width="26" stroke-linecap="round"/><path d="M-80 0 H20 Q50 0 50 30 V50" fill="none" stroke="#c9d3da" stroke-width="18" stroke-linecap="round"/>
 <rect x="-50" y="-34" width="30" height="22" rx="5" fill="#e5484d" stroke="${O}" stroke-width="3"/>${d<.3?`<circle cx="50" cy="${66+d*60}" r="4" fill="#9fd8ef" stroke="${O}" stroke-width="1"/>`:''}</g>`}
const bucket=(x,y,s,fill='#9fd8ef')=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-40 -60 L-32 0 H32 L40 -60 Z" fill="#2f6f9f" stroke="${O}" stroke-width="${SW}"/><ellipse cx="0" cy="-60" rx="40" ry="10" fill="${fill}" stroke="${O}" stroke-width="2.5"/><path d="M-40 -60 Q0 -110 40 -60" fill="none" stroke="${O}" stroke-width="3"/></g>`;
function baby(x,y,s,t){return `<g transform="translate(${x},${y}) scale(${s}) rotate(${Math.sin(t*2)*3})"><ellipse rx="40" ry="24" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/><circle cx="-30" cy="-6" r="16" fill="#6b3e26" stroke="${O}" stroke-width="${SW}"/><path d="M-36 -8 q3 2 6 0 M-26 -8 q3 2 6 0" stroke="${O}" stroke-width="1.6" fill="none"/></g>`}
function market(p,t){let s=sky(p,[440,150,36])+`<path d="M0 640 L540 640 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<rect x="60" y="420" width="420" height="40" fill="#e5484d" stroke="${O}" stroke-width="${SW}"/>${[0,1,2,3,4,5].map(i=>`<rect x="${60+i*70}" y="420" width="35" height="40" fill="#fff" opacity=".8"/>`).join('')}<path d="M80 460 V680 M460 460 V680" stroke="${O}" stroke-width="8"/>
 <rect x="70" y="640" width="400" height="30" fill="#a8783c" stroke="${O}" stroke-width="${SW}"/>`;
 for(let r=0;r<2;r++)for(let c=0;c<5;c++)s+=jerry(120+c*75,640-r*62,1.3,'#f2c230');
 return s+headBody(450,900,1,'#5a3420','#7a4aa0','#e86a33',{t})}
