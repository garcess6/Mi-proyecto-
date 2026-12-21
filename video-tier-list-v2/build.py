# Tier list v2 (re-recorded takes). Uses the LAST attempt of every take.
# AI voice (Kokoro af_heart) says the hook and each option's question over the take's silent lead-in.
# python3 build.py <raw_dir> <transcripts.json> <cut_transcripts.json> [--cold]  -> edit.json
import json, sys, subprocess, numpy as np
from tighten import tighten, mapper
RAW, TR, TRC = sys.argv[1:4]; COLD = '--cold' in sys.argv
tr = json.load(open(TR)); trc = json.load(open(TRC))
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
def quiet_before(f, t):
    v = voiced(f); i = int(t*100)-1
    while i > 0 and not v[i-25:i].any(): i -= 1
    return max(0, i/100+0.12) if i > 0 else 0.05
# words: from the cut re-transcription (key, offset) when the take had several attempts
def words(f, start, cut=None):
    if cut: W = [dict(w, s=round(w['s']+cut[1],2), e=round(w['e']+cut[1],2)) for w in trc[cut[0]]['words']]
    else: W = tr[f]['words']
    return [w for w in W if w['s'] >= start-0.15]
FIX = {'-tier':'tier','-tier,':'tier,','-tier.':'tier.','AcoCorp.':'AquaCore.','wheels':'wells','clean':'clear','bacterias':'bacteria'}
ITEMS = [ # file, q, label, emoji, tier, start of last attempt, extra
 ('IMG_3413.mov',1,'River','🏞️','F',4.45,{'cut':('IMG_3413.mov',0.9),'phr':{('and','trade','it.'):['untreated.']}}),
 ('IMG_3415.mov',2,'Bottled','🧴','D',1.6,{}),
 ('IMG_3416.mov',3,'Well','🕳️','A',1.3,{'src':'Broken hand pumps: Foster et al. 2020 · sub-Saharan Africa'}),
 ('IMG_3417.mov',4,'Filter','🏺','B',1.45,{'phr':{('Bit','here,'):['B','tier,'],('crack.',):['clog.']}}),
 ('IMG_3418.mov',5,'Chlorine','💊','B',4.7,{'cut':('IMG_3418.mov',4.6)}),
 ('IMG_3419.mov',6,'Truck','🚚','D',8.0,{'cut':('IMG_3419.mov',7.9)}),
 ('IMG_3423.mov',7,'Sunlight','☀️','C',11.95,{'cut':('IMG_3423.mov',11.8),'phr':{('with','Kodegems.'):['will','kill','the','germs.']}}),
 ('IMG_3424.mov',8,'Boiling','🔥','C',5.9,{}),
 # the take says "25 minutes, 30 liters" (swapped) -> that phrase is cut; the right figures go on screen
 ('IMG_3425.mov',9,'AquaCore','💧','S',8.2,{'cut':('IMG_3425.mov',8.2),'drop':(14.8,17.75),'stat':'1 tablet · 25 L · 30 min',
   'src':'Lab tests: LANSPEX (Niger) · Centre Pasteur du Cameroun'}),
 ('IMG_3426.mov',None,None,None,None,4.0,{}),
]
QTXT = ['River water?','Bottled water?','A well?','A water filter?','Chlorine tablets?','Water trucks?','Sunlight?','Boiling?','Chlorine dioxide tablets?']
QSPEED = 1.1; GAP = 0.32; HANDFREE = 0.6
segs=[]; caps=[]; events=[]; qs=[]; T=0.0; off=0.0
def fr(x): return round(x*30)/30
def add_seg(f, a, b, mute=False, pad=0, zoom=1.0):
    global T
    d = fr(b-a); segs.append({'file':f,'in':round(a,3),'out':round(a+d,3),'pad':round(pad,3),'speed':1,'mute':mute,'zoom':zoom,'T':round(T,3)})
    T += pad + d; return d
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
def speak(f, W, k, zoom0):
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]): (runs[-1].append(b) if b['s']-a['e']<=GAP else runs.append([b]))
    z=zoom0
    for ri,r in enumerate(runs):
        s = r[0]['s']-0.08; e = r[-1]['e']+(0.35 if ri==len(runs)-1 else 0.08)
        if k is None and ri==len(runs)-1: e = min(dur(f'{RAW}/{f}')-0.1, r[-1]['e']+0.7)   # he reaches for the phone ~1 s after the last word
        if ri>0: z=round(2.06-z,2)
        spans=tighten(voiced(f), s, e)          # CapCut-style: pauses > 0.28 s inside the run are cut
        m=mapper(spans, T)
        for si,(a,b,rem) in enumerate(spans):
            if si>0 and rem>0.6: z=round(2.06-z,2)
            add_seg(f, a, b, zoom=z)
        for w in r: caps.append({'w':w['w'],'s':round(m(w['s']),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':k if k is not None else 99})
# optional cold open (podcast style): the most striking line first
if COLD:
    f='IMG_3416.mov'; W=[dict(w,w=FIX.get(w['w'].strip(),w['w'].strip())) for w in refine(tr[f]['words'],voiced(f)) if 8.6<=w['s']<12]
    t0=T; speak(f, W, -1, 1.0); events.append({'type':'cold','s':0,'e':round(T,3)}); off=T
# hook: his own recorded take (hook.json: {"file":..., "from":...}) - no AI voice over a still picture
import os
if os.path.exists('hook.json'):
    H=json.load(open('hook.json')); f=H['file']
    W=[dict(w,w=FIX.get(w['w'].strip(),w['w'].strip())) for w in refine(words(f,H.get('from',0)),voiced(f))]
    t0=T; speak(f, W, -2, 1.0); events.append({'type':'hook','s':round(t0,3),'e':round(T,3)})
else: events.append({'type':'hook','s':round(off,3),'e':round(off+2.6,3)})
for k,(f,q,label,em,tier,start,x) in enumerate(ITEMS):
    v=voiced(f); W=refine(words(f,start,x.get('cut')),v)
    if 'drop' in x: W=[w for w in W if not (x['drop'][0]<=w['s']<x['drop'][1])]
    W=[dict(w,w=FIX.get(w['w'].strip(),w['w'].strip())) for w in W if w['w'].strip() not in ('...','')]
    W=apply_phr(W, x.get('phr',{}))
    if q:
        # the AI asks while he waits: only the quiet frames right before he speaks, never the
        # start of the file (hand on the screen) and never a frozen frame
        qf=f'voz/q{q}_t.wav'; qraw=dur(qf)
        on = W[0]['s']-0.08; qb = max(quiet_before(f, on), HANDFREE); lead = max(0, on-qb)
        sp = min(1.35, max(QSPEED, qraw/max(lead-0.25, 0.1))); qd = qraw/sp; need = qd+0.25
        L = min(lead, need+0.1)
        early = max(0, min(0.3, need-L))   # not enough room: start the question in the previous take's silent tail
        if L+early < need: print('WARN short lead', f, round(L+early,2), round(need,2))
        add_seg(f, on-L, on, mute=True)
        qs.append({'file':qf,'t':round(T-L+0.05-early,3),'d':round(qd,3),'text':QTXT[q-1],'speed':round(sp,3)})
    t_item0 = T
    speak(f, W, k if q else None, 1.0 if k%2==0 else 1.06)
    if q:
        cw=[c for c in caps if c['clip']==k]
        tw=next((c for c in cw if c['w'].lower().strip('.,').startswith('tier')),cw[1])
        ev={'type':'item','label':label,'em':em,'tier':tier,'show':qs[-1]['t'],'slot':round(tw['e']+0.05,3),'end':round(T,3)}
        for kk in ('src','stat'):
            if kk in x: ev[kk]=x[kk]
        if 'stat' in x:
            # show the figures where the cut phrase was: from the end of "hospitals." on
            hw=next((c for c in cw if c['w'].lower().startswith('hospitals')),cw[-1]); ev['stat_t']=round(hw['e'],3)
        events.append(ev)
    else: events.append({'type':'close','s':round(t_item0,3),'e':round(T,3)})
json.dump({'total':round(T,3),'off':round(off,3),'segs':segs,'caps':caps,'events':events,'qs':qs},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'off',round(off,2))
for e in events: print(e)
