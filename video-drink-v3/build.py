# "Drink it or don't" v3 edit list: Vicente answers; the AI voice asks each question in his silent pause.
# One continuous shot per question+answer from the same take, same framing all the way (no zoom, no borrowed shots).
# usage: build.py <raw_dir> <transcripts.json> <tts_dir> A|B
import json, sys
RAW=sys.argv[1]; tr=json.load(open(sys.argv[2])); TTS=sys.argv[3]; VER=sys.argv[4]
TD=json.load(open(TTS+'/dur.json')); LINES=json.load(open(TTS+'/../lines.json'))
# file, shot start (still, looking at camera), answer onset, answer end, verdict, label, icon, badge
IT=[('IMG_3598.mov', 4.45, 6.04, 8.75,'drink','Tap water in Spain','🚰','🇪🇸'),
    ('IMG_3599.mov',10.6,12.07,16.0, 'dont','Mountain stream','🏞️',None),
    ('IMG_3600.mov', 0.65, 3.32, 7.2,  'dont','Ice cubes abroad','🧊',None),
    ('IMG_3601.mov', 1.45, 3.20, 5.6,  'drink','Boiled 1 minute','♨️',None),
    ('IMG_3602.mov', 1.35, 2.82, 6.4,  'dont','Rainwater from the roof','🌧️',None),
    ('IMG_3603.mov', 0.2,  2.13, 4.45, 'drink','Sealed bottle','BOTTLE',None),
    ('IMG_3605.mov',12.85,16.72,19.95, 'dont','Hotel tap for your teeth','🪥',None),
    ('IMG_3606.mov', 1.25, 3.62, 8.6,  'dont','Village well','🪣',None),
    ('IMG_3608.mov', 1.5,  4.24,14.05, 'drink','Chlorine dioxide tablet','LOGO',None)]
FIX={'white':'wild','walls':'wells','Walls':'Wells','aqua':'Aqua','core':'Core'}
FILEFIX={'IMG_3598.mov':{'is':"It's",'it':'it.'},'IMG_3605.mov':{"Don't":"Don't.",'use':'Use'}}
segs=[];caps=[];events=[];tts=[];T=0.0
def lay(f,a,b,hold=0):
    global T
    d=round((b-a)*30)/30; segs.append({'file':f,'in':round(a,3),'out':round(a+d,3),'zoom':1.0,'T':round(T,3),**({'hold':hold} if hold else {})}); T+=d+hold
def say(key,at,ci):
    tts.append({'key':key,'at':round(at,3)}); caps.append({'w':LINES[key],'s':round(at,3),'e':round(at+TD[key],3),'clip':ci,'q':True,'whole':True})
if VER=='B':                                    # hook: the AI line over a still shot of him looking at the camera
    say('hook',0.12,-1); lay('IMG_3605.mov',1.1,1.1+TD['hook']+0.4); events.append({'type':'hook','s':0,'e':round(T,3)})
if VER=='D':                                    # hook: his own answer about the village well (from later in the video)
    a,b=3.2,8.7; fx={**FIX}
    for w in tr['IMG_3606.mov']['words']:
        if a<=w['s']<b-0.1:
            ww=w['w'].strip(); core=ww.rstrip('.,?!'); ww=fx.get(core,core)+ww[len(core):]
            caps.append({'w':ww,'s':round(w['s']-a,3),'e':round(max(w['e'],w['s']+0.08)-a,3),'clip':-1})
    lay('IMG_3606.mov',a,b); events.append({'type':'hook','s':0,'e':round(T,3)})
for ci,(f,a,on,b,v,label,icon,badge) in enumerate(IT):
    q='q%d'%(ci+1); room=on-a; lead=max(0.05,min(0.15,room-TD[q]-0.25))
    assert room>=TD[q]+0.25, (f,room,TD[q])
    t0=T; say(q,T+lead,ci); lay(f,a,b)
    if f=='IMG_3608.mov': segs[-1]['mute']=[(1.5,2.15)]   # a quick sound of his before the question
    prevw=''
    for w in tr[f]['words']:
        if not (on-0.8<=w['s']<b-0.1) or (f=='IMG_3599.mov' and w['s']>16.0): continue
        ww=w['w'].strip(); core=ww.rstrip('.,?!'); fx={**FIX,**FILEFIX.get(f,{})}; ww=('that' if core=='than' and 'less' not in prevw else fx.get(core,core))+ww[len(core):]; prevw=core
        caps.append({'w':ww,'s':round(t0+max(w['s'],on)-a,3),'e':round(t0+max(w['e'],w['s']+0.08)-a,3),'clip':ci})
    events.append({'type':'item','v':v,'label':label,'icon':icon,'badge':badge,'s':round(t0,3),'verdict':round(t0+on-a+0.02,3),'fly':round(T-0.5,3),'e':round(T,3)})
for i,c in enumerate(caps):
    if c['w']=='Aqua' and i+1<len(caps) and caps[i+1]['w'].startswith('Core'): c['w']='AquaCore'+caps[i+1]['w'][4:]; c['e']=caps[i+1]['e']; caps[i+1]['drop']=1
caps=[c for c in caps if not c.get('drop')]
# ends on his last words (no AI outro: right after, he reaches for the phone)
caps.sort(key=lambda c:c['s'])
json.dump({'total':round(T,3),'segs':segs,'events':events,'caps':caps,'tts':tts},open(f'edit-{VER}.json','w'),indent=1,ensure_ascii=False)
print(VER,'total',round(T,2),'shots',len(segs))
