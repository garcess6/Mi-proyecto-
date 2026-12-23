# python3 mix.py dia-01/1-cuando : voice + soft music bed (ducked) + a pop on every icon/tag  -> .mix.wav
import json, sys, numpy as np, soundfile as sf, subprocess
base=sys.argv[1]; S=json.load(open(base+'.timing.json')); SR=48000; N=int(S['total']*SR)
v=subprocess.run(['ffmpeg','-loglevel','error','-i',base+'.voice.wav','-af','loudnorm=I=-15:TP=-1.5','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(v,'<f4').copy(); v=np.pad(v,(0,max(0,N-len(v))))[:N]
m=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i','../video-como-funciona/music.wav','-t',str(S['total']),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,cwd=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/x').stdout if False else b''
m=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../video-como-funciona/music.wav'),'-t',str(S['total']),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
m=np.frombuffer(m,'<f4').copy(); m=np.pad(m,(0,max(0,N-len(m))))[:N]; m=m/max(1e-6,np.abs(m).max())*0.12
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-0.55*np.clip(env/0.05,0,1); m*=duck
f=np.ones(N); a=int(0.4*SR); f[:a]=np.linspace(0,1,a); f[-int(0.8*SR):]=np.linspace(1,0,int(0.8*SR)); m*=f
t=lambda n:np.arange(n)/SR
def pop():
    n=int(0.12*SR); tt=t(n); return np.sin(2*np.pi*(600+900*np.exp(-tt*40))*tt)*np.exp(-tt*35)*0.25
sfx=np.zeros(N)
def add(at,x):
    s=int(at*SR); e=min(len(x),N-s)
    if s>=0 and e>0: sfx[s:s+e]+=x[:e]
for b in S['beats']:
    for o in b.get('art',[])+b.get('tags',[]): add(b['s']+o.get('at',0)+0.05,pop())
    if b.get('num') is not None: add(b['s'],pop()*1.2)
y=np.clip(v*0.95+m+sfx,-1,1); sf.write(base+'.mix.wav',np.stack([y,y],1),SR)
