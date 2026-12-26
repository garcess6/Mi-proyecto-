# What's inside your water? — «Sugar, salt and clean water» (suero oral, ORS)

Bloque B («lo que pasa dentro de tu cuerpo»). Gratis: SVG + voz Kokoro + whisper + Playwright/ffmpeg.

    KOKORO_DIR=<carpeta del modelo> python3 tts.py && python3 mix.py && node render.js

En words.json se corrigió a mano «weight and fluid» → «weight in fluid» (error de whisper): repetirlo si se regenera.
`tag2`/`tag2At` en guion.json: la etiqueta cambia a esos segundos de la frase.

## Fuentes (leídas en el documento original el 26 dic 2026)
| Dato | Fuente |
|---|---|
| Azúcar y sodio se absorben 1:1 en el intestino delgado, y el agua detrás | WHO, *Oral Rehydration Salts: Production of the new ORS* |
| 75 mmol/L de glucosa y 75 de sodio | Mismo documento |
| Ha contribuido mucho a bajar las muertes por diarrea («saves lives») | Mismo documento |
| Más de 10 % del peso perdido en líquido = deshidratación grave (niños) | WHO, *The treatment of diarrhoea* |
| Más del 90 % de los casos de deshidratación por diarrea aguda, salvo la grave | Mismo manual |
| 443.832 muertes al año de menores de 5 años («around 444,000»); ORS = agua limpia, azúcar y sal | WHO, ficha *Diarrhoeal disease* (7 mar 2024) |

La frase final («the hard part is the clean water») es una postura, no una cifra.
