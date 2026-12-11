# EP004 · handoff.md — para Google Antigravity

**Episodio:** EP004 · The Second Defender Decides the Pick-and-Roll · v01 · `basketball` · canal `multisport-en` · locales `EN`
**Estado:** SCRIPT_READY. **No producir el render final hasta que Juan lo pase a SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md` y `docs/RENDER_MANIFEST.md`.

## Archivos (paquete multisport: 6 archivos, sin script_ES)
- `production.json`: **fuente de verdad** (contrato v3). Pasa `validate_production`.
- `storyboard.md`: tablas por escena, generadas desde el JSON.
- `script_EN.md`: texto literal de locución y subtítulos.
- `research.md`, `publishing.md`, `handoff.md`.
- Generadores: `episodes/_tools/ep004_gen.py` y `ep004_docs.py`. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción
1. Una animación de 38.0 s, 30 fps, 1080×1920, vista cenital de media cancha (adaptador de baloncesto en `engine/`).
2. S5 y S7 empiezan en el estado EXACTO de S2 (rebobinado S4 y reinicio S6).
3. El bloqueo debe verse legal: O5 quieto desde 5.2 s, contacto suave.
4. No mostrar si el tiro entra. Congelados en 9.6, 17.4 y 26.8 s.
5. Jugadores genéricos: sin parecidos con jugadores NBA, sin logos de liga ni de equipos.
6. Interpolación suave; nada se teletransporta.
7. Subtítulos provisionales: re-alinear con la voz real. ≤ 42 caracteres por cue, máximo 2 líneas, zona segura.
8. Si una frase no cabe en su escena, avisar a Claude/Juan para reescribirla. No mover eventos.

## Licencias (bloquean el render final)
Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- Pase picado de S7 bota una vez y pasa por debajo de las manos de X5.
- Ningún texto en español.
- Audio −14 LUFS integrados, pico real ≤ −1.5 dBTP.
- Entregables en `renders/EP004/`: `EP004_EN_v01.mp4`, `.srt` EN, `thumbnail_EN.png`, `qa_report.md`, `manifest.json`.
