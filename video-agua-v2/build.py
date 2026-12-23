# Bottled-water tier list. Uses the LAST attempt of every take (transcripts6c.json = re-transcribed from that start).
# python3 build.py <raw_dir> <transcripts6c.json> [--cold]  -> edit.json
import json, sys, subprocess, numpy as np
from tighten import tighten, mapper
RAW, TR = sys.argv[1:3]; COLD = '--cold' in sys.argv
tr = json.load(open(TR))
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
VC = {}
def voiced(f):
    if f not in VC:
        a = subprocess.run(['ffmpeg','-loglevel','error','-i',f'{RAW}/{f}','-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        x = np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
        r = 20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); VC[f] = r > np.percentile(r,95)-22
    return VC[f]
def refine(W, v):
    out = []
    for w in W:
        a, b = int(w['s']*100), int(w['e']*100); idx = np.where(v[a:b])[0]
        if b-a > 40 and len(idx): w = dict(w, s=round((a+idx[0])/100,2), e=round((a+idx[-1])/100+0.04,2))
        out.append(w)
    return out
# on-screen spelling (accent / Whisper); key = (file, word) or word
FIX = {'VD.':'Fiji.','-tier,':'tier,','-tier':'tier','Avian':'Evian','Bos,':'Voss,','subwater':'tap water','recalls,':'recalls,',
       ('IMG_3494.mov','V'):'B',('IMG_3496.mov','Eight'):'A',('IMG_3496.mov','years,'):'tier,',('IMG_3499.mov','An'):'And',
       ('IMG_3488.mov','run',2):'rank',('IMG_3492.mov','bottles'):'bottles.',('IMG_3489.mov','the',1):'The'}
def merge(W):   # "1" ".9" -> "1.9", "93" "%" -> "93%"
    out=[]
    for w in W:
        if out and (w['w'] in ('%',) or w['w'].startswith('.') and w['w'][1:2].isdigit()):
            out[-1]=dict(out[-1],w=out[-1]['w']+w['w'],e=w['e'])
        else: out.append(dict(w))
    return out
def words(f, drop=None):
    W = merge(tr[f]['words']); W = refine(W, voiced(f)); seen={}
    out=[]
    for w in W:
        if drop and drop[0] <= w['s'] < drop[1]: continue
        k=w['w']; seen[k]=seen.get(k,0)+1
        k2=FIX.get((f,k,seen[k]), FIX.get((f,k), FIX.get(k, k)))
        out.append(dict(w, w=k2))
    return out
TAKES = [  # file, role, extra
 ('IMG_3487.mov','hook',{}),
 ('IMG_3488.mov','talk',{}),
 # "First," at the start belongs to an earlier attempt (with its tail) -> cut, starts on "the bad news"
 ('IMG_3489.mov','talk',{'drop':(0,2.6),'stat':('93%','of bottles tested had microplastics','Orb Media / SUNY Fredonia, 2018 · 259 bottles, 11 brands','93')}),
 # "So that's not what separates them." is cut (looks down while saying it)
 ('IMG_3490.mov','talk',{'drop':(1.5,4.6),'items':[('Fiji.','Fiji','C')]}),
 # "for magnesium and bacteria. The FDA recalled it low risk." is cut (it was manganese); the right facts go on screen
 ('IMG_3492.mov','talk',{'drop':(4.85,11.3),'stat':('1.9M','bottles recalled: manganese + bacteria','FDA Class III recall (lowest risk), 2024','bottles')}),
 ('IMG_3494.mov','talk',{'items':[('Evian','Evian','B'),('Voss,','Voss','B')]}),
 ('IMG_3496.mov','talk',{'items':[('Gather','Good & Gather','A'),('Arrowhead.','Arrowhead','A')],
   'stat':('0','"forever chemicals" (PFAS) detected in either','Consumer Reports PFAS test of 47 bottled waters, 2020','detected.')}),
 ('IMG_3499.mov','talk',{'items':[('filter.','Tap + filter','S')]}),
 ('IMG_3501.mov','close',{}),
]
GAP = 0.32
segs=[]; caps=[]; events=[]; T=0.0; off=0.0
def fr(x): return round(x*30)/30
def add_seg(f, a, b, zoom=1.0):
    global T
    d = fr(b-a); segs.append({'file':f,'in':round(a,3),'out':round(a+d,3),'pad':0,'speed':1,'mute':False,'zoom':zoom,'T':round(T,3)})
    T += d
def speak(f, W, k, zoom0, tail=0.35):
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]): (runs[-1].append(b) if b['s']-a['e']<=GAP else runs.append([b]))
    z=zoom0; placed=[]
    for ri,r in enumerate(runs):
        s = r[0]['s']-0.08; e = r[-1]['e']+(tail if ri==len(runs)-1 else 0.08)
        if ri>0: z=round(2.06-z,2)
        spans=tighten(voiced(f), s, e); m=mapper(spans, T)
        for si,(a,b,rem) in enumerate(spans):
            if si>0 and rem>0.6: z=round(2.06-z,2)
            add_seg(f, a, b, zoom=z)
        for w in r:
            c={'w':w['w'],'s':round(m(w['s']),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':k}; caps.append(c); placed.append(c)
    return placed
if COLD:   # podcast-style cold open: the microplastics line first
    f='IMG_3489.mov'; W=words(f,(0,2.6)); i0=next(i for i,w in enumerate(W) if w['w'].startswith('93')); i1=next(i for i,w in enumerate(W) if w['w'].startswith('microplastics'))
    P=speak(f, W[i0:i1+1], -1, 1.0); events.append({'type':'cold','s':0,'e':round(T,3)}); off=T
    c=next(c for c in P if c['w'].startswith('93'))
    events.append({'type':'stat','big':'93%','text':'of bottles tested had microplastics','src':'Orb Media / SUNY Fredonia, 2018 · 259 bottles, 11 brands','s':round(c['s'],3),'e':round(T,3),'cold':1})
for k,(f,role,x) in enumerate(TAKES):
    W=words(f, x.get('drop'))
    t0=T; P=speak(f, W, k, 1.0 if k%2==0 else 1.06, tail=0.5 if role=='close' else 0.35)
    if role=='hook': events.append({'type':'hook','s':round(t0,3),'e':round(T,3)})
    if role=='close': events.append({'type':'close','s':round(t0,3),'e':round(T,3)})
    for key,label,tier in x.get('items',[]):
        c=next(c for c in P if c['w']==key)
        events.append({'type':'item','label':label,'tier':tier,'show':round(c['s'],3),'slot':round(c['e']+0.35,3),'end':round(T,3)})
    if 'stat' in x:
        big,txt,src,key=x['stat']; c=next(c for c in P if c['w'].startswith(key))
        events.append({'type':'stat','big':big,'text':txt,'src':src,'s':round((c['s'] if key=='93' else c['e']-0.1),3),'e':round(T,3)})
# brand card stays up ~1.3 s (until the next brand appears)
its=[e for e in events if e['type']=='item']
for a,b in zip(its,its[1:]+[None]):
    a['slot']=round(min(a['show']+1.6, b['show']-0.5) if b else a['show']+1.6,3)
# a stat stays at least 2.8 s (into the next take), but leaves before the next brand card
for i,e in enumerate(events):
    if e['type']=='stat':
        nxt=[x['s'] for x in events if x['type']=='stat' and x['s']>e['s']]   # brand cards sit above the head now, so only the next stat limits it
        e['e']=round(min(max(e['e'],e['s']+2.8), (min(nxt)-0.15) if nxt else 1e9),3)
# hold the brand cards above the head while the reasons are explained
def cw(k): return [c for c in caps if c['clip']==k]
for e in events:
    if e['type']!='item': continue
    if e['tier']=='C': e['slot']=round(cw(5)[0]['s']+0.2,3)
    if e['tier']=='B': e['slot']=round(cw(5)[-1]['e']+0.1,3)
    if e['tier']=='A': e['slot']=round(next(c for c in cw(6) if c['w'].startswith('detected'))['s']+0.05,3)
b1=cw(1); i=next(j for j,c in enumerate(b1) if c['w']=='I' and b1[j+1]['w']=='run')
events.append({'type':'brand','s':b1[i]['s'],'e':round(next(c for c in b1 if c['w'].startswith('taste'))['e']+0.15,3)})
for e in events:
    if e['type']=='stat' and e.get('cold'): e['e']=off
    if e['type']=='stat' and e['big']=='93%' and not e.get('cold'): e['e']=round(cw(3)[0]['s']-0.15,3)   # gone before "C tier, Fiji"
    if e['type']=='stat' and e.get('cold'): e['s']=0.05
    if e['type']=='stat': e['em']={'93%':'🧪','1.9M':'⚠️','0':'✅'}.get(e['big'])
json.dump({'total':round(T,3),'off':round(off,3),'segs':segs,'caps':caps,'events':events,'qs':[]},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'off',round(off,2))
for e in events: print(e)
print(' '.join(c['w'] for c in caps))
