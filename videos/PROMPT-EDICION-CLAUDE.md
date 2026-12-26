# Prompt de edición y guion para Claude (AquaCore reels/TikTok)

Pega este bloque al pedir un vídeo nuevo, rellenando lo que está entre [corchetes].
Claude lo usa junto a `videos/GUIA-ESTILO.md`, `videos/TECNICAS-VENTA-EDICION.md`,
`videos/PLANTILLAS-FORMATO.md` (estructuras y tiempos por formato) y `videos/PILARES-CONTENIDO.md` (temas).
Tras cada edición, Claude suma el vídeo en `videos/CONTADOR-VIDEOS.md` (a los 20: recordar CTA con palabra clave).
Mientras tanto, CTA = pregunta para comentar o "save/share this".

---

```
VÍDEO NUEVO — AquaCore (@aquacoreglobal)

Tema: [ej. "Is spring water safe to drink?"]
Formato: [A lista-abierta | B contraste-verde-rojo | C mito-o-realidad | D qué-le-pasa-a-tu-cuerpo | E historia-personaje]  (ver PLANTILLAS-FORMATO.md)
Duración objetivo: [30–45 s]  (más de 45 s solo con lista abierta)
Red: [Instagram + TikTok]
Fuente(s) obligatoria(s): [OMS / CDC / UNICEF / JMP + año]
CTA: [pregunta para comentar | guardar/compartir]  (palabra clave "SAFE" solo cuando el contador llegue a 20)

REGLAS DE GUION
- Segundo 0–2: el gancho se DICE y se ESCRIBE a la vez. Es un mito, una pregunta o una
  contradicción. Nada de "hola" ni contexto previo.
- El veredicto o la respuesta principal se revela al final (open loop) y se anuncia
  al principio ("the #1 will surprise you").
- Frases de máximo 12 palabras. Una idea por frase. Inglés sencillo (B1).
- Resolver UNA objeción típica ("but it looks clear", "I already boil it").
- Cada cifra lleva su fuente en pantalla. No inventar datos.
- Prohibido: "100 % safe", "kills everything", virus o parásitos (solo bacterias:
  E. coli, Salmonella, Vibrio cholerae), precios, comparar marcas. AquaCore solo al final.

REGLAS DE EDICIÓN (tiempos)
- 0,0 s: título grande (2 líneas máx., palabra clave en color) + 1–2 iconos 3D.
- Un estímulo visual cada 2–3 s: icono, número que cuenta, zoom-in 105–110 %, sticker.
- Cada estímulo lleva SFX: pop (icono), whoosh (cambio de sección), thud (veredicto).
- Subtítulos palabra a palabra, abajo-centro, blanco + palabra clave en amarillo.
- Lista abierta: casillas vacías visibles desde el principio; se rellenan fuera de orden.
- Contraste: verde = seguro, rojo = peligro (luz, etiquetas, veredicto).
- Autoridad: 1,5–2 s de zoom a la portada o titular de la fuente oficial antes del cierre.
- Música baja (−18 dB respecto a la voz); se corta 0,3 s antes del veredicto.
- Cierre (últimos 4–5 s): CTA en pantalla + voz, y logo AquaCore pequeño.

ENTREGA QUE ESPERO DE CLAUDE
1. Guion con tiempos (tabla: segundo · voz · texto en pantalla · visual · SFX).
2. Lista de clips de stock (Pexels) e iconos necesarios.
3. Coste estimado en créditos de vidIQ antes de generar nada.
4. Snapshot/contact sheet para revisar antes del render final.
5. No publicar ni programar sin mi OK. Decir siempre en qué cuenta.
```

---

## Ejemplo rellenado

```
Tema: "4 waters ranked: which one would you drink?"
Formato: lista-abierta
Duración objetivo: 40 s
Fuente(s): WHO drinking-water fact sheet; CDC household water treatment
CTA: "Which one would you drink? Comment the number." (palabra clave SAFE: a partir del vídeo 20)
```

---

## Pasos automáticos con las skills del repo (añadido 26 dic 2026)
Antes de entregar cualquier guion, Claude:
1. Lee `videos/VOZ.md` (cómo hablas tú).
2. Escribe 3 ganchos con fórmulas distintas (`.claude/skills/ig-reel/hooks.json`) y los puntúa con `hookscore.py`. Se graba el de nota más alta (objetivo ≥ 70; < 50 no vale).
3. Comprueba tiempos con `beats.py --target <segundos>`: gancho ≤ 3 s, ningún bloque > 4 s sin cambio de plano o gráfico.
4. Pasa guion y caption por `ig-human` (`humanize.py` + `detect.py`) para quitar frases que suenan a IA.
5. Texto en pantalla: ≤ 6 palabras por tarjeta, dentro de la zona segura (nada por encima de y=230 ni por debajo de y=1440 en 1080×1920; deja libres los 230 px de la derecha).
