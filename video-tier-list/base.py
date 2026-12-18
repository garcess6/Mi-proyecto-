# Cuts the takes per edit.json into one vertical 1080x1920 30fps base video; 'pad' freezes the first frame
# (the take's lead-in was shorter than the AI question). The questions are mixed in audio.py.
import json, subprocess, sys, os
RAW=sys.argv[1]; OUT=sys.argv[2]; tmp=os.path.join(os.path.dirname(OUT),'segs5'); os.makedirs(tmp,exist_ok=True)
E=json.load(open('edit.json')); parts=[]
for i,s in enumerate(E['segs']):
    d=s['out']-s['in']; z=s['zoom']; p=s['pad']; sp=s.get('speed',1); tot=d*sp+p
    vf=(f"scale=1080:1920,crop={int(1080/z)//2*2}:{int(1920/z)//2*2}:{int((1080-1080/z)/2)}:{int(max(0,min(1920-1920/z,800-1920/z/2)))},scale=1080:1920" if z>1 else "scale=1080:1920")
    vf=(f"setpts={sp}*PTS," if sp!=1 else "")+vf+f",setsar=1,fps=30,tpad=start_duration={p:.3f}:start_mode=clone"
    af=f"atrim=0:{d:.4f},pan=mono|c0=c0,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03,adelay={int(p*1000)}"
    if s.get('mute'): af=f"atrim=0:{d:.4f},pan=mono|c0=c0,aresample=48000,volume=0,apad=whole_dur={tot:.4f}"
    o=f"{tmp}/s{i:02d}.mov"; parts.append(o)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(s['in']),'-t',f'{d+0.2:.3f}','-i',f"{RAW}/{s['file']}",
      '-vf',vf,'-af',af,'-frames:v',str(round(tot*30)),'-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True)
open(f'{tmp}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt',
  '-af','highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=7',
  '-c:v','copy','-c:a','pcm_s16le','-ar','48000',OUT],check=True)
print('ok',OUT)
