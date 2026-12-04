# Water Explained · generador por episodio

1. `base_build.py` es el generador aprobado (Clear ≠ Clean).
2. Cada episodio tiene su `cfg.py` (guion, secciones, clips, textos, marcador, final).
3. `python3 mk.py <episodio>` crea `<episodio>/build.py`; luego `python3 build.py` monta el proyecto HyperFrames y el audio (voz + música + efectos).
4. `render.sh <episodio> <Salida.mp4> <duración>` exporta por tramos y los une.
5. `covers.py` genera las portadas.

Las rutas apuntan al scratchpad de la sesión; ajustarlas si se ejecuta en otra máquina.
