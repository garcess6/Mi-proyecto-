# Safari edit list. usage: build.py <raw_dir> <transcripts.json>
# Takes in order; the hook keeps the glass gesture before the first word; inner pauses cut CapCut-style.
import json, sys, re, subprocess, numpy as np
from tighten import tighten, mapper
RAW=sys.argv[1]; tr=json.load(open(sys.argv[2])); TD=json.load(open(sys.argv[3]+'/dur.json')); tts=[]
def voiced(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
    r=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); return r>np.percentile(r,95)-22
CL=[ # file, from(s), to(s), role, data
 ('IMG_3556.mov',2.1,12.9,'hook',None),
 ('IMG_3561.mov',0.0,11.4,'country',dict(tts='southafrica',name='South Africa',em='🇿🇦',v='careful',sub='Cities: usually OK · Rural: bottled')),
 ('IMG_3563.mov',5.0,14.8,'country',dict(tts='tanzania',name='Tanzania',em='🇹🇿',v='dont',sub='Sealed bottles only · No ice')),
 ('IMG_3564.mov',0.0,7.7,'country',dict(tts='kenya',name='Kenya',em='🇰🇪',v='dont',sub='Brush your teeth with bottled water')),
 ('IMG_3568.mov',0.5,12.45,'country',dict(tts='india',name='India',em='🇮🇳',v='dont',sub='Bottled, boiled or filtered · No ice')),
 ('IMG_3566.mov',1.75,9.95,'country',dict(name='Botswana',em='🇧🇼',v='safe',sub='Long drives: carry your own')),
 ('IMG_3571.mov',1.1,6.1,'close',None)]
FIX={'CO':'Sealed','top':'tap','Most':'Most'}
segs=[];caps=[];events=[];T=0.0
for ci,(f,a,b,role,d) in enumerate(CL):
    v=voiced(f'{RAW}/{f}'); W=[w for w in tr[f]['words'] if a-0.05<=w['s']<b]
    t0=T; w0=W[0]['s']-0.05
    if role=='hook': spans=[(a,w0,0)]+tighten(v,w0,b)[0:]; spans=[(round(a,3),round(w0,3),0)]+[s for s in tighten(v,w0,b)]
    elif d and d.get('tts'):
        on=next(k/100 for k in range(int(a*100)+30,len(v)) if v[k:k+15].all())-0.06     # real voice onset (Whisper stretches)
        W=[w for w in W if w['e']>on]; pre=TD[d['tts']]+0.4; i0=max(a,on-pre)
        spans=[(round(i0,3),round(on,3),0)]+tighten(v,on,b)
        tts.append({'key':d['tts'],'at':round(T+0.12,3)}); caps.append({'w':d['name']+'?','s':round(T+0.12,3),'e':round(T+0.12+TD[d['tts']],3),'clip':ci,'ai':True})
    else: spans=tighten(v,max(a,w0),b)
    m=mapper(spans,T); zoom=1.0 if ci%2==0 else 1.12
    for si,(s,e,rem) in enumerate(spans):
        if rem>0.6: zoom=2.12-zoom
        dd=round((e-s)*30)/30; segs.append({'file':f,'in':round(s,3),'out':round(s+dd,3),'zoom':zoom,'T':round(T,3)}); T+=dd
    for w in W:
        ww=w['w'].strip(); core=ww.rstrip('.,?!'); ww=FIX.get(core,core)+ww[len(core):]
        if d and d.get('tts') and w['s']<spans[0][1]: w=dict(w,s=spans[0][1])
        caps.append({'w':ww,'s':round(m(w['s']),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':ci})
    cw=[c for c in caps if c['clip']==ci and not c.get('ai')]
    if role=='hook': events.append({'type':'hook','s':0,'speak':cw[0]['s'],'jump':[c for c in cw if c['w'].startswith("Let's")][0]['s'],'e':T})
    if role=='country':
        events.append({'type':'country',**d,'rank':len([e for e in events if e['type']=='country'])+1,'show':round(t0+0.05,3),'slot':round(T-0.55,3),'e':round(T,3),
          'kw':[{'w':c['w'],'s':c['s']} for c in cw]})
    if role=='close': events.append({'type':'close','s':t0,'e':T})
json.dump({'off':0,'total':round(T+1.2,3),'segs':segs,'events':events,'caps':caps,'tts':tts},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2))
for e in events: print({k:v for k,v in e.items() if k!='kw'})
