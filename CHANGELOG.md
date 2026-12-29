# Historial de cambios

## [Sin publicar]
- Se incorporaron las 13 páginas en inglés y las 13 en portugués de Brasil, con selector ES · EN · PT, enlaces a las páginas equivalentes y navegación en cada idioma.
- Generación estática de las 13 páginas con `python3 build.py` a partir de `src/`. Plantillas compartidas, textos y navegación por idioma, recursos locales y validación de enlaces internos. Se mantiene `public/` versionado.
- Se reorganizó el pie común con navegación, crédito institucional, logos y licencia CC BY 4.0. Se incorporó `/condiciones-de-uso.html` con acceso desde el pie de los trece HTML.
- Los logos de BC-UNS, UNS y CER enlazan a sus sitios institucionales desde la cabecera y el pie de las doce páginas. Cada texto alternativo identifica a la institución por nombre y sigla.
- Se eliminó de la cabecera y el pie de las doce páginas la leyenda que repetía el nombre incluido en el logo de la Biblioteca Central.
- Se reemplazaron los marcadores de BC-UNS, UNS y CER en la cabecera y el pie de las doce páginas por los PNG institucionales, con texto alternativo y proporciones originales.
- Revisión visual «Azul profundo» en las doce páginas. Tipografía del sistema, navegación y tarjetas diferenciadas, indicadores sobre fondo claro y reservas fotográficas vacías.
- Retiro de la ilustración, los iconos y las secciones finales de lectura sugerida. Se conservaron los enlaces contextuales y el contenido editorial.

- Definición de arquitectura, criterios editoriales y técnicos.
- Base de contenidos extraída de la documentación del rescate y del proyecto CER.
- Instrucciones para implementación de la primera maqueta multipágina.
- Primera maqueta estática en `public/` con once rutas, página 404, navegación sin JavaScript y bloqueo de indexación.
- Bootstrap 5.3.8 local con licencia MIT, estilos adaptables y menú HTML nativo.
- Cronología, cuatro áreas de buenas prácticas con quince fichas y enlaces públicos de jornadas y recursos. Laboratorio en implementación.
- Prueba local con `python3 -m http.server 8080 --bind 127.0.0.1 --directory public`. Resultados e inventario editorial en [pendientes](docs/pendientes.md).
