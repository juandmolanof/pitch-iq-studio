# EP012 · handoff.md — para Google Antigravity

**Episodio:** EP012 · The Screen Pass: Why the Line Lets Them In · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep012.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 34.0 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Ventana de 50 yardas (adaptador de EP005). LOS en x 30.
6. S4 es una pausa de predicción: congelado de S3 al final, sin voz, cuenta 3-2-1 en pantalla.
7. S5 continúa EXACTAMENTE desde el estado final de S3 (misma jugada, no es un rewind).
8. Linieros O5, O6, O7: nunca más allá de x 32 (1 yarda) antes de la recepción. La recepción de O2 ocurre detrás de la LOS (x 25).
9. Congelar en la recepción con los linieros por delante. Sin placaje ni touchdown.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- gridiron adapter from EP005 (turf, yard lines, hashes, LOS line): to be built in engine/ (original)
- player rig with helmets/pads in generic colours: to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- Catch behind the line of scrimmage (x < 30)
- Linemen O5-O7 stay at x <= 32 until the catch
- S5 starts from S3's exact end state
- No tackle or touchdown shown
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Single continuous timeline; freeze scenes use the stated master time
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- English only: no Spanish fields, captions or overlays in this multisport episode
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP012 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
