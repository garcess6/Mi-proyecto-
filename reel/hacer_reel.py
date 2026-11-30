"""Genera un reel vertical 1080x1920 completo a partir de un JSON.

Uso (desde la raíz del repo): python3 reel/hacer_reel.py reel/guiones/<reel>.json
Pasos: material de broll/ (scenes) + overlay de texto (overlay.html) + voz Kokoro (voice) -> videos/<out>.mp4

JSON:
{
  "out": "videos/2026-12-02-mito-agua-clara-en.mp4", "lang": "en", "duration": 15,
  "tag": "Myth or fact?",
  "scenes": [{"clip": "pour_water", "ss": 1.0, "dur": 3.0, "x": 0.5, "sat": 1.0}],   # x: horizontal crop 0..1 for landscape clips
  "captions": [[0.2, 3.0, "Clear water is <b>safe</b> water?", "mid", "big"]],       # pos: top|mid|low ; cls: big|dark
  "stamp": [3.2, 6.0, "MYTH", "#ff3b30"],
  "end": {"at": 11.0, "title": "...", "cta": "...", "cta2": "..."},
  "source": "Data: ... · Footage: Pexels (...)",
  "voice": [[0.3, 3.0, "texto hablado"]]
}
"""
import json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg_path = os.path.abspath(sys.argv[1])
cfg = json.load(open(cfg_path))
os.chdir(ROOT)
W = tempfile.mkdtemp()
FPS, D = 30, cfg["duration"]

# 1) overlay frames (transparent PNG)
node = f"""
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:540,height:960}},deviceScaleFactor:2}});
await p.addInitScript(c=>{{window.CFG=c}}, {json.dumps(cfg)});
await p.goto('file://{ROOT}/reel/overlay.html');
for(let i=0;i<{int(D*FPS)};i++){{await p.evaluate(t=>render(t),i/{FPS});
await p.screenshot({{path:'{W}/o'+String(i).padStart(4,'0')+'.png',omitBackground:true}});}}
await b.close();}})();"""
subprocess.run(["node", "-e", node], check=True)

# 2) video scenes
inputs, filters = [], []
for i, s in enumerate(cfg["scenes"]):
    inputs += ["-ss", str(s.get("ss", 0)), "-t", str(s["dur"]), "-i", f"broll/{s['clip']}.mp4"]
    x = s.get("x", 0.5)
    filters.append(
        f"[{i}]scale=-2:1920,crop=1080:1920:(iw-1080)*{x}:0,setsar=1,fps={FPS},"
        f"eq=saturation={s.get('sat', 1.0)},trim=duration={s['dur']},setpts=PTS-STARTPTS[v{i}]")
n = len(cfg["scenes"])
filters.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1,trim=0:{D},setpts=PTS-STARTPTS[base]")
filters.append(f"[base][{n}]overlay=format=auto,format=yuv420p[v]")
inputs += ["-framerate", str(FPS), "-i", f"{W}/o%04d.png"]

# 3) voice
wav = f"{W}/vo.wav"
if cfg.get("voice"):
    vj = f"{W}/vo.json"
    json.dump({"lang": cfg["lang"], "duration": D, "segments": cfg["voice"], **({"voice": cfg["voice_name"]} if cfg.get("voice_name") else {})}, open(vj, "w"))
    subprocess.run([sys.executable, "reel/voz.py", vj, wav], check=True)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", str(D), "-i", "anullsrc=r=24000:cl=mono", wav], check=True)
inputs += ["-i", wav]

out = cfg["out"]
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filters),
                "-map", "[v]", "-map", f"{n+1}:a", "-af", "loudnorm=I=-14:TP=-1.5", "-t", str(D),
                "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", out], check=True)
subprocess.run(["rm", "-rf", W])
print("OK ->", out)
