# EP009 · handoff.md — para Google Antigravity

**Episodio:** EP009 · Pressing Triggers: the Back Pass / Señales de presión: el pase atrás · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep009.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 36.5 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. **Colores:** aquí NUESTRO equipo (azul, A) es el que presiona y el rival (naranja, B) tiene el balón. El eje x apunta al arco rival (B1 en x 96).
6. S5: la carrera de A9 es CURVA (por fuera de la línea B1→B4), no recta al arquero. Dibujar la sombra de cobertura (triángulo gris detrás de A9).
7. Congelar antes de que el arquero decida. No mostrar robo ni gol.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S3: A9 presses B4 with no trigger and B4 passes square to B5
- S5: A9 starts his sprint exactly when B4 plays back to B1 (master 17.5 s)
- A9's run curves to block the B1->B5 lane; A11 steps toward B4 (pressing chain)
- S4 shows the prediction card WHEN WOULD YOU PRESS? on the reset frame
- No recovery or goal shown
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- EN and ES share the same animation; only VO, captions and overlay text differ; no mixed language
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP009 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
