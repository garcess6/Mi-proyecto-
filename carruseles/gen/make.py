# python3 make.py <spec.json> <outdir>  -> slides.html, slide-N.jpg, resumen.jpg
import json,sys,os,subprocess,glob,html
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
CSS=open(os.path.join(os.path.dirname(__file__),'style.css')).read()
def top(l): return f'<div class="top"><span>{l}</span><span>@aquacoreglobal</span></div>'
def src(s): return f'<div class="src">Source: {s}</div>' if s else ''
S=[]
for s in spec['slides']:
    t=s['t']
    if t=='cover':
        S.append(f'<div class="s">{top(s["label"])}{"<div class=pill>"+s["pill"]+"</div>" if s.get("pill") else ""}<div class="big" style="{s.get("style","")}">{s["title"]}</div><div class="sub">{s.get("sub","")}</div><div class="swipe">Swipe →</div></div>')
    elif t=='myth':
        S.append(f'<div class="s">{top(s["label"])}<div class="card myth"><div class="lab">❌ MYTH</div><p>{s["myth"]}</p></div><div class="card fact"><div class="lab">✅ FACT</div><p>{s["fact"]}</p></div>{src(s.get("src"))}</div>')
    elif t=='list':
        rows=''.join(f'<div class="row"><div class="k">{k}</div><p>{a}{"<small>"+b+"</small>" if b else ""}</p></div>' for k,a,b in s['rows'])
        S.append(f'<div class="s">{top(s["label"])}{"<div class=h2>"+s["h"]+"</div>" if s.get("h") else ""}<div class="list">{rows}</div>{src(s.get("src"))}</div>')
    elif t=='rate':
        S.append(f'<div class="s">{top(s["label"])}<div class="item">{s["item"]}</div><div class="score" style="color:{"#1fd3ff" if s["n"]>=6 else "#ff6b6b"}">{s["n"]}<span>/10</span></div><div class="why">{s["why"]}</div>{src(s.get("src"))}</div>')
    elif t=='stat':
        S.append(f'<div class="s">{top(s["label"])}<div class="huge">{s["big"]}</div><div class="mid">{s["text"]}</div><div class="sub">{s.get("sub","")}</div>{src(s.get("src"))}</div>')
    elif t=='table':
        hd=''.join(f'<th>{c}</th>' for c in s['cols']); bd=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in s['rows'])
        S.append(f'<div class="s">{top(s["label"])}<div class="h2">{s["h"]}</div><table><tr>{hd}</tr>{bd}</table>{src(s.get("src"))}</div>')
    elif t=='text':
        S.append(f'<div class="s">{top(s["label"])}<div class="mid" style="margin-top:260px">{s["text"]}</div>{src(s.get("src"))}</div>')
    elif t=='cta':
        S.append(f'<div class="s">{top(s["label"])}<div class="big" style="margin-top:300px">{s["title"]}</div><div class="sub">{s["sub"]}</div><div class="logo">💧 <i>AQUA</i>CORE</div></div>')
open(f'{out}/slides.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
for f in glob.glob(f'{out}/slide-*.jpg'): os.remove(f)
js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}}}});
await p.goto('file://{os.path.abspath(out)}/slides.html');const s=await p.$$('.s');for(let i=0;i<s.length;i++)await s[i].screenshot({{path:'{out}/slide-'+(i+1)+'.png'}});await b.close();}})()"""
subprocess.run(['node','-e',js],check=True)
from PIL import Image
fs=sorted(glob.glob(f'{out}/slide-*.png'),key=lambda x:int(x.split('-')[-1][:-4]));im=[Image.open(f).convert('RGB') for f in fs]
g=Image.new('RGB',(len(im)*370+10,470),'white')
for i,x in enumerate(im): g.paste(x.resize((360,450)),(10+i*370,10))
g.save(f'{out}/resumen.jpg',quality=88)
for f,x in zip(fs,im): x.save(f[:-4]+'.jpg',quality=92); os.remove(f)
open(f'{out}/caption.txt','w').write(spec['caption'])
print(out,len(im))
