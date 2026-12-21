# Prompt de implementación inicial — Salvar la memoria

Desarrollá en el repositorio actual la primera maqueta funcional multipágina del micrositio **Salvar la memoria**, de la Biblioteca Central «Prof. Nicolás Matijevic» de la Universidad Nacional del Sur, sobre el proyecto de rescate, conservación y preservación del patrimonio bibliográfico y documental con apoyo de Cultural Emergency Response (CER), después de la inundación del 7 de marzo de 2025.

## 1. Lectura inicial obligatoria y alcance
Antes de escribir código, leé completos:
- AGENTS.md
- README.md
- docs/arquitectura.md
- docs/contenidos.md
- docs/despliegue.md

Inspeccioná `git status` y el árbol de archivos. Trabajá en la raíz existente; no crees un proyecto paralelo. El repositorio puede estar recién inicializado. Respetá toda modificación previa del usuario. La documentación define las decisiones de diseño y arquitectura aprobadas. En casos de incertidumbre editorial, respetá la regla de lorem ipsum en lugar de inventar información.

El objetivo es dejar una **maqueta navegable, visualmente sólida, completa en su estructura y preparada para que el usuario cargue los textos, datos, fotografías y marcas definitivas posteriormente**. No publicar ni desplegar remotamente. No realizar commits o pushes automáticamente.

## 2. Tecnología estrictamente delimitada
Implementá un sitio estático multipágina con HTML5 semántico, CSS, JavaScript vanilla (ES6+) y Bootstrap 5.3.x oficial precompilado, alojado localmente. Fijá su versión y registrá fuente/licencia. Descargá la distribución oficial con herramientas básicas si está permitido; no instalar gestores de paquetes o dependencias de build. Si la descarga está bloqueada, no agregar un CDN ni sustituir Bootstrap por código de imitación: documentá el bloqueo, continuá con el resto y señalá qué queda sin verificar.

No uses Node.js, npm, TypeScript, Tailwind, react, vue, angular, jQuery, PHP, CMS, SSG, Sass, Vite, Webpack, backend, bases de datos ni herramientas de compilación. No agregues dependencias de JavaScript aparte de Bootstrap. No generar HTML mediante un script en tiempo de ejecución. No requerir Docker.

El directorio `public/` es el producto publicable. CSS de sitio y JS propio separados; nada inline. No modificar Bootstrap. Recursos locales (incluidas fuentes si se usan, con licencia). Usar rutas desde raíz, páginas con index.html y navegación sin JS. No utilizar CDN, trackers, cookies propias, reproductores embebidos ni otros servicios externos en la carga de página.

## 3. Construcción
Creá la estructura y páginas definidas en docs/arquitectura.md, incluyendo las cuatro subsecciones de Buenas prácticas, la página 404 y el robots.txt de maqueta. Hacé funcionales todas las rutas de la navegación y los enlaces internos. No generes sitemap, canonical u otras URL absolutas falsas mientras no se confirme el subdominio independiente. Marcá la maqueta noindex, nofollow.

Aplicá fielmente la estética acordada: editorial/documental, sobria y contemporánea; azul petróleo, verde grisáceo, marfil, grafito y acento papel. Titulares serif y texto sans serif, usando fuentes locales licenciadas o del sistema. Utilizá fotografía a gran formato, grillas, cronología y fichas cuando tengan sentido, sin convertirlo en una página genérica de marketing. Priorizar buena jerarquía visual y legibilidad, responsive en desktop, tablet y móvil.

El header/navbar y el footer de **cada página** deben incluir los tres placeholders identificados para los logos de:
1. Biblioteca Central UNS (BC-UNS)
2. Universidad Nacional del Sur (UNS)
3. Cultural Emergency Response (CER)

No fabriques logotipos ni los descargues de orígenes arbitrarios. Asegurá que puedan sustituirse fácilmente por archivos oficiales manteniendo el diseño y documentá las rutas/nombres de reemplazo.

Usá placeholders fotográficos neutros, con relación de aspecto y etiqueta de qué imagen corresponde incorporar. La maqueta también puede usar stock con licencia verificable almacenado localmente, siempre señalado «Imagen ilustrativa»; preferí placeholders si hay dudas. No utilices imágenes de otras inundaciones como si fueran la de Bahía Blanca ni piezas generadas como fotografías documentales reales. No exponer originales privados, capturas con datos internos ni fotos de los PDF.

Creá templates de estructura mediante HTML consistente replicado entre páginas; no añadas motores de templates, includes dinámicos ni dependencias de generación. Header, navbar, footer, espaciados, estilos y estados activos homologados. Sin botones sin acción ni enlaces href="#" que simulen funciones. La navegación esencial debe funcionar sin JS.

## 4. Contenidos: condición indispensable
Usá solo el contenido sustentado que consta en docs/contenidos.md para los textos fácticos, las referencias y cifras. Conservá las unidades, las condiciones y el carácter preliminar de los datos. Las referencias internas son para trazabilidad editorial, no para exponer archivos internos en el sitio.

**No generes texto de relleno verosímil.** No inventes prosa institucional, datos, afirmaciones, citas, aportes de entidades, servicios, títulos, biografías, comparaciones, resultados ni cronologías nuevas. Si un bloque requiere texto adicional que no aparece en la base documental, colocá literalmente «Lorem ipsum dolor sit amet, consectetur adipiscing elit.»; aplicá `class="content-placeholder"` y `data-placeholder="true"` y un estilo discreto pero distinguible. En campos de cifras sin dato no simules números: lorem ipsum sin cifra. En tarjetas con descarga futura no enlaces archivos inexistentes. Para gráficos pendientes insertá un placeholder, no una serie sintética.

El contenido técnico se presenta como experiencia de rescate documentada, no como recomendación universal ni protocolo ya aprobado. No publicar instrucciones químicas, sanitarias o de intervención que requieren validación especializada. No incluyas datos personales, ubicaciones internas, IDs de ejemplares, presupuestos preliminares, originales privados ni links internos.

En la sección de jornadas enlazá el programa, la colección del RID-UNS y la playlist reales. En recursos, incorporá únicamente enlaces públicos que constan en la base. El laboratorio se presentará en implementación; usar su fundamentación documentada y lorem ipsum para detalles no disponibles.

## 5. Revisión funcional y calidad
Después de construir la maqueta:
- Verificá el árbol del resultado y que solo `public/` sea necesario para su servicio.
- Usá un servidor local HTTP simple (Python estándar, sin build) para ensayar las once rutas, 404.html y los activos; comprobá que todos los enlaces internos, anclas y referencias a imágenes, CSS y JS existan. No confundir la prueba de 404.html con una verificación del código 404 del servidor productivo.
- Comprobá que la navegación y el contenido básico funcionen sin JavaScript y que no se carguen terceros. Inspeccioná que no haya estilos/handlers/scripts inline incompatibles con CSP.
- Si hay navegador disponible, verificá visualmente home y páginas internas en escritorio y móvil, navegación por teclado, foco visible, ausencia de desbordamientos, contrastes, encabezados y errores de consola. Corregí problemas. Si no hay navegador, reportá explícitamente qué revisión visual queda pendiente.
- Asegurá que los logos placeholder aparezcan en header y footer de todas las páginas, no haya imágenes rotas, ningún enlace simule una acción y el lorem ipsum marcado sea identificable.
- Revisá los textos contra docs/contenidos.md. No introduzcas resultados o cifras que la documentación advierte como pendientes.
- No configures producción, no solicites credenciales, no instales software externo ni cambies la arquitectura para resolver una limitación de entorno.
- Consultá git status y git diff antes de informar. No comitees ni publiques.

Ejecutá las validaciones que estén a tu alcance con herramientas ya instaladas. No agregues Node ni herramientas de pruebas como dependencias del repositorio. Si alguna prueba falla, corregila y repeti la verificación cuando sea posible; si está bloqueada, describí el motivo.

## 6. Documentación del resultado
Actualizá README.md y CHANGELOG.md con el estado real de la maqueta, versión exacta de Bootstrap y forma de probar. Creá `docs/pendientes.md` con:
- todos los bloques lorem ipsum y placeholders de imágenes/logos (página, ubicación y qué debe incorporarse);
- inconsistencias o datos por validar;
- archivos y nombres previstos para sustituir logos;
- recursos sin revisar y qué falta para publicar;
- verificaciones de accesibilidad/CSP/navegador/servidor que no se pudieron realizar.

Conservá la documentación de arquitectura, contenidos y despliegue como referencia; si se tomó una decisión nueva justificada, registrala sin cambiar restricciones aprobadas. No declares un sitio publicado ni aprobado.

Al finalizar, entregá un resumen ejecutivo con el árbol funcional, las pruebas ejecutadas y sus resultados, pendientes y decisiones relevantes, sin dar por efectuadas acciones que no realizaste. Trabajá de modo autónomo y detenete solo ante un bloqueo que impida continuar con un aspecto esencial (si no, dejá el pendiente y avanzá con el resto).
