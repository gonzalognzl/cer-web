# Arquitectura y diseño del micrositio

## Objetivo
Comunicar el proyecto BC-UNS/CER y su valor como logro de gestión institucional; compartir aprendizajes y herramientas transferibles sobre gestión de emergencias, rescate bibliográfico y conservación preventiva e interventiva-curativa; documentar la cooperación y las capacidades de conservación desarrolladas.

### Principios
- Sitio de memoria y referencia a largo plazo, no blog de noticias ni plataforma dinámica.
- Solución estática, portable, autocontenida, de mantenimiento mínimo.
- Dos públicos principales: comunidad universitaria y general; profesionales de bibliotecas, archivos y otras instituciones patrimoniales.
- Español en la raíz, inglés en `/en/` y portugués de Brasil en `/pt/`. Cada página incluye un selector ES · EN · PT y enlaces `hreflang` a las versiones disponibles de esa misma ruta.

## Identidad
Título editorial: **Salvar la memoria** (derivado de «Salvar la memoria después de la inundación», título de la presentación Hub.doc, 12/06/2026).
Subtítulo: «Rescate, conservación y preservación del patrimonio bibliográfico y documental».
Identificación: «Biblioteca Central “Prof. Nicolás Matijevic” · Universidad Nacional del Sur».
Reconocimiento: «Con el apoyo de Cultural Emergency Response (CER)».

### Dirección de arte
La identidad «Azul profundo» prioriza legibilidad, sobriedad y pertenencia institucional. Los seis colores se definen en `:root` de `src/assets/css/site.css`.

| Función | Variable | Color |
|---|---|---|
| Títulos e identidad | `--ink` | #203B60 |
| Enlaces, interacción y foco | `--blue` | #315F91 |
| Texto | `--text` | #303944 |
| Bordes y separadores | `--line` | #D6E0EC |
| Fondos secundarios | `--light` | #EEF3F9 |
| Fondo principal | `--white` | #FFFFFF |

- Usar `system-ui, sans-serif` en toda la interfaz. Diferenciar niveles con tamaño, peso y espaciado. Reservar cursivas para usos editoriales.
- Mantener los espacios de fotografías vacíos, con fondo claro, proporción estable y descripción del material pendiente hasta disponer de fotografías documentales autorizadas.
- Presentar los indicadores sobre fondo claro, con valores y calificadores asociados a sus descripciones, sin iconos.
- Distinguir accesos de navegación, fichas institucionales y materiales de referencia. Evitar numeraciones decorativas y bloques finales de enlaces sugeridos.
- Sin carruseles automáticos, parallax, animaciones innecesarias, contadores animados, overlays invasivos ni estética de dashboard.

### Header, navegación y footer
- La cabecera y el pie muestran los logos de BC-UNS y UNS como responsables y el de CER como apoyo. En el pie, el crédito incluye enlaces a BC-UNS, UNS y CER en pestañas nuevas. Cada logo enlaza al sitio de su institución en la misma pestaña.
- Usar los PNG suministrados en `/assets/img/` con texto alternativo descriptivo. Conservar las dimensiones intrínsecas en el HTML y la altura automática en CSS para respetar las proporciones institucionales.
- Enlaces de navegación: Inicio · El proyecto · Buenas prácticas · Cooperación institucional · Jornadas y capacitación · Laboratorio · Recursos.
- Menú responsive sin depender de JavaScript para ser accesible; marcar la página activa con `aria-current="page"` y la sección de las fichas con `aria-current="true"`. En condiciones de uso se marca solo su enlace en la licencia. En 404 no se marca ninguna opción del menú.
- El pie incluye navegación, crédito institucional con enlaces a BC, UNS y CER, tres logos centrados y una fila de licencia CC BY 4.0 con acceso a las condiciones de uso. No inventar datos de contacto ni leyendas legales. Si no se suministra un dato, usar lorem ipsum claramente marcado solo si el bloque es necesario.
- Breadcrumb en páginas internas cuando aporte orientación. Mantener jerarquía de encabezados y enlace de salto al contenido.

## Mapa del sitio (primera versión)
| Ruta | Sección |
|---|---|
| / | Inicio |
| /proyecto/ | El proyecto |
| /buenas-practicas/ | Índice de buenas prácticas |
| /buenas-practicas/gestion-emergencias/ | Preparación y respuesta ante emergencias |
| /buenas-practicas/intervencion-documental/ | Rescate e intervención documental |
| /buenas-practicas/documentacion-trazabilidad/ | Documentación y trazabilidad |
| /buenas-practicas/conservacion-preventiva/ | Conservación preventiva |
| /cooperacion/ | Cooperación institucional |
| /jornadas/ | Jornadas y capacitación |
| /laboratorio/ | Laboratorio de conservación |
| /recursos/ | Recursos |
| /condiciones-de-uso.html | Licencia y condiciones de uso, accesible desde el pie |
| /404.html | Página de error |

Se podrán añadir páginas posteriormente (por ejemplo, fichas individuales) con la misma estética y arquitectura, pero en esta maqueta agrupar las fichas por área en sus páginas, usando anclas a IDs estables cuando corresponda; no multiplicar páginas vacías.

## Organización del repositorio
```text
.
├── AGENTS.md
├── README.md
├── PROMPT_CODEX.md
├── CHANGELOG.md
├── .gitignore
├── docs/
│   ├── arquitectura.md
│   ├── contenidos.md
│   ├── despliegue.md
│   └── pendientes.md
├── build.py
├── src/
│   ├── templates/ (layout, header, footer, menu y trail)
│   ├── pages/{es,en,pt}/ (mismas rutas relativas)
│   ├── i18n/{es,en,pt}.json
│   ├── robots.txt
│   └── assets/
└── public/
    ├── index.html
    ├── condiciones-de-uso.html
    ├── 404.html
    ├── robots.txt
    ├── sitemap.xml (pendiente de dominio definitivo; ver más abajo)
    ├── favicon.ico (neutral, no logo ficticio; opcional)
    ├── proyecto/index.html
    ├── buenas-practicas/
    │   ├── index.html
    │   ├── gestion-emergencias/index.html
    │   ├── intervencion-documental/index.html
    │   ├── documentacion-trazabilidad/index.html
    │   └── conservacion-preventiva/index.html
    ├── cooperacion/index.html
    ├── jornadas/index.html
    ├── laboratorio/index.html
    ├── recursos/index.html
    ├── en/ (13 páginas en inglés)
    ├── pt/ (13 páginas en portugués de Brasil)
    └── assets/
        ├── css/site.css
        ├── js/site.js (solo si es necesario)
        ├── img/
        │   ├── proyecto/
        │   ├── buenas-practicas/
        │   ├── jornadas/
        │   ├── laboratorio/
        │   ├── logo_bc.png
        │   ├── logo_uns.png
        │   ├── logo-cer.png
        │   └── logo_cc-by.png
        ├── fonts/ (solo fuentes licenciadas que se utilicen)
        ├── downloads/ (solo materiales públicos disponibles y autorizados)
        └── vendor/bootstrap/
            ├── bootstrap.min.css
            ├── bootstrap.bundle.min.js (si se utiliza)
            └── LICENSE
```

La fuente de verdad es `src/`. El generador combina las plantillas compartidas, los textos por idioma y el contenido de cada página mediante `string.Template`. Copia los recursos sin transformaciones. La salida se conserva en Git. Ver el [procedimiento de edición](../README.md).

El usuario publica exclusivamente `public/`. Las carpetas vacías pueden omitirse hasta tener activos; no crear archivos de descarga falsos. Documentar rutas de sustitución de imágenes.

## Disposición de páginas
### Inicio
1. Cabecera y navegación.
2. Hero editorial: título, subtítulo, integración de logos/crédito CER, párrafo documentado corto, imagen placeholder visible con descripción de imagen deseada. Dos enlaces reales: El proyecto y Buenas prácticas.
3. Indicadores de contexto (ver contenidos; no mezclar cifras de impacto y resultados).
4. Relato breve «Del rescate a la preservación», con accesos a áreas de trabajo.
5. Destacados de las cuatro áreas de buenas prácticas.
6. Jornadas, laboratorio y cooperación: accesos apoyados por imágenes placeholder.
7. Footer.

### Páginas internas
Encabezado breve, bloque introductorio, contenido estructurado con subencabezados, fichas o cronología, fotografía cuando sirva al relato, enlaces contextuales pertinentes y pie. No repetir contenidos completos de otra sección. No utilizar una landing única o una SPA.

### Fichas de buenas prácticas
Título; problemática; contexto; metodología empleada; materiales y recursos; resultados o aprendizajes; limitaciones y precauciones; documentación relacionada. Usar solo el contenido documentado de cada ficha, y lorem ipsum para los campos aún sin información, evitando convertir el relato en un protocolo prescriptivo. Puede usarse un índice en cada página con enlaces ancla.

## Metadatos, indexación y archivos web
- Títulos únicos y descripciones basadas en los textos sustentados, UTF-8, `lang` según el idioma (`es-AR`, `en` o `pt-BR`), viewport.
- Atributos alt (vacío para imágenes decorativas), pies de fotos, enlaces con nombre accesible. Contraste y foco visible. Jerarquía h1-h2-h3 sin saltos injustificados; tablas accesibles y contenedores responsive.
- HTML estático indexable, sin contenido principal generado dinámicamente.
- Open Graph si resulta posible con datos reales (sin URL ni imagen absolutas inventadas). No crear canonical, og:url, sitemap público, hreflang ni schema.org con dominio ficticio; documentar su incorporación cuando se confirme el subdominio. Generar si se desea un inventario de rutas interno en docs, no sitemap inválido.
- En maqueta: robots.txt con Disallow: / y meta robots noindex, nofollow en todas las páginas. No son controles de acceso: no publicar una maqueta interna sin autorización. Revertir deliberadamente al aprobar publicación. No crear un ficticio dominio de producción.
- Favicon neutro opcional, no usar una marca inventada.
- No enlaces inertes, botones ficticios ni formularios de contacto sin implementación. No descargar o embeber servicios externos durante la navegación.

## Dependencias y funcionamiento
- Bootstrap 5.3.x fijado (distribución oficial, precompilada); no instalar npm ni otras herramientas de build. Verificar archivos locales y licencia; anotar versión exacta y procedencia en README.
- Descargar desde el sitio oficial / release oficial de Bootstrap con herramientas básicas si la red lo permite. No inventar ni sustituir Bootstrap con una implementación propia. Si no hay red, documentar la dependencia pendiente y no hacer fallback a CDN; seguir con lo posible e informar que la comprobación de Bootstrap queda bloqueada.
- CSS y JS propios externos, sin módulos/compilación. Bootstrap bundle solo si está justificado por componentes; si se incluye, debe ser local y de la misma versión.
- Navegación y lectura sin JS, y compatibilidad con política CSP restrictiva. No producir errores normales en consola ni solicitudes externas involuntarias.
- Usar solo la biblioteca estándar de Python 3 para generar y validar el sitio con `python3 build.py` y para la previsualización local. El servidor de producción sirve archivos estáticos. No añadir herramientas pesadas al proyecto.
- HTML responsive y accesibilidad objetivo WCAG 2.2 AA, con verificación manual de menú, foco, móvil, navegación por teclado y contraste donde sea posible.

## Criterios de aceptación de la maqueta
1. Las trece rutas del mapa existen en cada idioma y se sirven por HTTP como páginas HTML independientes.
2. Bootstrap local (versión fija) y CSS común; ninguna dependencia prohibida.
3. Cada página muestra los tres logos en cabecera y pie con sus proporciones originales.
4. Enlaces, anclas, recursos y rutas locales válidos; no hay archivos JS/CSS o imágenes faltantes. Sin links internos a descargas inexistentes.
5. Contenido extraído de docs/contenidos.md, ausencia de hechos inventados y faltantes en lorem ipsum reconocible. No mostrar datos internos ni imágenes que sugieran una atribución falsa.
6. Páginas adaptadas a desktop y móvil; menú utilizable y páginas legibles aun sin JS.
7. No conexiones a terceros durante la carga de página, estilos/scripts inline ni funcionalidad que requiera relajar CSP.
8. Checklist de publicación pendiente explicitado en docs/despliegue.md, y lista de placeholders pendientes de completar documentada.
