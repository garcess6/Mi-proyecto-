# Soft ambient background track: warm pad + gentle bell arpeggio + soft bass, with echo/reverb.
import json, numpy as np, soundfile as sf
sr=44100; total=json.load(open('timing.json'))['total']+0.5
n=int(sr*total); t=np.arange(n)/sr; out=np.zeros((n,2))
bpm=92; beat=60/bpm; bar=beat*4
mid=lambda m:440*2**((m-69)/12)
# I - vi - IV - V style progression (C, Am, F, G) with added 7ths/9ths for warmth
prog=[[48,55,64,67,71],[45,52,60,64,67],[41,53,57,60,64],[43,50,59,62,69]]
def env(length,a,r):
    e=np.ones(length); ai=min(int(a*sr),length//2); ri=min(int(r*sr),length//2)
    e[:ai]=np.linspace(0,1,ai); e[-ri:]*=np.linspace(1,0,ri); return e
def lowpass(x,cut):
    a=np.exp(-2*np.pi*cut/sr); y=np.zeros_like(x); s=0.0
    # vectorised one-pole via scipy-free loop on chunks is slow; use cumulative filter trick
    from numpy.lib.stride_tricks import sliding_window_view
    k=int(sr/cut*1.5)|1; w=np.hanning(k); w/=w.sum(); return np.convolve(x,w,'same')
nb=int(np.ceil(total/bar))
for b in range(nb):
    ch=prog[b%4]; st=int(b*bar*sr); ln=min(int(bar*1.6*sr),n-st)
    if ln<=0: break
    tt=np.arange(ln)/sr
    pad=np.zeros(ln)
    for m in ch[1:]:
        f=mid(m)
        for det in (-0.12,0.0,0.12):
            ff=f*2**(det/12)
            pad+=np.sin(2*np.pi*ff*tt)+0.3*np.sin(2*np.pi*2*ff*tt)+0.12*np.sin(2*np.pi*3*ff*tt)
    pad*=env(ln,1.2,1.4)*0.018
    bass=np.sin(2*np.pi*mid(ch[0]-12)*tt)*env(ln,0.4,1.2)*0.10
    pan=0.5+0.15*np.sin(b)
    out[st:st+ln,0]+=pad*(1-pan)*2+bass; out[st:st+ln,1]+=pad*pan*2+bass
    # bell arpeggio: 8th notes
    arp=[ch[1]+12,ch[2]+12,ch[3]+12,ch[4]+12,ch[3]+12,ch[2]+12,ch[4]+12,ch[3]+12]
    for i,m in enumerate(arp):
        s2=st+int(i*beat/2*sr); l2=min(int(1.4*sr),n-s2)
        if l2<=0: continue
        t2=np.arange(l2)/sr; f=mid(m)
        bell=(np.sin(2*np.pi*f*t2)+0.25*np.sin(2*np.pi*f*2.01*t2))*np.exp(-t2*3.2)*np.minimum(1,t2*200)*0.045
        p=0.3 if i%2 else 0.7
        out[s2:s2+l2,0]+=bell*(1-p)*2; out[s2:s2+l2,1]+=bell*p*2
# soften highs, stereo echo (ping-pong) + simple reverb tail
for c in range(2): out[:,c]=lowpass(out[:,c],5500)
d=int(beat*0.75*sr); wet=np.zeros_like(out)
for k in range(1,5):
    g=0.35**k; sh=d*k
    if sh<n: wet[sh:,(k)%2]+=out[:-sh,0]*g*0.5+out[:-sh,1]*g*0.5
out+=wet
rev=np.zeros_like(out)
for dl,g in [(0.029,.3),(0.037,.27),(0.041,.25),(0.053,.22),(0.067,.2),(0.089,.17),(0.113,.14)]:
    sh=int(dl*sr*3)
    rev[sh:]+=out[:-sh]*g
out+=lowpass(rev[:,0],3000)[:,None]*0.6
# fade in/out, normalise
fi=int(1.5*sr); fo=int(3.0*sr)
out[:fi]*=np.linspace(0,1,fi)[:,None]; out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.max(np.abs(out))*1.12
sf.write('music.wav',out.astype(np.float32),sr)
print('ok',total)
