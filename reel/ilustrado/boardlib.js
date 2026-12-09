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
