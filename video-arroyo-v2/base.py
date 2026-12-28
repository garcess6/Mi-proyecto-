# Cuts the takes per edit.json into one vertical 1080x1920 30fps base video.
# 'pad' freezes the first frame before a segment, 'hold' freezes its last frame after it.
import json, subprocess, sys, os
RAW=sys.argv[1]; OUT=sys.argv[2]; tmp=os.path.join(os.path.dirname(OUT),'segs_v5'); os.makedirs(tmp,exist_ok=True)
E=json.load(open('edit.json')); parts=[]
import numpy as np
GAIN={}
def take_gain(f):
    # same speaking level for every take: RMS of the voiced frames -> -20 dBFS
    if f not in GAIN:
        a=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{RAW}/{f}','-af','pan=mono|c0=c0,highpass=f=120','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        x=np.frombuffer(a,'<i2').astype(float)/32768; n=len(x)//160; r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))+1e-9
        d=20*np.log10(r); v=r[d>np.percentile(d,95)-15]; GAIN[f]=round(-20-20*np.log10(np.sqrt((v**2).mean())),2)
    return GAIN[f]
for i,s in enumerate(E['segs']):
    d=s['out']-s['in']; z=s['zoom']; p=s['pad']; h=s.get('hold',0); tot=d+p+h
    vf=(f"scale=1080:1920,crop={int(1080/z)//2*2}:{int(1920/z)//2*2}:{int((1080-1080/z)/2)}:{int((1920-1920/z)*0.45)},scale=1080:1920" if z>1 else "scale=1080:1920")
    vf+=f",setsar=1,fps=30,tpad=start_duration={p:.3f}:start_mode=clone:stop_duration={h+0.2:.3f}:stop_mode=clone"
    af=f"atrim=0:{d:.4f},pan=mono|c0=c0,volume={take_gain(s['file'])}dB,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0,d-0.03):.3f}:d=0.03,adelay={int(p*1000)},apad=whole_dur={tot:.4f}"
    if s.get('mute'): af=f"atrim=0:{d:.4f},pan=mono|c0=c0,aresample=48000,volume=0,apad=whole_dur={tot:.4f}"
    o=f"{tmp}/s{i:02d}.mov"; parts.append(o)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(s['in']),'-t',f'{(d if h>0 else d+0.2):.3f}','-i',f"{RAW}/{s['file']}",
      '-vf',vf,'-af',af,'-frames:v',str(round(tot*30)),'-t',f'{round(tot*30)/30:.4f}','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True)
open(f'{tmp}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt',
  '-af','highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=7',
  '-c:v','copy','-c:a','pcm_s16le','-ar','48000',OUT],check=True)
print('ok',OUT,GAIN)
