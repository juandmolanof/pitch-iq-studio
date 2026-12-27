# EP030 · handoff.md — para Google Antigravity

**Episodio:** EP030 · Attack the Closeout: Read It Before the Catch · v01  
**Canales:** multisport-en (SPORT IQ, solo inglés)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep030.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 37.5 s, 30 fps, 1080×1920. Solo inglés (SPORT IQ).
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Mismo punto de partida que EP028 (O3 en la esquina, X3 ayudando). Etiqueta 'YOU' sobre O3.
6. S3: O3 recibe y se queda con el balón; X3 cierra tranquilo y queda bien plantado. S5: O3 mira antes de recibir; X3 llega volando; O3 penetra por línea de fondo al recibir. Congelar antes de cualquier tiro o contacto.
7. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
8. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
9. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
10. **Cada versión solo en su idioma:** todo en inglés.

## Ensayo de 4 segundos (plano más difícil, 30 fps)

Plano: **S5 B · Read it, then drive**. Fotograma 0 = 15.5 s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.

| Fotogramas | Qué pasa |
|---|---|
| 0–12 | O3 scan head turn |
| 6–24 | X3 hard closeout |
| 6–24 | O1 skip pass → O3 |
| 24–36 | X3 fly by |
| 26–50 | O3 baseline drive on catch |
| 54–119 | Freeze. Path lines are drawn now over the route just seen; VO explains |

**Contacto: fotograma 24** (O3 receives (skip pass)). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima.
Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.

## Dependencias y licencias (bloquean el render final)

- Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- basketball half-court adapter (floor, lines, hoop) from EP004: to be built in engine/ (original)
- player rig: dribble, pass, catch, closeout, box-out stance: to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S5: O3 scans before the catch
- S5: drive starts on the catch, X3 past O3
- No shot result, contact or foul shown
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
- Fixed reference in frame and anchored to the ground during the action: White ground mark at O3's starting spot (90,8) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation
- Single variable between A and B: Only what YOU (corner) (O3) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play
- Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes
- Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI
- Comprehension test without sound, done by a person: 'You catch it wide open. Two seconds later, you're not.' → expected: 'You're most open on the catch: short closeout, shoot; hard closeout, drive.'. If nobody watched it: PENDIENTE: Juan in qa_report.md

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP030 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
