# Arquitectura y diseño del micrositio

## Objetivo
Comunicar el proyecto BC-UNS/CER y su valor como logro de gestión institucional; compartir aprendizajes y herramientas transferibles sobre gestión de emergencias, rescate bibliográfico y conservación preventiva e interventiva-curativa; documentar la cooperación y las capacidades de conservación desarrolladas.

### Principios
- Sitio de memoria y referencia a largo plazo, no blog de noticias ni plataforma dinámica.
- Solución estática, portable, autocontenida, de mantenimiento mínimo.
- Dos públicos principales: comunidad universitaria y general; profesionales de bibliotecas, archivos y otras instituciones patrimoniales.
- Español primero. Ante futura traducción revisada: HTML separado en /en/ y eventualmente /pt/, con hreflang. Sin selector de idiomas hasta contar con páginas reales.

## Identidad
Título editorial: **Salvar la memoria** (derivado de «Salvar la memoria después de la inundación», título de la presentación Hub.doc, 12/06/2026).
Subtítulo: «Rescate, conservación y preservación del patrimonio bibliográfico y documental».
Identificación: «Biblioteca Central “Prof. Nicolás Matijevic” · Universidad Nacional del Sur».
Reconocimiento: «Con el apoyo de Cultural Emergency Response (CER)».

### Dirección de arte
Estética editorial, documental y contemporánea; sobriedad y rigor técnico, sin dramatización de la catástrofe.
- Azul petróleo #263D43 (primario / encabezados).
- Verde grisáceo #627D79 (secundario / decoración, comprobar contraste real para texto).
- Papel #BB956F (acento, evitar texto de bajo contraste).
- Marfil #F5F2EB (fondos alternativos).
- Grafito #303330 (texto).
- Blanco #FFFFFF (superficies y fondos de lectura).
- Serif editorial para titulares: Source Serif 4 si se dispone de una fuente local con licencia; fallback Georgia o serif del sistema.
- Sans serif para cuerpo: Source Sans 3 o Inter local con licencia; fallback system-ui, sans-serif.
- Evitar cargar varias familias o pesos innecesarios. Si no hay recursos tipográficos oficiales/licenciados disponibles, emplear fuentes del sistema.
- Fotografías con relación de aspecto estable, tratamiento documental, epígrafes cuando aporten información e imágenes que expliquen actividades. Para la maqueta, preferir placeholders neutros de buen aspecto, no fotografías falsas. Sin galerías de stock que puedan confundirse con fotos del rescate.
- Usar secciones con aire, titulares claros, diagramas sencillos, grillas y tarjetas solo cuando faciliten la lectura.
- Sin carruseles automáticos, parallax, animaciones innecesarias, contadores animados, overlays invasivos ni estética de dashboard.

### Header, navegación y footer
- Header institucional con tres placeholders distintos para BC-UNS, UNS y CER (no representar sus logos reales sin disponer de archivos oficiales). Incluir los tres también en el footer. Diseño sobrio, jerarquía BC-UNS/UNS responsables y CER claramente identificado como apoyo.
- Reservar rutas simples bajo `/assets/img/logos/`, documentarlas y mantener texto alternativo descriptivo. Se puede emplear una caja HTML/CSS neutral con texto «Logo BC-UNS», «Logo UNS», «Logo CER»; dejar emplazamiento y rutas de reemplazo documentados. Si se usan archivos de placeholder, no imitar logotipos. Evitar imágenes rotas y conservar proporciones apropiadas.
- Enlaces de navegación: Inicio · El proyecto · Buenas prácticas · Cooperación institucional · Jornadas y capacitación · Laboratorio · Recursos.
- Menú responsive sin depender de JavaScript para ser accesible; marcar página activa con aria-current="page".
- Footer: identidad, tres placeholders de logo, reconocimiento a CER, acceso a la web de BC, CER y navegación esencial. No inventar datos de contacto ni leyendas legales. Si no se suministra un dato, usar lorem ipsum claramente marcado solo si el bloque es necesario.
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
│   └── despliegue.md
└── public/
    ├── index.html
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
    └── assets/
        ├── css/site.css
        ├── js/site.js (solo si es necesario)
        ├── img/
        │   ├── proyecto/
        │   ├── buenas-practicas/
        │   ├── jornadas/
        │   ├── laboratorio/
        │   └── logos/
        ├── fonts/ (solo fuentes licenciadas que se utilicen)
        ├── downloads/ (solo materiales públicos disponibles y autorizados)
        └── vendor/bootstrap/
            ├── bootstrap.min.css
            ├── bootstrap.bundle.min.js (si se utiliza)
            └── LICENSE
```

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
Encabezado breve, bloque introductorio, contenido estructurado con subencabezados, fichas o cronología, fotografía cuando sirva al relato, enlaces reales a secciones relacionadas y pie. No repetir contenidos completos de otra sección. No utilizar una landing única o una SPA.

### Fichas de buenas prácticas
Título; problemática; contexto; metodología empleada; materiales y recursos; resultados o aprendizajes; limitaciones y precauciones; documentación relacionada. Usar solo el contenido documentado de cada ficha, y lorem ipsum para los campos aún sin información, evitando convertir el relato en un protocolo prescriptivo. Puede usarse un índice en cada página con enlaces ancla.

## Metadatos, indexación y archivos web
- Títulos únicos y descripciones basadas en los textos sustentados, UTF-8, lang="es-AR", viewport.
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
- El validador y servidor de desarrollo pueden usar Python estándar como herramientas de prueba, no son dependencias de ejecución ni un build. No añadir herramientas pesadas al proyecto.
- HTML responsive y accesibilidad objetivo WCAG 2.2 AA, con verificación manual de menú, foco, móvil, navegación por teclado y contraste donde sea posible.

## Criterios de aceptación de la maqueta
1. Las once rutas del mapa (más 404) existen y se sirven por HTTP como páginas HTML independientes.
2. Bootstrap local (versión fija) y CSS común; ninguna dependencia prohibida.
3. Identidad editorial consistente; tres placeholders de logos en cabecera y footer de cada página.
4. Enlaces, anclas, recursos y rutas locales válidos; no hay archivos JS/CSS o imágenes faltantes. Sin links internos a descargas inexistentes.
5. Contenido extraído de docs/contenidos.md, ausencia de hechos inventados y faltantes en lorem ipsum reconocible. No mostrar datos internos ni imágenes que sugieran una atribución falsa.
6. Páginas adaptadas a desktop y móvil; menú utilizable y páginas legibles aun sin JS.
7. No conexiones a terceros durante la carga de página, estilos/scripts inline ni funcionalidad que requiera relajar CSP.
8. Checklist de publicación pendiente explicitado en docs/despliegue.md, y lista de placeholders pendientes de completar documentada.
