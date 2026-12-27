# EP015 · handoff.md — para Google Antigravity

**Episodio:** EP015 · Counter-Press: The Seconds After Losing It / Presión tras pérdida · v01  
**Canales:** football-en + football-es (una animación maestra, EN y ES)  
**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos

- `production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `script_EN.md`, `script_ES.md`: textos literales de locución.
- `research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).
- `episodes/_tools/specs/ep015.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción

1. Una animación maestra de 38.5 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.
4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.
5. El balón ya está perdido al inicio (B6 lo tiene). Nuestro equipo azul ataca hacia +x.
6. S3: A10, A8 y A9 se giran y trotan hacia su campo; B6 gira y juega vertical a B9.
7. S5: A10, A8 y A9 presionan de inmediato; A8 corta el pase de B6 a B8. Mostrar la recuperación y congelar ahí.
8. Fecha propuesta 1 de enero: Juan decide si se mueve.
9. **Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.
10. **Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.
11. **Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.
12. **Cada versión solo en su idioma:** la versión ES lleva rótulos, subtítulos, titular, portada y textos de plataforma solo en español (TikTok ES incluido); la EN, solo en inglés.

## Dependencias y licencias (bloquean el render final)

- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- football engine pitch + player rig (same as EP001-EP003): to be built in engine/ (original)
- font: PENDING: open licence (OFL), record in licenses/
- Prohibido: broadcast footage, club, team or league crests and logos, real player or driver likenesses or names, third-party voices or music.

## Criterios de aceptación (QA)

- JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json
- S3 and S5 start from the identical lost-ball state
- S5: A8 is on the B6->B8 lane when the pass is made
- Recovery shown as one simulated example (chip says PASS CUT OUT, not a guaranteed regain), then freeze
- S4 shows the pause card PRESS OR DROP? on the lost-ball frame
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

## Aprobación

- Guion: pendiente de Juan (`pipeline.py approve EP015 script --by Juan`, solo Juan).
- Final: pendiente. No publicar.
