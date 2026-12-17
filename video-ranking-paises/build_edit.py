# Builds the edit decision list (segments, zooms, events, captions) from word-level transcripts.
import json, sys, re
tr=json.load(open(sys.argv[1])); RAW=sys.argv[2]
CLIPS=[ # file, role, country data
 ('IMG_3192.mov','hook',None),
 ('IMG_3197.mov','country',{'name':'Spain','em':'🇪🇸','v':'99.5%','rank':2,'good':True,'key':'spain'}),
 ('IMG_3198.mov','country',{'name':'Mexico','em':'🇲🇽','v':'43%','rank':8,'good':False,'key':'mexico','note':'access ≠ safe'}),
 ('IMG_3200.mov','country',{'name':'USA','em':'🇺🇸','v':'97.6%','rank':3,'good':True,'key':'usa'}),
 ('IMG_3202.mov','country',{'name':'Nigeria','em':'🇳🇬','v':'29.9%','rank':10,'good':False,'key':'nigeria'}),
 ('IMG_3203.mov','country',{'name':'Switzerland','em':'🇨🇭','v':'96.7%','rank':4,'good':True,'key':'switzerland'}),
 ('IMG_3204.mov','country',{'name':'India','em':'🇮🇳','v':'76.4%','rank':7,'good':False,'key':'india'}),
 ('IMG_3205.mov','country',{'name':'Brazil','em':'🇧🇷','v':'88.6%','rank':5,'good':True,'key':'brazil'}),
 ('IMG_3206.mov','country',{'name':'Indonesia','em':'🇮🇩','v':'30.5%','rank':9,'good':False,'key':'indonesia'}),
 ('IMG_3207.mov','country',{'name':'Morocco','em':'🇲🇦','v':'80%','rank':6,'good':True,'key':'morocco'}),
 ('IMG_3208.mov','country',{'name':'Iceland','em':'🇮🇸','v':'100%','rank':1,'good':True,'key':'iceland','final':True}),
 ('IMG_3209.mov','cta',None),
]
norm=lambda w: re.sub(r'[^a-z0-9%]','',w.lower())
GAP_MAX=0.45; PAD_IN=0.08; PAD_OUT=0.22; KEEP_GAP=0.12
segs=[]; events=[]; caps=[]; T=0.0
for ci,(f,role,d) in enumerate(CLIPS):
    W=tr[f]['words']
    if f=='IMG_3208.mov':   # drop the repeated trailing "Number one."
        idx=max(i for i,w in enumerate(W) if norm(w['w'])=='water'); W=W[:idx+1]
    if f=='IMG_3209.mov':   # drop trailing stray word after "travel"
        idx=max(i for i,w in enumerate(W) if norm(w['w']).startswith('travel')); W=W[:idx+1]
    # split into speech runs at long pauses
    runs=[[W[0]]]
    for a,b in zip(W,W[1:]):
        (runs[-1].append(b) if b['s']-a['e']<=GAP_MAX else runs.append([b]))
    clip_start_T=T
    for ri,r in enumerate(runs):
        i0=max(0,r[0]['s']-(PAD_IN if ri==0 else KEEP_GAP)); i1=r[-1]['e']+(PAD_OUT if ri==len(runs)-1 else KEEP_GAP)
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
        if d.get('final'): tslot=T-0.6
        events.append({'type':'country',**d,'show':round(tshow,3),'slot':round(tslot,3)})
    if role=='cta': events.append({'type':'cta','s':clip_start_T,'e':T})
json.dump({'total':round(T+0.6,3),'segs':segs,'events':events,'caps':caps},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2),'segs',len(segs)); [print(e) for e in events]
