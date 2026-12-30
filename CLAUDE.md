# Instrucciones para Claude: AquaCore Global (contenido de Vicente)

Vicente trabaja en AquaCore Global: pastillas de **dióxido de cloro** para potabilizar agua
(**1 pastilla · 25 litros · 30 minutos**). Habla en español; el contenido se publica en **inglés**.

## Cuentas y herramientas
- Instagram **@aquacoreglobal** y TikTok **@aquacoreglobal**, siempre por **Metricool** (blogId / brandId `8452746`).
- Metricool muestra las horas en Africa/Lagos (+9 h respecto a California). Al programar, usa siempre
  `timezone: America/Los_Angeles`. **Todas las horas que se le dicen a Vicente son de California.**
- `updateScheduledPost` necesita `id` + `uuid` y la info completa; el `id` cambia en cada cambio, el `uuid` no.
- No hay herramienta para borrar posts programados: Vicente los borra en Metricool → Planner → papelera (Delete).
- Medios para Metricool: enlaces `raw.githubusercontent.com/garcess6/Mi-proyecto-/<commit completo>/...`.
- Instagram y Drive están bloqueados en la red: para traer un vídeo, `vidiq_video_upload` con el enlace
  (gratis) y luego `curl` del enlace de storage.googleapis.com.
- **vidIQ de pago:** di antes el coste en créditos y espera un "sí". `vidiq_video_upload` y `vidiq_job_poll` son gratis.

## Reglas de contenido (no negociables)
- **Nada falso.** Cada cifra con fuente verificada (WHO/UNICEF JMP, CDC, EPA, EFSA…) y fuente en el texto.
- AquaCore solo se presenta contra bacterias. No decir nada de Giardia/Crypto, agua turbia, "100 % seguro" ni
  "elimina todo". Sin comparar marcas ni precios de tratamiento de agua.
- Bebidas de marca (Red Bull, Monster…): solo datos de la etiqueta oficial u organismos; sin burlas.
  El ensayo JAHA 2019 no fue con ninguna marca.
- Contenido con IA: Instagram `isAiGenerated: true`, TikTok `isAigc: true`. Texto "AI voice for the questions" si la hay.
- Los posts de Instagram van **sin colaborador** (Vicente lo añade después). Rutas de la app de IG en inglés.

## Vídeos donde sale Vicente hablando
- Todo guion lleva **3 ganchos para elegir** (A/B/C); Vicente graba los 3 y se elige en edición.
- Siempre **dos versiones**: **B con gancho** (sale primero) y **A sin gancho** (unas 2 semanas después).
  Las dos a Instagram + TikTok, a las 10:00.
- Edición: última toma de cada bloque · su voz más alta que la de IA · sin fundido/blur al empezar ·
  textos en la zona segura sin taparle la cara · **pocos cambios de plano** (que parezca una sola grabación,
  sin zooms ni planos prestados) · fuera los momentos en que toca el móvil o hace ruidos.
- **Zona segura:** antes de programar, revisa capturas con `herramientas/zona-segura/zona.py` (nada en la cabecera, abajo ni
  en los botones de la derecha; ojos de Vicente hacia el 30–35 % de la altura).
- Color de marca de los reels: cian `#1fd3ff`. Portadas en `portadas/` (Vicente elige entre 3 opciones).
- Avisa con PushNotification cuando los vídeos estén listos.

## Stories
- **Solo los días con vídeo de Vicente hablando** (no los vídeos hechos con IA): 3 stories a las 10:00, 10:01 y 10:02.
- Instagram STORY, `isAiGenerated: true`, sin texto. No repiten el reel: dan información extra con fuente.
- Se hacen con código y gratis en `stories/` (ver `stories/README.md`). Color azul `#2f80d6`.

## Reels ilustrados «What's inside your water?»
- **2 por semana** (más 2 vídeos de Vicente hablando), a las 10:00, en días sin vídeo de Vicente (preferencia martes y sábado). Instagram + TikTok, sin stories.
- Estilo @thebesecrets (ver `ideas-ilustrados/README.md`), hecho gratis con el motor de `video-dentro-agua/`.
- Tarea programada «AquaCore: reels ilustrados semanales» (domingos): los hace, los sube y los anota en `calendario/reels-pendientes.md`, pero **NO los programa**.

## Carruseles (Instagram)
- Unos **2 por semana**, a las 10:00, en días sin otro post. Se hacen gratis con código en `carruseles/` (1080×1350); planning en `carruseles/PLANNING.md`.
- Tipos: noticia de la semana, mito vs realidad, lista de errores, el experto puntúa, comparativo, guía para guardar, humor de viajes.
- Fuente en cada diapositiva. `isAiGenerated: false` (sin imágenes de IA). En el calendario van en azul (clase `car`).
- **Vicente aprueba cada carrusel antes de programarlo.**
- **«This week in water»** (`carruseles/noticias-semana/`, estilo @wealth: foto a sangre + una frase grande en amarillo, 1080×1350).
  Desde febrero, reparto semanal: 2 vídeos IA + 2 de Vicente + 1 carrusel + 1 «This week in water» si hay 5 noticias o más con fuente
  (de `guiones/noticias/`); si no, ese hueco es otro carrusel. Fotos reales gratis (Pexels, organismos públicos) mezcladas con
  imágenes de IA desde el 3 ene 2027: con IA solo paisajes o escenas genéricas, nunca personas reales ni escenas que parezcan la noticia;
  "AI image" en la foto y `isAiGenerated: true` si lleva alguna. Cada foto lleva su fuente.
- «Ocultar likes» no existe en Metricool: Vicente lo hace a mano en la app de Instagram (post → ⋯ → Hide like count).

## Aprobación (Vicente, 26 dic 2026)
- **Todo vídeo hecho con IA lo aprueba Vicente antes de programarse o publicarse.** Que no conteste no es una aprobación. Los vídeos donde sale él y que ya están programados no necesitan otra aprobación.
- Vicente trabaja desde el móvil y no puede abrir las conversaciones de las tareas programadas. Todo lo relevante (vídeos, guiones, dudas, fallos) se envía a su **conversación central**, `session_01C2WTza1QKeKdSJ3EgvyQKR`, con `send_message`. Allí aprueba y desde allí se programa.

## Cambios en lo ya programado
- **Nunca cambiar un post ya programado en Metricool (vídeo, texto, hora…) sin que Vicente lo apruebe antes.**
  Primero se le enseña una comparativa ANTES / AHORA (capturas con la zona segura) y se espera su "sí" para cada vídeo.
  Que pida "analízalos y cámbialos" no basta: se preparan los cambios, se enseñan y se espera.

## Calendario
- `calendario/calendario.html` → se renderiza a `calendario.png/jpg`. Solo lo que se publica solo:
  **los borradores no aparecen** (Vicente cree que se van a publicar).
- **Los vídeos hechos con IA (sin Vicente) van en violeta**, para distinguirlos de los suyos (cian): violeta fuerte `#9333ea` en
  Instagram (clase `ig`), que es la red que más le importa ahora, y violeta apagado en TikTok (clase `tt`). Vale para cualquier calendario.
  Un vídeo de Vicente con voz de IA solo en las preguntas sigue siendo suyo (cian).
- Después de programar o mover algo, actualiza el calendario y vuelve a renderizarlo.

## Comentarios y DMs
- Respuestas con la voz de Vicente según `comentarios/RESPUESTAS.md`. Las aprueba y publica él. Precio y envíos, siempre por DM.
- Leer comentarios con vidIQ cuesta 5 créditos por post: decir el coste antes. Gratis si Vicente manda capturas.

## Dónde está cada cosa
- `guiones/VOZ.md`: cómo escribe y habla Vicente. **Todo guion, texto de reel o caption debe sonar a él.**
- `guiones/`: guiones por grabar (`grabar-febrero.md` es la tanda actual) y `PENDIENTES.md`.
- `guiones/noticias/`: propuestas diarias de guion a partir de noticias (tarea programada).
- `panel/`: panel de métricas de Instagram y TikTok (`panel/index.html`, datos en `panel/datos.json`).
- `video-*/`: un proyecto por vídeo (build + render). `stories/`, `portadas/`, `calendario/`.

## Git y sesión
- Trabajar en la rama `claude/jolly-fermat-1z0rxz`; hacer commit y push de todo. Sin PR si no lo pide.
- Sin identificadores de modelo en commits. Recordar a Vicente volver a poner en "Restringido" las carpetas de Drive.
