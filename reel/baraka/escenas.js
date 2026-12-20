const night=(t)=>`<rect width="540" height="960" fill="#2f3a63"/><rect x="330" y="120" width="160" height="200" fill="#1d2848" stroke="${O}" stroke-width="${SW}"/><circle cx="420" cy="190" r="26" fill="#f4ead6"/><circle cx="432" cy="182" r="24" fill="#1d2848"/>${[0,1,2,3].map(i=>`<circle cx="${350+i*35}" cy="${150+(i%2)*90}" r="2.5" fill="#fff" opacity="${.5+.5*Math.sin(t*3+i)}"/>`).join('')}<rect y="760" width="540" height="200" fill="#46406a" stroke="${O}" stroke-width="${SW}"/><circle cx="110" cy="250" r="${70+4*Math.sin(t*2)}" fill="#ffd76a" opacity=".12"/>`;
const lamp=(t)=>`<g transform="translate(110,700)"><rect x="-26" y="-20" width="52" height="60" rx="8" fill="#a8783c" stroke="${O}" stroke-width="3"/><path d="M-10 -20 Q0 ${-60+Math.sin(t*9)*4} 10 -20 Z" fill="#ffd76a" stroke="${O}" stroke-width="2"/></g><circle cx="110" cy="660" r="${120+6*Math.sin(t*4)}" fill="#ffd76a" opacity=".14"/>`;
const kid=(x,y,s,t,sad)=>headBody(x,y,s,'#5a3420','#7cc36a','#2b2118',{t,sad});
const mum=(x,y,s,t)=>headBody(x,y,s,'#6b3e26','#d6463a','#7a4aa0',{t});
const clock=(t)=>`<g transform="translate(150,230)"><rect x="-80" y="-36" width="160" height="72" rx="10" fill="#1d1d2a" stroke="${O}" stroke-width="4"/><text y="18" text-anchor="middle" font-family="Courier New" font-weight="900" font-size="46" fill="#e5484d">${Math.floor(t*2)%2?'02:00':'02 00'}</text></g>`;
const packet=(x,y,s,t)=>`<g transform="translate(${x},${y}) scale(${s}) rotate(${-8+Math.sin(t*2)*3})"><rect x="-60" y="-80" width="120" height="160" rx="8" fill="#fff" stroke="${O}" stroke-width="4"/><path d="M-60 -60 H60" stroke="${O}" stroke-width="3" stroke-dasharray="6 6"/><text y="0" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="40" fill="#1f6fe5">ORS</text><path d="M-10 30 Q-24 50 0 66 Q24 50 10 30 L0 16 Z" fill="#5aa0e0" stroke="${O}" stroke-width="3"/></g>`;
const cup=(x,y,s,t)=>`<g transform="translate(${x},${y}) scale(${s})"><path d="M-50 -60 L-40 60 H40 L50 -60 Z" fill="#e9f6ff" stroke="${O}" stroke-width="4"/><path d="M-46 -20 L-40 60 H40 L46 -20 Z" fill="#9fd8ef"/><path d="M50 -30 q30 0 30 30 t-30 30" fill="none" stroke="${O}" stroke-width="4"/></g>`;
const spoon=(t)=>`<g transform="translate(${300+Math.sin(t*3)*20},${520+Math.cos(t*3)*10}) rotate(30)"><ellipse rx="22" ry="14" fill="#c9d3da" stroke="${O}" stroke-width="3"/><path d="M20 0 H120" stroke="${O}" stroke-width="8" stroke-linecap="round"/><path d="M20 0 H120" stroke="#c9d3da" stroke-width="4" stroke-linecap="round"/></g>`;
const dropsBody=(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+headBody(270,780,2.4,'#5a3420','#7cc36a','#2b2118',{t})+[0,1,2,3,4,5].map(i=>{const k=(t*.6+i/6)%1;const out=i%2;return `<path d="M0 -14 Q-10 2 0 12 Q10 2 0 -14 Z" transform="translate(${out?120+k*80:420-k*80},${300+i*40}) scale(1.6)" fill="${out?'#e5484d':'#5aa0e0'}" stroke="${O}" stroke-width="1.5" opacity="${1-Math.abs(k-.5)}"/>`}).join('')+`<text x="110" y="270" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="26" fill="#e5484d">OUT</text><text x="430" y="270" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="26" fill="#1f6fe5">ORS IN</text>`;
const sunrise=(t)=>village(P.day,t,{sun:[440,480,44+t*2]});
window.SCHED=[
 ['hook',(t)=>night(t)+lamp(t)+clock(t)+kid(300,900,1.8,t,1),{zoom:[1.0,1.06]}],
 ['weak',(t)=>night(t)+lamp(t)+kid(270,920,2.4,t,1),{zoom:[1.04,1.1]}],
 ['mum',(t)=>night(t)+lamp(t)+mum(360,920,1.9,t)+kid(170,940,1.4,t,1),{zoom:[1.0,1.05]}],
 ['ors',(t)=>`<rect width="540" height="960" fill="#e3eef2"/>`+packet(170,520,1.3,t)+cup(380,600,1.5,t),{zoom:[1.0,1.06]}],
 ['sips',(t)=>night(t)+lamp(t)+mum(380,930,1.7,t)+kid(190,940,1.6,t,0)+cup(270,760,.8,t)+timerBox(390,230,Math.floor(t*600)),{zoom:[1.0,1.05]}],
 ['why',(t)=>dropsBody(t),{zoom:[1.0,1.04]}],
 ['fact',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+`<g opacity="${ease(clamp(t/.6))}"><path d="M270 330 Q200 440 220 520 Q240 600 270 600 Q300 600 320 520 Q340 440 270 330 Z" fill="#7fd3ff" stroke="#3b2a1a" stroke-width="5"/></g>`,{zoom:[1.0,1.03]}],
 ['clinic',(t)=>clinic(t,0)+headBody(270,900,2,'#5a3420','#ffffff','#2b2118',{t}),{zoom:[1.0,1.05]}],
 ['morning',(t)=>sunrise(t)+kid(200,920,1.8,t,0)+mum(400,930,1.6,t),{zoom:[1.0,1.06]}],
 ['end',(t)=>sunrise(t+3)+kid(270,920,1.9,t,0),{zoom:[1.05,1.12]}],
];
