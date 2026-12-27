# EP019 · handoff.md — para Google Antigravity

**Episodio:** EP019 · Receive Between the Lines / Recibe entre líneas · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep019.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 39.0 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Dibujar dos líneas horizontales translúcidas: línea de medios rival (D6-D8-D7) y línea defensiva (D4-D5). El 'bolsillo' entre ellas en verde en S5/S6.
6. S3: A10 baja y D8 lo sigue de cerca. S5: A10 sube al hueco; D6 y D8 no lo ven (miran el balón).
7. Congelar en la recepción de A10, antes de cualquier giro completo o remate.
8. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
9. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
10. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
11. **Cada versión solo en su idioma:** la versión ES lleva rótulos, subtítulos, titular, portada y textos de plataforma solo en español (TikTok ES incluido); la EN, solo en inglés.

## Ensayo de 4 segundos (plano más difícil, 30 fps)

Plano: **S5 B · Finds the pocket**. Fotograma 0 = 16.5 s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.

| Fotogramas | Qué pasa |
|---|---|
| 3–45 | A10 move into pocket |
| 48–78 | A5 through pass → A10 |
| 60–84 | D5 step late |
| 84–119 | Freeze. Path lines are drawn now over the route just seen; VO explains |

**Contacto: fotograma 78** (A10 receives (through pass)). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima.
Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S5 pass passes between D6 and D8 (gap) and reaches A10 in front of D4/D5
- S3 pass does not cross the midfield line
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
- Fixed reference in frame and anchored to the ground during the action: White ground mark at A5's starting spot (40,60) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation
- Single variable between A and B: Only what Attacking midfielder (THE RECEIVER) (A10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.1 s into the play
- Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes
- Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI
- Comprehension test without sound, done by a person: 'He comes closer to help. Why does that help nobody?' → expected: 'Don't come short in front of them; find the gap behind their midfield.'. If nobody watched it: PENDIENTE: Juan in qa_report.md

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP019 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
