# Estilo @thebesecrets aplicado a AquaCore (26 dic 2026)

## 1. Qué hace @thebesecrets (sus últimos 12 reels, sacados con vidIQ)

| Reel | Vistas | Tema |
|---|---|---|
| Te quitan un trozo de clavícula para estrechar los hombros | **677.500** | Cirugía por dentro |
| Diástasis de rectos después del embarazo | **222.400** | Cuerpo tras el embarazo |
| Al quitar implantes también sacan la cápsula | 162.400 | Cirugía por dentro |
| Lifting de muslos: la piel se «cuelga» por dentro | 95.200 | Cirugía por dentro |
| Mujeres que comían arsénico para la piel (s. XIX) | 71.000 | Historia oscura de la belleza |
| Carillas que en realidad son coronas (te liman los dientes) | 46.600 | «No es lo que crees» |
| Operación en el pecho para que no suden las manos | 45.800 | Operación rara para un problema común |
| Parafina en el pecho antes de la silicona (1899) | 42.500 | Historia oscura de la belleza |
| Lip flip: es bótox en el músculo, no relleno | 34.100 | Moda desmitificada |
| «Esperma de salmón» (PDRN) en la cara | 29.500 | Moda desmitificada |
| Depilación con rayos X en los años 20 | 22.400 | Historia oscura de la belleza |
| Belladona en los ojos en la Venecia renacentista | 8.900 | Historia oscura de la belleza |

**Cómo está hecho cada vídeo:**
- **Duración y voz:** siempre dura 46–56 s. Hay una sola voz en off con IA, tranquila, sin música que tape.
- **Imagen:** ilustración digital semirrealista, siempre con el mismo personaje (una mujer con los ojos cerrados). El fondo es verde azulado oscuro con un rayo de luz cálida arriba a la derecha.
- **El momento clave:** la imagen pasa a **vista por dentro** (rayos X, corte anatómico) y enseña el proceso paso a paso.
- **Subtítulos:** **una sola palabra en pantalla**, en blanco y grueso, a 2/3 de la altura. Cada cifra sale en una etiqueta oscura («2-3 cm», «−5 cm», «2 semanas»).
- **El guion:**
  1. Gancho: «¿Sabías que…?» o «Esto es lo que te hacen para… y no es lo que crees».
  2. Una comparación cotidiana: «tus clavículas son como una percha».
  3. 4–6 pasos con cifras concretas.
  4. El riesgo.
  5. Un final que no tiene vuelta atrás: «ese trozo de hueso no vuelve a crecer».
- **Por qué funciona:** enseña lo que **no se ve** (dentro del cuerpo) sobre algo que la gente conoce de fuera. Da curiosidad y un poco de impresión, pero sin sangre real.

## 2. ¿Lo podemos hacer gratis con Claude?

**Sí, con un matiz.** Claude puede dibujar las escenas con código (SVG), animarlas y renderizarlas igual que las stories:
- Voz con Kokoro, gratis.
- Palabra a palabra sincronizada con whisper, gratis.
- Render con Playwright y ffmpeg, gratis.

Prueba de estilo: `prueba-estilo.jpg` (vaso de agua → lupa → bacterias). Mismo fondo oscuro con rayo de luz, una palabra en pantalla y etiqueta de cifra, con nuestro cian `#1fd3ff`.

**El matiz:** dibujado con código queda **vectorial limpio**, tipo infografía animada. No queda pintado y semirrealista como el suyo. Para igualar su acabado harían falta imágenes con IA (vidIQ cobra créditos por imagen) y ahora quedan 3 créditos. Con agua, bacterias, tuberías y cortes de pozos o del intestino, el estilo vectorial funciona muy bien y se ve profesional.

## 3. Traducción a AquaCore: la serie «What's inside your water?»

La misma fórmula que ellos, cambiando **dentro del cuerpo** por **dentro del agua / de la tubería / del intestino**. En inglés, 45–55 s, una palabra en pantalla, cifra en etiqueta, fuente en el texto del post.
**Antes de hacer cada guion se vuelve a comprobar cada cifra en la fuente original.**

### A) «No es lo que crees» (su tema que más vistas da)
1. **«This water is clear. Here's what's inside.»**
   Vaso → lupa → E. coli. Por qué los laboratorios buscan E. coli y la regla de 0 en 100 mL.
   *Fuente: WHO Guidelines for Drinking-water Quality.*
2. **«Boiling water doesn't do what you think.»**
   Mata gérmenes, pero no quita barro ni químicos. 1 minuto de hervor (3 min por encima de 2.000 m).
   *Fuente: CDC.*
3. **«Your tap water was a river last week.»**
   Corte de una planta potabilizadora: coagulación → floculación → sedimentación → filtración → desinfección.
   *Fuente: CDC.*
4. **«Rainwater isn't clean. Here's the route it takes.»**
   Tejado → canalón → depósito, con la contaminación en cada paso.
   *Fuente: CDC.*

### B) «Lo que pasa dentro de tu cuerpo» (como sus cortes anatómicos)
5. **«What cholera does inside your body in a few hours.»**
   Intestino en corte, pérdida de agua, deshidratación. Puede matar en horas si no se trata.
   *Fuente: WHO, cholera fact sheet.*
6. **«Water, salt and sugar saved millions of lives.»**
   Cómo el suero oral hace que el intestino vuelva a absorber agua.
   *Fuente: WHO/UNICEF (ORS).*
7. **«A worm that comes out through your skin, almost gone.»**
   El gusano de Guinea: de unos 3,5 millones de casos en 1986 a solo un puñado hoy, sin vacuna ni medicina, solo filtrando el agua.
   *Fuente: The Carter Center / WHO (verificar la cifra del último año).*

### C) «Historia oscura del agua» (su segundo bloque fuerte)
8. **«In 1854, a doctor stopped an epidemic by removing a pump handle.»**
   John Snow, Broad Street, el mapa de muertes.
9. **«London smelled so bad that Parliament had to act.»**
   La «Gran Peste» de 1858 y las cloacas de Bazalgette.
10. **«'Plumbing' comes from the Latin word for lead.»**
    *Plumbum* y las tuberías romanas de plomo, sin afirmar que eso hiciera caer Roma.
11. **«The cook who infected dozens without ever getting sick.»**
    «Typhoid Mary», Nueva York, 1907: qué es un portador sano.

### D) «Esto es lo que hacen para…» (pasos con cifras)
12. **«This is how a well gets contaminated.»**
    Corte del terreno: letrina → agua subterránea → pozo, y la distancia recomendada.
    *Fuente: Sphere Handbook / WHO (verificar la cifra exacta).*
13. **«6 hours in the sun to make water safer.»**
    SODIS por dentro: qué hacen los rayos UV a una bacteria.
    *Fuente: CDC / WHO.*
14. **«How 1 tablet treats 25 liters in 30 minutes.»**
    El dióxido de cloro oxida la bacteria (solo bacterias, sin decir «elimina todo»). Corte del bidón de 25 L con el reloj de 30 min.
    *Fuente: resultados de laboratorio de AquaCore (LANSPEX, Centre Pasteur du Cameroun).*
15. **«Ice is where travelers get caught.»**
    El hielo y los cepillos de dientes al viajar. Encaja con el guion «Traveling soon?».
    *Fuente: CDC Yellow Book.*

**Para probar primero** (la versión más parecida a su vídeo de 677K): 1, 5, 8 y 14. Uno de cada bloque, para ver qué tipo engancha más a nuestro público.

## 4. Cómo encaja en la semana

| Día | Instagram + TikTok, 10:00 | Stories |
|---|---|---|
| Lun | Vicente hablando (B nuevo, o A dos semanas después) | 3 stories |
| Mar | Reel ilustrado «What's inside your water?» | — |
| Mié | Vicente hablando | 3 stories |
| Jue | Reel ilustrado | — |
| Vie | Vicente hablando (o ilustrado si esa semana solo hay 2) | 3 stories si habla él |
| Sáb | Reel ilustrado | — |
| Dom | Reel ilustrado (el mejor de la semana en formato «historia oscura») | — |

- **Identidad visual común** para que todo se vea de la misma marca: el cian `#1fd3ff` en etiquetas, aro de lupa y líneas; fondo azul petróleo oscuro; la misma tipografía en todo.
- **El agente semanal** («AquaCore contenido semanal») ahora hace 7 reels ilustrados en otro estilo. Habría que cambiarle las instrucciones para que haga 3–4 de esta serie.
