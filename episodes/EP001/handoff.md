# EP001 · handoff.md — para Google Antigravity

**Episodio:** EP001 · Third-Man Run / El tercer hombre · v02
**Estado:** borrador; el registro sigue en PLANNED hasta que Codex revise el calendario W51. Luego SCRIPT_READY y aprobación de Juan. **No producir el render final hasta que Juan marque SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos
- `episodes/EP001/production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues y QA).
- `episodes/EP001/storyboard.md`: la misma información en tablas legibles, generada desde el JSON.
- `episodes/EP001/script_EN.md`, `script_ES.md`: textos literales para la locución.
- `episodes/EP001/research.md`: verificación táctica, fuentes y metodología.
- `episodes/_tools/ep001_gen.py` + `ep001_docs.py`: regeneran el JSON y los documentos, validan continuidad, velocidades y fuera de juego, y corren `validate_production` del repo. Si se cambia una jugada, se cambia ahí, no a mano en el JSON.

## Instrucciones de producción
1. Una sola animación maestra de 35.0 s a 30 fps y 1080×1920. EN y ES comparten exactamente la misma animación. Solo cambian la VO, los subtítulos, los rótulos, la tarjeta final y la miniatura.
2. Interpolar las posiciones entre eventos con easing suave. Ningún jugador ni el balón se teletransporta. El poseedor del balón solo cambia con eventos de pase, intercepción o recepción.
3. **S3 rewind:** reproducir en reversa el intervalo 6.8 → 3.0 s y terminar EXACTAMENTE en `restore_state_at_end` (= estado inicial de S2).
4. **S7/S8:** freeze del estado en el tiempo maestro 16.65 s (instante de la descarga), no del gol.
5. La carrera de A8 (S5) es curva y pasa por (55,60.5), por detrás de D6. Nunca debe cruzar por delante de él.
6. Las rampas de velocidad (S2 0.5x y S5 0.6x opcional) son solo visuales; no alteran los tiempos maestros. Si se usan, se compensan dentro de la escena.
7. Los subtítulos son provisionales: re-alinear con la forma de onda real de cada voz. Máximo 2 líneas y ~32 caracteres por línea, en la zona segura (y 250–1500 px).
8. Si una locución no cabe en su escena, **reportarlo a Claude/Juan** para reescribir la frase. No mover eventos deportivos.

## Dependencias y licencias (bloqueantes para el render final)
- Voz EN y ES: elegir TTS con licencia comercial o locutor, y documentarlo en `licenses/`. **PENDIENTE.**
- Música y SFX: originales o con licencia documentada. **PENDIENTE.** No usar audio "en tendencia" de la plataforma dentro del master.
- Tipografía con licencia abierta (OFL), registrada en `licenses/`. **PENDIENTE.**
- Prohibido: metraje de retransmisiones, escudos, jugadores reales, voces o música de terceros.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- A8 a la altura o detrás del balón en 16.65 s (no hay fuera de juego).
- Rótulos legibles en móvil: cada chip ≥ 26 px de alto de texto a 1080 de ancho.
- Ni un solo texto del otro idioma en cada versión (subtítulos, chips, tarjeta, CTA, miniatura).
- Audio a −14 LUFS integrados, pico real ≤ −1.5 dBTP.
- Entregables en `renders/EP001/`: `EP001_EN_v01.mp4`, `EP001_ES_v01.mp4`, `.srt` de cada idioma, `thumbnail_EN.png`, `thumbnail_ES.png` y `qa_report.md`.

## Estilo pedido a partir de la referencia (ver research.md §2)
- Chip de sección arriba a la izquierda, junto al chip de marca (overlay `section_chip_top_left_2`).
- Subtítulos con la palabra clave coloreada: rojo en el error, verde en la solución (siempre con icono en los rótulos).
- Cámara más inclinada que la referencia: la cancha debe llenar el cuadro; evitar que tribunas y árboles ocupen el 20–25 % superior.

## Riesgos
- El audio de la referencia no se transcribió ni escuchó; solo se midió su nivel.
- La densidad de eventos entre 15.5 y 17.6 s exige que la cámara siga con poco lag (0.15 s).
- La tarjeta final en ES tiene líneas más largas: revisar el ajuste de línea.

## Registro
La fila de EP001 en `editorial/episode_registry.csv` sigue en PLANNED. Al revisar Codex el calendario, Claude la pasa a SCRIPT_READY en un PR aparte (o en este, si sigue abierto).
