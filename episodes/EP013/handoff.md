# EP013 · handoff.md — para Google Antigravity

**Episodio:** EP013 · Switch of Play: Overload to Isolate / Cambio de frente: cargar para aislar · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep013.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 39.5 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. Plano AMPLIO: todo el ancho (y 0-100) visible, cámara más alta que en EP007.
6. Contadores en S6: '5 v 4' sobre el lado izquierdo y '1 v 1' sobre A7 vs D2. Son conteos de la escena, sin etiqueta ILLUSTRATIVE.
7. Pase largo de A6 a A7 con parábola visible (z hasta ~6 m).
8. Congelar en la recepción de A7. No mostrar regate ni gol.
9. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
10. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
11. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
12. **Cada versión solo en su idioma:** la versión ES lleva rótulos, subtítulos, titular, portada y textos de plataforma solo en español (TikTok ES incluido); la EN, solo en inglés.

## Ensayo de 4 segundos (plano más difícil, 30 fps)

Plano: **S5 B · Back, then switch**. Fotograma 0 = 16.5 s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.

| Fotogramas | Qué pasa |
|---|---|
| 9–27 | D3 step in lane |
| 9–27 | D11 close down |
| 12–36 | A8 pass ground → A6 |
| 42–90 | A6 switch pass → A7 |
| 48–96 | D5 slide late |
| 48–96 | D8 slide late |
| 60–90 | D2 set 1v1 |
| 96–119 | Freeze. Path lines are drawn now over the route just seen; VO explains |

**Contacto: fotograma 36** (A6 receives (pass ground)). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima.
Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S3: pass into the crowded side intercepted by D3
- S5: switch reaches A7 before D5/D8 finish sliding
- No goal shown
- Weak-side inset (FAR SIDE) visible in S2 and at the start of S5; it never covers the ball or the crowded side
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
- Fixed reference in frame and anchored to the ground during the action: White ground mark at A8's starting spot (62,30) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation
- Single variable between A and B: Only what Left central midfielder (ON THE BALL) (A8) does changes; camera, scale, start, every other actor's path and speed are identical until +0.4 s into the play
- Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes
- Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI
- Comprehension test without sound, done by a person: 'Five players near the ball. The best option is far away.' → expected: 'Overload one side; finish on the other.'. If nobody watched it: PENDIENTE: Juan in qa_report.md

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP013 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
