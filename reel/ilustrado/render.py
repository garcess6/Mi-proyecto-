"""Renderiza un reel ilustrado. Uso (desde la raíz): python3 reel/ilustrado/render.py <carpeta> <en|fr> <salida.mp4>
<carpeta> contiene escenas.js, textos.json y guion-<lang>.json. Genera la voz (edge-tts) si falta <carpeta>/<lang>/voz.wav."""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
D_, L, OUT = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
if not os.path.exists(f"{D_}/{L}/voz.wav"):
    subprocess.run([sys.executable, "reel/voz_edge.py", f"{D_}/guion-{L}.json", f"{D_}/{L}"], check=True,
                   env={**os.environ, "SSL_CERT_FILE": "/root/.ccr/ca-bundle.crt"})
timing = json.load(open(f"{D_}/{L}/tiempos.json")); tx = json.load(open(f"{D_}/textos.json"))[L]
cfg = {"timing": timing, "scenes": os.path.relpath(f"{D_}/escenas.js", "reel/ilustrado"), **tx}
D = timing["total"]; FPS = 30; W = tempfile.mkdtemp()
node = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:540,height:960}},deviceScaleFactor:2}});
p.on('pageerror',e=>{{console.error('PAGE ERROR',e.message);process.exit(1)}});
await p.addInitScript(c=>{{window.CFG=c}}, {json.dumps(cfg)});await p.goto('file://{ROOT}/reel/ilustrado/base.html');
for(let i=0;i<{int(D*FPS)};i++){{await p.evaluate(t=>render(t),i/{FPS});await p.screenshot({{path:'{W}/f'+String(i).padStart(4,'0')+'.png'}});}}
await b.close();}})();"""
subprocess.run(["node", "-e", node], check=True)
subprocess.run([sys.executable, "reel/pad_musica.py", f"{W}/pad.wav", str(D + 1)], check=True)
SR = 44100; t = np.arange(int(.25 * SR)) / SR
pop = (np.sin(2*np.pi*620*t*(1-t*1.5)) * np.exp(-t*28) * .5).astype(np.float32)
fx = np.zeros(int((D + 1) * SR), np.float32)
for s in timing["segments"]:
    if "stamp" in tx["text"].get(s["id"], {}):
        i = int(max(0, s["start"] - .2) * SR); fx[i:i+len(pop)] += pop
tick = (np.sin(2*np.pi*1800*t[:int(.05*SR)]) * np.exp(-t[:int(.05*SR)]*90) * .6).astype(np.float32)
for s in timing["segments"]:
    if tx["text"].get(s["id"], {}).get("tick"):
        for k in range(3):
            i = int((s["start"] - .25 + k*.75) * SR); fx[i:i+len(tick)] += tick
sf.write(f"{W}/fx.wav", fx, SR)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{W}/f%04d.png",
  "-i", f"{D_}/{L}/voz.wav", "-i", f"{W}/pad.wav", "-i", f"{W}/fx.wav", "-filter_complex",
  "[1]aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80[v];"
  "[2]volume=0.18[m];[3]aformat=channel_layouts=stereo,volume=0.5[f];"
  f"[v][m][f]amix=inputs=3:normalize=0,afade=t=out:st={D-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5[a]",
  "-map", "0:v", "-map", "[a]", "-t", str(D), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
  "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
subprocess.run(["rm", "-rf", W]); print("OK ->", OUT)
