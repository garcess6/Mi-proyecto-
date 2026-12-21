# Video 5 "Don't drink the mountain stream". Uses the LAST attempt of every take, no AI voice.
# python3 build.py <raw_dir> <transcripts.json> [--cold]  -> edit.json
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
FIX = {'2,':'two,'}
# file, start of the last attempt, role, extra
TAKES = [
 ('IMG_3427b.mov', 0.0, 'hook',    {}),   # cut from 15.9 s: "That clear crystal mountain stream, don't drink it."
 ('IMG_3428.mov',  7.7, 'intro',   {'phr':{('this','is'):['these','are']}}),
 ('IMG_3430.mov',  7.7, 'tiny',    {}),
 ('IMG_3431.mov',  5.5, 'animals', {}),
 ('IMG_3433.mov',  0.9, 'boil',    {}),
 ('IMG_3434b.mov', 0.0, 'filter',  {}),   # cut from 10.9 s
 ('IMG_3436.mov',  1.0, 'doubt',   {'phr':{('when','out'):['when','in','doubt,']}}),
 ('IMG_3439.mov',  0.8, 'close',   {}),
]
segs=[]; caps=[]; events=[]; T=0.0; off=0.0; GAP=0.32
def fr(x): return round(x*30)/30
def add_seg(f, a, b, zoom=1.0):
    global T
    d = fr(b-a); segs.append({'file':f,'in':round(a,3),'out':round(a+d,3),'pad':0,'speed':1,'mute':False,'zoom':zoom,'T':round(T,3)})
    T += d
def apply_phr(W, phr):
    out=[]; i=0
    while i < len(W):
        hit=None
        for k,rep in phr.items():
            if tuple(w['w'].strip() for w in W[i:i+len(k)]) == k: hit=(k,rep); break
        if hit:
            k,rep = hit; s,e = W[i]['s'], W[i+len(k)-1]['e']; n=len(rep)
            for j,r in enumerate(rep): out.append({'w':r,'s':round(s+(e-s)*j/n,2),'e':round(s+(e-s)*(j+1)/n,2)})
            i += len(k)
        else: out.append(W[i]); i += 1
    return out
def speak(f, W, k, zoom0, last=False):
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]): (runs[-1].append(b) if b['s']-a['e']<=GAP else runs.append([b]))
    z=zoom0
    for ri,r in enumerate(runs):
        s = r[0]['s']-0.08; e = r[-1]['e']+(0.3 if ri==len(runs)-1 else 0.08)
        if last and ri==len(runs)-1: e = min(dur(f'{RAW}/{f}')-0.1, r[-1]['e']+0.7)
        if ri>0: z=round(2.06-z,2)
        spans=tighten(voiced(f), s, e)          # CapCut-style: pauses > 0.28 s are cut
        m=mapper(spans, T)
        for si,(a,b,rem) in enumerate(spans):
            if si>0 and rem>0.6: z=round(2.06-z,2)
            add_seg(f, a, b, zoom=z)
        for w in r: caps.append({'w':w['w'],'s':round(m(w['s']),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':k})
def take_words(f, start, x):
    W=[w for w in tr[f]['words'] if w['s']>=start-0.15]
    W=refine(W, voiced(f))
    W=[dict(w,w=FIX.get(w['w'].strip(),w['w'].strip())) for w in W if w['w'].strip() not in ('...','')]
    return apply_phr(W, x.get('phr',{}))
# optional cold open: the most striking line first
if COLD:
    f='IMG_3430.mov'; W=take_words(f, 7.7, {})
    speak(f, W, -1, 1.0); events.append({'type':'cold','s':0,'e':round(T,3)}); off=T
for k,(f,start,role,x) in enumerate(TAKES):
    W=take_words(f,start,x); t0=T
    speak(f, W, k, 1.0 if k%2==0 else 1.06, last=(role=='close'))
    cw=[c for c in caps if c['clip']==k]
    ev={'type':role,'s':round(t0,3),'e':round(T,3)}
    key={'hook':"don't",'boil':'boil','filter':'filter','doubt':'doubt'}.get(role)
    if key:
        hit=[c for c in cw if c['w'].lower().strip('.,').startswith(key)]
        ev['t']=hit[0]['s'] if hit else cw[0]['s']
    events.append(ev)
json.dump({'total':round(T,3),'off':round(off,3),'segs':segs,'caps':caps,'events':events,'qs':[]},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'off',round(off,2))
for e in events: print(e)
print(' '.join(c['w'] for c in caps))
