function coin(x,y,s,t,label='$1'){return `<g transform="translate(${x},${y}) scale(${s*Math.abs(Math.cos(t*2))+.15*s},${s})"><circle r="80" fill="#f6c344" stroke="${O}" stroke-width="6"/><circle r="62" fill="none" stroke="#d9a42a" stroke-width="5"/><text y="24" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#7a5a1a">${label}</text></g>`}
function latrine(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-50" y="-150" width="100" height="150" fill="#c9874f" stroke="${O}" stroke-width="${SW}"/><path d="M-60 -150 L0 -190 L60 -150 Z" fill="#8f939e" stroke="${O}" stroke-width="${SW}"/><rect x="-24" y="-110" width="48" height="110" fill="#3a2a1e" stroke="${O}" stroke-width="${SW}"/></g>`}
function coins4(t){let s='';for(let i=0;i<4;i++){const q=back(clamp((t-.5-i*.35)/.35));s+=`<g transform="translate(${120+i*100},520) scale(${q})">${coin(0,0,.6,0)}</g>`}return s}
window.SCHED=[
 ['hook',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+coin(270,520,1.6,t),{zoom:[1.0,1.06]}],
 ['invest',(t)=>village(P.day,t,{sun:[440,150,36]})+waterPoint(170,820,1.1,t)+latrine(400,820,1.0)+`<g transform="translate(270,${300+Math.min(1,t/1.5)*260}) scale(${1-Math.min(1,t/1.5)*.7})">${coin(0,0,.8,t)}</g>`,{zoom:[1.0,1.04]}],
 ['time',(t)=>schoolScene(P.day,t),{zoom:[1.0,1.05]}],
 ['health',(t)=>clinic(t,0)+counterBox(170,250,'SICK DAYS',String(Math.max(2,12-Math.floor(t*2)))),{zoom:[1.0,1.04]}],
 ['lives',(t)=>celebrate(t),{zoom:[1.0,1.05]}],
 ['add',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+coin(270,300,.8,0)+`<text x="270" y="430" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="60" fill="#f4ead6">↓</text>`+coins4(t)+`<text x="270" y="700" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#f6c344" stroke="#3b2a1a" stroke-width="3" paint-order="stroke">$1 → ~$4</text>`,{zoom:[1.0,1.04]}],
 ['charity',(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+coins4(t+3).replace(/translate\((\d+),520\)/g,(m,x)=>`translate(${x},620)`)+`<text x="270" y="420" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#1d1a16">INVESTMENT</text>`,{zoom:[1.0,1.05]}],
 ['end',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+coin(270,760,.9,t),{zoom:[1.05,1.1]}],
];
