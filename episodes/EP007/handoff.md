# EP007 · handoff.md — para Google Antigravity

**Episodio:** EP007 · The Blind-Side Run / El desmarque por el lado ciego · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep007.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 36.0 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. **Cono de visión** de D5: triángulo translúcido blanco desde su cabeza hacia el balón, visible en S2, S3, S5 y S6. A9 queda DENTRO del cono en S3 y FUERA en S5/S6.
6. S3 y S5 empiezan del estado exacto de S2; S4 termina en `restore_state_at_end`.
7. En S3 D5 intercepta el pase: no mostrar contragolpe. En S5 congelar en la recepción de A9, antes de cualquier remate.
8. Fuera de juego: en el pase de S5 (master 18.8 s) A9 está a la altura de D4 o por detrás. Revisar en el render.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S3: A9 runs in FRONT of D5 (inside the vision cone); S5: A9 starts on D5's far side (outside the cone) and runs behind him
- A9 onside at both passes (level with or behind the second-last defender)
- No goal shown
- Pass frame of S5 (master 18.8 s) checked frame by frame: A9 level with or behind D4 (x 81); ONSIDE line visible 18.8-19.6 s
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- EN and ES share the same animation; only VO, captions and overlay text differ; no mixed language
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP007 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
