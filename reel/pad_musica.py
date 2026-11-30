"""Fondo musical ambiental original (pad de acordes lentos + notas sueltas de 'piano' suave).
Uso: python3 reel/pad_musica.py salida.wav segundos"""
import sys, numpy as np, soundfile as sf
SR=44100; D=float(sys.argv[2]); n=int(D*SR); t=np.arange(n)/SR
def hz(m): return 440*2**((m-69)/12)
# Am - F - C - Em  (midi), 4.5 s each
chords=[[57,60,64,69],[53,57,60,65],[48,55,60,64],[52,55,59,64]]
L=np.zeros(n); R=np.zeros(n); seg=4.5
for k in range(int(D/seg)+1):
    c=chords[k%4]; a=int(k*seg*SR); b=min(n,int((k+1)*seg*SR)+int(1.5*SR))
    if a>=n: break
    tt=np.arange(b-a)/SR
    env=np.minimum(1,tt/1.8)*np.minimum(1,np.maximum(0,(b-a)/SR-tt)/1.5)
    for m in c:
        for det,pan in [(-0.06,0.3),(0.05,0.7)]:
            f=hz(m)*(1+det/100)
            v=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt)+0.12*np.sin(2*np.pi*3*f*tt))*env*0.035
            L[a:b]+=v*(1-pan); R[a:b]+=v*pan
# sparse soft piano-like notes
rng=np.random.default_rng(7)
mel=[76,72,69,71,72,67,64,67,69,72,71,67]
for i,m in enumerate(mel):
    t0=2.2+i*2.25+rng.uniform(-.1,.1)
    if t0>D-2: break
    a=int(t0*SR); tt=np.arange(int(3*SR))/SR; f=hz(m)
    v=(np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*2.001*f*tt)+.15*np.sin(2*np.pi*3.003*f*tt))*np.exp(-tt*1.6)*np.minimum(1,tt/.008)*0.09
    b=min(n,a+len(v)); L[a:b]+=v[:b-a]*.55; R[a:b]+=v[:b-a]*.45
# reverb-ish
for d,g in [(.083,.4),(.131,.33),(.197,.26),(.283,.2),(.41,.14)]:
    k=int(d*SR); L[k:]+=g*R[:-k]; R[k:]+=g*L[:-k]
# lowpass (one-pole)
for X in (L,R):
    y=0
    out=np.empty_like(X); a=0.18
    for i in range(len(X)): y+=a*(X[i]-y); out[i]=y
    X[:]=out
fade=np.minimum(1,t/2.0)*np.minimum(1,(D-t)/2.5)
st=np.stack([L*fade,R*fade],1); st/=np.max(np.abs(st))/0.6
sf.write(sys.argv[1],st,SR); print("ok")
