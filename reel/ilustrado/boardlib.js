// Board theme drawing helpers (card space 460x390)
var K='#0b0c1a';
function rnd(i){const x=Math.sin(i*12.9898)*43758.5453;return x-Math.floor(x)}
function dish(cx,cy,r,n,blue=[],grow=1,opts={}){ // petri dish with n colonies; blue: indexes that are blue
 let s=`<ellipse cx="${cx}" cy="${cy+8}" rx="${r+6}" ry="${r*0.25+6}" fill="#000" opacity=".25"/>
 <circle cx="${cx}" cy="${cy}" r="${r+6}" fill="#cfe3ee" opacity=".55" stroke="#fff" stroke-width="2"/>
 <circle cx="${cx}" cy="${cy}" r="${r}" fill="${opts.agar||'#f1d3a6'}" stroke="${K}" stroke-width="2"/>`;
 for(let i=0;i<n;i++){const a=rnd(i+1)*6.283,d=Math.sqrt(rnd(i+50))*(r-12);const x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d;
  const rr=(3+rnd(i+9)*4)*grow;const b=blue.includes(i);
  s+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rr.toFixed(1)}" fill="${b?'#2f6bff':'#d98a4e'}" stroke="${b?'#173a9c':'#a35d2b'}" stroke-width="1.2"/>`}
 s+=`<path d="M${cx-r*0.6} ${cy-r*0.55} A ${r} ${r} 0 0 1 ${cx+r*0.2} ${cy-r*0.9}" stroke="#fff" stroke-width="5" fill="none" opacity=".5" stroke-linecap="round"/>`;
 return s}
function bacterium(x,y,s=1,c='#7bd389'){return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-9" y="-4" width="18" height="8" rx="4" fill="${c}" stroke="${K}" stroke-width="1.5"/></g>`}
function check(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><circle r="22" fill="#3fbf6f" stroke="${K}" stroke-width="2.5"/><path d="M-10 0 L-3 8 L11 -8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`}
function cross(x,y,s=1){return `<g transform="translate(${x},${y}) scale(${s})"><circle r="22" fill="#e0483e" stroke="${K}" stroke-width="2.5"/><path d="M-8 -8 L8 8 M8 -8 L-8 8" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>`}
function txt(x,y,t,size=22,col='#fff',w=800,anchor='middle'){return `<text x="${x}" y="${y}" font-family="Helvetica Neue,Arial,sans-serif" font-weight="${w}" font-size="${size}" fill="${col}" text-anchor="${anchor}">${t}</text>`}
function drop(x,y,s=1,c='#5bc0eb'){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M0 -26 C0 -26 -18 -4 -18 6 a18 18 0 0 0 36 0 C18 -4 0 -26 0 -26Z" fill="${c}" stroke="${K}" stroke-width="2"/><path d="M-8 4 a9 9 0 0 0 6 10" stroke="#fff" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round"/></g>`}
function waves(x,y,w,t,c='#5bc0eb',h=8){let d=`M${x} ${y}`;for(let i=0;i<=w;i+=10)d+=` L${x+i} ${(y+Math.sin(i*.06+t*3)*h*.4).toFixed(1)}`;return d}
function tank(x,y,w,h,level,col,t){ // open rect tank with water level 0..1
 const wy=y+h*(1-level);return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="#1b1c36" stroke="#9aa3c7" stroke-width="3"/>
 <path d="${waves(x+3,wy,w-6,t)} L${x+w-3} ${y+h-3} L${x+3} ${y+h-3} Z" fill="${col}" opacity=".9"/>`}
function germ2(x,y,s=1,pop=0){if(pop>=1)return '';return `<g transform="translate(${x},${y}) scale(${s*(1+pop*.6)})" opacity="${1-pop}"><circle r="10" fill="#7bd389" stroke="${K}" stroke-width="1.8"/>${[0,60,120,180,240,300].map(a=>`<path d="M0 -10 V-15" stroke="${K}" stroke-width="1.8" transform="rotate(${a})"/>`).join('')}<circle cx="-3" cy="-2" r="1.6" fill="${K}"/><circle cx="3" cy="-2" r="1.6" fill="${K}"/></g>`}
function vibrio(x,y,s=1,rot=0,t=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M-12 4 Q0 -10 12 2" stroke="${K}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-12 4 Q0 -10 12 2" stroke="#c6e86b" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M12 2 q8 ${4+Math.sin(t*12)*5} 16 0" stroke="#c6e86b" stroke-width="2" fill="none"/></g>`}
function glassB(x,y,s,col,lv=.8){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-40 -60 L-32 60 H32 L40 -60 Z" fill="#fff" opacity=".15" stroke="#fff" stroke-width="3"/><path d="M${-40+8*(1-lv)} ${60-120*lv} L-32 60 H32 L${40-8*(1-lv)} ${60-120*lv} Z" fill="${col}" opacity=".9"/></g>`}
function flame(x,y,s,t){const f=1+Math.sin(t*14)*.08;return `<g transform="translate(${x},${y}) scale(${s},${s*f})"><path d="M0 0 C-26 -6 -22 -40 0 -64 C6 -40 26 -34 18 -10 C14 0 6 0 0 0Z" fill="#ff7a2f" stroke="${K}" stroke-width="2"/><path d="M0 -4 C-12 -8 -10 -26 0 -40 C4 -26 14 -20 8 -8Z" fill="#ffd34d"/></g>`}
function clockF(x,y,r,a,label){a=Math.min(a,359.5);return `<g transform="translate(${x},${y})"><circle r="${r}" fill="#fff" stroke="${K}" stroke-width="3"/><path d="M0 0 A0 0 0 0 1 0 0" /><path d="M0 0 L0 ${-r} A${r} ${r} 0 ${a>180?1:0} 1 ${(Math.sin(a*Math.PI/180)*r).toFixed(1)} ${(-Math.cos(a*Math.PI/180)*r).toFixed(1)} Z" fill="#f2c14e" opacity=".8"/><circle r="4" fill="#151628"/>${label?txt(0,r+26,label,18,'#fff',900):''}</g>`}
function sunI(x,y,s,t){let r='';for(let i=0;i<12;i++)r+=`<path d="M0 -46 V-62" stroke="#ffd34d" stroke-width="6" stroke-linecap="round" transform="rotate(${i*30+t*20})"/>`;return `<g transform="translate(${x},${y}) scale(${s})">${r}<circle r="36" fill="#ffd34d" stroke="${K}" stroke-width="2.5"/></g>`}
function phoneCard(t,inner){return `<rect x="120" y="20" width="220" height="350" rx="30" fill="#0f1020" stroke="#9aa3c7" stroke-width="4"/>`+inner}
