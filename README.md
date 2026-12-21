# Salvar la memoria — Biblioteca Central UNS

Micrositio institucional de memoria y transferencia de conocimientos sobre el rescate, conservación y preservación del patrimonio bibliográfico y documental de la Biblioteca Central «Prof. Nicolás Matijevic» de la Universidad Nacional del Sur, con apoyo de CER, a raíz de la inundación de Bahía Blanca del 7 de marzo de 2025.

**Estado inicial:** documentación y especificaciones para construir la primera maqueta. El directorio `public/` será creado por Codex durante la implementación. No se trata de un sitio ya construido ni publicado.

## Documentación
| Archivo | Finalidad |
|---|---|
| `AGENTS.md` | Reglas permanentes de trabajo para Codex y agentes. |
| `PROMPT_CODEX.md` | Encargo de implementación inicial. |
| `docs/arquitectura.md` | Arquitectura, mapa del sitio, estética, accesibilidad y criterios técnicos. |
| `docs/contenidos.md` | Base documental y editorial; contenido disponible, fuentes y pendientes. |
| `docs/despliegue.md` | Publicación, seguridad y mantenimiento. |
| `CHANGELOG.md` | Historial de cambios del proyecto. |
| `.gitignore` | Exclusión de archivos privados, temporales y ajenos al sitio. |

## Inicialización
Desde un directorio vacío, extraer el paquete de documentación a su raíz (no crear otra carpeta interna). Si ya existiera un repositorio Git, no reinicializar ni cambiar su rama.

```bash
git init -b main
git add .
git status
git commit -m "docs: especificaciones iniciales del micrositio"
```

Abrir Codex en esta raíz y pedirle que ejecute íntegramente `PROMPT_CODEX.md`. El archivo `AGENTS.md` establece las reglas que debe respetar también en futuras iteraciones.

## Desarrollo local (después de la implementación)
Sin instalación de dependencias ni compilación. Usar un servidor HTTP estático para que las rutas desde la raíz se resuelvan correctamente:

```bash
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Abrir http://localhost:8080/. El servidor Python es solo para pruebas locales; no utilizarlo como servidor de producción.

## Edición futura
- HTML: editar el `index.html` de la sección correspondiente.
- Estilos: editar `public/assets/css/site.css`.
- Imágenes y logos: reemplazar los placeholders definidos por sus archivos oficiales/autorizados, y actualizar el texto alternativo cuando corresponda.
- Todo texto lorem ipsum o marcado `data-placeholder="true"` requiere carga de contenido editorial. Antes de la publicación real, revisar los resultados del relevamiento de pendientes.
- Mantener los materiales internos (PDF originales de trabajo, fotografías sin autorización, etc.) fuera de `public/`; se puede usar `fuentes/`, ignorado por Git. No hace falta copiar los PDF para la maqueta: la base extraída está en `docs/contenidos.md`.

Para producción se publica solo `public/`. Ver `docs/despliegue.md`.

No se presupone que el repositorio sea público. Antes de subirlo a un remoto público, verificar qué información se comparte (incluidos documentos de trabajo). El sitio no necesitará credenciales ni variables de entorno.
