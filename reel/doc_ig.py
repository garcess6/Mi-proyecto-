"""IG documental: plano real + voz por frases. Uso: python3 reel/doc_ig.py reel/ig-X/doc.json
Genera la config de montaje_v2 desde en11/tiempos.json (subtítulos frase a frase) y monta."""
import json, re, subprocess, sys, os
P = json.load(open(sys.argv[1])); d = os.path.dirname(sys.argv[1])
tm = json.load(open(f"{d}/en11/tiempos.json")); segs = tm["segments"]; D = round(tm["total"] + 0.6, 2)
HL = {w.lower() for w in P.get("hl", [])}
def fmt(ws):
    out = []
    for w in ws:
        k = re.sub(r"[^\w']", "", w).lower()
        out.append(f"<b>{w}</b>" if (k in HL or re.search(r"\d", w)) else w)
    return " ".join(out)
caps = []
for s in segs:
    if s["id"] == "end": continue
    ws = s["words"]; cls = "big" if s["id"] in P.get("big", []) else ("q" if s["id"] in P.get("q", []) else "")
    if cls == "big": caps.append([ws[0]["t"], s["end"] + 0.35, fmt([w["w"] for w in ws]), "big"]); continue
    chunk = []
    for i, w in enumerate(ws):
        chunk.append(w)
        brk = len(chunk) >= 6 or (re.search(r"[.,?!:]$", w["w"]) and len(chunk) >= 3) or i == len(ws) - 1
        if brk:
            a = chunk[0]["t"]; b = ws[i + 1]["t"] if i + 1 < len(ws) else s["end"] + 0.3
            caps.append([a, b, fmt([x["w"] for x in chunk]), cls]); chunk = []
scenes = []
for j, s in enumerate(segs):
    a = 0 if j == 0 else s["start"]; b = segs[j + 1]["start"] if j + 1 < len(segs) else D
    shots = P["shots"][s["id"]]; n = len(shots)
    for k, sh in enumerate(shots):
        dur = round((b - a) / n, 3)
        scenes.append({"clip": sh[0], "ss": sh[1], "dur": dur, "x": sh[2] if len(sh) > 2 else 0.5,
                       "grade": ("doc" if P["end"].get("brand") else "end") if s["id"] == "end" else (sh[3] if len(sh) > 3 else "doc")})
endseg = [s for s in segs if s["id"] == "end"][0]
cfg = {"out": P["out"], "duration": D, "scenes": scenes, "captions": caps,
       "end": {"at": endseg["start"], "title": P["end"]["title"], "cta": P["end"]["cta"], "brand": P["end"].get("brand", False)},
       "source": P["source"], "pill": P.get("pill"), "fadeOut": [D - 0.6, D],
       "audio": [{"file": f"{d}/en11/voz.wav", "at": 0, "vol": 1.0},
                 {"file": "reel/audio/musica-historia.mp3", "at": 0, "vol": 0.16, "fadein": 1.0, "fadeout_at": D - 2},
                 {"file": "reel/audio/viento.wav", "at": 0, "vol": 0.07, "fadein": 1.0, "fadeout_at": D - 2}]}
json.dump(cfg, open(f"{d}/montaje.json", "w"), indent=1)
subprocess.run(["python3", "reel/montaje_v2.py", f"{d}/montaje.json"], check=True)
