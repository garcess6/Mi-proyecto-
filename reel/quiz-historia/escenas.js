const fit=(f,s=.62)=>(t)=>`<g transform="translate(270,380) scale(${s}) translate(-270,-560)">${f(t)}</g>`;
const pumpH=(t)=>`<g transform="translate(270,600)"><rect x="-30" y="-200" width="60" height="260" rx="10" fill="#3a3a4a" stroke="${O}" stroke-width="5"/><path d="M30 -120 H80 V-90" stroke="${O}" stroke-width="16" fill="none"/><path d="M-30 -170 L${-150} ${-210+Math.sin(t*4)*20}" stroke="${O}" stroke-width="14" stroke-linecap="round"/><rect x="-80" y="60" width="160" height="30" fill="#9a8a72" stroke="${O}" stroke-width="4"/><text y="-230" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="30" fill="${O}">BROAD ST.</text></g>`;
const chlorI=(t)=>`<g transform="translate(270,560)">${testTube(0,0,1.4)}</g><text x="270" y="400" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#3f8a4a" stroke="${O}" stroke-width="2" paint-order="stroke">Cl</text>`;
const unI=(t)=>globe(270,540,150,t);
const calI=(t)=>`<g transform="translate(270,560) rotate(${Math.sin(t*2)*3})"><rect x="-130" y="-140" width="260" height="260" rx="18" fill="#fff" stroke="${O}" stroke-width="5"/><rect x="-130" y="-140" width="260" height="70" rx="18" fill="#e5484d" stroke="${O}" stroke-width="5"/><text y="-90" text-anchor="middle" font-family="Helvetica" font-weight="900" font-size="34" fill="#fff">?</text><path d="M-10 -20 Q-40 30 0 70 Q40 30 10 -20 L0 -50 Z" fill="#5aa0e0" stroke="${O}" stroke-width="4"/></g>`;
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["1754", "1854", "1954"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,fit(pumpH),["1754", "1854", "1954"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,fit(pumpH),["1754", "1854", "1954"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,fit(pumpH),["1754", "1854", "1954"],'a',1),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,fit(chlorI),["1808", "1908", "1968"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,fit(chlorI),["1808", "1908", "1968"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,fit(chlorI),["1808", "1908", "1968"],'a',1),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,fit(unI),["1948", "1990", "2010"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,fit(unI),["1948", "1990", "2010"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,fit(unI),["1948", "1990", "2010"],'a',2),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,fit(calI),["Jan 1", "Mar 22", "Oct 10"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,fit(calI),["Jan 1", "Mar 22", "Oct 10"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,fit(calI),["Jan 1", "Mar 22", "Oct 10"],'a',1),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["1754", "1854", "1954"],'q',-1),{zoom:[1.05,1.1]}],
];
