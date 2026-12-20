const fit=(f,s=.62)=>(t)=>`<g transform="translate(270,380) scale(${s}) translate(-270,-560)">${f(t)}</g>`;
const soap=(t)=>`<g transform="translate(270,560) rotate(${Math.sin(t*2)*4})"><rect x="-120" y="-60" width="240" height="120" rx="40" fill="#f7b6c8" stroke="${O}" stroke-width="5"/><text y="14" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="40" fill="#fff">SOAP</text></g>`+[0,1,2,3,4].map(i=>{const k=(t*.5+i*.2)%1;return `<circle cx="${180+i*45}" cy="${460-k*160}" r="${10+i%3*6}" fill="#fff" opacity="${.8-k*.7}" stroke="#9fd8ef" stroke-width="2"/>`}).join('');
const bodyI=(t)=>{const lv=.4+.02*Math.sin(t*3);return `<defs><clipPath id="bd"><circle cx="270" cy="330" r="46"/><path d="M200 400 Q200 380 230 376 H310 Q340 380 340 400 L350 560 H310 L300 700 H240 L230 560 H190 Z"/></clipPath></defs><g clip-path="url(#bd)"><rect x="150" y="270" width="240" height="440" fill="#f1e2c4"/><rect x="150" y="${270+440*lv}" width="240" height="440" fill="#5aa0e0"/><path d="M150 ${270+440*lv} q30 -10 60 0 t60 0 t60 0 t60 0" fill="#7fd3ff"/></g><circle cx="270" cy="330" r="46" fill="none" stroke="${O}" stroke-width="5"/><path d="M200 400 Q200 380 230 376 H310 Q340 380 340 400 L350 560 H310 L300 700 H240 L230 560 H190 Z" fill="none" stroke="${O}" stroke-width="5"/>`};
const dayI=(t)=>jerry(190,600,2.6,'#f2c230',.9)+bucket(350,600,1.7)+potFire(270,700,.9,t);
const orsI=(t)=>`<g transform="translate(270,560)"><path d="M-70 -110 L-56 90 H56 L70 -110 Z" fill="#e9f6ff" stroke="${O}" stroke-width="5"/><path d="M-64 -40 L-56 90 H56 L64 -40 Z" fill="#9fd8ef"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${-30+i*12}" cy="${-170+((t*120+i*40)%110)}" r="5" fill="${i%2?'#fff':'#f1d9a0'}" stroke="${O}" stroke-width="1.5"/>`).join('')}</g><g transform="translate(130,470) rotate(-14)"><rect x="-38" y="-50" width="76" height="100" rx="8" fill="#ffffff" stroke="${O}" stroke-width="4"/><text y="6" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="24" fill="#1f6fe5">ORS</text></g>`;
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["30%", "60%", "90%"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,fit(bodyI),["30%", "60%", "90%"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,fit(bodyI),["30%", "60%", "90%"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,fit(bodyI),["30%", "60%", "90%"],'a',1),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,fit(dayI),["5 L", "50\u2013100 L", "500 L"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,fit(dayI),["5 L", "50\u2013100 L", "500 L"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,fit(dayI),["5 L", "50\u2013100 L", "500 L"],'a',1),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,fit(orsI),["Water + lemon", "Water + milk", "Water, salt + sugar"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,fit(orsI),["Water + lemon", "Water + milk", "Water, salt + sugar"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,fit(orsI),["Water + lemon", "Water + milk", "Water, salt + sugar"],'a',2),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,fit(soap),["4%", "Up to 40%", "100%"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,fit(soap),["4%", "Up to 40%", "100%"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,fit(soap),["4%", "Up to 40%", "100%"],'a',1),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["30%", "60%", "90%"],'q',-1),{zoom:[1.05,1.1]}],
];
