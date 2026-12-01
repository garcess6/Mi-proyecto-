// Escenas de 'Un día de Amina'
// ---------- scenes ----------
window.SCHED=[
 ['hook',  (t)=>village(P.day,t,{sun:[440,150,36],walkers:1}), {zoom:[1.0,1.08]}],
 ['amina', (t)=>village(P.day,t,{sun:[440,150,36]})+aminaFront(270,860,2.2,t), {zoom:[1.05,1.1]}],
 ['you',   (t)=>bedroom(t), {zoom:[1.0,1.06]}],
 ['t0500', (t)=>village(P.dawn,t)+aminaSide(150+t*24,880,1.6,t,'empty'), {zoom:[1.0,1.06]}],
 ['path',  (t)=>pathSceneBase(P.dawn,t,null)+baobab(110,600,1.2,P.dawn)+goat(520-t*70,760,1.1,t)+aminaSide(240,800,1.7,t,'empty')+counterBox(320,250,'STEPS',Math.round(6200*ease(clamp(t/3.5))).toLocaleString('en-US')), {zoom:[1.0,1.04]}],
 ['t0630', (t)=>riverScene(P.day,t), {zoom:[1.0,1.06]}],
 ['clear', (t)=>closeWater(P.day,t), {zoom:[1.0,1.05]}],
 ['lift',  (t)=>liftScene(t), {zoom:[1.0,1.05]}],
 ['suitcase',(t)=>suitcaseScene(t), {zoom:[1.0,1.04]}],
 ['t0800', (t)=>heatPath(P.day,t), {zoom:[1.02,1.0]}],
 ['t0830', (t)=>schoolScene(P.day,t), {zoom:[1.0,1.07]}],
 ['t1700', (t)=>sunsetScene(P.sunset,t), {zoom:[1.0,1.05]}],
 ['tally', (t)=>tallyScene(t), {zoom:[1.0,1.04]}],
 ['dream', (t)=>dreamScene(P.sunset,t), {zoom:[1.0,1.06]}],
 ['end',   (t)=>village(P.dawn,t+20), {zoom:[1.05,1.12]}],
];
