const fit=(f,s=.62)=>(t)=>`<g transform="translate(270,380) scale(${s}) translate(-270,-560)">${f(t)}</g>`;
const riverI=(t)=>`<path d="M120 300 Q300 360 220 460 T300 640 T260 780" fill="none" stroke="${O}" stroke-width="40" stroke-linecap="round"/><path d="M120 300 Q300 360 220 460 T300 640 T260 780" fill="none" stroke="#5aa0e0" stroke-width="32" stroke-linecap="round" stroke-dasharray="40 14" stroke-dashoffset="${-t*60}"/>`+acacia(400,520,1,P.day)+acacia(110,700,.8,P.day);
const lakeI=(t)=>`<ellipse cx="270" cy="540" rx="190" ry="150" fill="#5aa0e0" stroke="${O}" stroke-width="5"/>${[0,1,2].map(i=>`<path d="M${180+i*60} ${500+i*30+Math.sin(t*3+i)*6} q15 -10 30 0 t30 0" stroke="#bfe6ff" stroke-width="5" fill="none" stroke-linecap="round"/>`).join('')}<g transform="translate(${220+Math.sin(t)*30},470)"><path d="M-40 0 H40 L28 22 H-28 Z" fill="#8f5a33" stroke="${O}" stroke-width="3"/><path d="M0 0 V-50 L30 -6 Z" fill="#fff" stroke="${O}" stroke-width="3"/></g>`;
const carryI=(t)=>walker(270,760,2.0,t,'#7a4aa0','#f2c230','head');
const pumpI=(t)=>waterPoint(270,640,1.8,t);
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["Congo", "Niger", "Nile"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,fit(riverI),["Congo", "Niger", "Nile"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,fit(riverI),["Congo", "Niger", "Nile"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,fit(riverI),["Congo", "Niger", "Nile"],'a',2),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,fit(lakeI),["Tanganyika", "Victoria", "Chad"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,fit(lakeI),["Tanganyika", "Victoria", "Chad"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,fit(lakeI),["Tanganyika", "Victoria", "Chad"],'a',1),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,fit(carryI),["Men", "Women & girls", "Nobody"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,fit(carryI),["Men", "Women & girls", "Nobody"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,fit(carryI),["Men", "Women & girls", "Nobody"],'a',1),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,fit(pumpI),["1 in 100", "1 in 4", "All of them"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,fit(pumpI),["1 in 100", "1 in 4", "All of them"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,fit(pumpI),["1 in 100", "1 in 4", "All of them"],'a',1),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["Congo", "Niger", "Nile"],'q',-1),{zoom:[1.05,1.1]}],
];
