# Builds the edit decision list from word-level transcripts.
# usage: build_edit.py <transcripts.json> <raw_dir> <clips.json> <tts_dir> [--cold FILE:START:END]
# Country takes start with a gap where the AI voice (tts_dir/<key>.wav) says the country name.
# --cold puts a 2-4 s "podcast-style" teaser from later in the video at the very start.
import json, sys, re, subprocess, numpy as np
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
tr=json.load(open(sys.argv[1])); RAW=sys.argv[2]; CLIPS=json.load(open(sys.argv[3])); TTS=sys.argv[4]
DUR=json.load(open(f'{TTS}/dur.json'))
cold=None
if '--cold' in sys.argv: f,a,b=sys.argv[sys.argv.index('--cold')+1].split(':'); cold=(f,float(a),float(b))
norm=lambda w: re.sub(r'[^a-z0-9%]','',w.lower())
FIXW={'waters':'water',"don't@cta":"shouldn't"}
GAP_MAX=0.3; PAD_IN=0.05; PAD_OUT=0.15; KEEP_GAP=0.08
segs=[]; events=[]; caps=[]; tts=[]; T=0.0
from tighten import tighten, mapper
_V={}
def VO(f):
    if f not in _V: _V[f]=voiced(f'{RAW}/{f}')
    return _V[f]
def words(f): return refine(tr[f]['words'],VO(f))
if cold:
    f,a,b=cold; W=[w for w in words(f) if a-0.05<=w['s']<b]
    i0=W[0]['s']-0.05; i1=W[-1]['e']+0.12; i1=i0+round((i1-i0)*30)/30
    segs.append({'file':f,'in':round(i0,3),'out':round(i1,3),'zoom':1.14,'T':0.0})
    FX={}
    for c in CLIPS:
        if c['file']==f: FX=c.get('fix',{})
    for w in W:
        ww=w['w'].strip(); core=ww.rstrip('.,?!'); ww=FX.get(core,core)+ww[len(core):]
        caps.append({'w':ww,'s':round(w['s']-i0,3),'e':round(w['e']-i0,3),'clip':-1})
    T=i1-i0; events.append({'type':'cold','s':0,'e':round(T,3)})
OFF=T
for ci,cfg in enumerate(CLIPS):
    f=cfg['file']; role=cfg['role']; d=cfg.get('data')
    W=[w for w in words(f) if w['s']<cfg.get('until',1e9)]
    clip_start_T=T
    pre=(DUR[cfg['tts']]+0.3) if cfg.get('tts') else 0
    w0=W[0]['s']-PAD_IN; i0=max(0,w0-pre-cfg.get('lead',0)); iend=W[-1]['e']+PAD_OUT+cfg.get('tail',0)
    body=tighten(VO(f), w0, iend)           # CapCut-style: inner pauses > 0.35 s cut down
    spans=[(round(i0,3),body[0][1],0)]+body[1:]
    m=mapper(spans,T)
    if cfg.get('tts'):
        tts.append({'key':cfg['tts'],'at':round(T+0.08,3)})
        caps.append({'w':d['name']+'?','s':round(T+0.08,3),'e':round(T+0.08+DUR[cfg['tts']],3),'clip':ci,'ai':True})
    zoom=1.0 if ci%2==0 else 1.14
    for si,(a,b,rem) in enumerate(spans):
        if rem>0.6: zoom=2.14-zoom          # punch in/out only on the bigger jumps
        dd=round((b-a)*30)/30; hold=cfg.get('hold',0) if si==len(spans)-1 else 0
        segs.append({'file':f,'in':round(a,3),'out':round(a+dd,3),'zoom':zoom,'T':round(T,3),'hold':hold})
        T+=dd+hold
    for w in W:
        ww=w['w'].strip(); b=norm(ww)
        core=ww.rstrip('.,?!'); ww=cfg.get('fix',{}).get(core,core)+ww[len(core):]   # on-screen fixes (accent / Whisper)
        if role=='cta' and b=='waters': ww='water'
        if role=='cta' and b=='dont' and ww.lower().startswith("don"): ww="shouldn't"
        caps.append({'w':ww,'s':round(m(w['s']),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':ci})
    cw=[c for c in caps if c['clip']==ci and not c.get('ai')]
    if role=='hook':
        rk=[c for c in cw if norm(c['w']).startswith('rank')]
        events.append({'type':'hook','s':clip_start_T,'rank':rk[0]['s'] if rk else T-1})
    if role=='country':
        if cfg.get('tts'): tshow=clip_start_T+0.08
        else:
            nm=[c for c in cw if norm(c['w'])==d['key']]; tshow=nm[0]['s'] if nm else clip_start_T+0.1
        nums=[i for i,c in enumerate(cw) if norm(c['w'])=='number']
        if d.get('final'):
            pw=[c for c in cw if norm(c['w'])=='people' and c['s']>tshow]
            tslot=pw[0]['e']+0.3 if pw else tshow+1.0   # let the big number count up before it flies to #1
        elif nums and nums[-1]+1<len(cw): tslot=cw[nums[-1]+1]['e']
        else: tslot=T-0.45
        events.append({'type':'country',**d,'show':round(tshow,3),'slot':round(tslot,3)})
    if role=='cta': events.append({'type':'cta','s':clip_start_T,'e':T}); ctaLine=cfg.get('line')
json.dump({'ctaLine':globals().get('ctaLine'),'off':round(OFF,3),'total':round(T+0.6,3),'segs':segs,'events':events,'caps':caps,'tts':tts},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'segs',len(segs),'off',round(OFF,2)); [print(e) for e in events]
