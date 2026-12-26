# Panel de métricas (Instagram + TikTok)

- `datos.json`: datos sacados de Metricool (brand 8452746) con `getAnalyticsDataByMetrics`:
  Instagram Reels IGRE02,03,06,23,11,10,07,12,21,30 · TikTok TKPO02,05,03,07,08,09,10 · seguidores IGEV01, TKEV07.
  En `insights` van 4–6 frases con lo que funciona (solo con datos, nada inventado).
- `python3 panel/build.py` genera `index.html` (abre sin servidor) y se captura a `panel.jpg`.
- Se actualiza solo los lunes con la tarea programada «AquaCore: noticias y panel».
