window.SCHED=[
 ['hook',(t)=>village(P.day,t,{sun:[440,150,36]})+aminaFront(270,860,2.2,t),{zoom:[1.0,1.06]}],
 ['point',(t)=>village(P.day,t,{sun:[440,150,36]})+waterPoint(300,860,1.5,t)+aminaSide(150,900,1.4,t*.3,'none',0),{zoom:[1.0,1.06]}],
 ['minutes',(t)=>village(P.day,t,{sun:[440,150,36]})+aminaSide(120+t*50,900,1.5,t,'head')+counterBox(320,250,'WALK',`${Math.max(5,Math.round(120-115*ease(clamp(t/1.8))))} min`),{zoom:[1.0,1.05]}],
 ['class',(t)=>classroomFull(t),{zoom:[1.0,1.06]}],
 ['progress',(t)=>bigNumber(t,961,'gained safe drinking water since 2015','#7fd3ff'),{zoom:[1.0,1.04]}],
 ['still',(t)=>peopleGrid(t,[1,6,11,12,18]),{zoom:[1.0,1.03]}],
 ['end',(t)=>village(P.sunset,t,{sun:[270,600,60]})+waterPoint(300,860,1.4,t),{zoom:[1.05,1.12]}],
];
