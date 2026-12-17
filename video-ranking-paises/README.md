# Video 1 — "Safe water at home · 10 countries ranked"

Montaje a partir de las 12 tomas en bruto (carpeta de Drive "Aquacore - Video 1").

Pipeline:
1. `build_edit.py <transcripts.json> <raw_dir>` — a partir de las marcas de tiempo de cada palabra (Whisper), corta los silencios, quita repeticiones y escribe `edit.json` (segmentos, zooms, eventos de banderas y subtítulos).
2. `base.py <raw_dir> <base.mov>` — corta y une las tomas (1080x1920, 30 fps) con punch-ins alternos y la voz limpia y normalizada.
3. `audio.py <base.mov> <mix.wav>` — música sintetizada + efectos (pop, whoosh, ding) sincronizados, con ducking bajo la voz.
4. `node render.js <base.mov> <out.mp4> <mix.wav>` — dibuja `overlay.html` (ranking, banderas, subtítulos, cierre) fotograma a fotograma y lo compone encima.
   `node render.js --stills 5,20 <base.mov>` genera capturas de comprobación.

Datos: WHO/UNICEF JMP 2024, agua potable "safely managed" (ver `../guiones/datos-jmp-2024.csv`).
