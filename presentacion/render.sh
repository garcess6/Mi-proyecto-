#!/bin/bash
# usage: render.sh <slides_dir> <out.pdf> <prefix>
S=/tmp/claude-0/s/532014116860/scratchpad; cd $S/deck
python3 - "$1" <<'PY'
import json,re,sys
S='/tmp/claude-0/s/532014116860/scratchpad'
d=json.load(open('project/deck.json'));css=open('project/deck.css').read()
m={'6792b8cefcc1f55b84c94b5766bc03e3':'01-hero','d7951fedb0d6fb9d91e458b7967a9ea1':'02-broken-pump','1fde5489e97235e0e0bce7f0e106bf33':'03-tablet-jerrycan','3bac3a3e27224cd7c7310992b7ad1639':'04-field-worker','b5ec0922d2e1b9c2cd9ba01f23649800':'05-clinic','429c8ab6c212e3258d1387ba8c327a50':'06-flood','9717f9120caca19a183707570901f730':'07-product-soft','a445099bf347e5be1424c80aafb739ca':'07-hospital','65ddb08dc2b8f22242d9e7bf6ee694be':'08-aquaculture','4060ba0014849bf1fcc044fbe5331773':'08-agriculture'}
body=''
for i in d['order']:
    h=open(f'{sys.argv[1]}/{i}.html').read()
    for k,v in m.items(): h=h.replace(f'/_blob/{k}',f'{S}/deck-img/{v}.jpg')
    body+=re.sub(r'<aside>.*?</aside>','',h,flags=re.S)
assert '/_blob/' not in body
links=''.join(f'<link rel="stylesheet" href="{f["href"]}">' for f in d['faces'].values())
open('render.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{links}<style>@page{{size:1920px 1080px;margin:0}}html,body{{margin:0}}section{{width:1920px;height:1080px;position:relative;overflow:hidden;break-after:page}}section *{{animation:none!important}}{css}</style></head><body>{body}</body></html>')
PY
OUT="$2" PRE="$3" node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/render.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const r=await p.evaluate(()=>[...document.querySelectorAll('section')].flatMap(s=>{const sb=s.getBoundingClientRect();const f=s.querySelector('.foot');const fb=f?f.getBoundingClientRect().top:1e9;return [...s.querySelectorAll('h1,h2,h3,p,td')].filter(e=>{const b=e.getBoundingClientRect();return b.bottom>sb.bottom-40||(f&&!f.contains(e)&&b.bottom>fb+2)}).map(e=>s.id+': '+e.textContent.slice(0,40))}));console.log('overflow',JSON.stringify(r));
const s=await p.\$\$('section');for(let i=0;i<s.length;i++)await s[i].screenshot({path:process.env.PRE+String(i+1).padStart(2,'0')+'.png'});
await p.pdf({path:process.env.OUT,width:'1920px',height:'1080px',printBackground:true});await b.close();})()"
