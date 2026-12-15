# EP022 · handoff.md — para Google Antigravity

**Episodio:** EP022 · Rugby 2-on-1: Draw Before You Pass · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep022.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 34.5 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Ventana de 50 m de campo de rugby union. Línea de 22 en x 56.
6. Pase SIEMPRE hacia atrás: el receptor tiene x menor que el pasador en el momento del pase.
7. S3: D13 deriva hacia A13 y lo alcanza; congelar antes del placaje.
8. S5: A10 corre al hombro interior de D13; D13 se compromete; pase tardío; A13 rompe la línea. Congelar sin try.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- rugby union pitch adapter (try line, 22, 10 m dashes, 5 m and 15 m dashes): to be built in engine/ (original)
- player rig: carry in two hands, pass, dummy, tackle, kick: to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- Every pass travels backward
- No tackle impact and no try shown
- S5 pass only after D13 commits to A10
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- English only: no Spanish fields, captions or overlays in this multisport episode
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP022 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
