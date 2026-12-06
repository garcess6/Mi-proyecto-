window.SCHED=[
 ['hook',(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+jerry(270,800,6,'#f2c230')+`<circle cx="270" cy="600" r="${250+8*Math.sin(t*3)}" fill="#ffd76a" opacity=".15"/>`,{zoom:[1.0,1.06]}],
 ['market',(t)=>market(P.day,t),{zoom:[1.0,1.05]}],
 ['river',(t)=>riverScene(P.day,t),{zoom:[1.0,1.05]}],
 ['head',(t)=>pathSceneBase(P.day,t)+aminaSide(250,790,1.9,t,'head')+counterBox(320,250,'WEIGHT','20 kg'),{zoom:[1.0,1.04]}],
 ['kitchen',(t)=>outsideK(t),{zoom:[1.0,1.05]}],
 ['who',(t)=>peopleGrid(t,[0,1,2,4,5,6,8,9,10,12,13,14,16,17],'#e86a33'),{zoom:[1.0,1.03]}],
 ['again',(t)=>sunsetScene(P.sunset,t),{zoom:[1.0,1.05]}],
 ['count',(t)=>`<rect width="540" height="960" fill="#2a2440"/>`+[0,1,2,3,4,5,6,7,8].map(i=>jerry(90+(i%3)*180,560+Math.floor(i/3)*130,1.6,'#f2c230')).join(''),{zoom:[1.0,1.03]}],
 ['end',(t)=>`<rect width="540" height="960" fill="#f4ead6"/>`+jerry(270,800,6,'#f2c230'),{zoom:[1.05,1.1]}],
];
function outsideK(t){let s=`<rect width="540" height="960" fill="#c9874f"/><rect y="720" width="540" height="240" fill="#8f5a33" stroke="${O}" stroke-width="${SW}"/>`+jerry(120,800,2.2,'#f2c230',.7);
 const items=[['DRINK',potFire.length?0:0],['COOK',1],['WASH',2]];
 [['DRINK',300],['COOK',440],['WASH',580]].forEach(([l,y],i)=>{const a=clamp((t-i*.7)/.3);s+=`<g opacity="${a}" transform="translate(370,${y})"><rect x="-130" y="-50" width="260" height="100" rx="14" fill="#f4ead6" stroke="${O}" stroke-width="4"/><text y="16" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="46" fill="#1d1a16">${l}</text></g>`});
 return s}