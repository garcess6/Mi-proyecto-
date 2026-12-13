const coffee=(t)=>`<g transform="translate(270,470)"><path d="M-90 -70 H90 L76 80 Q74 100 54 100 H-54 Q-74 100 -76 80 Z" fill="#fff" stroke="${O}" stroke-width="5"/><path d="M90 -40 Q140 -40 140 10 Q140 60 84 60" stroke="${O}" stroke-width="12" fill="none"/><ellipse cx="0" cy="-70" rx="90" ry="16" fill="#6b3e26" stroke="${O}" stroke-width="4"/>${smoke(0,-110,t,4)}</g>`;
const cal=(t)=>`<g transform="translate(270,450)"><rect x="-110" y="-110" width="220" height="220" rx="16" fill="#fff" stroke="${O}" stroke-width="5"/><rect x="-110" y="-110" width="220" height="60" rx="16" fill="#e5484d" stroke="${O}" stroke-width="5"/><text y="60" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="110" fill="#1d1a16">?</text></g>`;
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["30%", "60%", "90%"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,(t)=>walker(270,620,2.0,t,'#2f6f9f','#f2c230','none'),["30%", "60%", "90%"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,(t)=>walker(270,620,2.0,t,'#2f6f9f','#f2c230','none'),["30%", "60%", "90%"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,(t)=>walker(270,620,2.0,t,'#2f6f9f','#f2c230','none'),["30%", "60%", "90%"],'a',1),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,coffee,["1 litre", "14 litres", "140 litres"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,coffee,["1 litre", "14 litres", "140 litres"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,coffee,["1 litre", "14 litres", "140 litres"],'a',2),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["South Asia", "Latin America", "Sub-Saharan Africa"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["South Asia", "Latin America", "Sub-Saharan Africa"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,(t)=>globe(270,450,120,t),["South Asia", "Latin America", "Sub-Saharan Africa"],'a',2),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,cal,["March 22", "June 5", "October 15"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,cal,["March 22", "June 5", "October 15"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,cal,["March 22", "June 5", "October 15"],'a',0),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["30%", "60%", "90%"],'q',-1),{zoom:[1.05,1.1]}],
];
