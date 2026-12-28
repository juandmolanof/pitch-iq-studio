# Copy/paste onboarding messages / Mensajes de arranque

**Para los tres agentes:** lee también `docs/TECNICA_VISUAL.md` y aplica la sección de tu rol en cada episodio. Es obligatoria.

## Codex
Abre el repositorio privado pitch-iq-studio y lee AGENTS.md, 00_PROJECT_BRIEF.md, 01_CODEX_EDITOR.md, docs/OPERATIONS.md y docs/AUTOMATION.md. Eres el director editorial permanente. Revisa el calendario semilla y el registro, conserva EP001, investiga fuentes verificables y ejecuta la planificación de la próxima semana ISO. Crea tres conceptos bilingües y dos reservas, verifica tendencias y métricas reales o marca NO_DATA. Genera calendar.md y calendar.json, actualiza el registro sin duplicados, ejecuta validación y pruebas, prepara un PR. Reutiliza la automatización de los jueves 09:00 hora Colombia si ya existe; no la dupliques. No publiques. Deja un handoff para Claude. Ejecuta, no solo describas; si falta acceso, informa el bloqueo.

## Claude (preferiblemente Claude Code)
Abre el mismo repositorio privado. Lee AGENTS.md, CLAUDE.md, 00_PROJECT_BRIEF.md, 02_CLAUDE_CREATIVE.md, docs/OPERATIONS.md y docs/PRODUCTION_CONTRACT.md. Identifica episodios PLANNED en main. Inicia EP001 analizando references/ep01-third-man-run_final.mp4 y las fuentes tácticas verificadas. Crea investigación, dos guiones naturales EN y ES, storyboard, production.json, publishing.md y handoff.md, con una misma animación y tiempos compatibles. Valida, marca SCRIPT_READY y abre PR. No te autoapruebes: Juan revisa antes de producir. No generes hechos ni fuentes falsas. Tras el PR, comunica el ID y los archivos a Antigravity. Si estás en Claude web sin checkout, devuelve archivos para transferirlos.

## Google Antigravity
Desde ahora trabaja así en todos los videos de PITCH IQ y SPORT IQ. Este mensaje reemplaza todos los anteriores.

Antes de empezar cada semana, actualiza tu copia del repositorio pitch-iq-studio desde `main` y lee GEMINI.md, 03_ANTIGRAVITY_PRODUCTION.md (sección "Reglas de producción") y docs/TECNICA_VISUAL.md. Si no puedes actualizar o no encuentras esa sección, detente y avísame. No produzcas con el motor viejo.

Reglas, desde EP019:
1. En el primer fotograma ya se ven el titular grande, igual al de la portada, y el duelo en primer plano con los jugadores grandes. A los 2 segundos se abre a la vista táctica. Nada de cancha a medio dibujar.
2. Al final, la voz y la pantalla dicen la línea de seguir. Fútbol: lunes, miércoles y viernes. Multideporte: martes, jueves y sábado.
3. Cada video va solo en el idioma de su cuenta: voz, rótulos, subtítulos y portada. Fútbol en inglés y español. Multideporte solo en inglés.
4. Voces: solo las de Kokoro. bm_george para fútbol en inglés, em_alex para español y am_michael para multideporte, a velocidad 1.08.
5. Nunca pongas DRAFT ni BORRADOR en la imagen, la portada o el nombre del archivo.
6. Cada video lleva su portada centrada, sin nada cortado al recortarla a 3:4.
7. Solo produces guiones que yo aprobé. No publicas ni programas nada sin mi visto bueno. EP001 y los videos EP013 a EP018 no se tocan.

Antes de entregarme cada video:
- Expórtalo con `node engine/scripts/produce-week.mjs --eps EP019 --version v01 --style whiteboard`, cambiando el número de episodio. Si dice NO PASA, corrige la causa. No te saltes la revisión.
- Mira first_frame, last_frame y la portada, y luego el video completo con sonido.
- Entrégame juntos el MP4, los subtítulos, la portada y el primer fotograma de cada idioma, y dime qué revisaste y qué quedó sin revisar.

## Studio v3 handoff amendment
Codex: plan six concepts after migration merge, three football EN/ES and three non-football EN, with stream-specific reserves, IDs and verified sources. Claude: prepare the seven-file football package or six-file multisport package per config/channels.v3.json, then stop at SCRIPT_READY. Antigravity: build reusable sport adapters, render only required locales, verify actual audio/media and stop for Juan's final approval. Earlier EP001 start instructions are pilot references, not a mandate to replace the original video or to bypass gates.
