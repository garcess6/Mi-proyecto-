# What's inside your water? — episodio 1 (prueba, estilo @thebesecrets)

Gratis: dibujos SVG por código + voz Kokoro (af_heart) + palabras con whisper + render Playwright/ffmpeg.

    python3 tts.py      # guion.json -> voice.wav, timing.json, words.json
    python3 mix.py      # voz + música suave + whoosh en cada cambio de escena -> mix.wav
    node render.js      # reel.html -> reel.mp4 (1080x1920, 30 fps, 53 s)
    node render.js --stills 2,16,30   # capturas para revisar

Fuentes (para el texto del post): WHO Guidelines for Drinking-water Quality (0 E. coli en 100 mL) ·
WHO drinking-water fact sheet (1.700 millones, datos de 2022; diarrea, cólera, tifoidea) · US EPA Method 1604 (filtro de membrana, ~24 h a 35 °C).
