# python3 tts.py -> voice.wav + timing.json (Kokoro af_heart) + words.json (whisper word times)
import json, numpy as np, soundfile as sf, whisper
from kokoro_onnx import Kokoro
import os; K=os.environ.get("KOKORO_DIR","/tmp/kokoro").rstrip("/")+"/"  # carpeta con kokoro-v1.0.onnx y voices-v1.0.bin
S=json.load(open('guion.json')); k=Kokoro(K+"kokoro-v1.0.onnx",K+"voices-v1.0.bin")
sr=24000; t=0.35; out=[np.zeros(int(sr*t))]
for b in S['beats']:
    a,sr=k.create(b['say'],voice='af_heart',speed=1.0,lang='en-us')
    i=np.where(np.abs(a)>0.01)[0]; a=a[max(0,i[0]-240):i[-1]+480]; d=len(a)/sr
    b['s']=round(t,3); b['e']=round(t+d,3); out+=[a,np.zeros(int(sr*0.4))]; t+=d+0.4
t+=1.0; out.append(np.zeros(int(sr*1.0))); S['total']=round(t,3)
sf.write('voice.wav',np.concatenate(out),sr); json.dump(S,open('timing.json','w'),indent=1)
m=whisper.load_model('base.en'); r=m.transcribe('voice.wav',word_timestamps=True,language='en')
W=[{'w':w['word'].strip(),'s':round(w['start'],2),'e':round(w['end'],2)} for seg in r['segments'] for w in seg['words']]
json.dump(W,open('words.json','w')); print(S['total'], len(W)); print(' '.join(w['w'] for w in W))
