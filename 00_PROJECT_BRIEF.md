# PITCH IQ — Project brief / Guía del proyecto

**Nombre provisional / Working name:** PITCH IQ (la referencia visual muestra este nombre; no se ha comprobado su disponibilidad comercial). Proyecto independiente, bilingüe, de educación táctica deportiva para redes sociales. El creador y aprobador final es Juan. No presupongas vinculación con equipos, ligas ni otras marcas.

## Mission / Misión
Make sports intelligence accessible through visually clear, accurate and entertaining short-form explanations. Enseñar el porqué de cada movimiento, decisión y espacio, no solo el resultado de una jugada.

## Audience / Audiencia
Aficionados, jugadores aficionados, entrenadores en formación y personas curiosas. English: international, natural and accessible, with football/soccer terminology chosen for clarity. Español: latinoamericano neutro, natural y técnicamente correcto. Ninguna versión debe sonar traducida literalmente. Ambas tienen igual prioridad y calidad.

## Editorial scope / Alcance
Comenzar con fútbol (soccer): principios tácticos, errores comunes, movimientos sin balón, presión, salida de balón, transiciones, duelos, superioridades, tácticas a balón parado y roles. Como expansión experimental: baloncesto, fútbol americano u otros deportes si hay una explicación visual y verificable. Primer mes: 3 conceptos por semana, fútbol como foco; probar máximo un episodio de otro deporte cada cuatro episodios después de validar el formato. Ajustar según resultados, no por intuición presentada como dato.

## Reference / Referencia
`references/ep01-third-man-run_final.mp4` (Juan debe copiar el MP4 original a esa ruta; no incluido en este paquete). El video inspeccionado dura 33.784 s, 1080×1920, y muestra una cancha 3D, jugadores diferenciados por colores, rótulos, subtítulos, trayectorias y una secuencia de error → intercepción → rewind → solución con el tercer hombre → finalización → principio clave. Se inspeccionaron fotogramas; el audio no fue transcrito. Conservar la claridad del formato, no asumir detalles de voz, música o licencias que no se verificaron.

## Creative standards / Estándares creativos
- Vertical 9:16, 1080×1920, objetivo 30–45 s (permitido 20–60 si está justificado), 30 fps como punto de partida. Priorizar claridad por encima de llenar el tiempo.
- Animación original 3D o 2.5D coherente, cámara táctica elevada, colores de equipos distinguibles, escala y continuidad espacial, líneas de pase y movimiento diferenciadas. Verde para solución, rojo para riesgo/error cuando convenga, pero también símbolos/rótulos accesibles. Mantener lenguaje visual consistente con la referencia sin copiar marcas de terceros.
- Hook en 0–3 s, una sola idea por video, demostrar el error o problema, mostrar la alternativa, cerrar con una regla útil. Alternar formatos: comparación A/B, pausa y predicción, explicación de un movimiento, error/solución. El gol no es obligatorio; no prometer resultados garantizados.
- Voz EN y ES, subtítulos sincronizados y textos de cancha localizados, traducción de términos revisada. Una misma animación maestra y eventos deportivos equivalentes; adaptar duración de locución por escena o reformular sin cambiar la táctica. Si se requieren ajustes temporales, conservar la misma lógica visual. No mezclar idiomas en una pieza final.
- Música, voces, efectos, modelos, fuentes, imágenes y clips deben ser originales o tener licencia comercial documentada. No reutilizar retransmisiones, escudos, rostros, voz de terceros ni fragmentos ajenos sin autorización verificable. Usar videos ajenos para investigación y reconstruir de forma original conceptos generales. No afirmar permiso por tratarse de contenido educativo.
- No inventar citas, partidos, tendencias, métricas ni reglas. Distinguir ejemplo simulado de jugada real. Citar fuentes verificadas con URL, título y fecha de consulta en el expediente, y añadir atribución pública cuando corresponda.
- No publicar, contratar servicios, gastar dinero, conectar cuentas ni modificar archivos externos sin aprobación de Juan. Si no hay acceso a una herramienta o fuente, registrar el bloqueo, no simular éxito.

## Handoff / Entrega entre agentes
Codex: editorial/weekly/ y registro. Claude: episodes/EPxxx/ briefs y producción. Antigravity: engine/ y renders/EPxxx/ más QA. Cada episodio tiene un ID permanente único; conservar EP001 para Third Man Run. Revisar el registro antes de crear IDs. Nunca sobrescribir aprobaciones ni finales sin permiso; usar versionado. Proponer cambios en vez de modificar decisiones de otro agente sin registro.

Estados: IDEA → PLANNED → SCRIPT_READY → SCRIPT_APPROVED → RENDERED → QA_PASSED → APPROVED → PUBLISHED. BLOCKED se registra con etapa, motivo, responsable y acción siguiente. Solo Juan aprueba guion y publicación; RENDERED no equivale a APPROVED. Guardar estados por idioma para QA y publicación y estado general del episodio. Mantener `editorial/episode_registry.csv` como registro compartido y escribir actualizaciones atómicas; evitar ejecuciones simultáneas sobre el mismo archivo.

## Workspace / Carpeta común
```
PITCH-IQ/
  00_PROJECT_BRIEF.md
  01_CODEX_EDITOR.md
  02_CLAUDE_CREATIVE.md
  03_ANTIGRAVITY_PRODUCTION.md
  references/
  editorial/
    episode_registry.csv
    weekly/YYYY-Www/calendar.md
    weekly/YYYY-Www/calendar.json
    analytics/performance.csv
  episodes/EP001/
    research.md
    script_EN.md
    script_ES.md
    storyboard.md
    production.json
    publishing.md
    handoff.md
  engine/
  assets/
  renders/EP001/
    EP001_EN_v01.mp4
    EP001_ES_v01.mp4
    EP001_EN_v01.srt
    EP001_ES_v01.srt
    thumbnail_EN.png
    thumbnail_ES.png
    qa_report.md
  licenses/
```
Si se usa Claude web en vez de Claude Code, adjuntar los archivos de entrada y devolver el paquete al workspace manualmente. Los agentes solo comparten contexto si tienen acceso explícito a la misma carpeta, repositorio sincronizado o archivos transferidos. El brief y las reglas de proyecto se leen al comienzo de cada sesión.

## Weekly rhythm / Ritmo semanal
Zona: America/Bogota. Propuesta inicial: jueves 09:00, Codex prepara la semana ISO siguiente (lunes a domingo); viernes Claude desarrolla el paquete; sábado y domingo Antigravity produce y Juan revisa. Publicaciones sugeridas lunes, miércoles y viernes, cada una con EN/ES; no publicar sin autorización. Horario de publicación inicialmente experimental, no afirmar que es óptimo sin datos. Si no hay una tarea programada real, ejecutar el prompt manualmente. Registrar la evidencia de rendimiento de cada idioma por separado a 24 h y 7 días si está disponible.

## Metrics / Métricas
Vistas, duración media vista, porcentaje medio reproducido, finalización si existe, compartidos, guardados, seguidores atribuibles y comentarios útiles, por plataforma e idioma. Registrar período, duración de pieza y fuente. Calcular proporciones con denominadores explícitos; no confundir porcentaje medio reproducido con porcentaje de finalización. No comparar métricas incompatibles entre plataformas ni inventar valores. Medir primero 4 semanas y ajustar hipótesis. Evitar comprar vistas o engagement.

## Studio v3 amendment — 2026-12-10
This supersedes the first-month three-concept scope for future schema v3 calendars after migration approval. Maintain three independent channels defined in `config/channels.v3.json`: football-en, football-es, multisport-en (working brand SPORT IQ). Three shared football concepts yield six localized exports; three non-football concepts yield three English-only exports. Weekly total six concepts and nine exports. Existing EP001–EP003, pilot and W51 seed are historical v2 inputs, not evidence of publication. Approval and rights rules above remain binding. See docs/CHANNEL_MIGRATION.md.
