# B-roll window above the head, one clip per section (crossfaded), laid over the base video.
# python3 broll.py <base.mov> <broll_dir> <out.mov>
import json, subprocess, sys
from PIL import Image, ImageDraw
base,BD,out=sys.argv[1:4]; E=json.load(open('edit.json'))
X,Y,WW,HH=150,225,780,330; R=WW/HH
AQ='../video-como-funciona/aquacore-how-it-works.mp4'
# role -> (file, start second, vertical position of the crop 0=top 1=bottom)
SRC={'cold':('micro.mp4',3.0,.5),'hook':('stream.mp4',0.5,.5),'intro':(AQ,12.0,.45),'tiny':('micro.mp4',3.0,.5),
     'animals':('cows2.mp4',0.5,.62),'boil':('@boil',1.0,.45),'filter':('glass.mp4',1.0,.55),'doubt':('stream2.mp4',0.3,.5),
     'close':('drink.mp4',3.0,.5)}
def path(f): return AQ if f==AQ else ('/tmp/claude-0/s/532014116860/scratchpad/broll/dl/boil.mp4' if f=='@boil' else f'{BD}/{f}')
mask=f'{BD}/mask5.png'; m=Image.new('L',(WW,HH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,WW-1,HH-1),28,fill=255); m.save(mask)
ins=['-i',base]; fc=[]; last='0:v'; n=1
for ev in E['events']:
    if ev['type'] not in SRC: continue
    f,ss,pos=SRC[ev['type']]; st=ev['s']; D=round(ev['e']-ev['s']+0.25,3)
    ins+=['-ss',str(ss),'-t',str(D),'-i',path(f),'-loop','1','-t',str(D),'-i',mask]
    a,b=n,n+1; n+=2
    crop=f"crop='min(iw,ih*{R})':'min(ih,iw/{R})':'(iw-min(iw,ih*{R}))/2':'(ih-min(ih,iw/{R}))*{pos}'"
    fc.append(f"[{a}:v]{crop},scale={WW}:{HH},fps=30,format=yuva420p[c{a}];[{b}:v]format=gray,scale={WW}:{HH}[m{a}];"
              f"[c{a}][m{a}]alphamerge,fade=t=in:st=0:d=0.2:alpha=1,fade=t=out:st={D-0.2}:d=0.2:alpha=1,setpts=PTS-STARTPTS+{st}/TB[w{a}];"
              f"[{last}][w{a}]overlay={X}:{Y}:eof_action=pass:enable='between(t,{st},{st+D})'[v{a}]")
    last=f'v{a}'
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','0:a','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','copy',out],check=True)
print('ok',out)
