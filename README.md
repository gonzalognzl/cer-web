# Salvar la memoria — Biblioteca Central UNS

Micrositio institucional de memoria y transferencia de conocimientos sobre el rescate, conservación y preservación del patrimonio bibliográfico y documental de la Biblioteca Central «Prof. Nicolás Matijevic» de la Universidad Nacional del Sur, con apoyo de CER, a raíz de la inundación de Bahía Blanca del 7 de marzo de 2025.

**Primera maqueta navegable, sin publicar y pendiente de aprobación.** Las once rutas temáticas, `condiciones-de-uso.html` y `404.html` son páginas HTML independientes en `public/`. Todas llevan `noindex, nofollow` y el rastreo está bloqueado en `robots.txt`. Estos avisos no controlan el acceso.

## Documentación
| Archivo | Finalidad |
|---|---|
| `AGENTS.md` | Reglas permanentes de trabajo para Codex y agentes. |
| `PROMPT_CODEX.md` | Encargo de implementación inicial. |
| `docs/arquitectura.md` | Arquitectura, mapa del sitio, estética, accesibilidad y criterios técnicos. |
| `docs/contenidos.md` | Base documental y editorial; contenido disponible, fuentes y pendientes. |
| `docs/despliegue.md` | Publicación, seguridad y mantenimiento. |
| `docs/pendientes.md` | Inventario de textos e imágenes pendientes, logos en uso, pruebas y revisiones. |
| `CHANGELOG.md` | Historial de cambios del proyecto. |
| `.gitignore` | Exclusión de archivos privados, temporales y ajenos al sitio. |

## Archivos y dependencias

- La portada enlaza a El proyecto, Buenas prácticas, Cooperación institucional, Jornadas y capacitación, Laboratorio y Recursos. Las cuatro páginas de Buenas prácticas reúnen 15 fichas con anclas. El pie enlaza a [Licencia y condiciones de uso](public/condiciones-de-uso.html). Ver el [mapa de rutas](docs/arquitectura.md).
- Se usa la grilla de **Bootstrap 5.3.8**, con `css/bootstrap.min.css` extraído sin cambios de la [distribución oficial precompilada](https://github.com/twbs/bootstrap/releases/download/v5.3.8/bootstrap-5.3.8-dist.zip) y la [licencia MIT de la misma versión](https://raw.githubusercontent.com/twbs/bootstrap/v5.3.8/LICENSE) en `src/assets/vendor/bootstrap/`. Huella SHA-384 en base64 del CSS local, `sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB`.
- La identidad «Azul profundo» se define en `src/assets/css/site.css`. Toda la interfaz usa `system-ui, sans-serif`. Los espacios fotográficos son reservas de HTML y CSS sin archivos de imagen. El menú compacto usa `details` y `summary`. Se prescindió del paquete JavaScript de Bootstrap y de scripts propios.

## Desarrollo local
Desde la raíz, con Python 3 y su biblioteca estándar, ejecutar ambos comandos. La navegación solo requiere un servidor web estático con `public/` como raíz.

```bash
python3 build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Abrir http://127.0.0.1:8080/. Recorrer el menú, las fichas y sus anclas con Tab y Enter, también en una ventana angosta y con JavaScript desactivado. Comprobar en la pestaña de red que todas las solicitudes de carga sean locales. Abrir directamente [404.html](http://127.0.0.1:8080/404.html) para revisar su diseño. Este servidor de prueba devuelve el archivo con estado 200 y no configura la página de error ni la CSP de producción. Detenerlo con Ctrl+C.

## Fuentes y generación

**Editar en `src/` y mantener `public/` versionado.** Después de cada cambio, volver a ejecutar `python3 build.py`, recargar el navegador y revisar `git diff` y `git status`. El servidor puede seguir abierto.

| Ubicación | Qué editar |
|---|---|
| `src/pages/es/` | Un HTML por página, con la misma ruta que en `public/`. |
| `src/templates/` | `layout.html` contiene el documento, el head, los recursos comunes y el salto a main. `header.html`, `footer.html`, `menu.html` y `trail.html` definen la interfaz compartida. |
| `src/i18n/es.json` | Idioma, textos comunes, alternativas de imágenes y menú ordenado por ruta. |
| `src/assets/` y `src/robots.txt` | Recursos publicables que se copian sin transformación. |
| `build.py` | Generación y comprobaciones locales. |
| `public/` | Salida completa para publicar. No editar directamente. |

El generador usa `string.Template`. Comprueba configuración, archivos necesarios, variables, identificadores, referencias locales en `href`, `src` y `poster` y anclas HTML antes de escribir. Un error devuelve un código de salida distinto de cero. Solo escribe archivos nuevos o distintos y conserva los que no administra. Al retirar o mover una fuente, revisar y retirar expresamente la salida obsoleta antes de publicar.

### Editar una página

Para cambiar `/proyecto/`, abrir [su fuente](src/pages/es/proyecto/index.html). Entre las líneas `---` hay un objeto JSON con `title` y `description` obligatorios. Se usan en el título y los metadatos Open Graph. El sufijo del título es el nombre del sitio salvo que se indique `title_suffix`, como en la portada.

Después del JSON va el HTML interior de `main`. Se pueden reutilizar `$title`, `$description` y `$trail` (migas de pan). Escribir `$$` para un signo de pesos literal. Usar rutas desde la raíz para los enlaces locales.

### Editar componentes e idiomas

Cambiar el HTML común una vez en la plantilla correspondiente. Editar los rótulos y el orden de `menu` en el JSON del idioma. El generador crea los menús de escritorio, móvil y pie con la misma lista. La ruta de la página determina el estado activo y sus antecesores. Las fichas señalan Buenas prácticas como sección. La página de condiciones se marca en la licencia y la 404 deja los menús sin selección.

Por ahora solo existe `es` (`es-AR`) y se publica en la raíz. Cuando haya traducciones revisadas, usar `src/pages/<idioma>/` y `src/i18n/<idioma>.json`. Las demás lenguas se publican bajo `/<idioma>/`. Conservar la ruta relativa de las páginas equivalentes para generar los enlaces de idioma y `hreflang`. El menú usa rutas sin el prefijo de idioma. En el contenido se puede usar `${home}proyecto/` para enlazar dentro del idioma. Verificar que cada destino esté disponible, incluidas la portada y las condiciones de uso.

### Personalizar una página

Sin campos opcionales se usan los componentes comunes. Para una excepción, crear el fragmento HTML en `src/templates/` y agregar su nombre al JSON de la página. Los fragmentos pueden usar las variables de la página y del idioma.

| Campo opcional | Efecto |
|---|---|
| `head_extra`, `header_extra`, `footer_extra` | Insertar el fragmento al final del elemento correspondiente, antes de su cierre. |
| `header`, `footer` | Elegir una plantilla alternativa reutilizable o una exclusiva con el elemento completo. Para aceptar agregados, incluir allí `$header_extra` o `$footer_extra`. |
| `"header": null` o `"footer": null` | Omitir ese componente. No combinarlo con su fragmento adicional. |

### Recursos y revisión editorial

- Los logos de BC-UNS, UNS y CER están en `src/assets/img/`. Si cambian los archivos, actualizar las dimensiones en las plantillas de cabecera y pie y los textos alternativos en el JSON. Ajustar solo el ancho en CSS y mantener la altura automática.
- Reemplazar las reservas fotográficas por imágenes autorizadas con texto alternativo contextual.
- Todo texto lorem ipsum o marcado `data-placeholder="true"` requiere carga de contenido editorial. Antes de la publicación real, revisar los resultados del relevamiento de pendientes.
- Mantener los materiales internos (PDF originales de trabajo, fotografías sin autorización, etc.) fuera de `src/` y `public/`. Se puede usar `fuentes/`, ignorado por Git. La base extraída está en `docs/contenidos.md`.

Para producción se publica solo `public/`. Ver `docs/despliegue.md`.

No se presupone que el repositorio sea público. Antes de subirlo a un remoto público, verificar qué información se comparte (incluidos documentos de trabajo). El sitio no necesitará credenciales ni variables de entorno.
