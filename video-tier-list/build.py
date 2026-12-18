# Tier-list edit: AI question (voz/qN.mp3) over the take's silent lead-in, then the take's answer with pauses cut.
# python3 build.py <transcripts.json> <raw_dir>  -> edit.json
import json, sys, re, subprocess, numpy as np
tr=json.load(open(sys.argv[1])); RAW=sys.argv[2]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def voiced(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
    r=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); return r>np.percentile(r,95)-22
def refine(W,v):
    out=[]
    for w in W:
        a,b=int(w['s']*100),int(w['e']*100); idx=np.where(v[a:b])[0]
        if b-a>40 and len(idx): w=dict(w,s=round((a+idx[0])/100,2),e=round((a+idx[-1])/100+0.04,2))
        out.append(w)
    return out
# caption fixes for words Whisper misheard (audio is right) or slips we show correctly on screen
FIX={'V':'B','Eight':'A','year':'tier','Sit':'C','here,':'tier,','-tear,':'tier,','burns,':'germs,','bacterias':'bacteria','clean':'clear','-tier':'tier','-tier.':'tier.','-tier,':'tier,'}
ITEMS=[ # file, question, label, emoji, tier, extra
 ('IMG_3301.mov',1,'River','🏞️','F',{}),
 ('IMG_3302.mov',2,'Bottled','🧴','D',{}),
 ('IMG_3303.mov',3,'Well','🕳️','A',{'src':'Broken pumps: Foster et al. 2020 · sub-Saharan Africa'}),
 ('IMG_3304.mov',4,'Filter','🏺','B',{'cut_after':6.05}),
 ('IMG_3307.mov',5,'Chlorine','💊','B',{}),
 ('IMG_3308.mov',6,'Truck','🚚','D',{}),
 ('IMG_3312.mov',7,'Sunlight','☀️','C',{}),
 ('IMG_3313.mov',8,'Boiling','🔥','C',{}),
 ('IMG_3314.mov',9,'AquaCore','💧','S',{'from':3.3,'src':'Lab tests: LANSPEX (Niger) · Centre Pasteur du Cameroun'}),
 ('IMG_3316.mov',None,None,None,None,{}),
]
QTXT=['River water?','Bottled water?','A well?','A water filter?','Chlorine tablets?','Water trucks?','Sunlight?','Boiling?','And chlorine dioxide tablets?']
def onset(v,after=0):
    i=int(after*100)
    while i<len(v)-15:
        if v[i:i+15].mean()>0.8: return i/100
        i+=1
    return after
QSPEED=1.15; CLEAN_TAIL={'IMG_3304.mov':False}
GAP=0.32; segs=[]; caps=[]; events=[]; qs=[]; T=0.0
for k,(f,q,label,em,tier,x) in enumerate(ITEMS):
    W=[w for w in refine(tr[f]['words'],voiced(f'{RAW}/{f}')) if w['s']>=x.get('from',-1) and w['s']<x.get('cut_after',1e9) and w['w'].strip()!='...']
    W=[dict(w,w=FIX.get(w['w'].strip(),w['w'].strip())) for w in W]
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]): (runs[-1].append(b) if b['s']-a['e']<=GAP else runs.append([b]))
    t0=T; v=voiced(f'{RAW}/{f}')
    if q:
        qd=dur(f'voz/q{q}.mp3')/QSPEED; need=qd+0.12
        on=max(onset(v,x.get('from',0)),0.2)-0.04; lead=on-x.get('from',0)
        borrow=0
        if lead<need and k>0 and CLEAN_TAIL.get(ITEMS[k-1][0],True):
            pf=ITEMS[k-1][0]; last=segs[-1]; room=dur(f'{RAW}/{pf}')-0.1-last['out']
            borrow=round(max(0,min(room,need-lead,0.9))*30)/30
            if borrow<0.2: borrow=0
            if borrow>0:
                segs.append({'file':pf,'in':last['out'],'out':round(last['out']+borrow,3),'pad':0,'speed':1,'mute':True,'zoom':last['zoom'],'T':round(T,3)}); T+=borrow
        qs.append({'n':q,'t':round(T-borrow+0.02,3),'d':round(qd,3),'text':QTXT[q-1],'speed':QSPEED})
        rest=need-borrow; sp=max(1,min(2.4,rest/max(lead,0.1)))
        ld=round(min(lead,rest)*30)/30 if sp<=1 else round(lead*30)/30
        segs.append({'file':f,'in':round(max(0,on-ld),3),'out':round(on,3),'pad':0,'speed':round(sp,3),'mute':True,'zoom':1.0 if k%2==0 else 1.12,'T':round(T,3)})
        T+=ld*sp; pad=0; i0=on
    else: pad=0; i0=max(0,runs[0][0]['s']-0.1)
    for ri,r in enumerate(runs):
        s=i0 if ri==0 else r[0]['s']-0.08
        e=r[-1]['e']+(0.35 if ri==len(runs)-1 else 0.08)
        if ri==len(runs)-1 and not q: e=min(dur(f'{RAW}/{f}')-0.05,r[-1]['e']+1.6)
        d=round((e-s)*30)/30
        p=pad if ri==0 else 0
        segs.append({'file':f,'in':round(s,3),'out':round(s+d,3),'pad':round(p,3),'speed':1,'mute':False,'zoom':1.0 if (k+ri)%2==0 else 1.12,'T':round(T,3)})
        for w in r: caps.append({'w':w['w'],'s':round(T+p+w['s']-s,3),'e':round(T+p+w['e']-s,3),'clip':k})
        T+=p+d
    if q:
        cw=[c for c in caps if c['clip']==k]
        tw=next((c for c in cw if c['w'].lower().startswith('tier')),cw[1])
        events.append({'type':'item','label':label,'em':em,'tier':tier,'show':qs[-1]['t'],'slot':round(tw['e']+0.05,3),'end':round(T,3),**{kk:v for kk,v in x.items() if kk=='src'}})
    else: events.append({'type':'close','s':round(t0,3),'e':round(T,3)})
json.dump({'total':round(T,3),'segs':segs,'caps':caps,'events':events,'qs':qs},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2));[print(e) for e in events];[print(s) for s in segs if s['mute']]
