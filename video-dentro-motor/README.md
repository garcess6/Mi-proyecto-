# Motor común de los reels «What's inside your water?»

Cada reel es una carpeta `video-dentro-<tema>/` con `guion.json` (frases, escena y etiqueta) y `escenas.js` (dibujos).
Desde esa carpeta:

    KOKORO_DIR=<carpeta con kokoro-v1.0.onnx y voices-v1.0.bin> python3 ../video-dentro-motor/tts.py
    python3 ../video-dentro-motor/mix.py
    node ../video-dentro-motor/render.js --stills 2,10,20   # revisar antes
    node ../video-dentro-motor/render.js                    # reel.mp4

- `tts.py`: voz y subtítulos. Los subtítulos salen del guion, no de whisper. Si dura menos de 46 s, habla más despacio.
- `base.html`: fondo, piezas (vaso, bacteria, olla, cubito…) y funciones. `S.<escena>={init(g), up(l,o,t,i)}`: `l` = segundos desde que empieza la escena.
- Etiquetas en guion.json: `tag`, `tagAt` (retraso), `tag2` + `tag2At` (cambio a mitad de frase).
