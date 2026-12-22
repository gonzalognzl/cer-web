# Despliegue, seguridad y mantenimiento

## Entorno
Sitio 100% estático alojado en un subdominio institucional propio, servido por Apache o Nginx. No se conoce aún el hostname definitivo. La generación se realiza localmente con Python 3. En producción no hay instalación de aplicación, intérprete, base de datos ni generación de HTML. El único producto desplegable es `public/`.

## Desarrollo
Desde la raíz del repositorio:

```bash
python3 build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Abrir http://127.0.0.1:8080/. Este servidor no simula todas las cabeceras de producción y no se usará en producción.

## Publicación (posterior a la aprobación)
- Configurar un VirtualHost/server block independiente. DocumentRoot/root debe apuntar a una copia del directorio `public/`, no al repositorio completo.
- HTTPS obligatorio; HTTP redirige a HTTPS. Certificados gestionados mediante el procedimiento institucional y renovación automatizada.
- Servir archivos estáticos con index.html por directorio y página 404 personalizada, con estado HTTP 404 para rutas inexistentes. No fallback de SPA ni reescritura a index.html de raíz.
- Deshabilitar listado de directorios, ejecución de PHP, CGI, SSI u otros intérpretes en el VirtualHost. Sin WebDAV ni endpoint de carga. Permitir GET/HEAD salvo necesidades institucionales justificadas.
- El usuario del servidor web solo necesita lectura. Mantener permisos mínimos y separación entre identidad de despliegue y lectura del sitio.
- No subir `src/`, `build.py`, .git, .env, docs/, fuentes/, material original, archivos de trabajo, claves, backups o paquetes de distribución.
- Desplegar con copia directa/rsync o el procedimiento institucional, con vista previa de cambios, sin borrar archivos a ciegas. Mantener una revisión versionada para rollback.
- No se pide que Codex conecte a servidores ni publique en esta entrega.

## Cabeceras (especificación para la configuración de producción)
Configurar sobre HTTPS:
```text
Strict-Transport-Security: max-age=31536000
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none';
```
- HSTS debe activarse tras verificar HTTPS y renovación. No añadir includeSubDomains ni preload sin coordinación con administración del dominio.
- CSP: recursos necesarios locales; `data:` en imágenes contempla, entre otros, recursos embebidos de Bootstrap. Sin unsafe-inline ni unsafe-eval. Sin videos incrustados ni carga de datos por fetch en esta maqueta. Si un componente no funciona con la política, preferir otro componente o HTML nativo en vez de relajarla.
- Verificar Content-Type correcto y servir HTML en UTF-8. Configurar CSP mediante cabecera HTTP (no un sustituto parcial en meta HTML; frame-ancestors requiere cabecera).
- Antes de activar CSP en producción, probarla en una instancia de staging o con report-only; revisar consola/carga de recursos y verificar cabeceras con curl -I. El servidor de Python simple no prueba esta configuración.
- Si se añadieran reproductores externos, analítica, formularios o componentes que requieran otras fuentes, evaluar explícitamente privacidad, seguridad, consentimiento cuando aplique y política CSP antes de incorporarlos.

Referencias oficiales: https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html y https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP.

## Cache y rendimiento
- Compresión HTTP de HTML, CSS, JS y texto según capacidades del servidor.
- HTML con revalidación efectiva (Cache-Control: no-cache, por ejemplo). Cache moderada para activos que podrán reemplazarse conservando su nombre; no usar immutable con archivos que puedan cambiar bajo la misma URL.
- Los archivos vendor versionados por ruta/versión o hash podrían tener cache más extensa si su URL cambia de forma fiable cuando cambia su contenido.
- Imágenes WebP optimizadas (generar tamaños apropiados al seleccionar fotos); conservar originales fuera de public/.
- Indicar dimensiones/relación de aspecto y lazy loading para imágenes fuera del primer bloque visible. No agregar un servicio de transformación en producción.

## Metadatos y checklist editorial previo a publicación
La maqueta queda marcada como no indexable, con disallow en robots.txt; esto no es una medida de autenticación. Mantenerla local/interna hasta aprobación explícita.
1. Sustituir lorem ipsum y media placeholders que correspondan a contenido publicable; no ocultarlos para fingir finalización.
2. Revisar el uso de los logos incorporados y completar autorizaciones de imagen, epígrafes, créditos y licencias.
3. Aprobar cifras, fechas, textos y guías técnicas, con revisión de datos sensibles y documentos internos.
4. Probar rutas y enlaces externos con datos reales; eliminar los rotos o actualizar. Evitar links a documentos no disponibles.
5. Confirmar el hostname definitivo del subdominio.
6. Construir sitemap.xml con URL absolutas reales y solo páginas indexables; actualizar robots.txt y canonical/og:url/og:image cuando se conozca el dominio. No indexar 404. Incluir JSON-LD Schema.org con hechos y URL reales si aporta valor (sin scripts inline ejecutables; verificar compatibilidad CSP). No agregar hreflang a idiomas inexistentes.
7. Si se aprueba indexar, retirar noindex/nofollow y Disallow: / de la maqueta, reemplazarlos por la política de rastreo definitiva, referenciar sitemap y revisar respuesta HTTP.
8. Revisar accesibilidad, responsive y navegación sin JS; cargar cada sección con CSP activa y verificar consola, cabeceras, HTTPS, 404 y ausencia de solicitudes externas no previstas.
9. Confirmar que el árbol a publicar contiene únicamente archivos públicos y que no hay secretos ni originales privados.
10. Registrar la revisión de publicación en Git. Publicar solo por autorización expresa.

## Mantenimiento mínimo
- Mantener parches del SO/servidor web, TLS y monitoreo habitual de disponibilidad de la UNS.
- Revisar Bootstrap semestralmente y ante vulnerabilidades relevantes: registrar versión instalada, actualizar los archivos precompilados y licencia cuando sea necesario, revisar compatibilidad y CSP. No actualización automática de librerías desde terceros.
- Revisar enlaces y descargas semestralmente, actualizar si cambian los recursos públicos.
- Mantener copia versionada del código y activos autorizados. Respaldar los originales y documentos privados según política institucional, fuera del árbol público.
- Editar en `src/`, ejecutar `python3 build.py`, validar navegación y enlaces y revisar la lista de pendientes. Mantener `public/` versionado. Controlar los archivos obsoletos antes de desplegar porque el generador no elimina archivos.
- No añadir CMS, formularios, cookies, analytics, APIs ni búsquedas externas sin evaluar necesidad y aprobar cambio arquitectónico.
