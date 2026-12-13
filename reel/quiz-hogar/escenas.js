const sunI2=(t)=>{let r='';for(let i=0;i<12;i++)r+=`<path d="M0 -95 V-125" stroke="#f2a93b" stroke-width="10" stroke-linecap="round" transform="rotate(${i*30+t*15})"/>`;return `<g transform="translate(270,420)">${r}<circle r="80" fill="#ffd76a" stroke="${O}" stroke-width="${SW}"/></g>`};
const chem=(t)=>`<g transform="translate(270,500)">${testTube(0,0,1.3)}</g>`;
window.SCHED=[
 ['hook',(t)=>quizScene(t,(t)=>'',["10 seconds", "1 minute", "10 minutes"],'q',-1),{zoom:[1.0,1.04]}],
 ['q1',(t)=>quizScene(t,(t)=>potFire(270,520,1.6,t),["10 seconds", "1 minute", "10 minutes"],'q',-1),{zoom:[1.0,1.03]}],
 ['c1',(t)=>quizScene(t,(t)=>potFire(270,520,1.6,t),["10 seconds", "1 minute", "10 minutes"],'c',-1),{zoom:[1.0,1.05]}],
 ['a1',(t)=>quizScene(t,(t)=>potFire(270,520,1.6,t),["10 seconds", "1 minute", "10 minutes"],'a',1),{zoom:[1.03,1.0]}],
 ['q2',(t)=>quizScene(t,(t)=>bucket(270,560,1.8),["1 minute", "5 minutes", "30 minutes"],'q',-1),{zoom:[1.0,1.03]}],
 ['c2',(t)=>quizScene(t,(t)=>bucket(270,560,1.8),["1 minute", "5 minutes", "30 minutes"],'c',-1),{zoom:[1.0,1.05]}],
 ['a2',(t)=>quizScene(t,(t)=>bucket(270,560,1.8),["1 minute", "5 minutes", "30 minutes"],'a',2),{zoom:[1.03,1.0]}],
 ['q3',(t)=>quizScene(t,sunI2,["30 minutes", "2 hours", "6 hours"],'q',-1),{zoom:[1.0,1.03]}],
 ['c3',(t)=>quizScene(t,sunI2,["30 minutes", "2 hours", "6 hours"],'c',-1),{zoom:[1.0,1.05]}],
 ['a3',(t)=>quizScene(t,sunI2,["30 minutes", "2 hours", "6 hours"],'a',2),{zoom:[1.03,1.0]}],
 ['q4',(t)=>quizScene(t,chem,["Bacteria", "Viruses", "Chemicals"],'q',-1),{zoom:[1.0,1.03]}],
 ['c4',(t)=>quizScene(t,chem,["Bacteria", "Viruses", "Chemicals"],'c',-1),{zoom:[1.0,1.05]}],
 ['a4',(t)=>quizScene(t,chem,["Bacteria", "Viruses", "Chemicals"],'a',2),{zoom:[1.03,1.0]}],
 ['score',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+scoreboard(t,'?','4','YOUR SCORE','OUT OF').replace('translate(270,300)','translate(270,520)'),{zoom:[1.0,1.05]}],
 ['end',(t)=>quizScene(t,(t)=>'',["10 seconds", "1 minute", "10 minutes"],'q',-1),{zoom:[1.05,1.1]}],
];
