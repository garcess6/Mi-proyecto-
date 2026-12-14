// IG v3 · "He boiled every drop" — safe storage
const daniel=(x,y,s,t)=>headBody(x,y,s,'#5a3420','#c4563a','#2b2118',{t});
function yard(t){return `<rect width="540" height="960" fill="#e9d3b0"/><rect y="0" width="540" height="330" fill="#d9bd92"/><rect y="700" width="540" height="260" fill="#b5784a" stroke="${O}" stroke-width="${SW}"/>`}
function openBucket(x,y,s,t,germs=0){let o=`<g transform="translate(${x},${y}) scale(${s})"><path d="M-80 -120 L-64 0 H64 L80 -120 Z" fill="#2f6f9f" stroke="${O}" stroke-width="5"/><ellipse cx="0" cy="-120" rx="80" ry="20" fill="#9fd8ef" stroke="${O}" stroke-width="4"/>`;
 for(let i=0;i<germs;i++){const a=i*2.1+t*1.5;o+=`<g transform="translate(${Math.cos(a)*50},${-120+Math.sin(a)*10})"><ellipse rx="7" ry="4" fill="#7bbf5a" stroke="${O}" stroke-width="1.5"/></g>`}
 return o+`</g>`}
function lidTap(x,y,s,t,drip=1){const k=(t*1.3)%1;return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-70" y="-170" width="140" height="170" rx="18" fill="#2f6f9f" stroke="${O}" stroke-width="5"/><rect x="-78" y="-190" width="156" height="26" rx="8" fill="#1f4f73" stroke="${O}" stroke-width="5"/><rect x="-16" y="-210" width="32" height="22" rx="5" fill="#1f4f73" stroke="${O}" stroke-width="4"/>
 <path d="M70 -40 H100 V-20" fill="none" stroke="${O}" stroke-width="14" stroke-linecap="round"/><path d="M70 -40 H100 V-20" fill="none" stroke="#c9d3da" stroke-width="8" stroke-linecap="round"/>
 ${drip?`<ellipse cx="100" cy="${-6+k*60}" rx="6" ry="9" fill="#7fd3ff" stroke="${O}" stroke-width="2" opacity="${1-k}"/>`:''}</g>`}
function cup(x,y,s,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M-22 -40 L-18 0 H18 L22 -40 Z" fill="#e86a33" stroke="${O}" stroke-width="3"/><path d="M22 -30 q14 0 14 12 q0 12 -14 12" fill="none" stroke="${O}" stroke-width="4"/></g>`}
function dipping(t,germs){let s=yard(t)+openBucket(270,880,2.2,t,germs);
 const hands=[[90,0],[450,1.1],[150,2.2],[390,3.1]];
 hands.forEach(([x,t0],i)=>{const k=clamp((t-t0)/1.0);if(t<t0||k>=1)return;const d=Math.sin(k*Math.PI);
  s+=`<g transform="translate(${x+(270-x)*d*.75},${420+d*170})"><path d="M0 -300 L0 0" stroke="${O}" stroke-width="30" stroke-linecap="round"/><path d="M0 -300 L0 0" stroke="${skins[i%3]}" stroke-width="22" stroke-linecap="round"/>${cup(0,30,1.6,20)}</g>`});
 return s}
function spot(t){let s=dipping(1.6,0);s+=`<rect width="540" height="960" fill="#14213d" opacity=".35"/>`;
 const r=60+8*Math.sin(t*6);return s+`<circle cx="270" cy="620" r="${r+60}" fill="none" stroke="#f6c344" stroke-width="8" stroke-dasharray="14 10"/>`}
function handGerms(t){let s=`<rect width="540" height="960" fill="#e9f3e2"/>`+magnifier(260,460,190,t,0);
 s+=`<g transform="translate(260,470)"><path d="M-90 80 Q-100 -40 -60 -90 L-50 -150 Q-38 -168 -26 -150 L-24 -100 L-14 -170 Q0 -186 12 -170 L10 -100 L24 -160 Q38 -174 48 -156 L40 -90 L60 -130 Q74 -140 82 -124 L60 0 Q50 80 0 100 Z" fill="#8a5636" stroke="${O}" stroke-width="5"/></g>`;
 const n=Math.floor(clamp(t/1.5)*16);for(let i=0;i<n;i++){const a=i*2.4+t*.8,rr=40+((i*37)%110),x=260+Math.cos(a)*rr,y=440+Math.sin(a)*rr*.9;s+=`<g transform="translate(${x},${y}) rotate(${(i*40+t*60)%360})"><ellipse rx="12" ry="7" fill="#7bbf5a" stroke="${O}" stroke-width="2"/><path d="M12 0 q8 -4 12 2" stroke="${O}" stroke-width="1.8" fill="none"/></g>`}
 return s}
function ruleSplit(t){const k=clamp(t/1.8);return `<rect width="540" height="480" fill="#fbe3c6"/><rect y="480" width="540" height="480" fill="#d9f0e1"/><path d="M0 480 H540" stroke="${O}" stroke-width="6"/>`
 +potFire(270,400,1.6,t)+`<text x="270" y="70" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="34" fill="#c4563a">BOILING = SAFE</text>`
 +`<g opacity="${k}">`+lidTap(250,945,1.4,t)+`<text x="270" y="550" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="34" fill="#3f8a4a">STORAGE = STAYS SAFE</text></g>`}
function sideBySide(t){const k=ease(clamp(t/1));return yard(t)+`<path d="M270 330 V960" stroke="${O}" stroke-width="5" stroke-dasharray="14 10"/>`
 +potFire(135,520,1,t)+potFire(405,520,1,t)
 +openBucket(135,880,1.2,t,6)+`<g transform="translate(405,${880+(1-k)*300})">${lidTap(0,0,1.1,t)}</g>`
 +`<g transform="translate(135,360)"><circle r="30" fill="#e5484d" stroke="${O}" stroke-width="4"/><path d="M-12 -12 l24 24 m0 -24 l-24 24" stroke="#fff" stroke-width="6"/></g>`
 +`<g transform="translate(405,360) scale(${k})"><circle r="30" fill="#3f8a4a" stroke="${O}" stroke-width="4"/><path d="M-12 0 l8 10 l16 -20" stroke="#fff" stroke-width="6" fill="none"/></g>`}
window.SCHED=[
 ['hook',(t)=>t<2.2?yard(t)+potFire(270,640,2,t)+daniel(430,900,1.5,t):(t<4.2?sickKids(t):dipping(t-4.2,0)),{zoom:[1.08,1.0]}],
 ['boil',(t)=>t<3?yard(t)+potFire(270,640,2.2,t)+timerBox(320,240,Math.min(60,t*25)):yard(t)+potFire(220,640,2,t)+daniel(430,900,1.6,t),{zoom:[1.0,1.08]}],
 ['pour',(t)=>yard(t)+openBucket(300,880,2,t,0)+`<g transform="translate(${190-t*10},${470}) rotate(${-40+Math.min(t,1.5)*-10})"><path d="M-60 -10 Q-60 40 0 44 Q60 40 60 -10 Z" fill="#3a3a3a" stroke="${O}" stroke-width="5"/></g><path d="M240 520 Q270 600 290 680" stroke="#9fd8ef" stroke-width="16" fill="none" opacity="${t<3?1:0}"/>`,{zoom:[1.0,1.06]}],
 ['dip',(t)=>dipping(t,0),{zoom:[1.0,1.05]}],
 ['spot',(t)=>spot(t),{zoom:[1.04,1.12]}],
 ['hands',(t)=>t<2.6?handGerms(t):dipping(t-2.6+1.4,8),{zoom:[1.0,1.06]}],
 ['rule',(t)=>ruleSplit(t),{zoom:[1.0,1.03]}],
 ['fix',(t)=>yard(t)+lidTap(260,900,2.3,t)+(t>3?cup(480,900,1.5,0):''),{zoom:[1.0,1.06]}],
 ['same',(t)=>sideBySide(t),{zoom:[1.0,1.04]}],
 ['end',(t)=>`<rect width="540" height="960" fill="#14213d"/>`+lidTap(270,930,1.1,t),{zoom:[1.0,1.05]}],
];
