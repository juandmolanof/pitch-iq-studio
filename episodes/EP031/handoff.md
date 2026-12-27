# EP031 · handoff.md — para Google Antigravity

**Episodio:** EP031 · The False Nine: Drop to Open the Door / El falso nueve: bajar para abrir la puerta · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep031.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 39.0 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. S3: A9 se queda entre D4 y D5; recibe de espaldas y los dos centrales cierran. Congelar sin pérdida.
6. S5: A9 baja a x 68; D4 lo sigue; el hueco de D4 en verde; A11 ataca en diagonal. A11 en posición legal al salir el pase (detrás de D5).
7. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
8. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
9. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
10. **Cada versión solo en su idioma:** la versión ES lleva rótulos, subtítulos, titular, portada y textos de plataforma solo en español (TikTok ES incluido); la EN, solo en inglés.

## Ensayo de 4 segundos (plano más difícil, 30 fps)

Plano: **S5 B · Drops**. Fotograma 0 = 16 s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.

| Fotogramas | Qué pasa |
|---|---|
| 0–54 | A9 drop deep |
| 6–60 | D4 follow out |
| 24–90 | A11 diagonal run |
| 36–84 | D2 chase |
| 54–87 | A8 through pass → A11 |
| 90–119 | Freeze. Path lines are drawn now over the route just seen; VO explains |

**Contacto: fotograma 87** (A11 receives (through pass)). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima.
Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S5: A11 behind D5's line at the pass
- D4 visibly leaves the back line
- No goal shown
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- EN and ES share the same animation; only VO, captions and overlay text differ; no mixed language
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text
- S1 frame 0 already shows the XL headline (hook_headline_xl, 2 lines, top centre, inside safe area) and the shot opens tight on the key duel: players at least ~35% of frame height, then pull out to the tactical view
- Final ends on the follow card: spoken + on-screen follow line with the publish days
- Final export carries NO 'BORRADOR', 'DRAFT', 'PREVIEW' or any work-in-progress label/watermark
- Each language version carries ONLY its own language: overlays, captions, headline, cover, title and the platform text (no English in the ES TikTok/Reel/Short)
- Fixed reference in frame and anchored to the ground during the action: White ground mark at A9's starting spot (82,48) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation
- Single variable between A and B: Only what Striker (THE FALSE NINE) (A9) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play
- Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes
- Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI
- Comprehension test without sound, done by a person: 'The striker runs away from goal. On purpose. Why?' → expected: 'If he follows you, someone else gets his space.'. If nobody watched it: PENDIENTE: Juan in qa_report.md

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP031 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
