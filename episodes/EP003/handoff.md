# EP003 · handoff.md — para Google Antigravity

**Episodio:** EP003 · Scan Before You Receive / Escanea antes de recibir · v02
**Estado:** SCRIPT_READY (v02), pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos
- `episodes/EP003/production.json`: **fuente de verdad**. Pasa `validate_production` del repo.
- `episodes/EP003/storyboard.md`: tablas generadas desde el JSON.
- `episodes/EP003/script_EN.md`, `script_ES.md`: textos literales de locución.
- `episodes/EP003/research.md`: fuentes y límites del dato científico.
- `episodes/_tools/ep003_gen.py` + `ep003_docs.py`: regeneran todo. Cambiar la jugada ahí.

## Instrucciones de producción
1. S1 (0–3.5 s) es el hook: congelado con la presión fuera del cono de A6. Una animación maestra de 35.0 s, 30 fps, 1080×1920. EN y ES comparten la animación.
2. **Nuevo requisito del motor: giro de cabeza.** El rig necesita control de yaw de cabeza independiente del cuerpo. Eventos `scan_head_turn`: ≥ 60° fuera del balón, ≥ 0.3 s, y volver al balón. Es el corazón del episodio.
3. **Cono de visión** de A6 (60°, blanco al 25 %). En S2 apunta siempre al balón; en S4 barre hacia D8 (se enciende naranja "PRESIÓN") y hacia el espacio (zona verde "ESPACIO"). En S4 va además un recuadro POV arriba a la derecha "WHAT HE SEES / LO QUE VE" con lo que capta cada mirada.
4. **Comparación justa:** el pase de A4 y la carrera de D8 son iguales en S2 y S4 (misma velocidad y trayectoria). Solo cambian la cabeza de A6, su perfil y su primer toque.
5. S3: rewind de S2 (7.0 → 3.5 s maestro) a ~2x; termina exactamente en `restore_state_at_end`.
6. S5: sin remate ni gol. Congelar en 18.8 s.
7. S6: congelado en 13.9 s (balón en vuelo). Arcos tenues SIN numerar (no se prescribe un número fijo de miradas) alrededor de la cabeza de A6 y minimapa arriba a la derecha "WHAT HE KNOWS / LO QUE SABE". Chip de fuente visible ≥ 3 s.
8. Subtítulos provisionales: re-alinear con la voz real; ≤ 2 líneas, ≤ 42 caracteres por cue, zona segura.

## Dependencias y licencias
- Voz EN/ES, música, SFX y tipografía: **PENDIENTES** (`licenses/`).
- Rig con yaw de cabeza, cono, arcos y minimapa: crear en `engine/` (original).
- Prohibido: retransmisiones, escudos, jugadores reales, fotos del investigador.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- En S2, D8 nunca entra en el cono de A6 antes del robo.
- Los giros de cabeza de S4 se distinguen en un móvil a tamaño real.
- La frase del estudio dice "linked / asoció", nunca "proved / demostró".
- Entregables en `renders/EP003/` con el mismo esquema que EP002.

## Riesgos
- Si el motor no puede girar la cabeza, el episodio no funciona: avisar antes de producir (bloqueo, no sustituir por otro gesto).
- La tarjeta ES es más larga ("Vuelve a mirar mientras viaja"): revisar ajuste de línea.
