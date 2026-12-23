# Cuts the raw takes per edit.json into one vertical 1080x1920 30fps base video with cleaned voice,
# then lays the AI-voice country names (edit.json "tts") on top.
# usage: base.py <raw_dir> <tts_dir> <base.mov>
import json, subprocess, sys, os
RAW=sys.argv[1]; TTS=sys.argv[2]; OUT=sys.argv[3]; tmp=os.path.join(os.path.dirname(os.path.abspath(OUT)),'segs'); os.makedirs(tmp,exist_ok=True)
E=json.load(open('edit.json')); parts=[]
for i,s in enumerate(E['segs']):
    d=s['out']-s['in']; z=s['zoom']; h=s.get('hold',0)
    vf=(f"scale=1080:1920,crop={int(1080/z)//2*2}:{int(1920/z)//2*2}:{int((1080-1080/z)/2)}:{int(max(0,min(1920-1920/z,900-1920/z/2)))},scale=1080:1920,setsar=1,fps=30" if z>1 else "scale=1080:1920,setsar=1,fps=30")
    af=f"atrim=0:{d:.4f},pan=mono|c0=c0,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03"
    for ma,mb in s.get('mute',[]): af+=f",volume=0:enable='between(t,{ma-s['in']:.3f},{mb-s['in']:.3f})'"
    if h: vf+=f",tpad=stop_mode=clone:stop_duration={h}"; af+=f",apad=pad_dur={h}"
    o=f"{tmp}/s{i:02d}.mov"; parts.append(o)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(s['in']),'-t',f'{d+0.2:.3f}','-i',f"{RAW}/{s['file']}",
      '-vf',vf,'-af',af,'-frames:v',str(round((d+h)*30)),'-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',o],check=True)
open(f'{tmp}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
cat=f'{tmp}/cat.mov'
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt',
  '-af','highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=7',
  '-c:v','copy','-c:a','pcm_s16le','-ar','48000',cat],check=True)
inp=['-i',cat]; fc=[]; labs=[]
for j,t in enumerate(E.get('tts',[])):
    inp+=['-i',f"{TTS}/{t['key']}.wav"]; ms=int(t['at']*1000)
    fc.append(f"[{j+1}:a]aresample=48000,pan=mono|c0=c0,loudnorm=I=-19:TP=-3,adelay={ms}[t{j}]"); labs.append(f'[t{j}]')
if labs:
    fc.append(f"[0:a]{''.join(labs)}amix=inputs={len(labs)+1}:normalize=0:duration=first[a]")
    subprocess.run(['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','0:v','-map','[a]','-c:v','copy','-c:a','pcm_s16le','-ar','48000',OUT],check=True)
else: os.replace(cat,OUT)
print('ok',OUT)
