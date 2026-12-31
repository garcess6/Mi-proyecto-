# «This week in water»: estilo @wealth (foto a sangre + una frase grande en amarillo). 1080x1350.
# usage: python3 make.py <slides.json> <out_dir>
import json, sys, os, base64, subprocess
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.dirname(os.path.abspath(sys.argv[1]))
def b64(p): return 'data:image/%s;base64,'%('png' if p.endswith('png') else 'jpeg')+base64.b64encode(open(p,'rb').read()).decode()
logo=b64(os.path.join(HERE,'..','..','herramientas','logo.png'))
CSS="""@import url('https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;background:#000;font-family:Inter}
.bg{position:absolute;inset:0;background-size:cover;background-position:var(--pos,50% 50%)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 38%,rgba(0,0,0,.72) 62%,rgba(0,0,0,.96) 100%)}
.n{position:absolute;top:44px;right:48px;font:700 26px Inter;color:#fff;background:rgba(0,0,0,.45);padding:8px 18px;border-radius:30px}
.tag{position:absolute;top:44px;left:48px;font:700 30px Inter;color:#000;background:#ffd400;padding:8px 18px;border-radius:30px}
.h{position:absolute;left:44px;right:44px;bottom:150px;font-family:Anton;color:#ffd400;text-transform:uppercase;text-align:center;line-height:1.04;letter-spacing:.5px;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.sub{position:absolute;left:60px;right:60px;bottom:96px;text-align:center;font:500 27px Inter;color:#fff}
.src{position:absolute;left:0;right:0;bottom:40px;text-align:center;font:500 21px Inter;color:rgba(255,255,255,.7)}
.month{position:absolute;left:0;right:0;top:470px;text-align:center;font-family:Anton;font-size:190px;line-height:1;color:#fff;letter-spacing:4px;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.75),0 0 2px rgba(0,0,0,.9)}
.place{position:absolute;left:0;right:0;top:675px;text-align:center;font:700 34px Inter;color:#ffd400;letter-spacing:6px;text-transform:uppercase;text-shadow:0 3px 14px rgba(0,0,0,.9)}
.logo{position:absolute;left:50%;top:330px;width:200px;transform:translateX(-50%);border-radius:40px}"""
html=[]
for i,s in enumerate(S['slides']):
    bg=f"<div class=bg style=\"background-image:url('{b64(os.path.join(BASE,s['img']))}');--pos:{s.get('pos','50% 50%')}\"></div><div class=sh></div>" if s.get('img') else "<div class=bg style='background:radial-gradient(circle at 50% 35%,#0f3a52,#03080b 70%)'></div>"
    extra=f"<img class=logo src='{logo}'>" if s.get('logo') else ''
    html.append(f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{bg}{extra}
{f"<div class=tag>{s['tag']}</div>" if s.get('tag') else ''}{f"<div class=month>{s['month']}</div><div class=place>{s.get('place','')}</div>" if s.get('month') else ''}<div class=n>{i+1}/{len(S['slides'])}</div>
<div class=h style='font-size:{s.get('size',84)}px'>{s['h']}</div>{f"<div class=sub>{s['sub']}</div>" if s.get('sub') else ''}<div class=src>{s.get('src','')}</div></body></html>""")
for i,h in enumerate(html): open(f'{OUT}/s{i+1}.html','w').write(h)
js="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=%d;i++){await p.goto('file://%s/s'+i+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>{const h=document.querySelector('.h').getBoundingClientRect();return h.top<120});if(o)console.log('OVERFLOW s'+i);
await p.screenshot({path:'%s/slide-'+i+'.jpg',type:'jpeg',quality:90});}await b.close();})();"""%(len(html),os.path.abspath(OUT),os.path.abspath(OUT))
open(f'{OUT}/shot.js','w').write(js); subprocess.run(['node',f'{OUT}/shot.js'],check=True)
for i in range(len(html)): os.remove(f'{OUT}/s{i+1}.html')
os.remove(f'{OUT}/shot.js'); print('ok',len(html))
