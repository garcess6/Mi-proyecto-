# Cuts the raw takes per edit.json into one vertical 1080x1920 30fps base video with cleaned voice.
import json, subprocess, sys, os
RAW=sys.argv[1]; OUT=sys.argv[2]; tmp=os.path.join(os.path.dirname(OUT),'segs'); os.makedirs(tmp,exist_ok=True)
E=json.load(open('edit.json')); parts=[]
for i,s in enumerate(E['segs']):
    d=s['out']-s['in']; z=s['zoom']
    # punch-in: crop around the face (face centre ~ x540, y900 in the 1080x1920 frame)
    vf=(f"scale=1080:1920,crop={int(1080/z)//2*2}:{int(1920/z)//2*2}:{int((1080-1080/z)/2)}:{int(max(0,min(1920-1920/z,900-1920/z/2)))},scale=1080:1920,setsar=1,fps=30" if z>1 else "scale=1080:1920,setsar=1,fps=30")
    af=f"atrim=0:{d:.4f},pan=mono|c0=c0,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03"
    o=f"{tmp}/s{i:02d}.mp4"; parts.append(o)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(s['in']),'-t',f'{d+0.2:.3f}','-i',f"{RAW}/{s['file']}",
      '-vf',vf,'-af',af,'-frames:v',str(round(d*30)),'-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o.replace('.mp4','.mov')],check=True)
    parts[-1]=o.replace('.mp4','.mov')
open(f'{tmp}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt',
  '-af','highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=7',
  '-c:v','copy','-c:a','pcm_s16le','-ar','48000',OUT],check=True)
print('ok',OUT)
