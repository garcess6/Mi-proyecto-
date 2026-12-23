# Stories diarias (estilo highlights: blanco, iconos de línea negro + azul)

Sin créditos: animación por código + voz Kokoro (af_heart).

    python3 tts.py dia-01/1-cuando.json      # voz + tiempos  (.voice.wav, .timing.json)
    python3 mix.py dia-01/1-cuando           # voz + música + pops  (.mix.wav)
    node render.js dia-01/1-cuando           # vídeo 1080x1920 (.mp4)
    node render.js dia-01/1-cuando --stills 2,6   # capturas para revisar

Cada story es un JSON con `series` (pastilla de arriba), `steps` (barra opcional) y `beats`
(frase hablada `say`, subtítulo `cap`, palabras en azul `hi`, iconos `art`, etiquetas `tags`, fuente `src`).
Iconos disponibles: ver `ART` en story.html.

## Día 1
1. When to use it (4 momentos) — fuente CDC (agua tras inundaciones)
2. How many tablets? — CDC / Ready.gov: 1 galón (3,8 L) por persona y día, reserva de 2 semanas
3. Boil or tablet? — CDC: hervir 1 min (3 min por encima de 2.000 m)

Fuente: Nunito (SIL Open Font License, fonts/OFL.txt).

## Días 2–5 (enero)
- dia-02 (2 ene, agua embotellada): check the seal · store it right · no bottles left? — CDC Yellow Book, CDC, Ready.gov
- dia-03 (5 ene, tier list): clear ≠ safe · filter or tablet? · chlorine or chlorine dioxide? — CDC, Minnesota Dept. of Health
- dia-04 (7 ene, safari): ice abroad · brush safe · pack it — CDC, CDC Yellow Book
- dia-05 (8 ene, arroyo): meet Giardia · higher up? boil longer · ask us — CDC, Minnesota Dept. of Health

## Días 6–9 (enero)
- dia-06 (13 ene, ranking): 1 in 4 · what is safe water? · good news — WHO/UNICEF JMP 2025
- dia-07 (16 ene, África): what is basic water? · surface water (DR Congo 7,7 %) · pilot program — JMP
- dia-08 (19 ene, tier list A): boiling ≠ clean · cold tap only · boil water advisory — CDC, EPA
- dia-09 (22 ene, arroyo A): meet Crypto · 45 min vs 10 días · save this (3 reglas) — CDC

Regla: 3 stories (10:00, 10:01, 10:02) solo los días de vídeos en los que sale Vicente hablando.
- dia-00 (30 dic, Drink it or not): coffee abroad (CDC Yellow Book) · got a well? (CDC well testing) · your score / 9
- dia-10 (26 ene, Drink it or not A): clean hands (CDC) · emergency water: store more for pets/pregnant/sick/hot (CDC) · unsafe tap: cooking, ice, teeth (CDC Yellow Book)
