function outside(p,t){return sky(p,[450,150,36])+`<path d="M0 640 Q270 610 540 640 L540 960 L0 960 Z" fill="${p.ground}" stroke="${O}" stroke-width="${SW}"/>`+hut(420,700,1.6,p)+acacia(60,660,1,p)}
window.SCHED=[
 ['hook',(t)=>outside(P.day,t)+grandma(270,900,1.9,t),{zoom:[1.0,1.06]}],
 ['awa',(t)=>outside(P.day,t)+potFire(300,830,1.4,t)+grandma(120,930,1.5,t),{zoom:[1.0,1.06]}],
 ['right',(t)=>outside(P.day,t)+potFire(270,830,1.6,t),{zoom:[1.04,1.1]}],
 ['germs',(t)=>`<rect width="540" height="960" fill="#dfeef2"/>`+magnifier(270,470,180,Math.max(0,1.4-t*0.6),18)+(t>1.2?`<text x="270" y="760" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="42" fill="#3f8a4a" stroke="${O}" stroke-width="2" paint-order="stroke">✓ GERMS KILLED</text>`:''),{zoom:[1.0,1.04]}],
 ['mud',(t)=>outside(P.day,t)+potFire(270,830,1.6,t,'#9c7a4a',0)+`<g transform="translate(400,420)"><circle r="70" fill="#f4ead6" stroke="${O}" stroke-width="4"/><text y="14" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="38" fill="#e5484d">MUD</text></g><g transform="translate(150,380)"><circle r="86" fill="#f4ead6" stroke="${O}" stroke-width="4"/><text y="12" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="23" fill="#e5484d">CHEMICALS</text></g>`,{zoom:[1.0,1.05]}],
 ['fuel',(t)=>pathSceneBase(P.day,t)+walker(250,800,1.8,t,'#d6463a','#f2c230','none')+`<g transform="translate(254,${800-1.8*150})"><rect x="-70" y="-14" width="140" height="22" rx="6" fill="#8a5a34" stroke="${O}" stroke-width="2.5"/><rect x="-60" y="-30" width="120" height="18" rx="6" fill="#a8783c" stroke="${O}" stroke-width="2.5"/></g>`,{zoom:[1.0,1.04]}],
 ['end',(t)=>outside(P.sunset,t)+potFire(270,830,1.4,t),{zoom:[1.05,1.1]}],
];
