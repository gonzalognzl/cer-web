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
- Se usa la grilla de **Bootstrap 5.3.8**, con `css/bootstrap.min.css` extraído sin cambios de la [distribución oficial precompilada](https://github.com/twbs/bootstrap/releases/download/v5.3.8/bootstrap-5.3.8-dist.zip) y la [licencia MIT de la misma versión](https://raw.githubusercontent.com/twbs/bootstrap/v5.3.8/LICENSE) en `public/assets/vendor/bootstrap/`. Huella SHA-384 en base64 del CSS local, `sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB`.
- La identidad «Azul profundo» se define en `public/assets/css/site.css`. Toda la interfaz usa `system-ui, sans-serif`. Los espacios fotográficos son reservas de HTML y CSS sin archivos de imagen. El menú compacto usa `details` y `summary`. Se prescindió del paquete JavaScript de Bootstrap y de scripts propios.

## Desarrollo local
Sin instalación de dependencias ni compilación. Usar un servidor HTTP estático para que las rutas desde la raíz se resuelvan correctamente:

```bash
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Abrir http://127.0.0.1:8080/. Recorrer el menú, las fichas y sus anclas con Tab y Enter, también en una ventana angosta y con JavaScript desactivado. Comprobar en la pestaña de red que todas las solicitudes de carga sean locales. Abrir directamente [404.html](http://127.0.0.1:8080/404.html) para revisar su diseño. Este servidor de prueba devuelve el archivo con estado 200 y no configura la página de error ni la CSP de producción. Detenerlo con Ctrl+C.

## Edición futura
- HTML: editar el `index.html` de la sección correspondiente. Replicar los cambios comunes de cabecera, menú (amplio y compacto) y pie en los trece HTML, conservando el estado activo de cada sección.
- Estilos: editar `public/assets/css/site.css`.
- Los logos de BC-UNS, UNS y CER están en `public/assets/img/`. Si cambian los archivos, actualizar sus dimensiones originales y textos alternativos en los trece HTML. Ajustar solo el ancho en CSS y mantener la altura automática.
- Reemplazar las reservas fotográficas por imágenes autorizadas con texto alternativo contextual.
- Todo texto lorem ipsum o marcado `data-placeholder="true"` requiere carga de contenido editorial. Antes de la publicación real, revisar los resultados del relevamiento de pendientes.
- Mantener los materiales internos (PDF originales de trabajo, fotografías sin autorización, etc.) fuera de `public/`; se puede usar `fuentes/`, ignorado por Git. No hace falta copiar los PDF para la maqueta: la base extraída está en `docs/contenidos.md`.

Para producción se publica solo `public/`. Ver `docs/despliegue.md`.

No se presupone que el repositorio sea público. Antes de subirlo a un remoto público, verificar qué información se comparte (incluidos documentos de trabajo). El sitio no necesitará credenciales ni variables de entorno.
