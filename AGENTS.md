# AGENTS.md — Salvar la memoria / BC-UNS

## Propósito y alcance
Micrositio institucional sobre el proyecto de rescate, conservación y preservación del patrimonio bibliográfico y documental de la Biblioteca Central «Prof. Nicolás Matijevic» (Universidad Nacional del Sur), con apoyo de Cultural Emergency Response (CER), a raíz de la inundación de Bahía Blanca del 7 de marzo de 2025. Debe ser una memoria institucional de larga duración y un espacio de transferencia de conocimientos.

El usuario decidió alojarlo en un subdominio institucional propio (todavía no definido). No asumir un nombre de dominio ni publicarlo sin pedido explícito.

## Documentación de referencia obligatoria
Antes de implementar o cambiar el sitio, leer:
- `README.md`: instrucciones operativas del repositorio.
- `docs/arquitectura.md`: alcance, estructura, diseño, tecnología y criterios de aceptación.
- `docs/contenidos.md`: inventario editorial, texto base validable, fuentes y límites de publicación.
- `docs/despliegue.md`: criterios de publicación, seguridad y mantenimiento.
- `PROMPT_CODEX.md`: encargo inicial (no sustituye estas reglas permanentes).

La información del usuario prevalece sobre esta documentación cuando la actualice expresamente. Si dos fuentes se contradicen, no resolver la contradicción mediante suposiciones.

## Generación y edición
- `src/` es la fuente de verdad. No editar directamente los archivos generados en `public/`. Conservar en Git tanto las fuentes como la salida publicable completa.
- Para cambios comunes, editar `src/templates/`. Mantener la navegación y los textos de interfaz de cada idioma en `src/i18n/<idioma>.json`. Los tres menús usan la misma definición.
- Para una página, editar sus metadatos JSON y el HTML en `src/pages/<idioma>/`. La ruta determina el idioma y el estado activo. Usar los fragmentos y excepciones documentados en `README.md` sin repetir la estructura general.
- Editar recursos en `src/assets/` y las reglas de rastreo en `src/robots.txt`. Mantener allí solo material publicable.
- Después de cada modificación, ejecutar `python3 build.py`, validar el resultado y revisar el diff de fuentes y salida. Comprobar navegación, anclas, equivalencias entre idiomas si las hay y vistas de escritorio y móvil. Revisar expresamente cualquier salida obsoleta al retirar o mover una fuente. El generador no borra archivos.
- Estas reglas de generación reemplazan las indicaciones históricas de replicar el HTML manualmente en `PROMPT_CODEX.md`.

## Reglas técnicas no negociables
- MPA íntegramente estática. HTML5 semántico, CSS, Bootstrap 5.3.x precompilado y JavaScript vanilla (ES6+).
- Sin Node.js, npm, TypeScript, React, Vue, Angular, Tailwind, Sass, Vite, Webpack, jQuery, PHP, CMS, backend, base de datos ni generadores externos. Solo `build.py` con la biblioteca estándar de Python 3 y `string.Template` para generar el sitio. Sin Python en producción.
- No incorporar dependencias ajenas a Bootstrap sin autorización expresa.
- Publicar únicamente el contenido de `public/`. No colocar la documentación, archivos de trabajo, fuentes originales ni secretos dentro de `public/`.
- Bootstrap oficial: descargar distribución precompilada, fijar versión, conservar licencia y registrar procedencia. No modificar sus archivos. CSS de diseño propio centralizado en `src/assets/css/site.css`. JS propio, si es necesario, en `src/assets/js/site.js`.
- Recursos necesarios (CSS, JS, tipografías, imágenes, iconos) locales. No CDN, Google Fonts remoto, servicios de terceros al cargar la página, analítica, cookies propias, almacenamiento local, workers ni trackers.
- Reutilizar HTML semántico coherente en cabecera, menú y pie. Generar documentos completos e independientes. Sin includes dinámicos ni fragmentos cargados por JS.
- Usar rutas internas desde la raíz del sitio (`/proyecto/`, `/assets/...`). Cada ruta temática contiene su propio `index.html`. Sin enrutamiento por JS ni rewrite obligatorio.
- Lectura y navegación funcional sin JS, incluyendo el menú en dispositivos chicos. JS solo para mejorar una experiencia que ya funciona.
- Diseño responsive, accesible (objetivo WCAG 2.2 AA), texto alternativo, foco visible, navegación por teclado y contraste suficiente. Mantener español de Argentina (`es-AR`) en la raíz, inglés (`en`) en `/en/` y portugués de Brasil (`pt-BR`) en `/pt/`.
- Sin scripts, handlers ni estilos inline. Diseñar compatibilidad con la CSP de `docs/despliegue.md`. No debilitarla para habilitar un adorno visual.
- URLs externas navegables como enlaces normales; no incrustar videos ni documentos de sitios externos en esta etapa. Evitar enlaces rotos, # falsos o botones sin acción.

## Reglas editoriales estrictas
- No inventar hechos, cifras, fechas, declaraciones, testimonios, citas, resultados, actividades, títulos de documentos, nombres, biografías, servicios, presupuestos ni afiliaciones.
- La base de contenido disponible para esta etapa es `docs/contenidos.md`. Usar sus bloques de texto y datos sustentados, sin agregar nuevos hechos ni ampliar con inferencias. Mantener las precisiones y estados (estimación, prueba, proyecto, en implementación).
- El nombre del proyecto y los rótulos de navegación son decisiones de diseño ya acordadas. No transformar un esquema propuesto de prácticas en un protocolo validado.
- En cualquier área editorial donde falte contenido real: escribir literalmente lorem ipsum, marcado visualmente y con `class="content-placeholder"` y `data-placeholder="true"`. No generar prosa verosímil para suplir faltantes. No simular valores numéricos, gráficas, indicadores, citas ni fechas. Los títulos y nombres de secciones previstos pueden permanecer reales; en cifras pendientes colocar «Lorem ipsum» sin inventar unidades ni resultados.
- No redactar en primera persona como si estuviera la BC emitiendo una recomendación validada. Las técnicas se presentan como relato de experiencia documentada. Las recomendaciones sanitarias, químicas o de intervención que requieran validación experta no deben convertirse en instrucciones.
- No copiar datos personales, números de documento, mails privados, rutas internas, IDs de ejemplares, enlaces privados, hojas de cálculo internas ni notas operativas. No publicar los PDF originales sin autorización. Utilizar exclusivamente enlaces públicos explícitamente suministrados.
- No presentar como ejecutadas actividades meramente propuestas en el formulario de aplicación. No usar montos de solicitud ni totales de rescate/intervención contradictorios como resultados oficiales.
- No generar logos institucionales, ni imitarlos. Conservar los logos suministrados de BC-UNS, UNS y CER en cabecera y pie. Si falta una marca, reservar su ubicación con un placeholder de texto diferenciado.
- No presentar stock ni placeholders como imágenes del acontecimiento. Si se utiliza fotografía de stock, debe tener permiso/licencia verificable, almacenarse localmente y estar etiquetada «Imagen ilustrativa». En esta primera versión, preferir placeholders fotográficos locales, neutros y reemplazables.
- Reutilizar RID-UNS y YouTube mediante enlaces públicos conocidos; no inventar enlaces permanentes a ítems individuales. No añadir botones de descarga si el archivo todavía no existe.
- Para contenido nuevo, incorporar solo traducciones revisadas. Conservar las mismas rutas relativas e identificadores de ancla en los tres idiomas. Escribir los enlaces a páginas en el cuerpo y el menú sin prefijo de idioma. Verificar el selector y los enlaces `hreflang` después de generar.

## Trabajo en Git y entregas
- Inspeccionar el árbol y `git status` antes de modificar. Respetar cambios manuales y archivos existentes del usuario.
- Conservar archivos de configuración y documentación; actualizarla si la implementación real difiere.
- No commitear, pushear, publicar remotamente, crear dominios, configurar producción ni incorporar certificados sin pedido expreso.
- Trabajar dentro del repositorio. No sobreescribir material oficial que el usuario haya incorporado posteriormente. No crear una segunda aplicación o carpeta de proyecto dentro del repositorio.
- Al finalizar cada encargo, informar archivos modificados, validaciones efectivamente realizadas, pendientes y decisiones relevantes. No afirmar éxito en pruebas no ejecutadas.
