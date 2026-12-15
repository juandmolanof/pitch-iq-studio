# EP017 · handoff.md — para Google Antigravity

**Episodio:** EP017 · Volleyball: Defend the Hole the Block Leaves · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep017.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 35.0 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Cancha de vóley (adaptador nuevo). Nuestro equipo (azul) defiende el lado x < 50; red en x 50.
6. Dibujar la sombra del bloqueo (zona gris translúcida detrás de RB y MB, hacia la línea).
7. S3: BR se queda dentro de la sombra; el balón va al ángulo vacío. S5: BR sale de la sombra al ángulo y el balón le llega.
8. Congelar antes del contacto/caída del balón. Sin puntos.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- indoor volleyball court adapter (net 2.43 m, antennae, attack lines): to be built in engine/ (original)
- player rig: pass, set, approach, spike, block, tip, dig: to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- Block shadow drawn consistently in S3, S5 and S6
- BR inside the shadow in S3, outside (in the angle) in S5
- Point outcome never shown
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- English only: no Spanish fields, captions or overlays in this multisport episode
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP017 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
