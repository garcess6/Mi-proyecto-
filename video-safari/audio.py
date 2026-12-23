# Synthesizes a light beat + SFX synced to edit.json, then mixes them under the voice (ducked).
import json, sys, numpy as np, subprocess, wave
SR=48000; E=json.load(open('edit.json')); base=sys.argv[1]; out=sys.argv[2]
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',base]))
N=int(dur*SR); rng=np.random.default_rng(3); t=lambda n:np.arange(n)/SR
def env(n,a,r): a=min(a,n//2); r=min(r,n//2); e=np.ones(n); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r); return e
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
mus=np.zeros(N); BPM=100; beat=60/BPM
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
hz=lambda m:440*2**((m-69)/12)
for b in range(int(dur/beat)+1):
    s=int(b*beat*SR)
    if s>=N: break
    # kick on 1 and 3, soft
    if b%2==0:
        n=int(0.25*SR); tt=t(n); k=np.sin(2*np.pi*(45+60*np.exp(-tt*30))*tt)*np.exp(-tt*14)*0.5; e=min(n,N-s); mus[s:s+e]+=k[:e]
    # clap on 2 and 4
    if b%2==1:
        n=int(0.15*SR); c=lp(rng.standard_normal(n),3)*np.exp(-t(n)*30)*0.12; e=min(n,N-s); mus[s:s+e]+=c[:e]
    # hats on 8ths
    for h in (0,0.5):
        hs=int((b+h)*beat*SR); n=int(0.05*SR)
        if hs+n<N: x=rng.standard_normal(n); x=x-lp(x,4); mus[hs:hs+n]+=x*np.exp(-t(n)*80)*0.05
    # pad per bar + pluck arpeggio
    if b%4==0:
        n=int(4*beat*SR); ch=chords[(b//4)%4]; tt=t(n)
        p=sum(np.sin(2*np.pi*hz(m)*tt)+0.3*np.sin(2*np.pi*hz(m)*2*tt) for m in ch)*env(n,int(0.3*SR),int(0.4*SR))*0.045
        bass=np.sin(2*np.pi*hz(ch[0]-24)*tt)*env(n,500,int(0.3*SR))*0.18
        e=min(n,N-s); mus[s:s+e]+=(p+bass)[:e]
    ch=chords[(b//4)%4]
    for j,h in enumerate((0,0.5)):
        ps=int((b+h)*beat*SR); n=int(0.4*SR); m=ch[(b*2+j)%3]+12
        if ps+n<N: tt=t(n); mus[ps:ps+n]+=np.sin(2*np.pi*hz(m)*tt)*np.exp(-tt*9)*0.05
mus[:int(0.4*SR)]*=np.linspace(0,1,int(0.4*SR)); fo=int(2*SR); mus[-fo:]*=np.linspace(1,0,fo)
sfx=np.zeros(N)
def add(at,x):
    s=int(at*SR); e=min(len(x),N-s)
    if e>0 and s>=0: sfx[s:s+e]+=x[:e]
def pop():
    n=int(0.12*SR); tt=t(n); return np.sin(2*np.pi*(500+900*np.exp(-tt*40))*tt)*np.exp(-tt*35)*0.45
def whoosh(d=0.5):
    n=int(d*SR); x=rng.standard_normal(n); out=np.zeros(n); k=np.linspace(40,4,n).astype(int)
    cs=np.cumsum(np.insert(x,0,0)); idx=np.arange(n); lo=np.clip(idx-k//2,0,n); hi=np.clip(idx+k//2,1,n)
    out=(cs[hi]-cs[lo])/(hi-lo); return out*np.sin(np.pi*np.linspace(0,1,n))**2*0.5
def ding():  # low impact for #1 (nothing to celebrate)
    n=int(1.6*SR); tt=t(n); return (np.sin(2*np.pi*(38+50*np.exp(-tt*8))*tt)*np.exp(-tt*2.5)*0.9+sum(np.sin(2*np.pi*f*tt)*a for f,a in ((220,.12),(261.6,.1),(329.6,.08)))*np.exp(-tt*2))
def riser(d):
    n=int(d*SR); x=rng.standard_normal(n); x=x-lp(x,6); return x*np.linspace(0,1,n)**2*0.12
GL=0.55
for ev in E['events']:
    if ev['type']=='hook':
        add(0.55,whoosh(0.6)*0.7); add(1.4,ding()*0.5); add(1.4,pop()*0.6); add(max(0,ev['jump']-0.3),whoosh(0.5)*0.6)
    if ev['type']=='country':
        add(ev['show'],pop()); add(ev['show']+0.5,pop()*0.6); add(ev['slot']-0.05,whoosh(GL+0.1)); add(ev['slot']+GL,pop()*0.5)
    if ev['type']=='close': add(ev['s'],whoosh(0.5)*0.6); add(ev['s']+0.6,pop()*0.7)
def w(path,x):
    x=np.clip(x,-1,1); d=(x*32767).astype('<i2')
    with wave.open(path,'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(d.tobytes())
w('/tmp/claude-0/s/532014116860/scratchpad/sf/mus.wav',mus/np.abs(mus).max()*0.8); w('/tmp/claude-0/s/532014116860/scratchpad/sf/sfx.wav',sfx/max(1,np.abs(sfx).max())*0.9)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',base,'-i','/tmp/claude-0/s/532014116860/scratchpad/sf/mus.wav','-i','/tmp/claude-0/s/532014116860/scratchpad/sf/sfx.wav','-filter_complex',
 '[0:a]aformat=channel_layouts=mono,asplit=2[v][sc];[1:a]volume=0.22[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];'
 '[2:a]volume=0.55[s];[v][md][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95,pan=stereo|c0=c0|c1=c0',
 '-ar','48000',out],check=True)
print('ok')
