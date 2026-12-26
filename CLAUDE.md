# Instrucciones para Claude en este repo (AquaCore / Elite Escapes)

Antes de guionizar o editar cualquier vídeo, lee:
1. `videos/GUIA-ESTILO.md` — estilo visual de la marca.
2. `videos/PLANTILLAS-FORMATO.md` — estructuras y tiempos (lista abierta, contraste, mito/realidad, cuerpo, historia).
3. `videos/PILARES-CONTENIDO.md` — temas (bebidas y salud, viajes, agua segura, historias) y reglas de fuentes.
4. `videos/PROMPT-EDICION-CLAUDE.md` — reglas de guion/edición y entregables.
5. `videos/CONTADOR-VIDEOS.md` — suma cada vídeo editado; **al llegar a 20, recuerda al usuario montar los CTA con palabra clave**.
6. `videos/VOZ.md` — cómo habla el usuario. Todo guion o caption debe sonar a él.

Skills del repo (`.claude/skills/`, MIT, de Jake Schincariol "instagram-agent-skill"):
- `ig-reel`: para cada guion, escribe 3 ganchos y puntúalos con `python3 -I .claude/skills/ig-reel/hookscore.py hooks.txt`.
  Usa el que saque ≥ 70 (nunca < 50). Luego `beats.py guion.txt --target 40` para comprobar tiempos.
- `ig-human`: pasa guion y caption por `humanize.py --report` y `detect.py` antes de enseñarlos (quita frases de IA).

Reglas fijas:
- Nunca publicar ni programar sin enseñar el vídeo y tener un "sí". Decir siempre en qué cuenta.
- AquaCore publica por Metricool; Elite Escapes por vidIQ. Nunca mezclar cuentas.
- Cada cifra con fuente. Nada de "100 % seguro" ni "elimina todo". AquaCore: solo bacterias (E. coli, Salmonella, Vibrio cholerae).
- Precio público 0,50 €/persona/mes; el precio para inversores nunca aparece en contenido público. Sin comparar precios ni marcas de tratamiento de agua.
- Bebidas de marca: datos solo de etiqueta oficial u organismos (EFSA, OMS, FDA); sin burlas.
- No hacer público este repo (contiene datos internos). No clonar voces de terceros; la voz del propio usuario solo con su permiso explícito.
