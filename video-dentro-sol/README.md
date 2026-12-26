# What's inside your water? — «6 hours in the sun» (desinfección solar, SODIS)

Bloque D («esto es lo que hacen para…»). Gratis: SVG + voz Kokoro + whisper + Playwright/ffmpeg.

    KOKORO_DIR=<carpeta del modelo> python3 tts.py && python3 mix.py && node render.js

`tagAt`, `tag2` y `tag2At` en guion.json: retraso y cambio de la etiqueta (segundos desde el inicio de la frase).
Están también en timing.json; tts.py los conserva.

## Fuentes (leídas en el documento original el 26 dic 2026)
| Dato | Fuente |
|---|---|
| UV daña los ácidos nucleicos e impide que se multipliquen; la luz provoca oxidación que daña la célula | WHO, *Compendium of drinking-water systems and technologies*, ficha H.9 (p. 168) |
| Máx. ~10 cm de agua; no quita químicos; no usar con lluvia continua; beber en 24 h | Misma ficha H.9 |
| 6 horas de sol, o 2 días si está nublado; el agua debe estar relativamente clara | WHO, *Household water treatment… after emergencies* (hwt-after-emergencies.pdf) |
| Botella tumbada, para que entre más UV | WHO, *Managing Water in the Home* (WHO/SDE/WSH/02.07) |

Ojo: la ficha H.9 da «al menos 6 h con cielo 50 % nublado»; los 2 días son para sol tapado por nubes. El caption lo dice así.
