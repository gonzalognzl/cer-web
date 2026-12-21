# Salvar la memoria · Revisión de la primera maqueta

La maqueta está pendiente de aprobación institucional. Solo se ensayó localmente. Usar [contenidos](contenidos.md) para la trazabilidad de las fuentes y [despliegue](despliegue.md) para el control previo a publicación.

## Textos por incorporar

Hay 53 párrafos con `class="content-placeholder"` y `data-placeholder="true"`. Para localizarlos, ejecutar `git grep --no-index -n 'data-placeholder="true"' -- public` desde la raíz. Reemplazar cada párrafo completo con material revisado y quitar la marca al completar el campo. Si se descarta un bloque, revisar el título y los enlaces asociados.

| Página | Cantidad | Ubicación y contenido requerido |
|---|---:|---|
| `/proyecto/` | 3 | Patrimonio afectado, historia y composición de los fondos. Resultados y continuidad, balance cuantitativo y datos de ejecución, cierre o continuidad que se autoricen. |
| `/cooperacion/` | 2 | Ficha de Casa K'ojom, precisar la contribución. Colaboración local y comunitaria, detallar aportes y organizaciones con autorización. |
| `/jornadas/` | 1 | Talleres de fortalecimiento, detalles del taller intensivo según el programa comprobado. |
| `/laboratorio/` | 7 | El espacio de conservación, completar adquisición y acondicionamiento, distribución y zonas de trabajo, equipamiento e instrumental, condiciones ambientales. Actividades y proyección, completar actividades previstas, evolución del acondicionamiento y proyección institucional. |
| `/recursos/` | 6 | Documentos y herramientas por incorporar, completar memoria, plantilla de trazabilidad, plantilla de monitoreo ambiental, criterios de daños y triage, materiales de capacitación y guías o protocolos. Habilitar enlaces solo cuando las versiones públicas estén disponibles y aprobadas. |

Los otros 34 párrafos corresponden a las fichas bajo `/buenas-practicas/`. Cada campo enumerado requiere un bloque. Las fichas relatan una experiencia situada y necesitan revisión profesional.

| Subruta y ancla | Campos por completar |
|---|---|
| `gestion-emergencias/#triage` | Materiales y recursos, cuadro definitivo de triage. |
| `gestion-emergencias/#coordinacion` | Resultados o aprendizajes, limitaciones y precauciones. |
| `gestion-emergencias/#espacios` | Resultados o aprendizajes. |
| `gestion-emergencias/#preparacion` | Metodología, materiales y recursos, limitaciones y precauciones, planes o protocolos autorizados. |
| `intervencion-documental/#secado` | Materiales y recursos. |
| `intervencion-documental/#congelamiento` | Materiales y recursos. |
| `intervencion-documental/#limpieza` | Materiales y recursos, resultados o aprendizajes, limitaciones y precauciones. |
| `intervencion-documental/#contaminacion` | Materiales y recursos, resultados o aprendizajes. |
| `intervencion-documental/#consolidacion` | Resultados o aprendizajes, limitaciones y precauciones, fichas de tratamientos. |
| `intervencion-documental/`, después de las fichas | Casos y resultados por tipo de material. |
| `documentacion-trazabilidad/#decisiones` | Materiales y recursos, resultados o aprendizajes, limitaciones y precauciones. |
| `documentacion-trazabilidad/#seguimiento` | Resultados o aprendizajes, limitaciones y precauciones. |
| `documentacion-trazabilidad/#herramientas` | Materiales y recursos, resultados o aprendizajes, limitaciones y precauciones. |
| `conservacion-preventiva/#colecciones` | Materiales y recursos, limitaciones y precauciones. |
| `conservacion-preventiva/#monitoreo` | Limitaciones y precauciones. |
| `conservacion-preventiva/#guarda` | Resultados o aprendizajes, limitaciones y precauciones, documentación relacionada con criterios, guías, plan de mantenimiento y ficha. |

## Identidad, imágenes y gráfico

En cada uno de los doce HTML hay tres cajas de texto `.brand` en la cabecera y tres en el pie. Mantenerlas como contenedores al sustituir sus textos por imágenes oficiales, respetar proporciones, ajustar el borde y fondo provisionales en `site.css` y comprobar las guías de uso. Se prevén los siguientes archivos dentro de `public/assets/img/logos/`.

| Caja | Archivo previsto | Texto alternativo de referencia |
|---|---|---|
| BC-UNS | `bc-uns.svg` | Biblioteca Central «Prof. Nicolás Matijevic» |
| UNS | `uns.svg` | Universidad Nacional del Sur |
| CER | `cer.svg` | Cultural Emergency Response |

Reservas fotográficas bajo `public/assets/img/`. Las rutas de reemplazo son propuestas. Todos los espacios son recuadros vacíos con texto descriptivo y fondo azul grisáceo claro. Hay **11 ubicaciones**.

| Página y ubicación | Fotografía autorizada por incorporar | Ruta prevista |
|---|---|---|
| Inicio, portada | Documentación del rescate patrimonial | `proyecto/rescate.webp` |
| Inicio, acceso a Jornadas | Semana de talleres y jornadas | `jornadas/semana.webp` |
| Inicio, acceso al laboratorio | Espacio en acondicionamiento | `laboratorio/espacio.webp` |
| Inicio, acceso a cooperación | Voluntariado | `cooperacion/voluntariado.webp` |
| El proyecto, respuesta institucional | Rescate de las colecciones afectadas | `proyecto/colecciones.webp` |
| Preparación y respuesta, final de fichas | Organización de los equipos de rescate | `buenas-practicas/equipos.webp` |
| Rescate e intervención, casos | Evidencia de intervención documental | `buenas-practicas/intervencion.webp` |
| Cooperación, colaboración local | Voluntariado | `cooperacion/voluntariado.webp` |
| Jornadas, talleres de fortalecimiento | Semana de talleres y jornadas | `jornadas/semana.webp` |
| Laboratorio, espacio de conservación | Acondicionamiento del espacio | `laboratorio/espacio.webp` |
| Laboratorio, actividades y proyección | Zonas de trabajo | `laboratorio/zonas.webp` |

Sustituir el contenido de cada `figure` y adaptar sus estilos. Conservar la proporción prevista (32:25 para la portada y 16:9 en los recuadros) o ajustar el diseño al material aprobado. Incorporar dimensiones reales, texto alternativo contextual, epígrafe, crédito y permiso de uso. Usar carga diferida fuera de la primera vista. Excluir originales, metadatos sensibles e identificadores.

En `/buenas-practicas/conservacion-preventiva/#monitoreo`, sustituir `.chart` por un gráfico o captura autorizada y accesible, por ejemplo `buenas-practicas/registro-ambiental.webp`, con alternativa textual. Revisar unidades, período y anonimización. No deducir series de una captura ni presentar límites internos como valores ideales.

## Datos y recursos por validar

- Mantener la estimación de aproximadamente 70.000 volúmenes afectados como dato de impacto. La cifra de 55.000 de H refiere a rescate o reubicación y el borrador R tiene datos incompletos. Conciliar definiciones, fuentes y fecha de corte antes de informar rescatados, intervenidos, estabilizados, congelados, reincorporados, insumos, capacitación u horas.
- Validar hitos de 2025 y 2026, estado del laboratorio, adquisición y adecuación del contenedor, cronograma y alcance de actividades. El formulario CER contiene propuestas. Las fechas y montos financieros requieren respaldo y autorización de divulgación.
- Verificar los aportes institucionales, en especial Casa K'ojom, y los datos de los talleres. Confirmar fechas, docencia y participación local del intensivo. Distinguir el programa de las jornadas del programa del taller.
- Revisar técnicas, precauciones y alcance de las pruebas de liofilización. Validar las fichas y el esquema de seguimiento. Anonimizar las plantillas y eliminar enlaces internos antes de ofrecerlas. No convertir planes propuestos en protocolos aprobados.
- Los ocho destinos externos coinciden con las URL indicadas en la base. Falta comprobar disponibilidad y contenido de BC-UNS, CER, programa, colección RID-UNS, playlist de YouTube, NEDCC, IFLA y Hub.doc. Confirmar enlaces persistentes individuales cuando existan depósitos. Los videos se enlazan mediante la lista general.
- Acordar licencias, fotografías y marcas. Mantener únicamente el español hasta disponer de traducciones revisadas.

## Alcance de las pruebas

- El servidor Python local sirvió las once rutas, `404.html` y todos los activos desde `public/`. Se contrastaron las respuestas con los archivos y se comprobaron 322 enlaces internos contando repeticiones, incluidas 35 referencias a anclas, además de las rutas de recursos, marcas, campos pendientes, metadatos y jerarquía de encabezados.
- En una segunda prueba local se envió la CSP de [despliegue](despliegue.md) mediante cabecera HTTP. Chrome sin interfaz cargó los doce HTML con JavaScript desactivado a 320, 390, 768, 1024, 1200 y 1440 píxeles. Sin desbordamiento horizontal, solicitudes a terceros, errores de carga ni avisos de consola en las pruebas. Se revisaron capturas de inicio e interiores, foco del menú con Tab y apertura con Enter a 390 px. Se verificó la familia tipográfica calculada de todos los elementos del cuerpo. Las seis combinaciones de texto y fondos dieron contrastes de 5,93:1 a 11,70:1.
- Falta la auditoría completa WCAG 2.2 AA, incluyendo lector de pantalla, ampliación, espaciado, recorrido exhaustivo por teclado, otros navegadores y dispositivos físicos. Repetir tras cargar los recursos definitivos.
- Quedan pendientes el subdominio, aprobación editorial y autorización expresa, pruebas de staging y servidor institucional, HTTPS, cabeceras y CSP reales, caché, tipos MIME y respuesta personalizada con estado HTTP 404 para rutas inexistentes. El archivo de error se ensayó directamente con estado 200.
- Seguir el checklist de [despliegue](despliegue.md). Con dominio y aprobación, definir sitemap, canonical, URL e imagen sociales, revisar robots y retirar las restricciones de indexación solo en páginas aprobadas. Mantener el error 404 fuera del índice.
