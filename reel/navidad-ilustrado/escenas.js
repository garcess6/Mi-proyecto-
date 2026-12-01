// Escenas de 'Dos mesas de Navidad'
function splitHook(t){
 let top=`<rect width="540" height="480" fill="#25365f"/>`;
 for(let i=0;i<26;i++){top+=`<circle cx="${(i*83)%540}" cy="${(i*41+t*35)%480}" r="2.4" fill="#fff"/>`}
 top+=`<rect x="70" y="140" width="400" height="340" fill="#b5653a" stroke="${O}" stroke-width="${SW}"/><path d="M50 150 L270 60 L490 150 Z" fill="#5b3a2a" stroke="${O}" stroke-width="${SW}"/>
  <rect x="140" y="220" width="260" height="180" fill="#ffcf73" stroke="${O}" stroke-width="${SW}"/>${xmasTree(200,395,.7,t)}
  ${headBody(300,400,1,'#f0c8a0','#c4363a','#6b4a2f',{t})}${headBody(360,400,.9,'#e2b38c','#2f6f9f','#2b2118',{t})}
  <path d="M270 220 V400 M140 310 H400" stroke="${O}" stroke-width="6"/><path d="M270 220 V400 M140 310 H400" stroke="#f4ead6" stroke-width="3"/>`;
 let bot=`<g transform="translate(0,0)">${sky(P.dawn)}</g>`;
 bot+=`<rect y="480" width="540" height="480" fill="${P.dawn.sky1}"/>`;
 for(let i=0;i<20;i++){bot+=`<circle cx="${(i*97)%540}" cy="${500+(i*31)%200}" r="1.4" fill="#fff" opacity=".8"/>`}
 bot+=`<path d="M0 760 Q270 730 540 760 L540 960 L0 960 Z" fill="${P.dawn.ground}" stroke="${O}" stroke-width="${SW}"/>`+hut(130,800,1.4,P.dawn)+acacia(470,770,.9,P.dawn)+fire(300,880,1.1,t)
  +headBody(230,920,.8,'#6b3e26','#1f8a8a','#e86a33',{t,sad:1})+headBody(380,925,.8,'#5a3420','#d6463a',null,{t,sad:1})+clayJar(470,930,1);
 return `<g transform="translate(0,-90)">${top}</g><g transform="translate(0,20)">${bot.replace(sky(P.dawn),'')}</g><rect x="0" y="390" width="540" height="170" fill="#f4ead6" stroke="${O}" stroke-width="${SW}"/>`}
function lyon(t){return room()+winSnow(320,90,170,170,t)+xmasTree(80,610,.85,t)
 +headBody(150,640,1.05,'#f0c8a0','#c4363a','#d8a04a',{t})+headBody(250,628,1.0,'#e2b38c','#2f6f9f','#5a3a2a',{t})
 +headBody(345,628,.95,'#f0c8a0','#3f8a4a','#2b2118',{t})+headBody(440,640,1.05,'#e8b896','#f2c230','#7a4a2c',{t})+dinnerTable(t)}
function chad(t){let s=sky(P.dawn)+`<path d="M0 640 Q270 610 540 640 L540 960 L0 960 Z" fill="${P.dawn.ground}" stroke="${O}" stroke-width="${SW}"/>`;
 s+=hut(410,720,1.6,P.dawn)+acacia(70,660,1,P.dawn)+fire(270,850,1.4,t);
 s+=headBody(140,880,1.0,'#6b3e26','#1f8a8a','#e86a33',{t,sad:1})+headBody(400,890,1.0,'#5a3420','#7a4aa0',null,{t,sad:1})+headBody(200,940,.7,'#6b3e26','#f2c230',null,{t})+headBody(330,945,.7,'#5a3420','#d6463a',null,{t});
 s+=clayJar(480,930,1.1)+jerry(60,930,1.3,'#f2c230',.7);
 // warm firelight glow
 return s+`<circle cx="270" cy="830" r="${200+8*Math.sin(t*7)}" fill="#ffb03a" opacity=".12"/>`}
window.SCHED=[
 ['hook',(t)=>splitHook(t),{zoom:[1.0,1.05]}],
 ['lyon',(t)=>lyon(t),{zoom:[1.0,1.04]}],
 ['debate',(t)=>lyon(t)+`<g transform="translate(270,470)"><text x="-90" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="46" fill="#7a1f2b" stroke="${O}" stroke-width="1.5" opacity="${(Math.floor(t*2)%2)?1:.25}">RED?</text><text x="90" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="46" fill="#c9b23a" stroke="${O}" stroke-width="1.5" opacity="${(Math.floor(t*2)%2)?.25:1}">WHITE?</text></g>`,{zoom:[1.04,1.1]}],
 ['tap',(t)=>tapScene(t),{zoom:[1.0,1.05]}],
 ['taps',(t)=>tapScene(t+3)+counterBox(170,700,'TAPS TODAY',Math.round(18*ease(clamp(t/2.5)))+'+'),{zoom:[1.0,1.04]}],
 ['chad',(t)=>chad(t),{zoom:[1.0,1.05]}],
 ['hole',(t)=>dryHole(t),{zoom:[1.0,1.06]}],
 ['question',(t)=>cupMurky(t),{zoom:[1.0,1.05]}],
 ['same',(t)=>splitHook(t+5),{zoom:[1.06,1.0]}],
 ['stat',(t)=>peopleGrid(t,[1,6,11,12,18]),{zoom:[1.0,1.03]}],
 ['end',(t)=>village(P.dawn,t+20),{zoom:[1.05,1.12]}],
];