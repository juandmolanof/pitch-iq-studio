# EP047 · handoff.md — para Google Antigravity

**Episodio:** EP047 · Four Verticals: Four Runners, Three Deep · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep047.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 37.5 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. LOS en x 30. Tercios profundos dibujados en S2 (tres franjas).
6. S3: solo O8 y O9 van profundo; O10 y O11 hacen rutas cortas; todo cubierto. Congelar.
7. S5: cuatro verticales; D9 se inclina hacia O11; balón a O10 por la costura. Congelar con el balón llegando.
8. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
9. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
10. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
11. **Cada versión solo en su idioma:** todo en inglés.

## Ensayo de 4 segundos (plano más difícil, 30 fps)

Plano: **S5 B · Four deep**. Fotograma 0 = 15.5 s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.

| Fotogramas | Qué pasa |
|---|---|
| 6–15 | O5 snap → O1 |
| 9–63 | O8 go route |
| 9–63 | O9 go route |
| 9–63 | D7 bail deep third |
| 9–63 | D8 bail deep third |
| 9–66 | O11 seam |
| 9–66 | O10 seam |
| 9–54 | D9 lean to seam |
| 9–39 | D10 curl drop |
| 9–39 | D11 curl drop |
| 15–33 | O1 drop |
| 57–87 | O1 throw → O10 |
| 81–119 | Freeze. Path lines are drawn now over the route just seen; VO explains |

**Contacto: fotograma 15** (O1 receives (snap)). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima.
Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- gridiron adapter from EP005 (turf, yard lines, hashes, LOS line): to be built in engine/ (original)
- player rig with helmets/pads in generic colours: to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- Same snap and coverage in A and B
- Ball in the air at the freeze, no catch outcome
- Three deep defenders visible
- Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive
- Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state
- No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match
- English only: no Spanish fields, captions or overlays in this multisport episode
- Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render
- Blue/orange team pair; green/red meanings always also carried by icon and text
- S1 frame 0 already shows the XL headline (hook_headline_xl, 2 lines, top centre, inside safe area) and the shot opens tight on the key duel: players at least ~35% of frame height, then pull out to the tactical view
- Final ends on the follow card: spoken + on-screen follow line with the publish days
- Final export carries NO 'BORRADOR', 'DRAFT', 'PREVIEW' or any work-in-progress label/watermark
- Each language version carries ONLY its own language: overlays, captions, headline, cover, title and the platform text (no English in the ES TikTok/Reel/Short)
- Fixed reference in frame and anchored to the ground during the action: White ground mark at O10's starting spot (29.5,72) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation
- Single variable between A and B: Only what Slot right (O10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.3 s into the play
- Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes
- Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI
- Comprehension test without sound, done by a person: 'Three defenders deep. Four receivers running at them. Do the math.' → expected: 'Three deep can't cover four: watch the middle safety and throw away from him.'. If nobody watched it: PENDIENTE: Juan in qa_report.md

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP047 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
