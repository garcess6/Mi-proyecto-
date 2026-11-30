"""Montaje v2 (estándares de ESTANDARES-VIDEO.md): cortes secos, grado por escena, grano,
subtítulos frase a frase (overlay2.html) y mezcla de varias capas de audio.
Uso (desde la raíz): python3 reel/montaje_v2.py reel/guiones/<reel>.json

JSON: {"out": "...mp4", "duration": 32,
  "scenes": [{"clip":"champagne","ss":1.2,"dur":1.6,"x":0.5,"grade":"warm|doc|end"}],
  "captions": [[a,b,"html"]], "end": {"at":26.6,"title":"...","cta":"..."}, "source": "...",
  "fadeOut": [31.2, 32],
  "audio": [{"file":"reel/audio/navidad.wav","at":0,"vol":1.0,"fadein":0,"fadeout_at":null}]}
"""
import json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.abspath(sys.argv[1]))); os.chdir(ROOT)
W = tempfile.mkdtemp(); FPS = 30; D = cfg["duration"]

node = f"""const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:540,height:960}},deviceScaleFactor:2}});
await p.addInitScript(c=>{{window.CFG=c}}, {json.dumps(cfg)});
await p.goto('file://{ROOT}/reel/overlay2.html');
for(let i=0;i<{int(round(D*FPS))};i++){{await p.evaluate(t=>render(t),i/{FPS});
await p.screenshot({{path:'{W}/o'+String(i).padStart(4,'0')+'.png',omitBackground:true}});}}
await b.close();}})();"""
subprocess.run(["node", "-e", node], check=True)

GRADE = {
    "warm": "eq=saturation=1.12:contrast=1.04:gamma=0.98,colorbalance=rs=.05:gs=.01:bs=-.04:rm=.04:bm=-.03",
    "doc":  "eq=saturation=0.86:contrast=1.07:gamma=0.97,colorbalance=rs=.03:bs=-.03:rh=.02",
    "end":  "eq=saturation=0.7:contrast=1.02:brightness=-0.04,gblur=sigma=4",
}
inp, flt = [], []
for i, s in enumerate(cfg["scenes"]):
    inp += ["-ss", str(s.get("ss", 0)), "-t", str(s["dur"] + 0.2), "-i", f"broll/{s['clip']}.mp4"]
    flt.append(f"[{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{s.get("x",0.5)}:(ih-1920)/2,setsar=1,fps={FPS},"
               f"{GRADE[s.get('grade','doc')]},trim=duration={s['dur']},setpts=PTS-STARTPTS[v{i}]")
n = len(cfg["scenes"])
flt.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1,noise=alls=5:allf=t+u,trim=0:{D},setpts=PTS-STARTPTS[base]")
inp += ["-framerate", str(FPS), "-i", f"{W}/o%04d.png"]
flt.append(f"[base][{n}]overlay=format=auto,format=yuv420p[v]")
a_labels = []
for j, a in enumerate(cfg["audio"]):
    idx = n + 1 + j; inp += ["-i", a["file"]]
    chain = f"[{idx}]aresample=44100,aformat=channel_layouts=stereo,volume={a.get('vol',1.0)}"
    if a.get("fadein"): chain += f",afade=t=in:d={a['fadein']}"
    if a.get("fadeout_at") is not None:
        chain += f",afade=t=out:st={a['fadeout_at'] - a['at']}:d={a.get('fadeout_d',1.5)}"
    chain += f",adelay={int(a['at']*1000)}|{int(a['at']*1000)}[a{j}]"
    flt.append(chain); a_labels.append(f"[a{j}]")
flt.append("".join(a_labels) + f"amix=inputs={len(a_labels)}:normalize=0,atrim=0:{D},"
           f"afade=t=out:st={D-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5[a]")
os.makedirs(os.path.dirname(cfg["out"]), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[v]", "-map", "[a]",
                "-t", str(D), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", cfg["out"]], check=True)
subprocess.run(["rm", "-rf", W]); print("OK ->", cfg["out"])
