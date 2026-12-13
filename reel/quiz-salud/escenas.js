const ors=(t)=>`<g transform="translate(270,430) rotate(${Math.sin(t*2)*3})"><rect x="-90" y="-110" width="180" height="220" rx="14" fill="#f6c344" stroke="${O}" stroke-width="5"/><text y="10" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="64" fill="#1d1a16">ORS</text><text y="56" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="20" fill="#1d1a16">salt + sugar</text></g>`;
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["12 hours", "2 weeks", "2 months"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,(t)=>glassABC(270,560,1.6,'?',1,t),["12 hours", "2 weeks", "2 months"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,(t)=>glassABC(270,560,1.6,'?',1,t),["12 hours", "2 weeks", "2 months"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,(t)=>glassABC(270,560,1.6,'?',1,t),["12 hours", "2 weeks", "2 months"],'a',0),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,ors,["Antibiotics", "Surgery", "ORS"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,ors,["Antibiotics", "Surgery", "ORS"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,ors,["Antibiotics", "Surgery", "ORS"],'a',2),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,(t)=>magnifier(270,450,120,t,12),["Mosquitoes", "The air", "Food & water"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,(t)=>magnifier(270,450,120,t,12),["Mosquitoes", "The air", "Food & water"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,(t)=>magnifier(270,450,120,t,12),["Mosquitoes", "The air", "Food & water"],'a',2),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["14", "1,400", "14,000"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["14", "1,400", "14,000"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["14", "1,400", "14,000"],'a',0),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["12 hours", "2 weeks", "2 months"],'q',-1),{zoom:[1.05,1.1]}],
];
