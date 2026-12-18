# Edit list for the "Drink it / Don't drink it" Q&A video: cuts on the voice, question/verdict timing per item.
import json, sys, re, subprocess, numpy as np
tr=json.load(open(sys.argv[1])); RAW=sys.argv[2]; CL=json.load(open(sys.argv[3]))
def voiced(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
    r=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); return r>np.percentile(r,95)-22
def refine(W,v):
    out=[]
    for w in W:
        a,b=int(w['s']*100),int(w['e']*100); idx=np.where(v[a:b])[0]
        if b-a>45 and len(idx): w=dict(w,s=round((a+idx[0])/100,2),e=round((a+idx[-1])/100+0.04,2))
        out.append(w)
    return out
GAP_MAX=0.3; PAD_IN=0.05; PAD_OUT=0.15; KEEP_GAP=0.08
segs=[];caps=[];events=[];T=0.0
for ci,c in enumerate(CL):
    f=c['file']; W=[w for w in refine(tr[f]['words'],voiced(f'{RAW}/{f}')) if w['s']>=c.get('from',-1) and not any(a<=w['s']<b for a,b in c.get('drop',[]))]
    fx=c.get('fix',{}); W=[dict(w,w=' '+fx.get(w['w'].strip(),w['w'].strip())) for w in W]
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]): (runs[-1].append(b) if b['s']-a['e']<=GAP_MAX else runs.append([b]))
    t0=T
    for ri,r in enumerate(runs):
        i0=max(0,r[0]['s']-(PAD_IN if ri==0 else KEEP_GAP)); i1=r[-1]['e']+(PAD_OUT+c.get('tail',0) if ri==len(runs)-1 else KEEP_GAP)
        i1=i0+round((i1-i0)*30)/30
        segs.append({'file':f,'in':round(i0,3),'out':round(i1,3),'zoom':1.0 if (ci+ri)%2==0 else 1.12,'T':round(T,3)})
        for w in r: caps.append({'w':w['w'].strip(),'s':round(T+w['s']-i0,3),'e':round(T+w['e']-i0,3),'clip':ci})
        T+=i1-i0
    cw=[x for x in caps if x['clip']==ci]
    if c['role']=='hook': events.append({'type':'hook','s':t0,'e':T})
    if c['role']=='cta': events.append({'type':'cta','s':t0,'e':T})
    if c['role']=='item':
        qi=next((i for i,x in enumerate(cw) if x['w'].endswith('?')),None)
        if qi is None: qi=next(i for i,x in enumerate(cw) if re.sub(r'[^a-z]','',x['w'].lower()) in ('drink','dont'))-1; cw[qi]['w']+='?'
        for x in cw[:qi+1]: x['q']=True
        events.append({'type':'item','v':c['v'],'label':c['label'],'icon':c['icon'],'badge':c.get('badge'),
                       's':round(cw[0]['s'],3),'verdict':round(cw[qi+1]['s'],3),'fly':round(T-0.5,3),'e':round(T,3)})
json.dump({'total':round(T,3),'segs':segs,'events':events,'caps':caps},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2)); [print(e['type'],e.get('label',''),e['s'],e.get('verdict'),e.get('fly')) for e in events]
