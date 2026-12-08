# AquaCore — Estándares de producción de reels

Basado en el análisis plano a plano de los 3 videos con más rendimiento del nicho (30-11-2026, vidIQ):
- **Water 4 Mercy, Dodoma (89 veces su media):** documental, con un donante que hace el trabajo por sí mismo.
- **"U hate the rain..?" (98 veces su media):** inversión de una tendencia; empieza con un audio viral y corta a la realidad.
- **Escuela en Uganda (35 veces su media):** gancho de impacto, reverse psychology en una pizarra y CTA de muy poco esfuerzo.

## Lo que hacen los profesionales (y lo que hicimos mal)

| Elemento | Videos que funcionan | Nuestro borrador |
|---|---|---|
| **Duración** | 27–50 s, sin prisa | 15 s, con datos encadenados |
| **Ritmo** | Gancho rápido (2–5 s) y después planos largos de 5–7 s para que cale la emoción | Un cambio cada 3 s, sin respiro |
| **Transiciones** | **Solo cortes secos.** J/L-cuts de audio (la voz entra antes que la imagen o sigue sobre ella). Algún movimiento de cámara motivado (whip/tilt). Fundido a negro al final | Fundidos y overlays con aspecto de plantilla |
| **Audio** | **Sonido ambiente real** (agua, viento, voces locales) y música discreta: acústica o un pad vocal melancólico. Corte brusco de audio en el momento del contraste | Silencio o voz sintética |
| **Voz** | Humana y real (testimonio o creador hablando a cámara), o ninguna | TTS robótico ❌ |
| **Texto** | Frase a frase (5–8 palabras), sincronizado con lo que se ve. **Un solo estilo:** blanco sobre caja azul marino, o amarillo con borde negro. Tercio inferior o arriba | Palabra a palabra con escalado y cajas blancas: "parece IA" |
| **Imagen** | Grado naturalista y cálido, o desaturado para lo duro. Cámara en mano. Primeros planos de texturas (agua turbia, manos) | Stock correcto pero sin hilo narrativo |
| **Gancho** | Inversión de tendencia o meme, bait-and-switch, una imagen de impacto con una frase | Texto sobre fondo |
| **CTA** | Muy poco esfuerzo ("comenta 💧", "comparte"), tarjeta final con el logo | Correcto en idea, pero con aspecto genérico |
| **Datos** | Uno, como mucho, que la imagen demuestra | Tres cifras seguidas |

## Reglas para AquaCore a partir de ahora
1. **Una idea y un dato por video.** La imagen cuenta la historia y el texto la acompaña.
2. **Cortes secos y J/L-cuts.** Nada de efectos de plantilla. Fundido a negro solo al final.
3. **Sonido real primero:** ambiente de agua y entorno, y música emotiva baja que se atenúa bajo la voz.
4. **Voz:** sin voz en los formatos de contraste (como los que funcionan). En los explicativos, voz humana de calidad: una voz de ElevenLabs bien elegida o, mejor, una persona real del equipo.
5. **Subtítulos frase a frase**, con un único estilo de marca, en el tercio inferior y con buen contraste.
6. **Duración de 25–40 s:** gancho de 2–5 s, desarrollo con planos de 4–7 s y tarjeta final con CTA y logo.
7. **Gancho por inversión de tendencia** (audio o meme viral seguido de la realidad del agua) o por una imagen de impacto.
8. **Material:** primero, metraje propio de terreno (ningún stock lo supera); después, stock documental (Thirty Story/Pexels); y para planos imposibles, IA generativa de alta calidad (Veo 3.1 o Seedance) con aspecto documental, nunca "brillante".
9. **Revisión de calidad antes de enviar un borrador:** verlo sin sonido (¿se entiende?), con sonido (¿emociona?) y comprobar que nada "huela" a plantilla.

## Calidad v2 (08-12-2026, aprobada)
- **Voz:** ElevenLabs a través de vidIQ: *Liam* (energético) para quizzes y mitos, *George* (narrador cálido) para historias. Se monta frase a frase con `reel/voz_lineas.py`.
- **Música:** pistas originales generadas con vidIQ (`reel/audio/musica-quiz.mp3`, `reel/audio/musica-historia.mp3`), que se atenúan solas bajo la voz.
- **Imagen:** pequeño zoom con desenfoque y "whoosh" en cada cambio de escena, palabras que entran con rebote, cifras resaltadas en amarillo y textura de papel (`v2` en `reel/ilustrado/base.html`).
- **Coste aproximado:** unos 28 créditos de vidIQ por video (la voz); la música se reutiliza.
