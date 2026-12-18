# Lays a 2.4 s B-roll clip in a rounded window above the head when each tier is said.
# python3 broll.py <base.mov> <broll_dir> <out.mov>
import json, subprocess, sys, os
from PIL import Image, ImageDraw
base,BD,out=sys.argv[1:4]; E=json.load(open('edit.json'))
X,Y,WW,HH,D=240,150,600,338,2.4
# label -> (file, start second, crop filter before scaling)
SRC={'River':('river.mp4',2.0,''),'Bottled':('bottled.mp4',3.0,''),'Well':('well.mp4',0.5,''),
     'Chlorine':('chlorine.mp4',0.3,''),'Truck':('truck.mp4',2.0,'crop=900:507:880:260,'),'Sunlight':('sun.mp4',0.5,''),
     'Boiling':('boil.mp4',6.5,''),'AquaCore':('@aq',11.4,'crop=680:383:200:900,')}
mask=f'{BD}/mask.png'; m=Image.new('L',(WW,HH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,WW-1,HH-1),28,fill=255); m.save(mask)
ins=['-i',base]; fc=[]; last='0:v'; n=1
for ev in E['events']:
    if ev.get('type')!='item' or ev['label'] not in SRC: continue
    f,ss,crop=SRC[ev['label']]; st=round(ev['slot']-0.15,3)
    ins+=['-ss',str(ss),'-t',str(D),'-i',('../video-como-funciona/aquacore-how-it-works.mp4' if f=='@aq' else f'{BD}/{f}'),'-loop','1','-t',str(D),'-i',mask]
    a,b=n,n+1; n+=2
    fc.append(f"[{a}:v]{crop}scale={WW}:{HH}:force_original_aspect_ratio=increase,crop={WW}:{HH},fps=30,format=yuva420p[c{a}];[{b}:v]format=gray,scale={WW}:{HH}[m{a}];"
              f"[c{a}][m{a}]alphamerge,fade=t=in:st=0:d=0.2:alpha=1,fade=t=out:st={D-0.25}:d=0.25:alpha=1,setpts=PTS-STARTPTS+{st}/TB[w{a}];"
              f"[{last}][w{a}]overlay={X}:{Y}:eof_action=pass:enable='between(t,{st},{st+D})'[v{a}]")
    last=f'v{a}'
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','0:a','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','copy',out],check=True)
print('ok',out)
