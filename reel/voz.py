"""Genera una pista de voz en off sincronizada por segmentos con Kokoro TTS.

Uso: python3 reel/voz.py guion.json salida.wav
guion.json: {"lang": "en"|"fr", "voice": "...", "duration": 15,
             "segments": [[inicio_s, fin_s, "texto"], ...]}
Cada segmento empieza en inicio_s; si no cabe antes de fin_s se acelera (máx. 1.35x).
"""
import json, sys, os
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

M = os.path.expanduser("~/.cache/kokoro")
cfg = json.load(open(sys.argv[1]))
lang = cfg.get("lang", "en")
voice = cfg.get("voice") or {"en": "am_michael", "fr": "ff_siwis"}[lang]
code = {"en": "en-us", "fr": "fr-fr"}[lang]
k = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")

SR = 24000
track = np.zeros(int(cfg["duration"] * SR), dtype=np.float32)
for start, end, text in cfg["segments"]:
    speed = cfg.get("speed", 1.0)
    while True:
        audio, sr = k.create(text, voice=voice, speed=speed, lang=code)
        if len(audio) / sr <= (end - start) or speed >= 1.35:
            break
        speed = round(speed + 0.05, 2)
    a = int(start * SR)
    b = min(len(track), a + len(audio))
    track[a:b] += audio[: b - a]
    print(f"{start:>5.1f}s  {len(audio)/sr:4.1f}s  x{speed}  {text}")
sf.write(sys.argv[2], track, SR)
