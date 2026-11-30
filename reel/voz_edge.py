"""Voz en off con voces neurales de Microsoft (edge-tts) + tiempos por palabra.
Uso: python3 reel/voz_edge.py guion.json salida_dir
guion.json: {"voice": "en-US-AndrewNeural", "rate": "-4%", "gap": 0.35, "lead": 0.4,
             "segments": [{"id": "hook", "text": "...", "pause_after": 0.6}, ...]}
Genera salida_dir/voz.wav y salida_dir/tiempos.json
([{id, start, end, words:[{w, t}]}], en segundos sobre la pista final).
"""
import asyncio, json, os, subprocess, sys, tempfile
import edge_tts

cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
W = tempfile.mkdtemp()

async def synth(i, text):
    for attempt in range(4):
        try:
            c = edge_tts.Communicate(text, cfg["voice"], rate=cfg.get("rate", "+0%"),
                                     pitch=cfg.get("pitch", "+0Hz"), proxy=PROXY, boundary="WordBoundary")
            words, mp3 = [], open(f"{W}/{i}.mp3", "wb")
            async for ch in c.stream():
                if ch["type"] == "audio": mp3.write(ch["data"])
                elif ch["type"] == "WordBoundary": words.append({"w": ch["text"], "t": ch["offset"] / 1e7})
            mp3.close()
            if words: return words
        except Exception as e:
            print("retry", i, e); await asyncio.sleep(2)
    raise SystemExit(f"no audio for segment {i}")

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

async def main():
    t = cfg.get("lead", 0.4); timings = []; parts = []
    for i, s in enumerate(cfg["segments"]):
        words = await synth(i, s["text"])
        wav = f"{W}/{i}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/{i}.mp3", "-ar", "44100", "-ac", "1",
                        "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", wav], check=True)
        d = dur(wav)
        # shift word times by the trimmed leading silence (estimate from first word offset)
        off = words[0]["t"]
        timings.append({"id": s["id"], "start": round(t, 3), "end": round(t + d, 3),
                        "words": [{"w": w["w"], "t": round(t + w["t"] - off, 3)} for w in words]})
        parts.append((t, wav)); t += d + s.get("pause_after", cfg.get("gap", 0.35))
    total = t + cfg.get("tail", 0.0)
    inputs, flt = [], []
    for j, (st, wav) in enumerate(parts):
        inputs += ["-i", wav]; flt.append(f"[{j}]adelay={int(st*1000)}[a{j}]")
    flt.append("".join(f"[a{j}]" for j in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(flt), "-map", "[o]",
                    "-t", str(total), f"{out}/voz.wav"], check=True)
    json.dump({"total": round(total, 3), "segments": timings}, open(f"{out}/tiempos.json", "w"), ensure_ascii=False, indent=1)
    for s in timings: print(f'{s["start"]:6.2f}-{s["end"]:6.2f} {s["id"]}')
    print("total", round(total, 2))

asyncio.run(main())
