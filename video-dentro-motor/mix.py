# voice + soft music bed (ducked) + soft whoosh on each scene change -> mix.wav
import json, numpy as np, soundfile as sf, subprocess
S=json.load(open('timing.json')); SR=48000; N=int(S['total']*SR)
rd=lambda a:np.pad(np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error']+a+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').copy(),(0,N))[:N]
v=rd(['-i','voice.wav','-af','loudnorm=I=-15:TP=-1.5'])
m=rd(['-stream_loop','-1','-i','../video-como-funciona/music.wav','-t',str(S['total'])]); m=m/max(1e-6,np.abs(m).max())*0.10
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); m*=1-0.5*np.clip(env/0.05,0,1)
f=np.ones(N); f[:int(.3*SR)]=np.linspace(0,1,int(.3*SR)); f[-int(1*SR):]=np.linspace(1,0,int(1*SR)); m*=f
rng=np.random.default_rng(1); sfx=np.zeros(N); n=int(.5*SR); tt=np.arange(n)/SR
wh=np.convolve(rng.standard_normal(n),np.ones(60)/60,'same')*np.sin(np.pi*tt/.5)**2*0.10
prev=None
for b in S['beats']:
    if b['scene']!=prev and prev is not None:
        s=int((b['s']-0.4)*SR); sfx[s:s+n]+=wh[:N-s]
    prev=b['scene']
y=np.clip(v*0.95+m+sfx,-1,1); sf.write('mix.wav',np.stack([y,y],1),SR); print('ok')
