# EP016 · handoff.md — para Google Antigravity

**Episodio:** EP016 · F1 2026: Why the Attack Starts a Lap Earlier · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep016.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 36.0 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Mapa esquemático (adaptador de EP006). Línea de detección en x 30, recta principal de x 30 a x 92 (y 70).
6. Todas las cifras de diferencia llevan la etiqueta visible ILLUSTRATIVE.
7. S5: chip 'NEXT LAP' y halo eléctrico (azul claro) en CA cuando tiene Overtake Mode. Congelar lado a lado, sin completar el adelantamiento.
8. No usar logos de F1, FIA, equipos ni pilotos.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- F1 schematic adapter from EP006: track polyline, pit lane, two generic open-wheel cars (top-down): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- Gap chips show ILLUSTRATIVE
- S3: CA crosses the detection line > 1 s behind; S5: < 1 s
- Overtake not completed on screen
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- English only: no Spanish fields, captions or overlays in this multisport episode
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text
- Every number on screen carries the visible ILLUSTRATIVE tag (Juan's rule for simulated data)

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP016 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
