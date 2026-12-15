# Vídeo "How AquaCore works" (inglés, 9:16, ~50 s)

- `aquacore-how-it-works.mp4` — vídeo final (1080×1920, 30 fps, voz en inglés y subtítulos integrados).
- `narration.json` — guion de la voz en off (`say`) y texto de subtítulos (`cap`).
- `animation.html` — la animación (canvas). Para previsualizar hace falta inyectar `timing.json` (lo hace `render.js`).
- `render.js` — renderiza: `node render.js 30` (MP4) o `node render.js 30 --stills 5,12,30` (capturas).
- `voice.wav` / `timing.json` — voz generada con Kokoro (voz `af_heart`) y tiempos de cada frase.
- `music.py` → `music.wav` — música ambiental suave generada por código (sin derechos de terceros).
- `mix.wav` — voz + música (la música baja sola cuando habla la voz). `render.js` usa este archivo si existe.

Para cambiar el texto: editar `narration.json`, regenerar la voz (script de Kokoro) y volver a renderizar.
