# Cómo publicar el nuevo sitio en aquacoreglobal.com

El sitio completo está en la carpeta **`sitio/`**: 11 páginas con las **mismas direcciones** que el sitio actual de Zyro. Así no pierdes posicionamiento en Google ni enlaces existentes.

| Página | Dirección |
|---|---|
| Inicio | `/` |
| Solutions | `/solutions/` |
| For NGOs | `/for-ngos/` |
| For Governments | `/for-governments/` |
| A Solvable Crisis | `/a-solvable-crisis/` |
| Technology | `/technology/` |
| Partnership Programs | `/partnership-programs/` |
| Partnership Inquiry | `/partnership-inquiry/` |
| Q & A | `/q-and-a/` |
| Terms and conditions | `/terms-and-conditions/` |
| Privacy policy | `/privacy-policy/` |

---

## Opción recomendada: GitHub + Netlify (gratis, con aprobación)

Así funciona: **Claude prepara los cambios → tú los apruebas en GitHub con un clic → Netlify los publica solo.** No hace falta compartir contraseñas.

### Paso 1. Conectar Netlify (una sola vez, ~10 min)
1. Entra a **https://app.netlify.com** y crea una cuenta con **"Sign up with GitHub"**.
2. Haz clic en **"Add new site" → "Import an existing project" → GitHub**.
3. Autoriza a Netlify y elige el repositorio **`garcess6/Mi-proyecto-`**.
4. En **Branch to deploy** elige **`main`**. El resto se completa solo, porque el archivo `netlify.toml` ya indica que se publique la carpeta `sitio`.
5. Haz clic en **Deploy**. En 1–2 minutos tendrás un enlace de prueba (algo como `nombre.netlify.app`).

> Si Netlify no detecta la configuración, elige **"Configure manually"**: Build command **vacío**, Publish directory **`sitio`**.
> El primer despliegue de `main` falla con *"Deploy directory 'sitio' does not exist"* mientras el Pull Request no esté fusionado. Es normal; se arregla solo al hacer "Merge".

### Paso 2. Aprobar los cambios
1. Claude abre un **Pull Request** en GitHub con los cambios.
2. Netlify crea automáticamente una **vista previa** de ese Pull Request, con un enlace para revisarla.
3. Si te gusta, en GitHub haces clic en **"Merge pull request"**. Eso es tu aprobación, y el sitio se publica solo.

### Paso 3. Conectar tu dominio (una sola vez)
1. En Netlify: **Domain management → Add a domain → `aquacoreglobal.com`**.
2. Netlify te mostrará los registros DNS. En el panel donde compraste el dominio (seguramente Hostinger → **Dominios → DNS**):
   - Registro **A** de `@` → la IP que indique Netlify
   - Registro **CNAME** de `www` → `tu-sitio.netlify.app`
   - **Borra los registros A/CNAME que apuntan a Zyro.**
3. Espera entre 1 y 24 horas. Netlify activa el HTTPS solo.

> ⚠️ **No toques los registros MX ni TXT**: son los de tu correo `info@aquacoreglobal.com`. Si los borras, dejas de recibir emails.
>
> ⚠️ **No canceles Zyro hasta confirmar que el nuevo sitio funciona** en tu dominio.

---

## Opción rápida sin GitHub: arrastrar y soltar
1. Descarga la carpeta `sitio/` (o el archivo `sitio-aquacore.zip`).
2. Entra a **https://app.netlify.com/drop** y arrastra la carpeta.
3. Conecta el dominio como en el Paso 3.

Con esta opción, cada cambio futuro implica volver a subir la carpeta.

---

## Antes de publicar, revisa
- [ ] **Términos y Privacidad**: son borradores adaptados del sitio anterior. Revísalos con tu abogado.
- [ ] **Formulario de contacto**: abre el programa de correo de quien escribe, con la consulta ya redactada para `info@aquacoreglobal.com`. Si prefieres que lleguen sin abrir el correo, Netlify Forms es gratis hasta 100 mensajes al mes y se activa con un cambio pequeño.
- [ ] **Imágenes**: son generadas con IA. No las uses como prueba de proyectos reales.
- [ ] **Informes de laboratorio**: están a nombre del distribuidor. Prepara una carta que explique la marca propia antes de enviarlos.

## Para editar en el futuro
Las páginas se generan con `python3 herramientas/build_site.py`, a partir de `propuesta-3/index.html` (la portada) y del propio script (el resto de las páginas). Cambia el contenido allí y vuelve a ejecutar el script.

<!-- Redeploy: portada compacta (PR #16) - 2026-12-19 -->
