# Builds the edit decision list (segments, zooms, events, captions) from word-level transcripts.
import json, sys, re, subprocess, numpy as np
def voiced(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
    r=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); return r>np.percentile(r,95)-22
def refine(W,v):
    # whisper stretches words over silences; snap each word to where the voice actually is
    out=[]
    for w in W:
        a,b=int(w['s']*100),int(w['e']*100); idx=np.where(v[a:b])[0]
        if b-a>45 and len(idx): w=dict(w,s=round((a+idx[0])/100,2),e=round((a+idx[-1])/100+0.04,2))
        out.append(w)
    return out
tr=json.load(open(sys.argv[1])); RAW=sys.argv[2]
CLIPS=[(c['file'],c['role'],c.get('data'),c) for c in json.load(open(sys.argv[3]))]
norm=lambda w: re.sub(r'[^a-z0-9%]','',w.lower())
GAP_MAX=0.3; PAD_IN=0.05; PAD_OUT=0.15; KEEP_GAP=0.08
segs=[]; events=[]; caps=[]; T=0.0
for ci,(f,role,d,cfg) in enumerate(CLIPS):
    if role=='insert':   # graphic-only beat over silent footage
        z=1.14; dd=round((cfg['out']-cfg['in'])*30)/30
        segs.append({'file':f,'in':cfg['in'],'out':round(cfg['in']+dd,3),'zoom':z,'T':round(T,3)})
        events.append({'type':'country',**d,'insert':True,'show':round(T+0.15,3),'slot':round(T+dd-0.75,3)}); T+=dd; continue
    W=[w for w in refine(tr[f]['words'],voiced(f'{RAW}/{f}')) if not any(a<=w['s']<b for a,b in cfg.get('drop',[])) and w['s']>=cfg.get('from',-1)]
    if f=='IMG_3208.mov' and 'drop' not in cfg:   # drop the repeated trailing "Number one."
        idx=max(i for i,w in enumerate(W) if norm(w['w'])=='water'); W=W[:idx+1]
    if f=='IMG_3209.mov' and 'drop' not in cfg:   # drop trailing stray word after "travel"
        idx=max(i for i,w in enumerate(W) if norm(w['w']).startswith('travel')); W=W[:idx+1]
    # split into speech runs at long pauses
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]):
        (runs[-1].append(b) if b['s']-a['e']<=GAP_MAX else runs.append([b]))
    clip_start_T=T
    for ri,r in enumerate(runs):
        i0=max(0,r[0]['s']-(PAD_IN if ri==0 else KEEP_GAP)); i1=r[-1]['e']+((PAD_OUT+cfg.get('tail',0)) if ri==len(runs)-1 else KEEP_GAP)
        i1=i0+round((i1-i0)*30)/30
        zoom=1.0 if (ci+ri)%2==0 else 1.14
        segs.append({'file':f,'in':round(i0,3),'out':round(i1,3),'zoom':zoom,'T':round(T,3)})
        for w in r: caps.append({'w':w['w'].strip(),'s':round(T+w['s']-i0,3),'e':round(T+w['e']-i0,3),'clip':ci})
        T+=i1-i0
    cw=[c for c in caps if c['clip']==ci]
    if role=='hook':
        rk=[c for c in cw if norm(c['w']).startswith('rank')]
        events.append({'type':'hook','s':clip_start_T,'rank':rk[0]['s'] if rk else T-1})
    if role=='country':
        names={'usa':['usa','us','america'],'switzerland':['switzerland']}.get(d['key'],[d['key']])
        nm=[c for c in cw if norm(c['w']) in names]; tshow=nm[0]['s'] if nm else clip_start_T+0.1
        nums=[i for i,c in enumerate(cw) if norm(c['w'])=='number']
        tslot=(cw[nums[-1]+1]['e'] if nums and nums[-1]+1<len(cw) else T-0.3)
        if d.get('final'): tslot=max(T-0.6,tshow+1.5)
        events.append({'type':'country',**d,'show':round(tshow,3),'slot':round(tslot,3)})
    if role=='cta': events.append({'type':'cta','s':clip_start_T,'e':T}); ctaLine=cfg.get('line')
json.dump({'ctaLine':globals().get('ctaLine'),'total':round(T+0.6,3),'segs':segs,'events':events,'caps':caps},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'segs',len(segs)); [print(e) for e in events]
