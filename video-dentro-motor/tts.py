# (desde la carpeta del reel) KOKORO_DIR=... python3 ../video-dentro-motor/tts.py -> voice.wav, timing.json, words.json
# Los subtítulos salen del guion; whisper solo da los tiempos (así no hay errores de transcripción).
import json, os, re, difflib, numpy as np, soundfile as sf, whisper
from kokoro_onnx import Kokoro
K=os.environ.get("KOKORO_DIR","/tmp/kokoro").rstrip("/")+"/"
S=json.load(open('guion.json')); k=Kokoro(K+"kokoro-v1.0.onnx",K+"voices-v1.0.bin")
def voz(sp):
    sr=24000; t=0.35; out=[np.zeros(int(sr*t))]
    for b in S['beats']:
        a,sr=k.create(b['say'],voice='af_heart',speed=sp,lang='en-us')
        i=np.where(np.abs(a)>0.01)[0]; a=a[max(0,i[0]-240):i[-1]+480]; d=len(a)/sr
        b['s']=round(t,3); b['e']=round(t+d,3); out+=[a,np.zeros(int(sr*0.4))]; t+=d+0.4
    out.append(np.zeros(sr)); S['total']=round(t+1.0,3); return out,sr
out,sr=voz(1.0)
if S['total']<46: out,sr=voz(max(.86,S['total']/47.5))   # la serie dura 45-55 s
sf.write('voice.wav',np.concatenate(out),sr); json.dump(S,open('timing.json','w'),indent=1,ensure_ascii=False)
r=whisper.load_model('base.en').transcribe('voice.wav',word_timestamps=True,language='en')
H=[(re.sub(r'\W','',w['word'].lower()),w['start'],w['end']) for g in r['segments'] for w in g['words']]
n=lambda x:re.sub(r'\W','',x.lower()); W=[]
for b in S['beats']:
    T=b['say'].split(); h=[w for w in H if b['s']-0.25<=(w[1]+w[2])/2<=b['e']+0.25]; st=[None]*len(T)
    for m in difflib.SequenceMatcher(None,[n(x) for x in T],[w[0] for w in h],autojunk=False).get_matching_blocks():
        for j in range(m.size): st[m.a+j]=max(b['s'],h[m.b+j][1])
    if st[0] is None: st[0]=b['s']
    pts=[(i,x) for i,x in enumerate(st) if x is not None]+[(len(T),b['e'])]
    for (i0,x0),(i1,x1) in zip(pts,pts[1:]):   # sin pareja: reparte según el largo de la palabra
        L=[len(T[i])+2 for i in range(i0,i1)]; c=0
        for i in range(i0,i1): st[i]=x0+(x1-x0)*c/sum(L); c+=L[i-i0]
    for i,x in enumerate(T):
        W.append({'w':'WHO' if x.startswith('W.H.O.') else re.sub(r'[,.:;?!]+$','',x),'s':round(st[i],2),'e':round(st[i+1] if i+1<len(T) else b['e'],2)})
json.dump(W,open('words.json','w'),ensure_ascii=False)
bad=[w['w'] for w in H and W if not w['w']]; print(os.path.basename(os.getcwd()),S['total'],len(W),bad)
