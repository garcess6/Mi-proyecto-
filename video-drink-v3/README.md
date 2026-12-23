# Drink it or don't (v3, con preguntas en voz IA)
Vicente responde; la voz IA (Kokoro af_heart, ai-lines.json) hace cada pregunta en su pausa.
Clips: IMG_3598–3608 (Drive "Aquacore video 8"); se usa el último intento de cada respuesta.
En la pastilla se corta en "25 liters" (no se dice "30 minutos": para Cryptosporidium hace falta más tiempo).
Sin gancho ni cierre grabados: el gancho y la pregunta final los hace la voz IA.
Pasos: build.py <raw> <transcripts.json> <tts_dir> → base.py <raw> <tts_dir> base.mov → audio.py base.mov mix.wav → node render.js base.mov out.mp4 mix.wav
