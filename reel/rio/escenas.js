function riverBase(p,t,col='#8fb8a0'){let s=sky(p,[90,170,34])+cloud(330+t*4,110,.8);
 s+=`<path d="M0 470 L540 450 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/><path d="M0 600 Q270 560 540 610 L540 820 Q270 780 0 830 Z" fill="${col}" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<7;i++){const x=(i*90+t*40)%600-30;s+=`<path d="M${x} ${650+i%3*50} q12 -6 24 0" stroke="#e6f6fb" stroke-width="3" fill="none" opacity=".8"/>`}
 return s+`<path d="M0 820 Q270 780 540 820 L540 960 L0 960 Z" fill="${p.ground2}" stroke="${O}" stroke-width="${SW}"/>`+acacia(60,480,1,p)+acacia(470,470,.8,p)}
const lf=(t)=>leaf(40+((t*70)%560),700,1.4,t);
window.SCHED=[
 ['hook',(t)=>riverBase(P.day,t)+lf(t),{zoom:[1.0,1.06]}],
 ['start',(t)=>riverBase(P.day,t,'#5bb6d8')+lf(t),{zoom:[1.04,1.08]}],
 ['up',(t)=>riverBase(P.day,t,'#7fb6b0')+cow(170,740,1.3,t)+cow(380,760,1.1,t+1)+lf(t),{zoom:[1.0,1.06]}],
 ['mid',(t)=>riverBase(P.day,t,'#8fb8a0')+washer(160,800,1.2,t,'#7a4aa0')+washer(360,810,1.2,t+.7,'#1f8a8a')+`<g opacity=".8">${[0,1,2,3,4].map(i=>`<circle cx="${200+i*40+Math.sin(t*2+i)*10}" cy="${700-((t*20+i*15)%40)}" r="${6+i%3*3}" fill="#fff" stroke="${O}" stroke-width="1.5"/>`).join('')}</g>`+lf(t),{zoom:[1.0,1.06]}],
 ['swim',(t)=>riverBase(P.day,t,'#9cb59a')+swimmer(160,700,1.6,t,0)+swimmer(300,730,1.5,t,1.5)+swimmer(420,690,1.4,t,3)+lf(t),{zoom:[1.0,1.06]}],
 ['down',(t)=>riverBase(P.day,t,'#a8b48c')+aminaKneel(250,830,1.6,t).replace(/#1f8a8a/g,'#d6463a').replace(/#e86a33/g,'#f2c230')+jerry(330,830,1.3,'#f2c230',clamp(t/3)*.8)+leaf(Math.min(320,40+t*80),720,1.4,t),{zoom:[1.0,1.06]}],
 ['same',(t)=>{let s=riverBase(P.day,t,'#a8b48c');s+=`<g opacity=".9">`+cow(90,720,.8,t)+washer(230,760,.8,t,'#7a4aa0')+swimmer(340,700,1,t,1)+`</g>`+jerry(460,820,1,'#f2c230',.7);return s},{zoom:[1.08,1.0]}],
 ['tap',(t)=>riverBase(P.sunset,t,'#a8b48c')+jerry(270,830,2,'#f2c230',.8),{zoom:[1.0,1.06]}],
 ['end',(t)=>riverBase(P.sunset,t,'#a8b48c'),{zoom:[1.05,1.1]}],
];