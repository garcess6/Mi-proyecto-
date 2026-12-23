# python3 tts.py <story.json>  ->  <story>.voice.wav + timing inside <story>.timing.json (Kokoro af_heart)
import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
K="/tmp/claude-0/s/532014116860/scratchpad/kokoro/"
src=sys.argv[1]; base=src[:-5]; spec=json.load(open(src))
k=Kokoro(K+"kokoro-v1.0.onnx",K+"voices-v1.0.bin")
sr=24000; t=0.5; out=[np.zeros(int(sr*t))]
for b in spec['beats']:
    a,sr=k.create(b['say'],voice='af_heart',speed=1.05,lang='en-us')
    i=np.where(np.abs(a)>0.01)[0]; a=a[max(0,i[0]-240):i[-1]+480]; d=len(a)/sr
    b['s']=round(t,3); b['e']=round(t+d,3); out+=[a,np.zeros(int(sr*0.45))]; t+=d+0.45
t+=0.9; out.append(np.zeros(int(sr*0.9))); spec['total']=round(t,3)
sf.write(base+'.voice.wav',np.concatenate(out),sr); json.dump(spec,open(base+'.timing.json','w'),indent=1); print(base,spec['total'])
