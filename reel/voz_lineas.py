"""Monta una voz en off a partir de audios por frase (p. ej. ElevenLabs vía vidIQ) y genera tiempos.json.
Uso: python3 reel/voz_lineas.py <guion.json> <urls.json> <salida_dir> [tempo]
urls.json: lista de URLs MP3 en el mismo orden que guion.json["segments"].
Los tiempos por palabra se estiman proporcionalmente a la longitud de cada palabra."""
import json, os, re, subprocess, sys, urllib.request
g = json.load(open(sys.argv[1])); urls = json.load(open(sys.argv[2])); out = sys.argv[3]
tempo = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
os.makedirs(out, exist_ok=True); W = os.path.join(out, "_lineas"); os.makedirs(W, exist_ok=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
t = g.get("lead", 0.3); segs = []; parts = []
for i, (s, u) in enumerate(zip(g["segments"], urls)):
    mp3 = f"{W}/{i}.mp3"
    if not os.path.exists(mp3):
        subprocess.run(["curl","-sSL","--max-time","120","-o",mp3,u], check=True)
    wav = f"{W}/{i}.wav"
    subprocess.run(["ffmpeg","-v","error","-y","-i",mp3,"-ar","44100","-ac","1","-af",
        f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo}", wav], check=True)
    d = dur(wav)
    words = re.findall(r"[\w'’.,!?%-]+", re.sub(r"\[[^\]]*\]", "", s["text"]))
    total = sum(len(w)+2 for w in words) or 1; acc = 0; ws = []
    for w in words:
        ws.append({"w": w, "t": round(t + d*acc/total, 3)}); acc += len(w)+2
    segs.append({"id": s["id"], "start": round(t,3), "end": round(t+d,3), "words": ws})
    parts.append((t, wav)); t += d + s.get("pause_after", g.get("gap", 0.3))
total = t + g.get("tail", 4.6)
inp, flt = [], []
for j, (st, wav) in enumerate(parts):
    inp += ["-i", wav]; flt.append(f"[{j}]adelay={int(st*1000)}[a{j}]")
flt.append("".join(f"[a{j}]" for j in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[o]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(flt),"-map","[o]","-t",str(total),f"{out}/voz.wav"], check=True)
json.dump({"total": round(total,3), "segments": segs}, open(f"{out}/tiempos.json","w"), ensure_ascii=False, indent=1)
print("total", round(total,2))
