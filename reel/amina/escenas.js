// Escenas de 'Un día de Amina'
// ---------- scenes ----------
function riverScene(p,t){let s=sky(p,[90,180,34])+cloud(320,110,.8);
 s+=`<path d="M0 470 L540 450 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M0 600 Q270 560 540 610 L540 820 Q270 780 0 830 Z" fill="${p.water}" stroke="${O}" stroke-width="${SW}"/>`;
 for(let i=0;i<7;i++){const x=(i*90+t*30)%600-30;s+=`<path d="M${x} ${650+i%3*50} q12 -6 24 0" stroke="#e6f6fb" stroke-width="3" fill="none" opacity=".8"/>`}
 s+=`<path d="M0 820 Q270 780 540 820 L540 960 L0 960 Z" fill="${p.ground2}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=acacia(60,480,1,p)+acacia(470,470,.8,p)+bush(300,470,1,p);
 s+=aminaKneel(250,830,1.6,t)+jerry(330,830+Math.sin(t*2)*4,1.3,'#f2c230',clamp(t/3)*.8);
 return s}
function closeWater(p,t){let s=`<rect width="540" height="960" fill="#cfe9f2"/>`;
 s+=jerry(270,820,6,'#f2c230',.85);
 const r=150;s+=`<circle cx="270" cy="470" r="${r}" fill="#dff3f8" stroke="${O}" stroke-width="6"/><path d="M370 580 L460 690" stroke="${O}" stroke-width="22" stroke-linecap="round"/><path d="M370 580 L460 690" stroke="#8a5a34" stroke-width="14" stroke-linecap="round"/>`;
 const n=Math.floor(clamp(t/1.2)*14);
 for(let i=0;i<n;i++){const a=i*2.4+t*.6,rr=30+((i*37)%100),x=270+Math.cos(a)*rr,y=470+Math.sin(a)*rr*.9;
   s+=`<g transform="translate(${x},${y}) rotate(${(i*40+t*60)%360})"><ellipse rx="11" ry="6" fill="#7bbf5a" stroke="${O}" stroke-width="2"/><path d="M11 0 q8 -4 12 2" stroke="${O}" stroke-width="1.8" fill="none"/></g>`}
 return s}
function pathScene(p,t){let s=sky(p,[440,160,40])+cloud(60+t*5,120,.8)+cloud(300+t*4,200,.6);
 s+=`<path d="M0 540 Q270 500 540 540 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M0 760 Q270 730 540 770" stroke="${p.path}" stroke-width="70" fill="none"/>`;
 const off=(t*40)%300;
 for(let i=-1;i<3;i++){s+=acacia(600-((i*300+off)%900),560,.9,p)+bush(520-((i*300+off+150)%900),640,1.1,p)}
 s+=aminaSide(250,790,1.9,t,'head');
 return s}
function schoolScene(p,t){let s=sky(p,[90,150,30])+cloud(330,110,.8);
 s+=`<path d="M0 640 L540 640 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<rect x="70" y="390" width="400" height="250" fill="#f1e2c4" stroke="${O}" stroke-width="${SW}"/><path d="M50 400 L270 310 L490 400 Z" fill="#c4563a" stroke="${O}" stroke-width="${SW}" stroke-linejoin="round"/>
 <rect x="215" y="350" width="110" height="34" fill="#f4ead6" stroke="${O}" stroke-width="2"/><text x="270" y="374" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="20" fill="#1d1a16">${C.school||"SCHOOL"}</text>
 <rect x="100" y="430" width="340" height="170" fill="#7cc7ee" stroke="${O}" stroke-width="${SW}"/><path d="M270 430 V600 M100 515 H440" stroke="${O}" stroke-width="${SW}"/>`;
 const seats=[[150,505],[215,505],[325,505],[390,505],[150,590],[215,590],[325,590],[390,590]];
 seats.forEach(([x,y],i)=>{s+=`<rect x="${x-22}" y="${y-10}" width="44" height="10" fill="#a8783c" stroke="${O}" stroke-width="1.8"/>`;
   if(i!==6){s+=`<circle cx="${x}" cy="${y-30}" r="10" fill="${['#6b3e26','#5a3420','#7a4a2c'][i%3]}" stroke="${O}" stroke-width="1.8"/><path d="M${x-12} ${y-10} Q${x} ${y-24} ${x+12} ${y-10}" fill="${['#e9e3d2','#1f8a8a','#d6463a'][i%3]}" stroke="${O}" stroke-width="1.8"/>`}});
 const pulse=.5+.5*Math.sin(t*6);s+=`<circle cx="325" cy="575" r="${30+pulse*4}" fill="none" stroke="#e5484d" stroke-width="5" stroke-dasharray="8 6"/>`;
 s+=bush(40,660,1.4,p)+bush(500,670,1.2,p);
 return s}
function sunsetScene(p,t){let s=sky(p,[270,560-t*14,70]);
 s+=`<path d="M0 600 Q270 570 540 600 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=`<path d="M270 960 Q300 780 330 640" stroke="${p.path}" stroke-width="50" fill="none" stroke-linecap="round"/>`;
 s+=hut(80,700,1.2,p)+hut(460,720,1.3,p)+acacia(30,640,1,p)+acacia(500,630,.9,p);
 s+=aminaSide(300-t*6,860-t*14,1.6-t*.05,t,'empty');
 return s}


// scene schedule by segment id (from timing)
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
