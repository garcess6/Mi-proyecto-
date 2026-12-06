const nurse=(x,y,s,t)=>headBody(x,y,s,'#5a3420','#ffffff','#2b2118',{t}).replace('</g>',`<path d="M-14 -96 h28 v-8 h-28 Z" fill="#fff" stroke="${O}" stroke-width="2"/><path d="M-3 -102 h6 M0 -105 v6" stroke="#e5484d" stroke-width="2"/></g>`);
window.SCHED=[
 ['hook',(t)=>clinic(t,1)+dryTap(420,420,1.4,t),{zoom:[1.0,1.06]}],
 ['meet',(t)=>clinic(t,0)+nurse(270,900,2,t),{zoom:[1.04,1.1]}],
 ['night',(t)=>clinic(t,1)+headBody(200,660,1.0,'#6b3e26','#d6463a','#e86a33',{t,sad:1})+nurse(440,900,1.5,t),{zoom:[1.0,1.06]}],
 ['tap',(t)=>clinic(t,1)+dryTap(300,420,2.4,t)+(t>.8?`<text x="300" y="700" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="54" fill="#e5484d" stroke="${O}" stroke-width="2" paint-order="stroke">NOTHING.</text>`:''),{zoom:[1.0,1.08]}],
 ['bucket',(t)=>clinic(t,1)+bucket(420,860,2)+nurse(170,920,1.4,t),{zoom:[1.0,1.05]}],
 ['boil',(t)=>clinic(t,1)+potFire(270,860,1.5,t)+nurse(450,940,1.2,t),{zoom:[1.0,1.06]}],
 ['born',(t)=>clinic(t,1)+baby(270,560,2.2,t)+nurse(440,920,1.4,t)+`<circle cx="270" cy="560" r="${130+6*Math.sin(t*3)}" fill="#ffd76a" opacity=".18"/>`,{zoom:[1.0,1.06]}],
 ['fact',(t)=>`<rect width="540" height="960" fill="#2a2440"/><g opacity="${ease(clamp(t/.6))}"><text x="270" y="600" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="170" fill="#7fd3ff" stroke="#3b2a1a" stroke-width="5" paint-order="stroke">1.1</text><text x="270" y="670" text-anchor="middle" font-family="Georgia" font-weight="900" font-size="48" fill="#7fd3ff" letter-spacing="6">BILLION</text><text x="270" y="730" text-anchor="middle" font-family="Helvetica" font-weight="800" font-size="22" fill="#f4ead6">people · health facilities without basic water</text></g>`,{zoom:[1.0,1.03]}],
 ['imagine',(t)=>clinic(t,0)+bucket(420,860,2)+baby(200,640,1.6,t),{zoom:[1.04,1.1]}],
 ['end',(t)=>clinic(t,0)+nurse(270,900,2,t),{zoom:[1.05,1.1]}],
];