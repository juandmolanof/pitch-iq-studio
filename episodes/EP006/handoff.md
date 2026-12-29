# EP006 · handoff.md — para Google Antigravity

**Episodio:** EP006 · The Undercut: Pass Without Overtaking on Track · v01 · `formula_1` · canal `multisport-en` · locales `EN`
**Estado:** SCRIPT_READY. **No producir el render final hasta que Juan lo pase a SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md` y `docs/RENDER_MANIFEST.md`.

## Archivos (paquete multisport: 6 archivos, sin script_ES)
- `production.json`: **fuente de verdad** (contrato v3). Pasa `validate_production`.
- `storyboard.md`: tablas por escena, generadas desde el JSON.
- `script_EN.md`: texto literal de locución y subtítulos.
- `research.md`, `publishing.md`, `handoff.md`.
- Generadores: `episodes/_tools/ep006_gen.py` y `ep006_docs.py`. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción
1. Una animación de 42.0 s, 30 fps, 1080×1920: mapa esquemático en el 55 % superior, panel de tiempos en el 45 % inferior.
2. Los coches siguen la polilínea `track_polyline_clockwise_on_screen` o el pit lane; nunca salen de ellos. Velocidades del mapa esquemáticas.
3. Orden de boxes: entrada → pit lane → parada → pit lane → salida.
4. Etiqueta ILLUSTRATIVE NUMBERS visible siempre que haya un número.
5. Coches genéricos de monoplaza vistos desde arriba; sin logos F1/FIA, libreas, pilotos, circuitos reales ni sonido de retransmisión.
6. Interpolación suave; nada se teletransporta.
7. Subtítulos provisionales: re-alinear con la voz real. ≤ 42 caracteres por cue, máximo 2 líneas, zona segura.
8. Si una frase no cabe en su escena, avisar a Claude/Juan para reescribirla. No mover eventos.

## Licencias (bloquean el render final)
Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- CA pasa la salida de boxes justo antes de que CB se reincorpore (28.4 s).
- Ningún texto en español.
- Audio −14 LUFS integrados, pico real ≤ −1.5 dBTP.
- Entregables en `renders/EP006/`: `EP006_EN_v01.mp4`, `.srt` EN, `thumbnail_EN.png`, `qa_report.md`, `manifest.json`.
