function riverBase(p,t){let s=sky(p,[90,170,34])+cloud(330+t*4,110,.8);
 s+=`<path d="M0 470 L540 450 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/><path d="M0 600 Q270 560 540 610 L540 820 Q270 780 0 830 Z" fill="#8fb8a0" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<7;i++){const x=(i*90+t*40)%600-30;s+=`<path d="M${x} ${650+i%3*50} q12 -6 24 0" stroke="#e6f6fb" stroke-width="3" fill="none" opacity=".8"/>`}
 return s+`<path d="M0 820 Q270 780 540 820 L540 960 L0 960 Z" fill="${p.ground2}" stroke="${O}" stroke-width="${SW}"/>`+acacia(60,480,1,p)+acacia(470,470,.8,p)}
function arrow(t,label){return `<g transform="translate(${60+((t*60)%120)},560)"><path d="M0 0 H60 l-14 -12 M60 0 l-14 12" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g><rect x="360" y="490" width="150" height="40" rx="6" fill="#f4ead6" stroke="${O}" stroke-width="2.5"/><text x="435" y="517" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="20" fill="#1d1a16">${label}</text>`}
window.SCHED=[
 ['hook',(t)=>riverBase(P.day,t),{zoom:[1.0,1.06]}],
 ['up',(t)=>riverBase(P.day,t)+cow(170,740,1.3,t)+cow(380,760,1.1,t+1)+arrow(t,'UPSTREAM'),{zoom:[1.0,1.06]}],
 ['mid',(t)=>riverBase(P.day,t)+washer(160,800,1.2,t,'#7a4aa0')+washer(360,810,1.2,t+.7,'#1f8a8a')+arrow(t,'MIDSTREAM'),{zoom:[1.0,1.06]}],
 ['down',(t)=>riverBase(P.day,t)+aminaKneel(250,830,1.6,t).replace(/#1f8a8a/g,'#d6463a').replace(/#e86a33/g,'#f2c230')+jerry(330,830,1.3,'#f2c230',clamp(t/3)*.8)+arrow(t,'DOWNSTREAM'),{zoom:[1.0,1.06]}],
 ['same',(t)=>{let s=riverBase(P.day,t);s+=`<g opacity=".9">`+cow(90,720,.8,t)+washer(270,760,.8,t,'#7a4aa0')+`</g>`+jerry(450,820,1,'#f2c230',.7);return s},{zoom:[1.08,1.0]}],
 ['tap',(t)=>riverBase(P.sunset,t)+jerry(270,830,2,'#f2c230',.8),{zoom:[1.0,1.06]}],
 ['end',(t)=>riverBase(P.sunset,t),{zoom:[1.05,1.1]}],
];
