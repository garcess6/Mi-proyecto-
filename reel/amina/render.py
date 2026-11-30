"""Renderiza 'Un día de Amina' (ilustrado) a MP4. Uso: python3 reel/amina/render.py en|fr"""
import json, os, subprocess, sys, tempfile
L = sys.argv[1]; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
timing = json.load(open(f"reel/amina/{L}/tiempos.json")); tx = json.load(open("reel/amina/textos.json"))[L]
cfg = {"timing": timing, **tx}; D = timing["total"]; FPS = 30; W = tempfile.mkdtemp()
node = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:540,height:960}},deviceScaleFactor:2}});
await p.addInitScript(c=>{{window.CFG=c}}, {json.dumps(cfg)});await p.goto('file://{ROOT}/reel/amina/amina.html');
for(let i=0;i<{int(D*FPS)};i++){{await p.evaluate(t=>render(t),i/{FPS});await p.screenshot({{path:'{W}/f'+String(i).padStart(4,'0')+'.png'}});}}
await b.close();}})();"""
subprocess.run(["node", "-e", node], check=True)
# music bed (original pad) + soft pops on time stamps
subprocess.run([sys.executable, "reel/pad_musica.py", f"{W}/pad.wav", str(D + 1)], check=True)
import numpy as np, soundfile as sf
SR = 44100; t = np.arange(int(.25 * SR)) / SR
pop = (np.sin(2*np.pi*620*t*(1-t*1.5)) * np.exp(-t*28) * .5).astype(np.float32)
fx = np.zeros(int((D + 1) * SR), np.float32)
for s in timing["segments"]:
    if "stamp" in tx["text"].get(s["id"], {}):
        i = int((s["start"] - .2) * SR); fx[i:i+len(pop)] += pop
sf.write(f"{W}/fx.wav", fx, SR)
out = f"videos/2026-12-amina-{L}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{W}/f%04d.png",
  "-i", f"reel/amina/{L}/voz.wav", "-i", f"{W}/pad.wav", "-i", f"{W}/fx.wav", "-filter_complex",
  "[1]aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.0[v];"
  "[2]volume=0.18[m];[3]aformat=channel_layouts=stereo,volume=0.5[f];"
  f"[v][m][f]amix=inputs=3:normalize=0,afade=t=out:st={D-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5[a]",
  "-map", "0:v", "-map", "[a]", "-t", str(D), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
  "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
subprocess.run(["rm", "-rf", W]); print("OK ->", out)
