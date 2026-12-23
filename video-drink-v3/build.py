# "Drink it or don't" v3 edit list: Vicente answers; the AI voice asks each question in his silent pause.
# usage: build.py <raw_dir> <transcripts.json> <tts_dir>
import json, sys, subprocess, numpy as np
from tighten import tighten, mapper
RAW=sys.argv[1]; tr=json.load(open(sys.argv[2])); TD=json.load(open(sys.argv[3]+'/dur.json'))
def voiced(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,'<i2').astype(float); hop=160; n=len(x)//hop
    r=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1); return r>np.percentile(r,95)-22
# file, silent window start, answer search from, answer end, verdict, label, icon, extra
IT=[('IMG_3598.mov',0.1,5.0,8.75,'drink','Tap water in Spain','🚰',dict(badge='🇪🇸',hook=True)),
    ('IMG_3599.mov',8.0,11.0,16.0,'dont','Mountain stream','🏞️',{}),
    ('IMG_3600.mov',0.1,2.5,7.2,'dont','Ice cubes abroad','🧊',{}),
    ('IMG_3601.mov',0.3,2.5,5.6,'drink','Boiled 1 minute','♨️',{}),
    ('IMG_3602.mov',0.3,2.5,6.4,'dont','Rainwater from the roof','🌧️',{}),
    ('IMG_3603.mov',0.2,1.6,4.45,'drink','Sealed bottle','BOTTLE',{}),
    ('IMG_3605.mov',12.0,15.5,19.95,'dont','Hotel tap for your teeth','🪥',{}),
    ('IMG_3606.mov',1.3,3.0,8.6,'dont','Village well','🪣',{}),
    ('IMG_3608.mov',1.95,4.0,12.04,'drink','Chlorine dioxide tablet','LOGO',dict(pre=[(0.5,1.6)]))]
FIX={'white':'wild','walls':'wells','Walls':'Wells','than':'that','aqua':'Aqua','core':'Core'}
FILEFIX={'IMG_3598.mov':{'is':"It's",'it':'it.'},'IMG_3605.mov':{"Don't":"Don't.",'use':'Use'}}
QS=['q%d'%i for i in range(1,10)]
segs=[];caps=[];events=[];tts=[];T=0.0;zoom=1.0
def lay(f,spans):
    global T,zoom
    m=mapper(spans,T)
    for s,e,rem in spans:
        if rem>0.3 or not segs or segs[-1]['file']!=f: zoom=2.12-zoom
        dd=round((e-s)*30)/30; segs.append({'file':f,'in':round(s,3),'out':round(s+dd,3),'zoom':zoom,'T':round(T,3)}); T+=dd
    return m
for ci,(f,a,srch,b,v,label,icon,x) in enumerate(IT):
    vv=voiced(f'{RAW}/{f}')
    on=next(k/100 for k in range(int(srch*100),len(vv)) if vv[k:k+12].all())-0.06
    q=QS[ci]; need=TD[q]+0.45+(TD['hook']+0.35 if x.get('hook') else 0)+0.12
    pre=x.get('pre',[]); have=sum(e-s for s,e in pre)
    i0=max(a,on-(need-have)); spans=[(s,e,0) for s,e in pre]+[(round(i0,3),round(on,3),0)]+tighten(vv,on,b)
    t0=T
    if x.get('hook'):
        tts.append({'key':'hook','at':round(T+0.12,3)}); caps.append({'w':"Drink it, or don't drink it? Let's see how many you get right.",'s':round(T+0.12,3),'e':round(T+0.12+TD['hook'],3),'clip':ci,'q':True,'whole':True})
        hook_e=T+0.12+TD['hook']+0.2; qa=T+0.12+TD['hook']+0.35
    else: qa=T+0.12
    tts.append({'key':q,'at':round(qa,3)})
    caps.append({'w':json.load(open(sys.argv[3]+'/../lines.json'))[q],'s':round(qa,3),'e':round(qa+TD[q],3),'clip':ci,'q':True,'whole':True})
    m=lay(f,spans)
    W=[w for w in tr[f]['words'] if on-0.8<=w['s']<b-0.1]
    for w in W:
        ww=w['w'].strip(); core=ww.rstrip('.,?!'); fx={**FIX,**FILEFIX.get(f,{})}; ww=(fx.get(core,core)+ww[len(core):]) if core in fx and ww==core else fx.get(core,core)+ww[len(core):]
        caps.append({'w':ww,'s':round(max(m(w['s']),m(on)),3),'e':round(max(m(w['e']),m(w['s'])+0.08),3),'clip':ci})
    if x.get('hook'): events.append({'type':'hook','s':0,'e':round(hook_e,3)}); qs=qa
    else: qs=t0
    events.append({'type':'item','v':v,'label':label,'icon':icon,'badge':x.get('badge'),'s':round(qs,3),'verdict':round(m(on)+0.02,3),'fly':round(T-0.5,3),'e':round(T,3)})
# merge "Aqua" "Core"
for i,c in enumerate(caps):
    if c['w']=='Aqua' and i+1<len(caps) and caps[i+1]['w'].startswith('Core'): c['w']='AquaCore'+caps[i+1]['w'][4:]; c['e']=caps[i+1]['e']; caps[i+1]['drop']=1
caps=[c for c in caps if not c.get('drop')]
# end hold: silent face after his last answer, AI voice asks for the score
t0=T; lay('IMG_3608.mov',[(13.95,15.45,1)]); lay('IMG_3606.mov',[(8.75,10.35,1)])
tts.append({'key':'cta','at':round(t0+0.25,3)}); caps.append({'w':json.load(open(sys.argv[3]+'/../lines.json'))['cta'],'s':round(t0+0.25,3),'e':round(t0+0.25+TD['cta'],3),'clip':99,'q':True,'whole':True})
events.append({'type':'cta','s':round(t0,3),'e':round(T,3)})
caps.sort(key=lambda c:c['s'])
json.dump({'total':round(T,3),'segs':segs,'events':events,'caps':caps,'tts':tts},open('edit.json','w'),indent=1,ensure_ascii=False)
print('total',round(T,2)); [print(e) for e in events]
