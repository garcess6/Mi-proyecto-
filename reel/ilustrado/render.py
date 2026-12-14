"""Renderiza un reel ilustrado. Uso (desde la raíz): python3 reel/ilustrado/render.py <carpeta> <en|fr> <salida.mp4>
<carpeta> contiene escenas.js, textos.json y guion-<lang>.json. Genera la voz (edge-tts) si falta <carpeta>/<lang>/voz.wav."""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
D_, L, OUT = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
VDIR = sys.argv[4] if len(sys.argv) > 4 else L   # carpeta de voz (p. ej. en11 = ElevenLabs)
MUSIC = os.environ.get("MUSIC")                  # pista de música real (opcional)
V2 = bool(MUSIC) or os.environ.get("V2") == "1"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
if not os.path.exists(f"{D_}/{VDIR}/voz.wav"):
    subprocess.run([sys.executable, "reel/voz_edge.py", f"{D_}/guion-{L}.json", f"{D_}/{L}"], check=True,
                   env={**os.environ, "SSL_CERT_FILE": "/root/.ccr/ca-bundle.crt"})
timing = json.load(open(f"{D_}/{VDIR}/tiempos.json")); tx = json.load(open(f"{D_}/textos.json"))[L]
cfg = {"timing": timing, "v2": V2, "ig": os.environ.get("IG")=="1", "scenes": os.path.relpath(f"{D_}/escenas.js", "reel/ilustrado"), **tx}
D = timing["total"]; FPS = 30; W = tempfile.mkdtemp()
node = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:540,height:960}},deviceScaleFactor:2}});
p.on('pageerror',e=>{{console.error('PAGE ERROR',e.message);process.exit(1)}});
await p.addInitScript(c=>{{window.CFG=c}}, {json.dumps(cfg)});await p.goto('file://{ROOT}/reel/ilustrado/{os.environ.get("BASE","base.html")}');
for(let i=0;i<{int(D*FPS)};i++){{await p.evaluate(t=>render(t),i/{FPS});await p.screenshot({{path:'{W}/f'+String(i).padStart(4,'0')+'.png'}});}}
await b.close();}})();"""
subprocess.run(["node", "-e", node], check=True)
if MUSIC:
    subprocess.run(["ffmpeg","-v","error","-y","-stream_loop","-1","-i",MUSIC,"-t",str(D+1),"-ar","44100","-ac","2",f"{W}/pad.wav"], check=True)
else:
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
clk_t = np.arange(int(.018*SR))/SR
rng0 = np.random.default_rng(7)
for s in timing["segments"]:  # split-flap clatter (board theme)
    fl = tx["text"].get(s["id"], {}).get("flip")
    if fl:
        st = max(0, s["start"]-.25); k = 0
        for r, ln in enumerate(fl):
            for ch in ln:
                if ch != ' ':
                    at = st + .12 + k*.035 + r*.05
                    c = (rng0.standard_normal(len(clk_t))*np.exp(-clk_t*260)*.22 + np.sin(2*np.pi*(900+rng0.integers(0,500))*clk_t)*np.exp(-clk_t*300)*.18).astype(np.float32)
                    i = int(at*SR); fx[i:i+len(c)] += c[:len(fx[i:i+len(c)])]
                k += 1
if V2:  # whoosh en cada cambio de escena
    rng = np.random.default_rng(1); n = int(.35*SR); tt = np.arange(n)/SR
    noise = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        c = 0.02 + 0.5*(i/n); a += c*(noise[i]-a); y[i] = a
    wh = y*np.sin(np.pi*tt/.35)**2*.35
    for s in timing["segments"][1:]:
        i = int(max(0, s["start"]-.3)*SR); fx[i:i+n] += wh[:len(fx[i:i+n])]
sf.write(f"{W}/fx.wav", fx, SR)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
vchain = "[1]aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80"
if V2:
    mix = (vchain + ",asplit=2[v][vd];[2]volume=0.55[mu];[mu][vd]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[m];")
else:
    mix = vchain + "[v];[2]volume=0.18[m];"
mix += f"[3]aformat=channel_layouts=stereo,volume=0.5[f];[v][m][f]amix=inputs=3:normalize=0,afade=t=out:st={D-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{W}/f%04d.png",
  "-i", f"{D_}/{VDIR}/voz.wav", "-i", f"{W}/pad.wav", "-i", f"{W}/fx.wav", "-filter_complex", mix,
  "-map", "0:v", "-map", "[a]", "-t", str(D), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
  "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
subprocess.run(["rm", "-rf", W]); print("OK ->", OUT)
